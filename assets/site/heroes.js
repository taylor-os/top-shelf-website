/* Plays the animated heroes. The HTML is the final frame; every frame is drawn from the clock alone
   (draw(t)), so pausing, replaying and jumping to the end are all the same call. */
(function () {
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var big = false; // a visitor who picked 11 to 25 people on Pricing sees that price everywhere
  try { big = localStorage.getItem("ts-size") === "11-25"; } catch (e) {}
  var each = function (r, s, f) { [].forEach.call(r.querySelectorAll(s), f); };

  function parts(st) {
    var out = [], add = function (a, f) { each(st, "[data-" + a + "]", function (el) { f(el, el.getAttribute("data-" + a)); }); };
    add("at", function (el, a) {
      var from = +a, to = +(el.getAttribute("data-out") || 1e9);
      out.push(function (t) { el.classList.toggle("off", t < from || t >= to); });
    });
    add("cls", function (el, a) {
      var list = JSON.parse(a); // a class can have several time ranges
      list.forEach(function (s) { out.push(function (t) { el.classList.toggle(s[1], list.some(function (r) { return r[1] === s[1] && t >= r[0] && t < (r[2] || 1e9); })); }); });
    });
    add("seq", function (el, a) {
      var list = JSON.parse(big && el.getAttribute("data-seq-big") || a);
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
    var by = [].slice.call(document.querySelectorAll("[data-by]")).map(function (el) { return [el, el.textContent, JSON.parse(el.getAttribute("data-by"))]; }), draws = stages.map(parts), cur = 0, t = 0, last = 0, seen = false, full = false, missed = false, paused = calm, raf = 0;
    // a visitor who said "Salon" on one page gets the salon scene on the next
    var trade = root.hasAttribute("data-biz"), was = "";
    try { was = localStorage.getItem("ts-trade"); } catch (e) {}
    var words = function (slug) { by.forEach(function (b) { var v = b[2][slug] || b[1]; if (b[0].textContent !== v) b[0].textContent = v; }); };
    var dur = function () { return +stages[cur].getAttribute("data-dur"); };
    var draw = function (x) { draws[cur].forEach(function (f) { f(x); }); bar.style.transform = "scaleX(" + Math.min(1, x / dur()) + ")"; whole(); };
    var label = function () { btn.textContent = t >= dur() ? "Play again" : paused ? "Play" : "Pause"; };
    var show = function (i) {
      cur = i; t = 0;
      stages.forEach(function (s, j) { s.hidden = j !== i; });
      tabs.forEach(function (b, j) { b.setAttribute("aria-pressed", String(j === i)); });
      words(tabs[i].getAttribute("data-slug") || was);
      // the picture below the scene follows the trade too
      if (trade) each(document, "[data-for]", function (d) { var own = d.parentNode.querySelector(':scope > [data-for="' + tabs[i].getAttribute("data-slug") + '"]') || d.parentNode.querySelector("[data-for]"); d.hidden = d !== own; });
      each(root, "[data-hrefs]", function (a) { a.href = JSON.parse(a.getAttribute("data-hrefs"))[tabs[i].getAttribute("data-slug")] || a.href; });
    };
    // a text that is only half in view would be a sliver at the top, so it waits out of sight
    var whole = function () {
      each(stages[cur], ".hs-msgs", function (m) { var top = m.getBoundingClientRect().top; each(m, ".hs-m,.hs-slots", function (x) { x.classList.toggle("cut", x.getBoundingClientRect().top < top - 1); }); });
    };
    root.addEventListener("transitionend", whole);
    var fit = function () { each(box, ".hs-scn", function (x) { if (x.offsetWidth) x.style.scale = x.parentNode.clientWidth / x.offsetWidth; }); if (root.classList.contains("hs-dv")) return; var w = box.clientWidth; stages.forEach(function (s) { if (s.offsetWidth) s.style.scale = w / s.offsetWidth; }); };
    function tick(now) {
      raf = 0;
      if (paused || !seen) return;
      t += Math.min(0.1, (now - (last || now)) / 1000);
      last = now;
      draw(t);
      if (t >= dur()) { paused = true; missed = !full && !missed && innerWidth < 1024; label(); return; }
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
        root.classList.add("cold"); show(i); fit(); // the first frame appears at once, with no flash of the finished one
        if (calm) { draw(1e6); bar.style.transform = ""; } else { paused = false; draw(0); go(); }
        void box.offsetWidth; root.classList.remove("cold");
        label();
        // on a phone, bring the whole scene up, with the buttons still showing
        // (or leave the page alone when only a sliver is missing: the headline stays whole)
        var more = box.getBoundingClientRect().bottom - innerHeight + 16, h1 = document.querySelector(".h1").getBoundingClientRect();
        if (more > 48) more = Math.min(Math.max(more, h1.bottom - 64), b.getBoundingClientRect().top - 76);
        if (innerWidth < 1024 && more > 48) scrollBy({ top: more, behavior: calm ? "auto" : "smooth" });
      });
    });
    if (was) words(was); // also the nine trades without a scene of their own
    tabs.forEach(function (b, i) { if (trade && b.getAttribute("data-slug") === was) show(i); });
    new ResizeObserver(fit).observe(box);
    if (!calm) { root.classList.add("run", "cold"); draw(0); void box.offsetWidth; root.classList.remove("cold"); } // cold: no fade from the finished frame
    label();
    new IntersectionObserver(function (x) { seen = x[0].intersectionRatio >= (t ? 0.15 : innerWidth < 1024 ? 0.3 : 0.5); full = x[0].intersectionRatio >= 0.97;
      // it played while part of it was below the screen: once all of it shows, it plays again
      if (full && missed && t >= dur()) { missed = false; t = 0; paused = false; }
      if (seen && !paused) go(); }, { threshold: [0, 0.15, 0.3, 0.5, 0.7, 0.97, 1] }).observe(box);
    root.hero = { draw: draw, show: show, stop: function () { paused = true; } }; // used by the page checks
  }
  if (big) each(document, "[data-big]", function (el) { el.textContent = el.getAttribute("data-big"); });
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
