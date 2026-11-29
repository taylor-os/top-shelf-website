/* Light / dark theme for Concept B. Loaded in <head> (not deferred) so the
   theme is set before the page paints. Picks, in order: #theme=light|dark or
   ?theme= in the link, then the visitor's saved choice, else dark. Internal
   links carry #theme=light so the choice survives where storage is blocked. */
(function () {
  var root = document.documentElement;
  function fromUrl() {
    var m = (location.hash + "&" + location.search).match(/theme=(light|dark)/);
    return m && m[1];
  }
  function saved() { try { return localStorage.getItem("ts-theme"); } catch (_) { return null; } }
  function save(t) { try { localStorage.setItem("ts-theme", t); } catch (_) {} }
  function apply(t) {
    if (t === "light") root.setAttribute("data-theme", "light");
    else root.removeAttribute("data-theme");
  }
  var t = fromUrl();
  if (t) save(t); else t = saved();
  apply(t);

  function isLight() { return root.getAttribute("data-theme") === "light"; }
  function tagLinks() {
    document.querySelectorAll('a[href]').forEach(function (a) {
      var h = a.getAttribute("href");
      if (/^(https?:|mailto:|tel:|sms:|#|\/\/)/.test(h) || !/\.html(#theme=light)?$/.test(h)) return;
      h = h.replace(/#theme=light$/, "");
      a.setAttribute("href", isLight() ? h + "#theme=light" : h);
    });
  }
  document.addEventListener("DOMContentLoaded", function () {
    var b = document.querySelector(".theme-btn");
    if (!b) return;
    var l = b.querySelector(".theme-l");
    function sync() {
      var on = isLight();
      l.textContent = on ? "Dark" : "Light";
      b.setAttribute("aria-label", on ? "Switch to the dark theme" : "Switch to the light theme");
      tagLinks();
    }
    b.addEventListener("click", function () {
      var next = isLight() ? "dark" : "light";
      apply(next); save(next); sync();
    });
    sync();
  });
})();
