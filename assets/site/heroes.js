/* Plays the animated heroes. The HTML is the final frame; every frame is drawn from the clock alone
   (draw(t)), so pausing, replaying and jumping to the end are all the same call. */
(function () {
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var each = function (r, s, f) { [].forEach.call(r.querySelectorAll(s), f); };

  function parts(st) {
    var out = [], add = function (a, f) { each(st, "[data-" + a + "]", function (el) { f(el, el.getAttribute("data-" + a)); }); };
    add("at", function (el, a) {
      var from = +a, to = +(el.getAttribute("data-out") || 1e9);
      out.push(function (t) { el.classList.toggle("off", t < from || t >= to); });
    });
    add("cls", function (el, a) {
      JSON.parse(a).forEach(function (s) { out.push(function (t) { el.classList.toggle(s[1], t >= s[0] && t < (s[2] || 1e9)); }); });
    });
    add("seq", function (el, a) {
      var list = JSON.parse(a);
      out.push(function (t) {
        var v = list[0][1];
        list.forEach(function (s) { if (t >= s[0]) v = s[1]; });
        if (el.textContent !== v) el.textContent = v;
      });
    });
    add("tap", function (el, a) { out.push(function (t) { el.classList.toggle("tap", t >= +a && t < +a + 0.6); }); });
    return out;
  }

  function Hero(root) {
    var stages = [].slice.call(root.querySelectorAll(".hs-st")), tabs = [].slice.call(root.querySelectorAll(".hs-tabs button"));
    var btn = root.querySelector(".hs-play"), bar = root.querySelector(".hs-bar i"), box = root.querySelector(".hs-box");
    var by = [].slice.call(document.querySelectorAll("[data-by]")).map(function (el) { return [el, el.textContent, JSON.parse(el.getAttribute("data-by"))]; }), draws = stages.map(parts), cur = 0, t = 0, last = 0, seen = false, paused = calm, raf = 0;
    var dur = function () { return +stages[cur].getAttribute("data-dur"); };
    var draw = function (x) { draws[cur].forEach(function (f) { f(x); }); bar.style.transform = "scaleX(" + Math.min(1, x / dur()) + ")"; };
    var label = function () { btn.textContent = t >= dur() ? "Play again" : paused ? "Play" : "Pause"; };
    var show = function (i) {
      cur = i; t = 0;
      stages.forEach(function (s, j) { s.hidden = j !== i; });
      tabs.forEach(function (b, j) { b.setAttribute("aria-pressed", String(j === i)); });
      by.forEach(function (b) { var v = b[2][tabs[i].getAttribute("data-slug")] || b[1]; if (b[0].textContent !== v) b[0].textContent = v; });
      // the picture below the scene follows the trade too
      each(document, "[data-for]", function (d) { if (trade) d.hidden = d.getAttribute("data-for") !== tabs[i].getAttribute("data-slug"); });
      each(root, "[data-hrefs]", function (a) { a.href = JSON.parse(a.getAttribute("data-hrefs"))[tabs[i].getAttribute("data-slug")] || a.href; });
    };
    var fit = function () { var w = box.clientWidth; stages.forEach(function (s) { if (s.offsetWidth) s.style.scale = w / s.offsetWidth; }); };
    function tick(now) {
      raf = 0;
      if (paused || !seen) return;
      // on a phone the second half waits until the visitor has scrolled the whole scene into view
      var wait = innerWidth < 1024 && t > dur() * 0.45 && box.getBoundingClientRect().bottom > innerHeight + 24;
      if (!wait) t += Math.min(0.1, (now - (last || now)) / 1000);
      last = now;
      draw(t);
      if (t >= dur()) { paused = true; label(); return; }
      raf = requestAnimationFrame(tick);
    }
    var go = function () { last = 0; label(); if (!raf) raf = requestAnimationFrame(tick); };
    btn.hidden = false;
    btn.addEventListener("click", function () {
      if (t >= dur()) { t = 0; paused = false; } else if (paused) { if (calm && !t) draw(0); paused = false; } else paused = true;
      go();
    });
    tabs.forEach(function (b, i) {
      b.addEventListener("click", function () {
        if (trade) try { localStorage.setItem("ts-trade", b.getAttribute("data-slug")); } catch (e) {}
        show(i); fit();
        if (calm) { draw(1e6); bar.style.transform = ""; } else { paused = false; draw(0); go(); }
        label();
      });
    });
    // a visitor who said "Salon" on one page gets the salon scene on the next
    var trade = root.hasAttribute("data-biz"), was = "";
    if (trade) try { was = localStorage.getItem("ts-trade"); } catch (e) {}
    tabs.forEach(function (b, i) { if (trade && b.getAttribute("data-slug") === was) show(i); });
    new ResizeObserver(fit).observe(box);
    if (!calm) { root.classList.add("run"); draw(0); }
    label();
    new IntersectionObserver(function (x) { seen = x[0].intersectionRatio >= (t ? 0.15 : innerWidth < 1024 ? 0.3 : 0.5); if (seen && !paused) go(); }, { threshold: [0, 0.15, 0.3, 0.5, 0.7] }).observe(box);
    root.hero = { draw: draw, show: show, stop: function () { paused = true; } }; // used by the page checks
  }
  each(document, ".hs", Hero);
  setTimeout(function () { document.documentElement.classList.remove("hs-wait"); }, 300); // after the observer has had its first look
  // the floating chat and "What do you pay now?" buttons stay off the scene and the form while those are on screen
  var up = [];
  each(document, ".hs-box, #contact-form", function (box) {
    new IntersectionObserver(function (x) {
      up = up.filter(function (b) { return b !== box; }).concat(x[0].isIntersecting ? box : []);
      document.documentElement.classList.toggle("hs-on", up.length > 0);
    }).observe(box);
  });
})();
