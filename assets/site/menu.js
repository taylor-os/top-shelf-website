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
      el.style.zoom = wide.matches && w > 0 ? (w / +el.dataset.fit).toFixed(4) : "";
    });
  }
  fit();
  if (window.ResizeObserver) { var ro = new ResizeObserver(fit); els.forEach(function (el) { ro.observe(el.parentElement); }); }
  else window.addEventListener("resize", fit);
})();
