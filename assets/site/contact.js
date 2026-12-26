/* Contact form: builds the lead the CRM's /api/website-lead takes, and posts it.
   The visitor is only told it went through when the server answers {ok:true}. */
var INTERESTS = ["crm", "website", "phone", "ledgerpro"];
var SPEND_KEYS = ["crm", "website", "phone", "accounting"];
var SPEND_MAX = 100000; // the CRM rejects the whole lead if a spend value is outside 0..100000

// ?want=crm,phone -> the boxes to tick. Unknown names are dropped.
function wantFromQuery(search) {
  var m = /[?&]want=([^&]*)/.exec(search || "");
  if (!m) return [];
  var raw;
  try { raw = decodeURIComponent(m[1]); } catch (x) { return []; } // a malformed query must not break the page
  var want = raw.split(",").map(function (t) { return t.trim().toLowerCase(); });
  return INTERESTS.filter(function (k) { return want.indexOf(k) !== -1; });
}

// The server's JSON, or {ok:false} when the body is not JSON: only a real {ok:true} counts as sent.
function readReply(r) {
  return r.json().catch(function () { return { ok: false }; });
}

// Only the four spend keys, only finite numbers from 0 to SPEND_MAX. Null when nothing is left.
function cleanSpend(spend) {
  if (!spend || typeof spend !== "object") return null;
  var out = {}, any = false;
  SPEND_KEYS.forEach(function (k) {
    var v = spend[k];
    if (typeof v === "number" && isFinite(v) && v >= 0 && v <= SPEND_MAX) { out[k] = v; any = true; }
  });
  return any ? out : null;
}

// The form's action is the production CRM; on localhost the same path goes to the page's own origin instead.
function leadUrl(action, loc) {
  var local = loc && (loc.hostname === "localhost" || loc.hostname === "127.0.0.1");
  return local ? loc.origin + String(action).replace(/^https?:\/\/[^\/]+/, "") : action;
}

function isLiveHost(hostname) {
  return /(^|\.)topshelfsolutions\.io$/.test(String(hostname || ""));
}

function leadPayload(fields, spend, page) {
  var note = (fields.need || "").trim();
  var picked = fields.interests || [];
  var payload = {
    name: (fields.name || "").trim(),
    business: (fields.business || "").trim(),
    email: (fields.email || "").trim(),
    phone: (fields.phone || "").trim(),
    need: "Users: " + (fields.users || "") + (note ? "\n" + note : ""),
    industry: fields.industry || "",
    sms_consent: fields.sms_consent === "yes",
    source: "website-form",
    interests: INTERESTS.filter(function (k) { return picked.indexOf(k) !== -1; }),
    page: page
  };
  var s = cleanSpend(spend);
  if (s) payload.spend = s;
  return payload;
}

if (typeof module === "object" && module.exports) module.exports = { isLiveHost: isLiveHost, leadUrl: leadUrl, leadPayload: leadPayload, wantFromQuery: wantFromQuery, readReply: readReply };

if (typeof document !== "undefined") {
  (function () {
    var form = document.getElementById("contact-form");
    if (!form) return;
    var err = document.getElementById("form-error");
    var lead = document.getElementById("form-error-lead");
    var btn = form.querySelector('button[type="submit"]');
    var label = btn.textContent;

    wantFromQuery(location.search).forEach(function (k) {
      var box = form.querySelector('input[name="interests"][value="' + k + '"]');
      if (box) box.checked = true;
    });
    // someone who came for a website reads about the website, not the free CRM setup
    if (/[?&]want=website(&|$)/.test(location.search)) document.documentElement.classList.add("want-web");
    // the trade and team size picked on another page come along
    try {
      [["industry", "ts-trade"], ["users", "ts-size"]].forEach(function (p) {
        var v = localStorage.getItem(p[1]), s = form.elements[p[0]];
        if (v && [].some.call(s.options, function (o) { return o.value === v; })) s.value = v;
      });
      var need = form.elements.need, ph = JSON.parse(need.getAttribute("data-ph"))[localStorage.getItem("ts-trade")];
      if (ph) need.placeholder = ph;
      // the total they built on Pricing, with the same boxes ticked
      var built = JSON.parse(sessionStorage.getItem("ts-build")), line = form.querySelector(".cf-build");
      if (built && line && !/want=website/.test(location.search)) {
        var names = { crm: "CRM", phone: "phone line", ledgerpro: "LedgerPro", website: "website" };
        var items = built.want.map(function (k) { return names[k]; }).join(", ");
        line.textContent = built.total; line.hidden = false;
        line.appendChild(document.createElement("small")).textContent = "Your total from Pricing: " + items + "." + (built.want.indexOf("phone") > 0 ? " Phone use past the included amounts costs extra. The rates are on the Pricing page." : "");
        built.want.forEach(function (k) { var b = form.querySelector('input[name="interests"][value="' + k + '"]'); if (b) b.checked = true; });
        // the total only stands while the form still says what it was built from
        var kept = [].slice.call(line.childNodes), same = true, boxes = [].slice.call(form.querySelectorAll('input[name="interests"]'));
        var sync = function () {
          var now = form.elements.users.value === built.size && boxes.every(function (b) { return b.checked === (built.want.indexOf(b.value) !== -1); });
          if (now === same) return;
          same = now; line.textContent = "";
          if (now) { kept.forEach(function (n) { line.appendChild(n); }); return; }
          var s = line.appendChild(document.createElement("small")), a = document.createElement("a");
          a.href = "pricing.html"; a.textContent = "See your new total on Pricing";
          s.append("You changed your picks. ", a);
        };
        form.addEventListener("change", sync); sync();
      }
      // the sample website for that trade, next to the form
      var sample = function (slug) {
        var mine = document.querySelector('.contact-shot img[data-slug="' + slug + '"]');
        if (mine) [].forEach.call(document.querySelectorAll(".contact-shot img"), function (x) { x.hidden = x !== mine; });
      };
      sample(localStorage.getItem("ts-trade"));
      form.elements.industry.addEventListener("change", function () { sample(this.value); });
    } catch (e) {}

    function fail(msg) {
      lead.textContent = msg;
      err.hidden = false;
      btn.disabled = false;
      btn.textContent = label;
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      err.hidden = true;
      btn.disabled = true;
      btn.textContent = "Sending…";

      var f = new FormData(form);
      var spend = null;
      try { spend = JSON.parse(sessionStorage.getItem("ts_spend")); } catch (x) { spend = null; } // blocked storage: no spend
      var payload = leadPayload({
        name: f.get("name"), business: f.get("business"), email: f.get("email"), phone: f.get("phone"),
        users: f.get("users"), need: f.get("need"), industry: f.get("industry"),
        sms_consent: f.get("sms_consent"), interests: f.getAll("interests")
      }, spend, location.pathname);

      // Only the live site sends a real lead. Anywhere else (localhost, a file, a preview) nothing leaves the page.
      if (!isLiveHost(location.hostname)) {
        console.info("Contact form: not on topshelfsolutions.io, so nothing was sent.", payload);
        location.href = "thank-you.html";
        return;
      }

      fetch(leadUrl(form.action, location), {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "application/json" },
        body: JSON.stringify(payload)
      })
        .then(readReply)
        .then(function (d) {
          if (d && d.ok) { if (window.tsTrack) window.tsTrack("generate_lead"); location.href = "thank-you.html"; return; }
          fail("We couldn't send that just now.");
        })
        .catch(function () { fail("We couldn't reach our server."); });
    });
  })();
}
