/* The CRM's phone bar: two items, a raised round button for calls and texts, two items.
   Works on any .tabs nav of a sample screen (links in the pictures, buttons in the live sample). Loaded before </body>; try.js calls it after each draw. */
window.glassBar = (root) => {
  const nav = (root || document).querySelector('.tabs');
  if (!nav || nav.querySelector('.gbs') || document.body.classList.contains('cx')) return;
  const icon = (t) => t.querySelector('use')?.getAttribute('href') || '';
  const talk = (t) => (/#phone/.test(icon(t)) ? 2 : /#(chat|inbox)/.test(icon(t)) ? 1 : 0);
  let mid = [...nav.children].sort((a, b) => talk(b) - talk(a))[0];
  if (!talk(mid)) mid = null;
  // a bar with no calls or texts of its own gets the phone button, the one every kit's bar has
  if (!mid || nav.children.length < 5) {
    if (nav.children.length > 4) nav.children[3].remove();
    mid = document.createElement('a');
    mid.innerHTML = '<svg class="i"><use href="#phone"/></svg>';
  } else {
    mid.setAttribute('aria-label', mid.textContent.replace(/\d+/g, '').trim());
  }
  const svg = mid.querySelector('svg'), ring = document.createElement('span');
  ring.className = 'gr';
  ring.append(svg);
  mid.prepend(ring);
  mid.classList.add('mid');
  mid.remove();
  nav.insertBefore(mid, nav.children[2] || null);
  nav.insertAdjacentHTML('beforebegin', '<span class="gfade" aria-hidden="true"></span>');
  nav.insertAdjacentHTML('afterbegin', '<span class="gbs" aria-hidden="true"><i></i><svg viewBox="0 0 106 68"><defs><linearGradient id="gbf" x1="0" y1="0" x2="0" y2="1"><stop style="stop-color:var(--g-bar)"/><stop offset="1" style="stop-color:var(--g-bar-b)"/></linearGradient></defs><path d="M0 0A12 12 0 0 1 12 12A41 41 0 0 0 94 12A12 12 0 0 1 106 0V68H0Z" fill="url(#gbf)"/><path d="M0 .5A12 12 0 0 1 12 12.5A41 41 0 0 0 94 12.5A12 12 0 0 1 106 .5" fill="none" stroke="#fff" stroke-opacity=".2"/></svg><i></i></span>');
  // a long word ("Dashboard", "Appointments") takes room from its neighbour instead of touching the screen's edge
  const items = [...nav.querySelectorAll(':scope > :is(a, button):not(.mid)')], W = nav.clientWidth;
  const wide = (t) => { const r = document.createRange(); r.selectNodeContents(t); return r.getBoundingClientRect().width * (nav.offsetWidth / nav.getBoundingClientRect().width || 1); };
  const w = items.map(wide);
  if (items.length === 4 && Math.max(...w) > (W - 100) / 4 - 10) {
    mid.style.flexBasis = '84px';
    for (const i of [0, 2]) {
      const room = ((W - 84) / 2 - w[i] - w[i + 1]) / 2;
      if (room > 0) [i, i + 1].forEach((k) => { items[k].style.flex = `0 0 ${w[k] + room}px`; });
    }
  }
};
glassBar();
