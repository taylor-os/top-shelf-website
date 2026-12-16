/* Phone menu: the button opens and closes #menu. Escape closes it and returns focus
   to the button, a link click closes it, and widening the window past 960px closes it. */
(function () {
  var btn = document.querySelector(".menu-btn");
  var menu = document.getElementById("menu");
  if (!btn || !menu) return;
  function set(open) {
    menu.hidden = !open;
    btn.setAttribute("aria-expanded", open ? "true" : "false");
  }
  btn.addEventListener("click", function () { set(menu.hidden); });
  document.addEventListener("keydown", function (ev) {
    if (ev.key !== "Escape" || menu.hidden) return;
    set(false);
    btn.focus();
  });
  menu.addEventListener("click", function (ev) {
    if (ev.target.closest("a")) set(false);
  });
  var wide = window.matchMedia("(min-width: 960px)");
  var onChange = function (m) { if (m.matches) set(false); };
  if (wide.addEventListener) wide.addEventListener("change", onChange);
  else wide.addListener(onChange);
})();

/* Home hero: the live CRM and phone screens are laid out at one design width (data-fit)
   and zoomed to fill their frames, so they shrink like a screenshot instead of reflowing. */
(function () {
  var els = [].slice.call(document.querySelectorAll("[data-fit]"));
  if (!els.length) return;
  var wide = window.matchMedia("(min-width: 960px)");
  document.documentElement.classList.add("fit");
  function fit() {
    els.forEach(function (el) {
      var p = el.parentElement, cs = getComputedStyle(p);
      var w = p.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
      el.style.zoom = (wide.matches || el.dataset.fit < 400) && w > 0 ? (w / +el.dataset.fit).toFixed(4) : "";
    });
  }
  fit();
  if (window.ResizeObserver) { var ro = new ResizeObserver(fit); els.forEach(function (el) { ro.observe(el.parentElement); }); }
  else window.addEventListener("resize", fit);
})();

/* + buttons open a side panel (a modal <dialog>); Esc, the close button or a click outside closes it.
   A panel's recording plays from the start when it opens (not with reduced motion) and pauses on close. */
(function () {
  var still = matchMedia("(prefers-reduced-motion: reduce)");
  function play(d, on) {
    var v = d.querySelector(".beat-vid");
    if (!v) return;
    if (!on) { v.pause(); return; }
    if (still.matches) return;
    v.preload = "auto";
    var t = +v.getAttribute("data-from") || 0; if (v.readyState > 0) { try { v.currentTime = t; } catch (e) {} } else if (t) v.addEventListener("loadedmetadata", function () { v.currentTime = t; }, { once: true }); else try { v.currentTime = 0; } catch (e) {}  // seek once it knows its length, or loading undoes it
    var p = v.play();
    if (p && p.catch) p.catch(function () {});
  }
  function lock(on) {
    document.documentElement.classList.toggle("sp-open", on);
    var l = window.__lenis;
    if (l) { if (on) l.stop(); else l.start(); }
  }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest("[data-sp]");
    if (b) {
      var d = document.getElementById(b.getAttribute("data-sp"));
      if (d && d.showModal && !d.open) { ev.preventDefault(); d._from = b; d.showModal(); lock(true); play(d, true); }
      return;
    }
    var x = ev.target.closest("[data-sp-close]");
    if (x) { x.closest("dialog").close(); return; }
    if (ev.target.tagName === "DIALOG" && ev.target.classList.contains("sp")) ev.target.close();  // the backdrop
  });
  document.querySelectorAll("dialog.sp").forEach(function (d) {
    var v = d.querySelector(".beat-vid");
    if (v) v.addEventListener("playing", function () { v.classList.add("is-on"); });
    d.addEventListener("close", function () { play(d, false); lock(!!document.querySelector("dialog.sp[open]")); if (d._from) d._from.focus(); });
  });
})();
