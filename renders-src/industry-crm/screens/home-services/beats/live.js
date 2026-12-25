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

  // ---- shared: a fingertip that lands, presses and lifts on an element at time a
  function tapper(touch) {
    var centre = function (el) { var r = el.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; };
    return function (t, taps) {
      var on = null;
      taps.forEach(function (x) { if (t >= x[0] - 0.12 && t < x[0] + 0.45) on = x; });
      if (!on) { touch.style.opacity = "0"; return; }
      var c = centre(on[1]), p = (t - on[0] + 0.12) / 0.57;
      touch.style.left = c[0] + "px"; touch.style.top = c[1] + "px";
      touch.style.opacity = String(p < 0.25 ? p / 0.25 : p > 0.6 ? clamp((1 - p) / 0.4) : 1);
      touch.style.transform = "scale(" + (p < 0.25 ? 1.25 - p : p < 0.45 ? 0.82 : 0.82 + (p - 0.45)).toFixed(3) + ")";
    };
  }
  // shown from a, gone after b (fade 0.3s each way)
  var window_ = function (el, t, a, b) {
    if (t < a || t >= b + 0.3) { el.style.opacity = "0"; return; }
    if (t < b) { pop(el, t, a); return; }
    el.style.opacity = String(1 - prog(t, b, 0.3)); el.style.transform = "translateY(" + (-6 * prog(t, b, 0.3)).toFixed(2) + "px)";
  };
  var bounce = function (dots, t, a) {
    [].slice.call(dots.children).forEach(function (d, k) {
      var ph = ((t - a) / 1.0 - k * 0.15) % 1, up = ph > 0 && ph < 0.3 ? Math.sin(ph / 0.3 * Math.PI) : 0;
      d.style.transform = "translateY(" + (-3 * up).toFixed(2) + "px)"; d.style.opacity = String(0.35 + 0.65 * up);
    });
  };

  // 01 A call comes in: the phone rings, the AI receptionist picks up, its summary writes itself,
  // the booking text goes out and Gloria confirms.
  function inbox() {
    var $ = function (s) { return document.querySelector(s); };
    var toast = $(".lv-toast"), ph = $(".dock .ph"), row = $(".cv.sel"), sep = $(".day-sep"), card = $(".ai-card"), head = [$(".th-h"), $(".composer")];
    var sum = $(".ai-card .bd p"), chips = [].slice.call(document.querySelectorAll(".ai-card .tags > *"));
    var meta = $(".msg-t.r"), out = $(".msg.out"), dots = $(".row-in .msg.dots"), cIn = $(".row-in .msg.in:not(.dots)"), cT = $(".row-in .msg-t");
    var full = sum.textContent, TYPE = 2.85, CPS = 52, typeEnd = TYPE + full.length / CPS;
    row.style.minHeight = "0"; row.style.overflow = "hidden";
    return {
      dur: 9.6,
      frameAt: function (t) {
        window_(toast, t, 0.3, 2.0);
        var ring = t >= 0.3 && t < 2.1 ? ((t - 0.3) % 0.6) / 0.6 : -1;
        ph.style.boxShadow = ring < 0 ? "" : "0 0 0 " + (2 + 9 * ring).toFixed(1) + "px rgb(212 160 122 / " + (0.55 * (1 - ring)).toFixed(3) + ")";
        ph.style.transform = ring < 0 ? "" : "rotate(" + (8 * Math.sin(t * 40) * (ring < 0.4 ? 1 : 0)).toFixed(2) + "deg)";
        ph.style.color = ring < 0 ? "" : "var(--accent)";
        var g = outCubic(prog(t, 2.0, 0.5));
        row.style.flexGrow = String(g); row.style.opacity = String(g);
        head.forEach(function (el) { pop(el, t, 2.15); });
        [sep, card].forEach(function (el) { pop(el, t, 2.4); });
        sum.textContent = t < typeEnd ? typed(full, t, TYPE, CPS) : full;
        sum.classList.toggle("caret", t >= TYPE && t < typeEnd + 0.3 && blink(t));
        chips.forEach(function (c, k) { pop(c, t, typeEnd + 0.15 + k * 0.2); });
        pop(meta, t, 5.6); pop(out, t, 5.7);
        dots.hidden = !(t >= 6.9 && t < 7.9);
        if (!dots.hidden) { pop(dots, t, 6.9); bounce(dots, t, 6.9); }
        cIn.hidden = t < 7.9; if (!cIn.hidden) pop(cIn, t, 7.9);
        pop(cT, t, 8.05);
      }
    };
  }

  // 02 It's booked: Gloria's job lands on Kyle's day, then the board runs: Tia taps On my way
  // (Andre gets the text), Marcus starts work at Owen's, and the now line moves on.
  function schedule() {
    var $ = function (s) { return document.querySelector(s); };
    var vbs = [].slice.call(document.querySelectorAll(".vb"));
    var find = function (name) { return vbs.filter(function (v) { return v.querySelector("b").textContent === name; })[0]; };
    var gloria = find("Gloria Banks"), andre = find("Andre Mitchell"), owen = find("Owen Fischer");
    var gChips = [].slice.call(gloria.querySelectorAll(".st > *")), kyle = document.querySelectorAll(".ch small")[0];
    var toast = $(".lv-toast"), now = $(".now"), nowT = now.querySelector("span");
    var status = function (v, cls, label) {
      v.classList.remove("blue", "violet", "amber"); v.classList.add(cls);
      var c = v.querySelector(".st .chip"); c.className = "chip " + cls; c.textContent = label;
    };
    var PX = 22.5 / 30;  // the board is 22.5px per half hour
    return {
      dur: 8.8,
      frameAt: function (t) {
        var p = prog(t, 0.8, 0.45);
        gloria.style.opacity = String(clamp(p * 2));
        gloria.style.transform = "translateY(" + (-18 * (1 - outBack(p))).toFixed(2) + "px) scale(" + (0.95 + 0.05 * outBack(p)).toFixed(4) + ")";
        var glow = t >= 1.1 && t < 2.6 ? Math.sin(prog(t, 1.1, 1.5) * Math.PI) : 0;
        gloria.style.boxShadow = glow ? "0 0 0 " + (2 + 4 * glow).toFixed(1) + "px rgb(var(--b-500) / " + (0.75 - 0.35 * glow).toFixed(2) + "), var(--shadow-sm)" : "";
        gChips.forEach(function (c, k) { pop(c, t, 1.35 + k * 0.25); });
        kyle.textContent = "HVAC · " + (t >= 1.0 ? 3 : 2) + " jobs";
        if (t >= 3.4) status(andre, "violet", "En route"); else status(andre, "blue", "Scheduled");
        if (t >= 3.4) pop(andre.querySelector(".chip"), t, 3.4);
        window_(toast, t, 3.5, 6.3);
        if (t >= 5.0) status(owen, "amber", "Working"); else status(owen, "violet", "En route");
        if (t >= 5.0) pop(owen.querySelector(".chip"), t, 5.0);
        var m = 28 + Math.min(7, Math.floor(prog(t, 0.2, 7.0) * 8));
        nowT.textContent = "7:" + m;
        now.style.transform = "translateY(" + (-(35 - m) * PX).toFixed(2) + "px)";
      }
    };
  }

  // 03 The estimate goes out: it lands in Gloria's texts, she opens it and approves Option 1.
  function estimate() {
    var $ = function (s) { return document.querySelector(s); };
    var lock = $(".lock"), note = $(".note"), opts = [].slice.call(document.querySelectorAll(".opt")), o2 = $(".o2");
    var ab = $(".ab"), spin = $(".spin"), tap = tapper($(".touch"));
    var T = { note: 0.5, open: 1.9, approve: 4.6, done: 5.3 };
    return {
      dur: 7.6,
      frameAt: function (t) {
        lock.style.opacity = String(1 - outCubic(prog(t, T.open + 0.1, 0.4)));
        if (t < T.open + 0.1) pop(note, t, T.note);
        else { var q = outCubic(prog(t, T.open + 0.1, 0.35)); note.style.opacity = String(1 - q); note.style.transform = "translateY(" + (-40 * q).toFixed(1) + "px)"; }
        opts.forEach(function (o, k) {
          var p = outCubic(prog(t, T.open + 0.35 + k * 0.25, 0.5));
          o.style.transform = "translateY(" + (26 * (1 - p)).toFixed(2) + "px)";
          o.style.opacity = String(p * (o === o2 ? 1 - 0.45 * outCubic(prog(t, T.done + 0.2, 0.4)) : 1));
        });
        ab.classList.remove("go", "wait", "done");
        ab.classList.add(t >= T.done ? "done" : t >= T.approve + 0.15 ? "wait" : "go");
        spin.style.transform = "rotate(" + Math.round(t * 520) + "deg)";
        var bp = prog(t, T.done, 0.45);
        ab.style.transform = t >= T.done ? "scale(" + (0.92 + 0.08 * outBack(bp)).toFixed(4) + ")" : "";
        tap(t, [[T.open, note], [T.approve, ab]]);
      }
    };
  }

  // 05 Review request sent: the text lands on Gloria's lock screen, she opens it and writes back.
  function review() {
    var $ = function (s) { return document.querySelector(s); };
    var lock = $(".lock"), note = $(".note"), tap = tapper($(".touch"));
    var rq = [].slice.call(document.querySelectorAll("[data-rq]")), reply = [].slice.call(document.querySelectorAll("[data-reply]"));
    var link = $(".bub[data-rq] a"), box = $(".cmp .box"), tx = $(".cmp .tx"), send = $(".cmp .send");
    var full = reply[0].textContent, T = { note: 0.5, open: 1.9, rq: 2.3, box: 4.2, type: 4.45, send: 7.15 }, CPS = 17;
    return {
      dur: 9.2,
      frameAt: function (t) {
        lock.style.opacity = String(1 - outCubic(prog(t, T.open + 0.1, 0.4)));
        if (t < T.open + 0.1) pop(note, t, T.note);
        else { var q = outCubic(prog(t, T.open + 0.1, 0.35)); note.style.opacity = String(1 - q); note.style.transform = "translateY(" + (-40 * q).toFixed(1) + "px)"; }
        rq.forEach(function (el) { el.hidden = t < T.rq; if (!el.hidden) pop(el, t, T.rq); });
        var hl = t >= 3.0 && t < 4.0 ? Math.sin(prog(t, 3.0, 1.0) * Math.PI) : 0;
        link.style.background = hl ? "rgb(47 124 246 / " + (0.22 * hl).toFixed(3) + ")" : "";
        tx.textContent = t >= T.send ? "" : typed(full, t, T.type, CPS);
        tx.classList.toggle("caret", t >= T.box && t < T.send && blink(t));
        reply.forEach(function (el, k) { el.hidden = t < T.send + 0.1 + k * 0.35; if (!el.hidden) pop(el, t, T.send + 0.1 + k * 0.35); });
        tap(t, [[T.open, note], [T.box, box], [T.send, send]]);
      }
    };
  }

  // LedgerPro page: six bank transactions come in, then one by one each is matched to its CRM payments,
  // its receipt approved or given a category. The count left to review runs down and the books catch up
  // with the bank, ending reconciled.
  function reconcile() {
    var $ = function (s) { return document.querySelector(s); };
    var all = function (s) { return [].slice.call(document.querySelectorAll(s)); };
    var rows = all(".tr"), cards = all(".match.det"), done = $(".match.done"), toast = $(".lv-toast"), tap = tapper($(".touch"));
    var left = $("[data-left]"), books = $("[data-books]"), bBank = $('[data-badge="bank"]'), bRcpt = $('[data-badge="rcpt"]');
    var money = function (x) { return (x < 0 ? "−$" : "$") + Math.abs(x).toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
    var amt = rows.map(function (r) { return +r.querySelector(".amt").textContent.replace(/[^0-9.]/g, "") * (r.querySelector(".amt.in") ? 1 : -1); });
    var chips = rows.map(function (r) { var c = r.querySelector(".chip"); return { el: c, html: c.innerHTML, pre: c.dataset.pre, preT: c.dataset.preT }; });
    var receipt = chips.map(function (c) { return c.preT === "Approve receipt"; });
    var BANK = +books.textContent.replace(/[^0-9.]/g, ""), START = BANK - amt.reduce(function (a, b) { return a + b; }, 0);
    var ARRIVE = 0.45, GAP = 0.13, S = 1.85, STEP = 1.35, TAP = 0.5, FLIP = 0.15, DONE = S + rows.length * STEP + 0.35;
    var sel = function (k) { return S + k * STEP; }, flip = function (k) { return sel(k) + TAP + FLIP; };
    return {
      dur: DONE + 1.6,
      frameAt: function (t) {
        window_(toast, t, 0.2, 1.5);
        var arrived = 0, posted = 0, bal = START, rcpt = 2;
        rows.forEach(function (r, k) {
          pop(r, t, ARRIVE + k * GAP);
          if (t >= ARRIVE + k * GAP) arrived++;
          r.classList.toggle("sel", t >= sel(k) && t < Math.min(sel(k + 1), DONE));
          var c = chips[k], isDone = t >= flip(k);
          c.el.className = "chip " + (isDone ? "green" : c.pre);
          c.el.innerHTML = isDone ? c.html : c.preT;
          if (isDone) { pop(c.el, t, flip(k)); posted++; if (receipt[k]) rcpt--; } else c.el.style.transform = "";
          bal += amt[k] * outCubic(prog(t, flip(k), 0.5));
        });
        var n = arrived - posted;
        left.textContent = String(n);
        left.className = arrived && !n ? "ok" : "warn";
        books.textContent = money(bal);
        books.className = Math.abs(bal - BANK) < 0.005 ? "ok" : "";
        bBank.textContent = String(n); bBank.hidden = !n;
        bRcpt.textContent = String(rcpt); bRcpt.hidden = !rcpt;
        cards.forEach(function (c, k) {
          window_(c, t, sel(k), (k + 1 < cards.length ? sel(k + 1) : DONE) - 0.35);  // gone before the next one pops
          var on = t >= flip(k);
          c.querySelector(".act").hidden = on;
          [].slice.call(c.querySelectorAll(".ok")).forEach(function (el) { el.hidden = !on; });
          if (on) pop(c.querySelector(".slot .ok"), t, flip(k));
        });
        if (t < DONE) done.style.opacity = "0"; else pop(done, t, DONE);
        tap(t, cards.map(function (c, k) { return [sel(k) + TAP, c.querySelector(".slot")]; }));
      }
    };
  }

  var SCENES = { inbox: inbox, schedule: schedule, estimate: estimate, review: review, reconcile: reconcile };
  var scene = SCENES[document.body.dataset.scene];
  window.LIVE = scene ? scene() : pay();
})();
