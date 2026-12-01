/* Light / dark theme and background options for Concept B. Loaded in <head>
   (not deferred) so both are set before the page paints. Order: #theme= /
   #bg= (or ?theme=) in the link, then the visitor's saved choice. Internal
   links carry the choice in their #hash so it survives where storage is blocked. */
(function () {
  var root = document.documentElement;
  var HEROS = [["0", "None"], ["1", "Reception"], ["2", "Shop counter"], ["3", "Owner's desk"], ["4", "Dusk, full photo"], ["5", "Framed print"]];
  var BGS = [["0", "Plain"], ["1", "Grain"], ["2", "Aurora"], ["3", "Photo"], ["4", "Contours"], ["5", "Spotlight"], ["6", "Monogram"]];
  function fromUrl(k, re) {
    var m = (location.hash + "&" + location.search).match(new RegExp(k + "=(" + re + ")"));
    return m && m[1];
  }
  function load(k) { try { return localStorage.getItem(k); } catch (_) { return null; } }
  function save(k, v) { try { localStorage.setItem(k, v); } catch (_) {} }
  function applyTheme(t) {
    if (t === "light") root.setAttribute("data-theme", "light");
    else root.removeAttribute("data-theme");
  }
  function applyHero(v) {
    if (v && v !== "0") root.setAttribute("data-hero", v);
    else root.removeAttribute("data-hero");
  }
  function applyBg(b) {
    if (b && b !== "0") root.setAttribute("data-bg", b);
    else root.removeAttribute("data-bg");
  }
  var pure = fromUrl("pure", "1");  // Concept B Light: from the link only, saves nothing
  var lv = fromUrl("lv", "[1-5]");    // light homepage samples 1-5: from the link only, saves nothing
  // Default look (Taylor's pick 2026-11-30): dark, Top Shelf homepage effects, story heading held, Center stage layout.
  // The older preview modes (pure=1, lv=N) still opt out of it.
  var optOut = fromUrl("pure", "1") || fromUrl("lv", "[1-5]");
  var fx = optOut ? null : "1";
  if (!optOut) {
    root.setAttribute("data-sh", "");
    root.setAttribute("data-ly", fromUrl("ly", "[1-3]") || "3");
  }
  var t, b, hv;
  if (fx) {
    t = fromUrl("theme", "light|dark") || "dark"; b = null; hv = null;
    root.setAttribute("data-fx", "");
  } else if (lv && !pure) {
    t = "light"; b = null; hv = lv === "5" ? "1" : null;
    root.setAttribute("data-lv", lv);
    var st = fromUrl("st", "[1-4]"); if (st) root.setAttribute("data-st", st);  // story-section background options
  } else if (pure) {
    t = "light"; b = fromUrl("bg", "[0-6]"); hv = fromUrl("hero", "[0-5]");
    root.setAttribute("data-pure", "");
  } else {
    t = fromUrl("theme", "light|dark"); if (t) save("ts-theme", t); else t = load("ts-theme");
    b = fromUrl("bg", "[0-6]"); if (b) save("ts-bg", b); else b = load("ts-bg");
    hv = fromUrl("hero", "[0-5]"); if (hv) save("ts-hero", hv); else hv = load("ts-hero");
  }
  applyTheme(t); applyBg(b); applyHero(hv);

  function isLight() { return root.getAttribute("data-theme") === "light"; }
  function bg() { return root.getAttribute("data-bg") || "0"; }
  function hero() { return root.getAttribute("data-hero") || "0"; }
  function stateParts() {
    var parts = [];
    if (isLight()) parts.push("theme=light");
    if (root.hasAttribute("data-pure")) parts.push("pure=1");
    if (bg() !== "0") parts.push("bg=" + bg());
    if (hero() !== "0") parts.push("hero=" + hero());
    return parts;
  }
  function tagLinks() {
    var parts = [];
    if (isLight()) parts.push("theme=light");
    if (root.hasAttribute("data-pure")) parts.push("pure=1");
    if (bg() !== "0") parts.push("bg=" + bg());
    if (hero() !== "0") parts.push("hero=" + hero());
    document.querySelectorAll("a[href]").forEach(function (a) {
      var h = a.getAttribute("href");
      if (/^(https?:|mailto:|tel:|sms:|#|\/\/)/.test(h)) return;
      var i = h.indexOf("#"), path = i < 0 ? h : h.slice(0, i);
      if (!/\.html$/.test(path)) return;
      // keep a real in-page anchor (e.g. industries.html#home-services) in front of the state
      var anchor = i < 0 ? [] : h.slice(i + 1).split("&").filter(function (x) { return x && x.indexOf("=") < 0; });
      var frag = anchor.concat(parts);
      if (path === "index.html" && root.hasAttribute("data-lv")) frag.push("lv=" + root.getAttribute("data-lv"));  // stay on the sample
      if (path === "index.html" && root.hasAttribute("data-st")) frag.push("st=" + root.getAttribute("data-st"));

      a.setAttribute("href", path + (frag.length ? "#" + frag.join("&") : ""));
    });
  }
  document.addEventListener("DOMContentLoaded", function () {
    // a hash like #home-services&theme=light matches no id, so scroll to the anchor ourselves
    var first = location.hash.slice(1).split("&")[0];
    if (first && first.indexOf("=") < 0 && location.hash.indexOf("&") > 0) {
      var target = document.getElementById(decodeURIComponent(first));
      if (target) setTimeout(function () { target.scrollIntoView(); }, 0);
    }
    // B Light saves nothing, so after a same-page jump (#fitness, #main) put the state back
    // into the URL; otherwise a reload or Back would open the regular page
    var keepState = function () {
      if (!root.hasAttribute("data-pure") && !root.hasAttribute("data-fx")) return;
      var h = location.hash.slice(1);
      var st = stateParts();
      if (!st.length || st.every(function (x) { return h.split("&").indexOf(x) >= 0; })) return;
      try { history.replaceState(history.state, "", location.pathname + location.search + "#" + (h ? h + "&" : "") + st.join("&")); } catch (_) {}
    };
    window.addEventListener("hashchange", keepState);
    document.addEventListener("click", function (ev) {
      if (ev.target.closest && ev.target.closest('a[href^="#"]')) setTimeout(keepState, 0);
    });
    var btn = document.querySelector(".theme-btn");
    if (btn) {
      var l = btn.querySelector(".theme-l");
      var syncBtn = function () {
        l.textContent = isLight() ? "Dark" : "Light";
        btn.setAttribute("aria-label", isLight() ? "Switch to the dark theme" : "Switch to the light theme");
      };
      btn.addEventListener("click", function () {
        var next = isLight() ? "dark" : "light";
        applyTheme(next); if (!root.hasAttribute("data-fx")) save("ts-theme", next); syncBtn(); tagLinks();
        document.dispatchEvent(new Event("ts-theme-change"));
        if (root.hasAttribute("data-fx")) { try { history.replaceState(history.state, "", location.pathname + location.search + "#" + stateParts().join("&")); } catch (_) {} }
      });
      syncBtn();
    }
    // background picker: a design-preview control, not part of the site
    var pick = document.createElement("div");
    pick.className = "bg-pick"; pick.setAttribute("role", "group"); pick.setAttribute("aria-label", "Background options (preview)");
    pick.innerHTML = '<div class="pick-row" data-k="bg"><span>Background</span>' + BGS.map(function (o) {
      return '<button type="button" data-v="' + o[0] + '">' + (o[0] === "0" ? "" : o[0] + " ") + o[1] + "</button>";
    }).join("") + "</div>";
    if (document.querySelector(".hero:not(.hero-page)")) {  // photo hero options: homepage only
      pick.insertAdjacentHTML("afterbegin", '<div class="pick-row" data-k="hero"><span>Photo hero</span>' + HEROS.map(function (o) {
        return '<button type="button" data-v="' + o[0] + '">' + (o[0] === "0" ? "" : o[0] + " ") + o[1] + "</button>";
      }).join("") + "</div>");
    }
    document.body.appendChild(pick);
    var syncPick = function () {
      pick.querySelectorAll("button").forEach(function (x) {
        x.setAttribute("aria-pressed", x.dataset.v === (x.closest('[data-k="hero"]') ? hero() : bg()));
      });
    };
    pick.addEventListener("click", function (ev) {
      var x = ev.target.closest("button"); if (!x) return;
      if (x.closest('[data-k="hero"]')) { applyHero(x.dataset.v); save("ts-hero", x.dataset.v); }
      else { applyBg(x.dataset.v); save("ts-bg", x.dataset.v); }
      syncPick(); tagLinks();
    });
    syncPick(); tagLinks();
    // spotlight follows the pointer (background 5)
    window.addEventListener("pointermove", function (e) {
      if (bg() !== "5") return;
      root.style.setProperty("--mx", e.clientX + "px"); root.style.setProperty("--my", e.clientY + "px");
    }, { passive: true });
  });

  // ---- Top Shelf homepage effects: drifting gold dust (ported from the live site's assets/site.js) ----
  document.addEventListener("DOMContentLoaded", function () {
    if (!root.hasAttribute("data-fx")) return;
    var layer = document.createElement("div");
    layer.id = "fx-layer"; layer.setAttribute("aria-hidden", "true");
    var canvas = document.createElement("canvas");
    layer.appendChild(canvas); document.body.insertBefore(layer, document.body.firstChild);
    var ctx = canvas.getContext("2d");
    var DPR = Math.min(window.devicePixelRatio || 1, 1.5);
    var W = 0, H = 0, particles = [], running = false, rafId = null, scrollY = 0;
    var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var DARK = [{ r: 201, g: 168, b: 106 }, { r: 228, g: 201, b: 138 }];
    var LIGHT = [{ r: 150, g: 104, b: 46 }, { r: 120, g: 76, b: 30 }];  // deeper golds so the dust reads on caramel
    function count() { return Math.max(40, Math.min(80, Math.round(window.innerWidth * window.innerHeight / (2560 * 1440) * 100))); }
    function make(randomY) {
      var depth = Math.pow(Math.random(), 1.6), glow = depth > 0.82 && Math.random() < 0.5;
      return { x: Math.random() * W, y: randomY ? Math.random() * H : H + 10 * DPR, depth: depth, layer: depth > 0.5 ? 1 : 0,
        r: (glow ? (1.6 + Math.random() * 0.9) : (0.5 + depth * 1.3)) * DPR, glow: glow, ci: Math.random() < 0.65 ? 0 : 1,
        vy: -(0.04 + depth * 0.10) * DPR, vx: (0.008 + depth * 0.028) * DPR * (Math.random() < 0.75 ? 1 : -1),
        wp: Math.random() * Math.PI * 2, ws: 0.0018 + Math.random() * 0.0022, wa: (0.015 + Math.random() * 0.03) * DPR,
        a0: 0.10 + Math.random() * 0.13, aa: 0.05 + Math.random() * 0.09, tp: Math.random() * Math.PI * 2, ts: 0.0035 + Math.random() * 0.0055 };
    }
    function seed() { particles = []; for (var i = 0, n = count(); i < n; i++) particles.push(make(true)); }
    function resize() { W = Math.round(window.innerWidth * DPR); H = Math.round(window.innerHeight * DPR); canvas.width = W; canvas.height = H; seed(); draw(0); }
    function draw(t) {
      ctx.clearRect(0, 0, W, H);
      var light = isLight(), pal = light ? LIGHT : DARK, boost = light ? 1.5 : 1;
      var p0 = -(scrollY * 0.012) * DPR, p1 = -(scrollY * 0.028) * DPR;
      for (var i = 0; i < particles.length; i++) {
        var p = particles[i], a = (p.a0 + p.aa * Math.sin(t * p.ts + p.tp)) * boost;
        if (a < 0.03) continue; a = Math.min(a, light ? 0.5 : 0.35);
        var py = p.y + (p.layer ? p1 : p0); py = ((py % H) + H) % H;
        var c = pal[p.ci], rgb = c.r + "," + c.g + "," + c.b;
        if (p.glow) {
          var g = ctx.createRadialGradient(p.x, py, 0, p.x, py, p.r * 3.2);
          g.addColorStop(0, "rgba(" + rgb + "," + a.toFixed(3) + ")");
          g.addColorStop(0.45, "rgba(" + rgb + "," + (a * 0.35).toFixed(3) + ")");
          g.addColorStop(1, "rgba(" + rgb + ",0)");
          ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p.x, py, p.r * 3.2, 0, Math.PI * 2); ctx.fill();
        } else { ctx.fillStyle = "rgba(" + rgb + "," + a.toFixed(3) + ")"; ctx.beginPath(); ctx.arc(p.x, py, p.r, 0, Math.PI * 2); ctx.fill(); }
      }
    }
    function step(t) {
      for (var i = 0; i < particles.length; i++) {
        var p = particles[i];
        p.y += p.vy; p.x += p.vx + Math.sin(t * p.ws + p.wp) * p.wa;
        if (p.y < -12 * DPR) { particles[i] = make(false); particles[i].x = Math.random() * W; }
        else if (p.x < -12 * DPR) p.x = W + 10 * DPR; else if (p.x > W + 12 * DPR) p.x = -10 * DPR;
      }
      draw(t); if (running) rafId = requestAnimationFrame(step);
    }
    function start() { if (running || reduceMotion) return; running = true; rafId = requestAnimationFrame(step); }
    function stop() { running = false; if (rafId) { cancelAnimationFrame(rafId); rafId = null; } }
    window.addEventListener("resize", resize, { passive: true });
    window.addEventListener("scroll", function () { scrollY = window.scrollY || 0; if (reduceMotion) draw(0); }, { passive: true });
    document.addEventListener("visibilitychange", function () { if (document.hidden) stop(); else start(); });
    document.addEventListener("ts-theme-change", function () { if (!running) draw(0); });
    resize(); start();
  });

  // ---- Story heading stays on screen while the cards scroll (#sh=1) ----
  document.addEventListener("DOMContentLoaded", function () {
    if (!root.hasAttribute("data-sh")) return;
    var sec = document.querySelector(".stage"), pin = sec && sec.querySelector(".stage-pin");
    var head = sec && sec.querySelector(":scope > .wrap");
    if (!pin || !head) return;
    var big = window.matchMedia("(min-width: 960px) and (min-height: 620px)");
    if (big.matches && sec.classList.contains("is-live")) {
      // desktop: the heading rides inside the pinned frame, above the cards
      head.classList.add("stage-head"); pin.insertBefore(head, pin.firstChild);
      if (window.ScrollTrigger) window.ScrollTrigger.refresh();
      return;
    }
    // phones and smaller screens: a slim bar with the title sticks under the header once the heading scrolls away
    var bar = document.createElement("div");
    bar.className = "stage-stick"; bar.setAttribute("aria-hidden", "true");
    bar.innerHTML = '<span class="wrap">' + (head.querySelector("h2") || head).textContent + "</span>";
    sec.insertBefore(bar, pin);
    var h2 = head.querySelector("h2") || head, ticking = false;
    var check = function () {
      ticking = false;
      var top = parseFloat(getComputedStyle(bar).top) || 0;  // the line the bar sticks to, under the header
      bar.classList.toggle("on", h2.getBoundingClientRect().bottom < top + 4 && sec.getBoundingClientRect().bottom > top + 60);
    };
    window.addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(check); } }, { passive: true });
    check();
  });

  // ---- CRM page: keep each feature's number, title and intro together so it can sit beside the centered phone ----
  document.addEventListener("DOMContentLoaded", function () {
    if (!root.hasAttribute("data-fx")) return;
    document.querySelectorAll(".group-copy").forEach(function (gc) {
      if (gc.querySelector(".group-lead")) return;
      var lead = document.createElement("div"); lead.className = "group-lead";
      gc.querySelectorAll(":scope > .beat-n, :scope > .h3, :scope > .lede").forEach(function (el) { lead.appendChild(el); });
      gc.insertBefore(lead, gc.firstChild);
    });
  });
})();
