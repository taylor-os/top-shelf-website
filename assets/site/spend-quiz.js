/* Spend quiz pop-up: "What do you pay now?" The visitor types what they pay for a CRM, website,
   phone system and accounting software; we set it next to our prices. Their numbers and our prices only.
   Prices come from pricing.js (PRICES, clampLines), which the page loads first. Copy is the JSON block
   #spend-quiz-copy. Opens only from its tab, which steps aside whenever it would cover content. Styles live in style.css (.sq-*). */
var SQ_PRICE = typeof module === "object" && module.exports ? require("./pricing.js") : { PRICES: PRICES, clampLines: clampLines, overLines: overLines };

// "$1,200" -> 1200. Blank, non-numeric or negative is null (not answered).
function parseMoney(v) {
  var s = String(v == null ? "" : v).replace(/[$,\s]/g, "");
  var n = /^\d+(\.\d+)?$/.test(s) ? Number(s) : null;
  return n !== null && isFinite(n) ? n : null;
}

function spendCompare(answers, opts) {
  var P = SQ_PRICE.PRICES, users = opts && opts.users;
  var ours = {
    crm: typeof P.crm[users] === "number" ? P.crm[users] : null,
    phone: SQ_PRICE.overLines(opts && opts.lines) ? null : P.phone * SQ_PRICE.clampLines(opts && opts.lines),
    accounting: P.ledgerpro,
    website: null
  };
  var rows = [], theirs = 0, mine = 0, call = false;
  ["crm", "website", "phone", "accounting"].forEach(function (key) {
    var t = parseMoney(answers && answers[key]);
    if (t === null) return;
    rows.push({ key: key, theirs: t, ours: ours[key], oneTime: key === "website" ? P.website : null });
    if (key === "website") return;
    theirs += t;
    if (ours[key] === null) call = true; else mine += ours[key];
  });
  // Phone and accounting are only sold with the CRM, so a total that has them also has the CRM.
  var has = function (k) { return rows.some(function (r) { return r.key === k; }); };
  var crmAdded = !has("crm") && (has("phone") || has("accounting"));
  if (crmAdded) { if (ours.crm === null) call = true; else mine += ours.crm; }
  var oursMonthly = call ? null : mine;
  return { rows: rows, theirsMonthly: theirs, oursMonthly: oursMonthly, crmAdded: crmAdded && !call ? ours.crm : null,
           diff: oursMonthly === null ? null : theirs - oursMonthly, answered: rows.length };
}

if (typeof module === "object" && module.exports) module.exports = { spendCompare: spendCompare, parseMoney: parseMoney };

