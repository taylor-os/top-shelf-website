/* "See your business" picker on industries.html. Twelve radio chips swap the sample website
   and CRM shown below them. Arrow keys, Home and End move between chips. The twelve rows
   further down the page are the no-JS fallback, so the picker stays hidden until this runs. */
(function () {
  var root = document.querySelector("[data-picker]");
  if (!root) return;
  var chips = [].slice.call(root.querySelectorAll('[role="radio"]'));
  var biz = root.querySelector("[data-biz]");
  var web = root.querySelector(".syb-web img");
  var crm = root.querySelector(".syb-crm img");
  var crmLink = root.querySelector("[data-crm-link]");
  var webLink = root.querySelector("[data-web-link]");
  var cur = 0;

  function pick(i, focus) {
    cur = i;
    var c = chips[i];
    chips.forEach(function (b, j) {
      b.setAttribute("aria-checked", j === i ? "true" : "false");
      b.tabIndex = j === i ? 0 : -1;
    });
    if (focus) c.focus();
    var name = c.getAttribute("data-business");
    biz.textContent = name;
    web.src = c.getAttribute("data-web");
    web.closest(".dev").classList.remove("is-missing");
    web.alt = "Sample website: " + name;
    crm.src = c.getAttribute("data-crm");
    crm.closest(".dev").classList.remove("is-missing");
    crm.alt = "Sample CRM: " + name + ", " + c.getAttribute("data-role");
    var slug = c.getAttribute("data-slug");
    crmLink.href = "industries/" + slug + "-crm.html";
    webLink.href = "industries/" + slug + "-website.html";
  }

  chips.forEach(function (b, i) {
    b.addEventListener("click", function () { pick(i, true); });
  });
  root.querySelector('[role="radiogroup"]').addEventListener("keydown", function (e) {
    var last = chips.length - 1, i = cur;
    if (e.key === "ArrowRight" || e.key === "ArrowDown") i = cur === last ? 0 : cur + 1;
    else if (e.key === "ArrowLeft" || e.key === "ArrowUp") i = cur === 0 ? last : cur - 1;
    else if (e.key === "Home") i = 0;
    else if (e.key === "End") i = last;
    else return;
    e.preventDefault();
    pick(i, true);
  });
  root.closest("section").hidden = false;
  // The browser jumped to the hash while this section was hidden, so jump again now it has height.
  var target = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1)));
  if (target) target.scrollIntoView();
})();
