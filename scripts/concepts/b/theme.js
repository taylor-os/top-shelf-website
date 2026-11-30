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
  var t, b, hv;
  if (lv && !pure) {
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
      if (!root.hasAttribute("data-pure")) return;
      var h = location.hash.slice(1);
      if (/(^|&)pure=1/.test(h)) return;
      var st = ["theme=light", "pure=1"];
      if (bg() !== "0") st.push("bg=" + bg());
      if (hero() !== "0") st.push("hero=" + hero());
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
        applyTheme(next); save("ts-theme", next); syncBtn(); tagLinks();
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
})();
