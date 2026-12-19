/* Website B: step tabs, calm reveals, and the matched job ringed on both opening screens. */
(function () {
  var root = document.documentElement;
  root.classList.add("js");

  // One job, start to finish: a tablist with arrow keys, Home and End
  var tabs = [].slice.call(document.querySelectorAll(".job-tab"));
  var pick = function (tab, focus) {
    tabs.forEach(function (t) {
      var on = t === tab;
      t.setAttribute("aria-selected", on);
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
    });
    if (focus) tab.focus();
  };
  // on phones the picture sits under the steps, so bring the new one into view
  var narrow = window.matchMedia("(max-width:859px)");
  var still = window.matchMedia("(prefers-reduced-motion:reduce)");
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () {
      pick(t);
      if (narrow.matches) document.getElementById(t.getAttribute("aria-controls")).scrollIntoView({ block: "nearest", behavior: still.matches ? "auto" : "smooth" });
    });
    t.addEventListener("keydown", function (e) {
      var n = { ArrowDown: i + 1, ArrowRight: i + 1, ArrowUp: i - 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
      if (n === undefined) return;
      e.preventDefault();
      pick(tabs[(n + tabs.length) % tabs.length], true);
    });
  });

  // reveal on first view; everything shows at once if IntersectionObserver is missing
  var items = document.querySelectorAll(".reveal");
  if (!("IntersectionObserver" in window)) { [].forEach.call(items, function (el) { el.classList.add("in"); }); }
  else {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    [].forEach.call(items, function (el) { io.observe(el); });
  }

  // ring Gloria Banks's 8:00 AM job on the office Today screen and on Kyle's phone (same-origin sample screens)
  var ring = { "today-d": ".jr.pick", "today-m": ".next" };
  // the office screen's "Click to look around" bubble lands on the Andre Mitchell row at this size; the gold pulse on Inbox and the caption still invite a click
  var extra = { "today-d": ".ts-tip{display:none!important}" };
  Object.keys(ring).forEach(function (name) {
    var fr = document.querySelector('.hero iframe[name="' + name + '"]');
    if (!fr) return;
    var mark = function () {
      try {
        var doc = fr.contentDocument, el = doc && doc.querySelector(ring[name]);
        if (!el || doc.getElementById("b-ring")) return;
        var s = doc.createElement("style");
        s.id = "b-ring";
        s.textContent = ring[name] + "{box-shadow:inset 0 0 0 2px #C9A86A!important;border-radius:12px}" + (extra[name] || "");
        doc.head.appendChild(s);
      } catch (e) { /* a different origin: leave the screen as it is */ }
    };
    fr.addEventListener("load", mark);
    if (fr.contentDocument && fr.contentDocument.readyState === "complete") mark();
  });
})();
