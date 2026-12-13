/* Pricing page: the monthly total for the CRM plus the add-ons the visitor ticks.
   PRICES and clampLines are the one copy of the price table; the spend quiz reuses them.
   The website is a one-time price and is never part of the monthly total. */
var PRICES = { crm: { "1-10": 99, "11-25": 199 }, phone: 99, ledgerpro: 50, website: 499 };

// Phone lines: a whole number from 1 to 20. Anything that is not a number counts as 1.
function clampLines(lines) {
  var n = parseInt(lines, 10);
  return isNaN(n) || n < 1 ? 1 : Math.min(n, 20);
}

// More than 20 phone lines is a call, not a number.
function overLines(lines) { return parseInt(lines, 10) > 20; }

// A number of dollars a month, or null when the team size or the line count needs a call (26+ users, over 20 lines or unknown).
function bundleTotal(o) {
  var crm = PRICES.crm[o.users];
  if (typeof crm !== "number" || (o.phone && overLines(o.lines))) return null;
  return crm + (o.phone ? PRICES.phone * clampLines(o.lines) : 0) + (o.ledgerpro ? PRICES.ledgerpro : 0);
}

if (typeof module === "object" && module.exports) module.exports = { bundleTotal: bundleTotal, PRICES: PRICES, clampLines: clampLines, overLines: overLines };

if (typeof document !== "undefined") {
  (function () {
    var form = document.getElementById("bundle");
    var out = document.getElementById("bundle-total");
    if (!form || !out) return;
    function update() {
      form.lines.disabled = !form.phone.checked;
      var t = bundleTotal({ users: form.users.value, phone: form.phone.checked, lines: form.lines.value, ledgerpro: form.ledgerpro.checked });
      out.textContent = t === null ? "Call for pricing" : "$" + t;
      // the rows in the animation up top tick the same boxes, and each team size shows its own total
      [].forEach.call(document.querySelectorAll("[data-add]"), function (b) { var k = b.getAttribute("data-add"); b.setAttribute("aria-pressed", String(k === "website" ? web : form[k].checked)); });
      [].forEach.call(document.querySelectorAll("[data-sum]"), function (b, i) {
        var s = bundleTotal({ users: ["1-10", "11-25"][i], phone: form.phone.checked, lines: form.lines.value, ledgerpro: form.ledgerpro.checked });
        var mine = b.parentNode, n = mine.querySelector("[data-sum-note]");
        mine.hidden = s === null || !(web || form.phone.checked || form.ledgerpro.checked);
        b.textContent = "$" + s;
        var sum = ["$" + PRICES.crm[["1-10", "11-25"][i]]].concat(form.phone.checked ? "$" + (s - PRICES.crm[["1-10", "11-25"][i]] - (form.ledgerpro.checked ? PRICES.ledgerpro : 0)) : [], form.ledgerpro.checked ? "$" + PRICES.ledgerpro : []);
        n.textContent = "a month" + (sum.length > 1 ? ": " + sum.join(" + ") : "") + (web ? ", plus $" + PRICES.website + " one time" : "");
        var go = b.closest(".hs-st").querySelector("[data-go]");
        go.textContent = mine.hidden ? "Start with the CRM, " + sum[0] + " a month" : "Start with this total";
      });
    }
    var web = false;
    // what they built comes along to the contact form
    function keep() {
      var want = ["crm"].concat(web ? "website" : [], form.phone.checked ? "phone" : [], form.ledgerpro.checked ? "ledgerpro" : []);
      var t = bundleTotal({ users: form.users.value, phone: form.phone.checked, lines: form.lines.value, ledgerpro: form.ledgerpro.checked });
      try {
        localStorage.setItem("ts-size", form.users.value);
        if (t === null) sessionStorage.removeItem("ts-build");
        else sessionStorage.setItem("ts-build", JSON.stringify({ want: want, total: "$" + t + " a month" + (web ? " + $" + PRICES.website + " one time" : "") }));
      } catch (e) {}
    }
    [].forEach.call(document.querySelectorAll("[data-add]"), function (b) {
      b.addEventListener("click", function () { var k = b.getAttribute("data-add"); if (k === "website") web = !web; else form[k].checked = !form[k].checked; update(); keep(); });
    });
    [].forEach.call(document.querySelectorAll("[data-go]"), function (a) { a.addEventListener("click", keep); });
    form.addEventListener("input", function () { update(); keep(); });
    form.addEventListener("change", function () { update(); keep(); });
    form.addEventListener("submit", function (ev) { ev.preventDefault(); });
    // the team size picked in the animation up top sets the calculator
    [].forEach.call(document.querySelectorAll(".hs-team .hs-tabs button"), function (b, i) {
      b.addEventListener("click", function () {
        form.users.value = ["1-10", "11-25"][i]; update(); keep();
      });
    });
    // a team size picked before is still picked, and the link up top opens the full calculator
    try { if (localStorage.getItem("ts-size") === "11-25") document.querySelectorAll(".hs-team .hs-tabs button")[1].click(); } catch (e) {}
    var more = document.querySelector(".bmore"), open = function () { more.open = true; };
    [].forEach.call(document.querySelectorAll("[data-total]"), function (a) { a.addEventListener("click", open); });
    if (location.hash === "#bundle-sec") open();
    update();
  })();
}
