/* Home page phone videos (render_live.py). The page markup is the LAST frame; frameAt(t) redraws the
   screen for time t in seconds, so every frame is a pure function of t and the video is reproducible.
   window.LIVE = { dur, frameAt }. Only loaded at render time, never on the site. */
(function () {
  var clamp = function (x) { return x < 0 ? 0 : x > 1 ? 1 : x; };
  var prog = function (t, a, d) { return clamp((t - a) / d); };
  var outCubic = function (p) { return 1 - Math.pow(1 - p, 3); };
  var outBack = function (p) { var c = 1.7; return 1 + (c + 1) * Math.pow(p - 1, 3) + c * Math.pow(p - 1, 2); };
  var typed = function (text, t, a, cps) { return text.slice(0, Math.max(0, Math.min(text.length, Math.floor((t - a) * cps)))); };
  var blink = function (t) { return Math.floor(t * 2) % 2 === 0; };
  // a message or the done button arriving: rises 14px, grows from .96, fades in
  var pop = function (el, t, a) {
    var p = prog(t, a, 0.35);
    el.style.opacity = String(clamp(p * 2));
    el.style.transform = "translateY(" + (14 * (1 - outBack(p))).toFixed(2) + "px) scale(" + (0.96 + 0.04 * outBack(p)).toFixed(4) + ")";
  };

  function pay() {
    var $ = function (s) { return document.querySelector(s); };
    var tips = [].slice.call(document.querySelectorAll(".tips a")), pick = $(".tips a.on");
    var flds = ["card", "exp", "zip"].map(function (k) {
      var el = $('.fld[data-f="' + k + '"]'), v = el.querySelector(".val");
      return { el: el, v: v, text: v.textContent };
    });
    var btn = $(".pay"), amt = $(".amt"), alt = $(".btn.alt"), note = $(".note"), spin = $(".spin"), touch = $(".touch");
    var due = +btn.dataset.due.slice(1), total = +amt.textContent.slice(1);
    var centre = function (el) { var r = el.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; };
    // [tap time, target, fields focused from here, type start, chars per second]
    var T = { tip: 0.7, roll: 0.85, card: 1.8, exp: 3.6, zip: 4.7, charge: 5.9, done: 7.2 };
    var taps = [[T.tip, pick], [T.card, flds[0].el], [T.exp, flds[1].el], [T.zip, flds[2].el], [T.charge, btn]];
    var typing = [[flds[0], T.card + 0.3, 16], [flds[1], T.exp + 0.3, 12], [flds[2], T.zip + 0.3, 12]];
    return {
      dur: 9.5,
      frameAt: function (t) {
        tips.forEach(function (a) { a.classList.toggle("on", t >= T.tip + 0.1 ? a === pick : a === tips[0]); });
        var r = outCubic(prog(t, T.roll, 0.6));
        amt.textContent = "$" + (due + (total - due) * r).toFixed(2);
        var focus = t >= T.charge ? null : t >= T.zip + 0.1 ? flds[2] : t >= T.exp + 0.1 ? flds[1] : t >= T.card + 0.1 ? flds[0] : null;
        typing.forEach(function (x) {
          var f = x[0], s = typed(f.text, t, x[1], x[2]);
          f.v.textContent = s;
          f.el.classList.toggle("empty", !s);
          f.el.classList.toggle("focus", f === focus);
          f.el.classList.toggle("caret", f === focus && blink(t));
        });
        btn.classList.remove("go", "wait", "done");
        btn.classList.add(t >= T.done ? "done" : t >= T.charge + 0.15 ? "wait" : "go");
        spin.style.transform = "rotate(" + Math.round(t * 520) + "deg)";
        var bp = prog(t, T.done, 0.45);
        btn.style.transform = t >= T.done ? "scale(" + (0.94 + 0.06 * outBack(bp)).toFixed(4) + ")" : "";
        alt.hidden = t >= T.done + 0.1;
        note.style.opacity = String(outCubic(prog(t, T.done + 0.3, 0.4)));
        // the fingertip: lands, presses, lifts
        var on = null;
        taps.forEach(function (x) { if (t >= x[0] - 0.12 && t < x[0] + 0.45) on = x; });
        if (on) {
          var c = centre(on[1]), p = (t - on[0] + 0.12) / 0.57;
          touch.style.left = c[0] + "px"; touch.style.top = c[1] + "px";
          touch.style.opacity = String(p < 0.25 ? p / 0.25 : p > 0.6 ? clamp((1 - p) / 0.4) : 1);
          touch.style.transform = "scale(" + (p < 0.25 ? 1.25 - p : p < 0.45 ? 0.82 : 0.82 + (p - 0.45)).toFixed(3) + ")";
        } else {
          touch.style.opacity = "0";
        }
      }
    };
  }

  function texts() {
    var live = [].slice.call(document.querySelectorAll("[data-live]"));
    var dots = document.querySelector(".msg.dots"), dot = [].slice.call(dots.children);
    var typer = document.querySelector("[data-type]"), tx = typer.querySelector(".tx"), link = typer.querySelector("a");
    var full = tx.textContent;
    // when each live item arrives; the review text types out after its bubble lands
    var at = [0.6, 0.6, 1.6, 1.6, 6.7], TYPE = 1.75, CPS = 45, typeEnd = TYPE + full.length / CPS, DOTS = [5.2, 6.7];
    return {
      dur: 8.6,
      frameAt: function (t) {
        live.forEach(function (el, i) { el.hidden = t < at[i]; if (t >= at[i]) pop(el, t, at[i]); });
        tx.textContent = t < typeEnd ? typed(full, t, TYPE, CPS) : full;
        tx.classList.toggle("caret", t >= TYPE && t < typeEnd + 0.3 && blink(t));
        link.style.opacity = String(outCubic(prog(t, typeEnd, 0.3)));
        dots.hidden = !(t >= DOTS[0] && t < DOTS[1]);
        if (!dots.hidden) {
          pop(dots, t, DOTS[0]);
          dot.forEach(function (d, k) {
            var ph = ((t - DOTS[0]) / 1.0 - k * 0.15) % 1, up = ph > 0 && ph < 0.3 ? Math.sin(ph / 0.3 * Math.PI) : 0;
            d.style.transform = "translateY(" + (-3 * up).toFixed(2) + "px)"; d.style.opacity = String(0.35 + 0.65 * up);
          });
        }
      }
    };
  }

  window.LIVE = document.querySelector(".pay") ? pay() : texts();
})();
