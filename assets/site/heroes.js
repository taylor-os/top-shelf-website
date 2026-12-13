/* Plays the animated heroes. The HTML is the final frame; every frame is drawn from the clock alone
   (draw(t)), so pausing, replaying and jumping to the end are all the same call. */
(function () {
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var FMT = {
    usd: function (n) { return "$" + n.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); },
    int: function (n) { return String(Math.round(n)); }
  };
  var each = function (r, s, f) { [].forEach.call(r.querySelectorAll(s), f); };

  function parts(st) {
    var out = [], add = function (a, f) { each(st, "[data-" + a + "]", function (el) { f(el, el.getAttribute("data-" + a)); }); };
    add("at", function (el, a) {
      var from = +a, to = +(el.getAttribute("data-out") || 1e9);
      out.push(function (t) { el.classList.toggle("off", t < from || t >= to); });
    });
    add("cls", function (el, a) {
      JSON.parse(a).forEach(function (s) { out.push(function (t) { el.classList.toggle(s[1], t >= s[0]); }); });
    });
    add("seq", function (el, a) {
      var list = JSON.parse(a);
      out.push(function (t) {
        var v = list[0][1];
        list.forEach(function (s) { if (t >= s[0]) v = s[1]; });
        if (el.textContent !== v) el.textContent = v;
      });
    });
    add("num", function (el, a) {
      var list = JSON.parse(a), f = FMT[el.getAttribute("data-fmt")];
      out.push(function (t) {
        var v = list[0][1];
        list.forEach(function (s) { if (t >= s[0]) { var k = Math.min(1, (t - s[0]) / 0.5); v = s[1] + (s[2] - s[1]) * k; } });
        el.textContent = f(v);
      });
    });
    add("tap", function (el, a) { out.push(function (t) { el.classList.toggle("tap", t >= +a && t < +a + 0.6); }); });
    return out;
  }

  function Hero(root) {
    var stages = [].slice.call(root.querySelectorAll(".hs-st")), tabs = [].slice.call(root.querySelectorAll(".hs-tabs button"));
    var btn = root.querySelector(".hs-play"), bar = root.querySelector(".hs-bar i"), box = root.querySelector(".hs-box");
    var draws = stages.map(parts), cur = 0, t = 0, last = 0, seen = false, paused = calm, picked = false, raf = 0;
    var dur = function () { return +stages[cur].getAttribute("data-dur"); };
    var draw = function (x) { draws[cur].forEach(function (f) { f(x); }); bar.style.transform = "scaleX(" + Math.min(1, x / dur()) + ")"; };
    var label = function () { btn.textContent = t >= dur() ? "Play again" : paused ? "Play" : "Pause"; };
    var show = function (i) {
      cur = i; t = 0;
      stages.forEach(function (s, j) { s.hidden = j !== i; });
      tabs.forEach(function (b, j) { b.setAttribute("aria-pressed", String(j === i)); });
    };
    var fit = function () { var w = box.clientWidth; stages.forEach(function (s) { if (s.offsetWidth) s.style.scale = w / s.offsetWidth; }); };
    function tick(now) {
      raf = 0;
      if (paused || !seen) return;
      t += Math.min(0.1, (now - (last || now)) / 1000); last = now;
      draw(t);
      // hold the finished frame, then the next sample business, unless the visitor picked one
      if (t >= dur() && !picked && cur < stages.length - 1) {
        if (t >= dur() + 2.5) { show(cur + 1); fit(); draw(0); }
      } else if (t >= dur()) { paused = true; label(); return; }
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
        picked = true; show(i); fit();
        if (calm) { draw(1e6); bar.style.transform = ""; } else { paused = false; draw(0); go(); }
        label();
      });
    });
    new ResizeObserver(fit).observe(box);
    if (!calm) { root.classList.add("run"); draw(0); }
    label();
    new IntersectionObserver(function (x) { seen = x[0].isIntersecting; if (seen && !paused) go(); }, { threshold: 0.3 }).observe(box);
    root.hero = { draw: draw, show: show, stop: function () { paused = true; } }; // used by the page checks
  }
  each(document, ".hs", Hero);
})();