if (typeof document !== "undefined") {
  (function () {
    var node = document.getElementById("spend-quiz-copy");
    if (!node) return;
    var T = JSON.parse(node.textContent), KEYS = ["crm", "website", "phone", "accounting"];
    var root, card, tab, opened = false, lastFocus = null;

    function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
    function money(n) { return "$" + n.toLocaleString("en-US"); }
    function fill(str, o) { return str.replace(/\{(\w+)\}/g, function (m, k) { return o[k]; }); }

    function formHtml() {
      var inputs = KEYS.map(function (k) {
        return '<label class="sq-f"><span>' + esc(T.fields[k]) + '</span>' + (k === "website" ? '<small class="sq-hint">' + esc(T.website_hint) + "</small>" : "") + '<input type="text" inputmode="decimal" autocomplete="off" name="' + k + '" placeholder="$"></label>';
      }).join("");
      var users = T.users_options.map(function (o) { return '<option value="' + esc(o.value) + '">' + esc(o.label) + "</option>"; }).join("");
      return '<form class="sq-form" novalidate>' + inputs +
        '<label class="sq-f"><span>' + esc(T.users) + '</span><select name="users">' + users + "</select></label>" +
        '<label class="sq-f"><span>' + esc(T.lines) + '</span><input type="number" name="lines" min="1" max="20" value="1" inputmode="numeric"></label>' +
        '<button class="btn btn-main sq-go" type="submit">' + esc(T.submit) + "</button></form>";
    }

    function rowHtml(r, lines) {
      var label = esc(T.labels[r.key]), you = money(r.theirs), us, note = "";
      if (r.key === "website") { us = ""; note = fill(T.website_note, { ours: money(r.oneTime) }); }
      else {
        us = r.ours === null ? T.call : money(r.ours) + " " + (r.key === "phone" && lines > 1 ? T.per_month : r.key === "phone" ? T.per_line : T.per_month);
        if (r.key === "phone") note = T.phone_note;
        if (r.key === "accounting") note = T.accounting_note;
      }
      return '<li class="sq-row"><strong>' + label + '</strong><span>' + esc(T.you) + " " + esc(you) + '</span>' +
        (us ? "<span>" + esc(T.ours) + " " + esc(us) + "</span>" : "") + (note ? '<em class="sq-note">' + esc(note) + "</em>" : "") + "</li>";
    }

    function resultHtml(res, lines) {
      if (!res.answered) return '<p class="sq-none">' + esc(T.none) + "</p>";
      var monthly = res.rows.some(function (r) { return r.key !== "website"; });
      var totals = "";
      if (monthly) {
        totals = "<p>" + esc(fill(T.total_you, { theirs: money(res.theirsMonthly) })) + "</p>" +
          "<p>" + esc(res.oursMonthly === null ? T.total_call : fill(T.total_ours, { ours: money(res.oursMonthly) })) + "</p>" +
          (res.crmAdded !== null ? '<p class="sq-note">' + esc(fill(T.crm_added, { crm: money(res.crmAdded) })) + "</p>" : "") +
          (res.diff > 0 ? '<p class="sq-diff">' + esc(fill(T.diff, { diff: money(res.diff) })) + "</p>" : "");
      }
      return '<ul class="sq-rows">' + res.rows.map(function (r) { return rowHtml(r, lines); }).join("") + "</ul>" + '<div class="sq-totals">' + totals + "</div>";
    }

    function store(answers) {
      var o = {};
      KEYS.forEach(function (k) { var n = parseMoney(answers[k]); if (n !== null) o[k] = n; });
      try { sessionStorage.setItem("ts_spend", JSON.stringify(o)); } catch (e) {}
    }

    function show() {
      var f = card.querySelector(".sq-form"), a = {};
      KEYS.forEach(function (k) { a[k] = f.elements[k].value; });
      var lines = SQ_PRICE.clampLines(f.elements.lines.value);
      var res = spendCompare(a, { users: f.elements.users.value, lines: f.elements.lines.value });
      store(a);
      card.querySelector(".sq-result").innerHTML = resultHtml(res, lines) + '<div class="ctas sq-acts"><a class="btn btn-main" href="' + esc(T.cta_href) + '">' + esc(T.cta) +
        '</a><button class="btn btn-ghost sq-edit" type="button">' + esc(T.edit) + "</button></div>";
      card.querySelector(".sq-edit").addEventListener("click", function () { card.querySelector(".sq-result").innerHTML = ""; f.hidden = false; f.elements[0].focus(); });
      f.hidden = true;
      card.querySelector(".sq-result a").focus();
    }

    function build() {
      root = document.createElement("div"); root.className = "sq"; root.hidden = true;
      root.innerHTML = '<div class="sq-card" role="dialog" aria-modal="true" aria-labelledby="sq-h" tabindex="-1">' +
        '<button type="button" class="sq-x" aria-label="' + esc(T.close) + '">&times;</button>' +
        '<p class="eyebrow">' + esc(T.kicker) + '</p><h2 class="h3" id="sq-h">' + esc(T.title) + '</h2>' +
        '<p class="sq-sub">' + esc(T.sub) + "</p>" + formHtml() + '<div class="sq-result" aria-live="polite"></div></div>';
      document.body.appendChild(root);
      card = root.firstChild;
      card.querySelector(".sq-form").addEventListener("submit", function (ev) { ev.preventDefault(); show(); });
      card.querySelector(".sq-x").addEventListener("click", close);
      root.addEventListener("click", function (ev) { if (ev.target === root) close(); });
      document.addEventListener("keydown", function (ev) {
        if (!opened) return;
        if (ev.key === "Escape") { ev.preventDefault(); close(); } else if (ev.key === "Tab") trap(ev);
      });
      tab = document.createElement("button"); tab.type = "button"; tab.className = "sq-tab"; tab.textContent = T.tab;
      tab.addEventListener("click", open);
      document.body.appendChild(tab);
    }

    function trap(ev) {
      var f = [].slice.call(card.querySelectorAll("a[href],button,input,select")).filter(function (el) { return el.offsetParent !== null; });
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1], a = document.activeElement;
      if (ev.shiftKey && (a === first || a === card)) { ev.preventDefault(); last.focus(); }
      else if (!ev.shiftKey && a === last) { ev.preventDefault(); first.focus(); }
      else if (!card.contains(a)) { ev.preventDefault(); first.focus(); }
    }

    function open() {
      if (opened) return;
      opened = true; lastFocus = document.activeElement;
      root.hidden = false; tab.hidden = true; document.documentElement.style.overflow = "hidden";
      var f = card.querySelector(".sq-form");
      (f.hidden ? card.querySelector(".sq-result a") : f.elements[0]).focus();
    }
    function close() {
      if (!opened) return;
      opened = false;
      root.hidden = true; tab.hidden = false; document.documentElement.style.overflow = "";
      (lastFocus && lastFocus !== document.body && lastFocus.focus ? lastFocus : tab).focus();
    }

    // The tab steps aside whenever it would sit on top of words, a link, a price or a picture,
    // and comes back over empty space. It never opens the quiz by itself.
    // Content = anything you can tap, any picture, or any element holding its own words.
    var TAPPABLE = "a,button,input,select,textarea,summary,label,img,video,svg,canvas,figure";
    function isContent(el) {
      if (!el.matches || el === document.body || el === document.documentElement) return false;
      if (el.matches(TAPPABLE)) return true;
      for (var n = el.firstChild; n; n = n.nextSibling) if (n.nodeType === 3 && n.nodeValue.trim()) return true;
      return false;
    }
    function blocked() {
      if (tab.hidden) return false;
      var r = tab.getBoundingClientRect(), hit = false;
      [0, 0.25, 0.5, 0.75, 1].forEach(function (fx) {
        [0, 0.5, 1].forEach(function (fy) {
          (document.elementsFromPoint(r.left + r.width * fx, r.top + r.height * fy) || []).forEach(function (el) {
            if (!hit && !tab.contains(el) && isContent(el)) hit = true;
          });
        });
      });
      return hit;
    }
    function watch() {
      var queued = false;
      function check() { queued = false; tab.classList.toggle("sq-tab-off", blocked()); }
      function soon() { if (!queued) { queued = true; requestAnimationFrame(check); } }
      window.addEventListener("scroll", soon, { passive: true });
      window.addEventListener("resize", soon);
      setInterval(soon, 300);  // reveals and scroll scenes move things under a still page
      soon();
    }

    function init() { build(); watch(); }
    if (document.readyState !== "loading") init(); else document.addEventListener("DOMContentLoaded", init);
  })();
}
