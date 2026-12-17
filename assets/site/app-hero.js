/* Hero lab: scale each app screen to its frame, load the other screens once someone reaches for the app,
   and switch screens when a screen's menu asks (applab.py injects that into each screen). */
(function () {
  var stage = document.querySelector(".ah-stage");
  if (!stage) return;
  var each = function (sel, fn) { [].forEach.call(stage.querySelectorAll(sel), fn); };
  var fit = function () { each(".ah-frame", function (f) { f.style.setProperty("--s", f.clientWidth / +f.getAttribute("data-w")); }); };
  fit();
  if (window.ResizeObserver) new ResizeObserver(fit).observe(stage); else addEventListener("resize", fit);
  var wake = function () { each("iframe[data-src]", function (fr) { fr.src = fr.getAttribute("data-src"); fr.removeAttribute("data-src"); }); };
  // phones: the Phone / Computer switch shows one device at a time
  [].forEach.call(document.querySelectorAll(".ah-switch button"), function (b, i, all) {
    b.addEventListener("click", function () {
      stage.setAttribute("data-view", b.getAttribute("data-ah"));
      [].forEach.call(all, function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); });
      wake(); fit();
    });
  });
  stage.addEventListener("pointerenter", wake, { once: true });
  stage.addEventListener("focusin", wake, { once: true });
  addEventListener("load", function () { setTimeout(wake, 1500); });
  // the floating quiz button would sit on the app's menu or tab bar: tuck it away while the app is on screen
  if (window.IntersectionObserver) new IntersectionObserver(function (es) {
    document.documentElement.classList.toggle("ah-in", es[0].isIntersecting);
  }).observe(stage);
  addEventListener("message", function (ev) {
    var d = ev.data, from = null;
    if (!d || !d.tsApp) return;
    each("iframe", function (f) { if (f.contentWindow === ev.source) from = f; });
    if (!from) return;
    var next = from.parentNode.querySelector('iframe[name="' + d.tsApp + '"]');
    if (!next) return;
    wake();
    [].forEach.call(from.parentNode.children, function (f) { f.classList.toggle("on", f === next); });
    if (document.activeElement === from) next.focus();
  });
})();
