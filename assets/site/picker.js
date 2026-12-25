/* "See your business" picker on industries.html. Twelve radio chips swap the sample website
   and CRM shown below them. Arrow keys, Home and End move between chips. The twelve rows
   further down the page are the no-JS fallback, so the picker stays hidden until this runs. */
(function () {
  var root = document.querySelector("[data-picker]");
  if (!root) return;
  var chips = [].slice.call(root.querySelectorAll('[role="radio"]'));
  var biz = root.querySelector("[data-biz]");
  var line = root.querySelector(".syb-show [data-line]");
  var pics = [".syb-web", ".syb-crm", ".syb-web-m", ".syb-crm-m"].map(function (s) { return root.querySelector(s + " img"); });
  var crmLink = root.querySelector("[data-crm-link]");
  var webLink = root.querySelector("[data-web-link]");
  var cur = 0;

  var sel = root.querySelector(".syb-sel"), tips = root.querySelectorAll(".syb-tip b"), turn = 0, shots = root.querySelector(".syb-shots"), row = chips[0].parentNode;

  function wide(on) { shots.classList.toggle("wide", on === true); if (on === true) shots.classList.remove("two"); }
  // a few seconds after it moves in: a second thing to look at, or (on a board) back out to the whole screen
  function later(c, mine) {
    var two = c.hasAttribute("data-tip2") || c.hasAttribute("data-tip-m2"), back = c.hasAttribute("data-back");
    if (!two && !back) return;
    setTimeout(function () {
      if (mine !== turn) return;
      if (back) return wide(true);
      if (c.hasAttribute("data-tip2")) tips[0].textContent = c.getAttribute("data-tip2");
      if (c.hasAttribute("data-tip-m2")) tips[1].textContent = c.getAttribute("data-tip-m2");
      shots.classList.add("two");
    }, 6200);
  }
  function pick(i, focus) {
    cur = i; sel.value = i;
    var c = chips[i], mine = ++turn;
    chips.forEach(function (b, j) {
      b.setAttribute("aria-checked", j === i ? "true" : "false");
      b.tabIndex = j === i ? 0 : -1;
    });
    if (focus) c.focus({ preventScroll: true });
    row.scrollLeft = c.offsetLeft - (row.clientWidth - c.offsetWidth) / 2; // phones: one row that swipes
    // the old pictures stay up until the new ones are ready, so a screen is never empty.
    // srcset goes with src: on its own, src leaves the old picture up on big and sharp screens
    var list = JSON.parse(c.getAttribute("data-pics"));
    Promise.all(list.map(function (p, j) {
      if (!pics[j].offsetWidth) return 0; // hidden at this size
      var im = new Image(); im.sizes = pics[j].sizes; im.srcset = p[1]; im.src = p[0];
      return im.decode().catch(function () {});
    })).then(function () {
      if (mine !== turn) return;
      var name = c.getAttribute("data-business"), slug = c.getAttribute("data-slug");
      wide(true); setTimeout(wide, 1600); later(c, mine); // the whole screen first, then it moves in to a part you can read
      biz.textContent = name;
      var h1 = document.querySelector(".hero-pick .h1"); if (h1) h1.textContent = "See it set up for your " + c.getAttribute("data-noun") + ".";
      var pk = document.querySelector(".hero-pick .pk-pick"); if (pk) pk.remove(); // picked: the prices stay, on one line, so the buttons don't move
      line.textContent = c.getAttribute("data-line"); root.querySelector("[data-ind]").textContent = "See the " + c.textContent + "\u00a0CRM\u00a0→"; root.querySelector(".syb-ai").hidden = !c.hasAttribute("data-ai");
      tips[0].textContent = c.getAttribute("data-tip"); tips[1].textContent = c.getAttribute("data-tip-m");
      shots.style.cssText = c.getAttribute("data-zoom");
      list.forEach(function (p, j) {
        pics[j].srcset = p[1];
        pics[j].src = p[0];
        pics[j].closest(".dev").classList.remove("is-missing");
        pics[j].alt = (j % 2 ? "Sample CRM" : "Sample website") + (j > 1 ? " on a phone: " : ": ") + name;
      });
      crmLink.href = "industries/" + slug + "-crm.html";
      webLink.href = "industries/" + slug + "-website.html";
    });
  }

  // It stays on one business. "Show all 12" walks through them.
  var play = root.querySelector(".syb-play"), show = root.querySelector(".syb-show"), timer = 0, left = 0, seen = false;
  function stop() { clearInterval(timer); timer = 0; show.setAttribute("aria-live", "polite"); play.textContent = "Show all 12"; }
  function start() {
    if (timer || !left || !seen) return;
    show.setAttribute("aria-live", "off");
    play.textContent = "Stop";
    timer = setInterval(function () {
      if (document.hidden) return;
      pick((cur + 1) % chips.length);
      if (!--left) stop();
    }, 9000);
  }
  play.addEventListener("click", function () { if (timer) { left = 0; stop(); } else { left = chips.length; seen = true; pick((cur + 1) % chips.length); left--; start(); } });
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
    play.hidden = false;
    wide(true); var first = 1;
    new IntersectionObserver(function (x) { seen = x[0].isIntersecting; if (seen && first) { first = 0; setTimeout(wide, 1800); later(chips[cur], turn); } if (seen) start(); else if (timer) { clearInterval(timer); timer = 0; } }, { threshold: 0.3 }).observe(show);
  }

  // keep the floating buttons off the pictures, and open on the trade picked on another page
  new IntersectionObserver(function (x) { document.documentElement.classList.toggle("hs-on", x[0].isIntersecting); }).observe(show);
  // the picked trade also leads the list further down the page
  function lead(slug) { var r = document.getElementById(slug); if (r) r.parentNode.prepend(r); }
  var was = "";
  try { was = localStorage.getItem("ts-trade"); } catch (e) {}
  chips.forEach(function (b, i) { if (was && b.getAttribute("data-slug") === was) { left = 0; pick(i); lead(was); } });

  sel.addEventListener("change", function () { chips[+sel.value].click(); }); // phones: one menu instead of twelve buttons
  chips.forEach(function (b, i) {
    b.addEventListener("click", function () { left = 0; stop(); pick(i, true);
      // on a phone the pictures can sit below the fold, so a tap brings them up
      if (show.getBoundingClientRect().top > innerHeight * 0.55) show.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
      var t = b.getAttribute("data-slug"); lead(t); try { localStorage.setItem("ts-trade", t); } catch (e) {} });
  });
  root.querySelector('[role="radiogroup"]').addEventListener("keydown", function (e) {
    var last = chips.length - 1, i = cur;
    if (e.key === "ArrowRight" || e.key === "ArrowDown") i = cur === last ? 0 : cur + 1;
    else if (e.key === "ArrowLeft" || e.key === "ArrowUp") i = cur === 0 ? last : cur - 1;
    else if (e.key === "Home") i = 0;
    else if (e.key === "End") i = last;
    else return;
    e.preventDefault();
    left = 0; stop();
    pick(i, true);
  });
  root.closest("section").hidden = false;
  // The browser jumped to the hash while this section was hidden, so jump again now it has height.
  var target = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1)));
  if (target) target.scrollIntoView();
})();
