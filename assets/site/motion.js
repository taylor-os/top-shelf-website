/* Concept B motion. Everything is readable without this file; it only adds motion
   when GSAP loaded and the visitor has not asked for reduced motion. */
(function () {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  if (!window.gsap || !window.ScrollTrigger) return;
  var gsap = window.gsap, ST = window.ScrollTrigger;
  gsap.registerPlugin(ST);
  document.documentElement.classList.add("motion");

  // Smooth scroll, driven by GSAP's ticker so pins stay in sync.
  if (window.Lenis) {
    var lenis = new window.Lenis({ lerp: 0.1 });
    window.__lenis = lenis;  // side panels pause it while open
    lenis.on("scroll", ST.update);
    gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
    gsap.ticker.lagSmoothing(0);
    document.querySelectorAll('a[href^="#"]').forEach(function (a) {
      a.addEventListener("click", function (ev) {
        var id = a.getAttribute("href");
        var el = id.length > 1 && document.getElementById(id.slice(1));
        if (!el) return;
        ev.preventDefault();
        lenis.scrollTo(el, { offset: -150 });
        el.setAttribute("tabindex", "-1");
        el.focus({ preventScroll: true });
        history.replaceState(null, "", id);
      });
    });
  }

  // Headline: words rise out of their own line box.
  gsap.from(".h-split .w", { yPercent: 105, duration: 1.1, ease: "expo.out", stagger: 0.045, delay: 0.05 });
  gsap.from(".hero-in > :not(h1)", { opacity: 0, y: 18, duration: 0.9, ease: "power3.out", stagger: 0.06, delay: 0.35 });

  // Generic reveals.
  gsap.set(".reveal", { opacity: 0, y: 26 });
  ST.batch(".reveal", {
    start: "top 90%", once: true,
    onEnter: function (b) { gsap.to(b, { opacity: 1, y: 0, duration: 0.9, ease: "power3.out", stagger: 0.07, overwrite: true }); }
  });

  // Hero: the phone drifts up a little over the laptop as you scroll.
  var hd = document.querySelector(".hero-desk");
  if (hd) {
    gsap.fromTo(".hero-phone", { y: 0 }, {
      y: -100, ease: "none",
      scrollTrigger: { trigger: ".hero-stage", start: "top 90%", end: "bottom top", scrub: 0.6 }
    });
  }

  // Home hero: a 9pm call plays out once, then the job lands in the open slot on the schedule.
  // The markup is the final frame; this hides it and plays it from the dial.
  var sc = document.querySelector(".scene-call");
  if (sc) {
    var q = function (s) { return sc.querySelectorAll(s); }, one = function (s) { return sc.querySelector(s); };
    var bubbles = gsap.utils.toArray(q(".sc-b")), typing = one(".sc-typing");
    var timer = one(".sc-timer"), clock = one(".sc-clock"), endAt = timer.textContent, endClock = clock.textContent;
    var secs = function (t) { var p = t.split(":"); return +p[0] * 60 + +p[1]; }, total = secs(endAt);
    var fmt = function (n) { n = Math.round(n); return Math.floor(n / 60) + ":" + ("0" + (n % 60)).slice(-2); };
    var landed = q(".sc-new, .sc-tag, .sc-li-new"), li = one(".sc-li-new");
    gsap.set(bubbles, { display: "none" });
    gsap.set(q(".sc-end, .sc-toast"), { autoAlpha: 0 });
    gsap.set(landed, { autoAlpha: 0 });
    if (li) gsap.set(li, { display: "none" });
    gsap.set(one(".sc-on"), { display: "none" });
    gsap.set(one(".sc-in"), { display: "inline" });
    clock.textContent = "9:04"; timer.textContent = "0:00";
    var t = { s: 0 };
    var call = gsap.timeline({ paused: true, delay: 0.5 });
    call.fromTo(one(".sc-avatar"), { boxShadow: "0 0 0 0 rgb(228 201 138 / .5)" },
        { boxShadow: "0 0 0 14px rgb(228 201 138 / 0)", duration: 0.8, repeat: 1, ease: "sine.out" })
      .set(one(".sc-in"), { display: "none" })
      .set(one(".sc-on"), { display: "inline-flex" })
      .addLabel("talk");
    bubbles.forEach(function (b) {
      if (b.classList.contains("sc-ai")) {
        call.set(typing, { display: "flex" }, "+=0.2").set(typing, { display: "none" }, "+=0.75");
      } else {
        call.to({}, { duration: 0.6 });
      }
      call.set(b, { display: "block" }).fromTo(b, { autoAlpha: 0, y: 8 }, { autoAlpha: 1, y: 0, duration: 0.3, ease: "power2.out" });
    });
    // the call clock runs at call speed: the whole talk maps onto the real 1:12
    call.fromTo(t, { s: 0 }, { s: total, ease: "none", duration: call.duration() - call.labels.talk,
      onUpdate: function () { timer.textContent = fmt(t.s); if (t.s > total * 0.6) clock.textContent = endClock === "9:04" ? "9:05" : endClock; } }, "talk");
    call.to(one(".sc-keys"), { autoAlpha: 0.35, duration: 0.3 }, "+=0.25")
      .to(one(".sc-end"), { autoAlpha: 1, duration: 0.4 }, "<")
      .fromTo(one(".sc-slot"), { boxShadow: "0 0 0 0 rgb(228 201 138 / .45)" }, { boxShadow: "0 0 0 10px rgb(228 201 138 / 0)", duration: 0.7, ease: "sine.out" }, "+=0.1")
      .fromTo(one(".sc-new"), { autoAlpha: 0, y: -22, scale: 0.94 }, { autoAlpha: 1, y: 0, scale: 1, duration: 0.6, ease: "back.out(1.5)" }, "-=0.35")
      .fromTo(one(".sc-tag"), { autoAlpha: 0, scale: 0.6 }, { autoAlpha: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, "-=0.15");
    if (li) call.set(li, { display: "flex" }, "<-0.5").fromTo(li, { autoAlpha: 0, y: -10 }, { autoAlpha: 1, y: 0, duration: 0.5, ease: "back.out(1.4)" }, "<");
    // the alert drops from the bell, stays long enough to read, then tucks back so the board is clear
    call.fromTo(one(".sc-toast"), { autoAlpha: 0, x: 24 }, { autoAlpha: 1, x: 0, duration: 0.5, ease: "power3.out" }, "+=0.15")
      .to(one(".sc-toast"), { autoAlpha: 0, y: -10, scale: 0.96, duration: 0.45, ease: "power2.in" }, "+=5");
    // start once the stage is properly on screen, not the moment its top edge peeks in
    ST.create({ trigger: sc, start: "top 70%", once: true, onEnter: function () { call.play(); } });
  }


  // How it fits together: a light runs the line and each step lights as it passes.
  var fl = document.querySelector(".flow");
  if (fl) {
    var nodes = gsap.utils.toArray(".fnode", fl), across = matchMedia("(min-width: 860px)").matches;
    var fill = fl.querySelector(".flow-fill"), dot = fl.querySelector(".flow-dot");
    if (across) gsap.set(fill, { scaleX: 0 });
    gsap.set(nodes, { opacity: 0.35 });
    var run = gsap.timeline({ paused: true });
    // phones have no running line (each step draws its own), so they just light in turn
    if (across) run.set(dot, { opacity: 1 })
      .fromTo(dot, { left: "0%" }, { left: "100%", duration: 2.4, ease: "none" }, 0)
      .to(fill, { scaleX: 1, duration: 2.4, ease: "none" }, 0)
      .to(dot, { opacity: 0, duration: 0.3 }, 2.4);
    nodes.forEach(function (n, i) { run.to(n, { opacity: 1, duration: 0.4 }, i * 0.7); });
    ST.create({ trigger: fl, start: "top 75%", once: true, onEnter: function () { run.play(); } });
  }

  // Recordings: each plays from the start over a still of its last frame. Home steps play as
  // their step comes up; any other recording on a page plays as it scrolls into view. Side
  // panel recordings are played by menu.js when the panel opens.
  var vids = gsap.utils.toArray(".beat-vid");
  var staged = vids.filter(function (v) { return v.closest(".stage"); });
  var loose = vids.filter(function (v) { return !v.closest(".stage") && !v.closest("dialog"); });
  vids.forEach(function (v) { v.addEventListener("playing", function () { v.classList.add("is-on"); }); });
  var playVid = function (v) {
    if (!v) return;
    v.preload = "auto";
    var t = +v.getAttribute("data-from") || 0; if (v.readyState > 0) { try { v.currentTime = t; } catch (e) {} } else if (t) v.addEventListener("loadedmetadata", function () { v.currentTime = t; }, { once: true }); else try { v.currentTime = 0; } catch (e) {}  // seek once it knows its length, or loading undoes it
    var p = v.play();
    if (p && p.catch) p.catch(function () {});
  };

  var mm = gsap.matchMedia();

  // The pinned device stage: one job, five beats.
  mm.add("(min-width: 960px) and (min-height: 620px)", function () {
    var sec = document.querySelector(".stage");
    if (!sec) return;
    var beats = gsap.utils.toArray(".beat", sec);
    var rail = gsap.utils.toArray(".rail li", sec);
    sec.classList.add("is-live");
    var cur = 0;
    gsap.set(beats.slice(1), { opacity: 0 });
    var tl = gsap.timeline({
      defaults: { ease: "power2.inOut", duration: 1 },
      scrollTrigger: {
        trigger: sec.querySelector(".stage-pin"), start: "top top",
        end: "+=" + beats.length * 60 + "%", pin: true, scrub: 0.5,
        onEnter: function () {
          staged.forEach(function (v) { if (v.preload !== "auto") { v.preload = "auto"; v.load(); } });
          cur = 0; playVid(beats[0].querySelector(".beat-vid"));
        },
        // come to rest on a step, never between two
        snap: { snapTo: function (v) { var d = tl.duration(), t = v * d; return t > beats.length - 0.8 ? v : Math.round(t) / d; },
                duration: { min: 0.25, max: 0.5 }, delay: 0.18, ease: "power2.inOut" }
      },
      onUpdate: function () {
        var i = Math.min(beats.length - 1, Math.round(tl.time()));
        rail.forEach(function (r, k) { r.classList.toggle("is-on", k === i); });
        if (i !== cur) { cur = i; playVid(beats[i].querySelector(".beat-vid")); }
      }
    });
    rail[0] && rail[0].classList.add("is-on");
    // a click on a step title scrolls the stage to that step
    var go = rail.map(function (r, k) {
      var f = function () {
        var st = tl.scrollTrigger, y = st.start + (st.end - st.start) * (k / tl.duration());
        if (lenis) lenis.scrollTo(y); else window.scrollTo({ top: y, behavior: "smooth" });
      };
      r.addEventListener("click", f);
      return f;
    });
    beats.forEach(function (b, i) {
      if (!i) return;
      var prev = beats[i - 1];
      // A quick swap centred on i-0.5 (where the rail label changes too): out over [i-0.62, i-0.5],
      // in over [i-0.5, i-0.34], then the step holds sharp for most of its scroll.
      tl.to(prev.querySelector(".beat-copy"), { y: -24, opacity: 0, duration: 0.12 }, i - 0.62)
        .to(prev.querySelector(".beat-shot"), { y: -16, scale: 0.98, opacity: 0, duration: 0.12 }, i - 0.62)
        .set(prev, { opacity: 0 }, i - 0.5)
        .set(b, { opacity: 1 }, i - 0.5)
        .fromTo(b.querySelector(".beat-copy"), { y: 28, opacity: 0 }, { y: 0, opacity: 1, duration: 0.16 }, i - 0.5)
        .fromTo(b.querySelector(".beat-shot"), { y: 24, scale: 1.02, opacity: 0 }, { y: 0, scale: 1, opacity: 1, duration: 0.16 }, i - 0.5);
    });
    tl.to({}, { duration: 0.4 });
    return function () { sec.classList.remove("is-live"); rail.forEach(function (r, k) { r.removeEventListener("click", go[k]); }); };
  });

  // No pinned stage on phones and short screens: each recording plays as it scrolls into view.
  mm.add("(max-width: 959px), (max-height: 619px)", function () {
    staged.forEach(function (v) {
      var go = function () { playVid(v); };
      ST.create({ trigger: v.parentElement, start: "top 70%", onEnter: go, onEnterBack: go });
    });
  });

  // Recordings outside the home stage, at every screen size: play on the way in, and again on re-entry.
  loose.forEach(function (v) {
    var go = function () { playVid(v); };
    ST.create({ trigger: v.parentElement, start: "top 75%", onEnter: go, onEnterBack: go });
  });

  // Website + CRM meet in the middle as each pair scrolls into view.
  mm.add("(min-width: 760px)", function () {
    gsap.utils.toArray(".pair-vis, .ind-vis").forEach(function (v) {
      var a = v.children[0], b = v.children[1];
      var st = { trigger: v, start: "top 95%", end: "top 45%", scrub: 0.6 };
      if (v.classList.contains("ind-vis")) {
        gsap.fromTo(a, { x: -60, rotateY: 8 }, { x: 0, rotateY: 0, ease: "none", scrollTrigger: st });
        gsap.fromTo(b, { x: 60, rotateY: -8 }, { x: 0, rotateY: 0, ease: "none", scrollTrigger: st });
      } else {
        gsap.fromTo(b, { x: 30, y: 30 }, { x: 0, y: 0, ease: "none", scrollTrigger: st });
      }
    });
    gsap.utils.toArray(".fan").forEach(function (f) {
      gsap.from(f.children, { y: 80, opacity: 0, stagger: 0.12, ease: "none", scrollTrigger: { trigger: f, start: "top 90%", end: "top 45%", scrub: 0.6 } });
    });
  });

  // The price: arrives big and sharpens, the glow swells behind it.
  gsap.utils.toArray(".price").forEach(function (p) {
    var n = p.querySelector(".mega-n");
    if (n) gsap.fromTo(n, { scale: 0.7, opacity: 0.15, filter: "blur(14px)" }, {
      scale: 1, opacity: 1, filter: "blur(0px)", ease: "none",
      scrollTrigger: { trigger: p, start: "top 85%", end: "top 20%", scrub: 0.6 }
    });
    var g = p.querySelector(".price-glow");
    if (g) gsap.fromTo(g, { scale: 0.5, opacity: 0.2 }, { scale: 1.1, opacity: 1, ease: "none", scrollTrigger: { trigger: p, start: "top bottom", end: "bottom top", scrub: true } });
  });

  // Layout can shift as lazy images load; let pins re-measure.
  window.addEventListener("load", function () { ST.refresh(); });
})();
