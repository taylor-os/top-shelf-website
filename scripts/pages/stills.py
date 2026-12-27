#!/usr/bin/env python3
"""Still pictures of the samples, for phones and tablets: one per step, framed on the part that step talks about.
  python scripts/pages/stills.py [part of parts | samples]   e.g. 1 3, or roofing law. Run it again after changing a sample or a step, then build.py.
Hidden browser, local files only: nothing is sent anywhere."""
import io
import mimetypes
import sys
import urllib.parse as U
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).parent))
import build  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets/v2/sp/st"
# px to start above (-) or below the top of the section, when lining it up under the sample's own header isn't best
NUDGE = {f"{k}-work": -22 for k in ("affordable", "construction", "hvac", "plumber", "roofing")} | {"restaurant-hero-hours": -9999, "restaurant-dish": -16, "restaurant-grid-3": -16, "realestate-statement": -34, "realestate-homes": -14, "law-cta-band": -22, "law-main-section-nth-of-type-7": -14, "law-steps": -14, "home-services": 113, "home-membership": 12, "home-services-plumbing": -14, "home-services-electrical": -14, "vet-section-mist": 120, "spa-section-oat": 262}
PART = {"home-services-plumbing": "#services .svc:nth-child(2)", "home-services-electrical": "#services .svc:nth-child(3)"}  # one card of the section, with the card before it hidden
# the six short samples have no header that stays put while you scroll. These pictures give them one.
BAR = "header{position:fixed!important;background:var(--bg)!important;color:var(--ink)!important}.x-plumber header{background:#0A5266!important;color:#fff!important}header .lg,header .mn{color:inherit!important}"


def wanted():
    w = {build.still_name(k, "top"): ("site", k, None) for k in build.SAMPLES}
    for p in build.PAGES.values():
        for b in build.stories(p):
            for s in b["steps"]:
                k = b.get("site") or b["biz"]
                w.setdefault(build.still_name(k, *s[2:]), ("site" if b.get("site") else "app", k, *s[2:]))
    return dict(sorted(w.items(), key=lambda x: (x[1][:2], x[0])))


def serve(r):
    u = U.urlparse(r.request.url)
    f = ROOT / U.unquote(u.path.lstrip("/"))
    f = f / "index.html" if f.is_dir() else f
    if u.hostname != "site.test" or not f.is_file():
        return r.abort()
    r.fulfill(body=f.read_bytes(), content_type=mimetypes.guess_type(f.name)[0] or "text/plain")


FRAME = """([sel, nudge]) => {
  const e = document.querySelector(sel), H = innerHeight, r = e.getBoundingClientRect(), top = r.top + scrollY;
  let bar = 0;
  document.querySelectorAll('header,nav,[class*=header]').forEach(x => { const s = getComputedStyle(x).position, b = x.getBoundingClientRect(); if ((s === 'fixed' || s === 'sticky') && b.height < 140 && b.width > 300) bar = Math.max(bar, b.height) });
  const y = top - bar + nudge;
  // a short form at the very end of a sample: stretch it to fill the screen instead of showing half a heading above it
  const big = e.querySelector('.f .t'), gap = y + H - document.documentElement.scrollHeight;
  if (big && gap > 0) { big.style.minHeight = big.offsetHeight + gap * .4 + 'px'; e.style.paddingBottom = parseFloat(getComputedStyle(e).paddingBottom) + gap * .6 + 'px' }
  scrollTo({top: Math.max(0, y), behavior: 'instant'});
}"""


# What a CRM picture opens on: "list" is the Inbox before a thread is opened, "open" the customer or estimate itself with the list under it,
# and anything else names the parts of the screen to show, in order, "Today:4 + Tomorrow" for four of today's rows and then tomorrow's.
VIEW = """([biz, tab, view]) => {
  const T = window.TRY[biz].s, keep = T[tab];
  if (!keep) throw Error(`${biz} has no ${tab}`);
  if (view) {
    const s = structuredClone(keep), all = [...s.l || [], ...s.r || []];
    if (view === 'list') s.b = null, s.l = [{rows: keep.b[0].chat.list.map(x => { const [n, w, t, u] = x.split('|'); return `@|${n}|${t}|${u ? 'b:New' : ''}|${w}` })}];
    else if (view === 'open') s.l = [...s.r, ...s.l.map(c => ({t: `All ${tab.toLowerCase()}`, ...c}))];
    else s.l = view.split(' + ').map(x => { const [t, n] = x.split(':'), c = all.find(c => c.t === t); if (!c) throw Error(`${biz} ${tab} has no ${t}`); return n ? {...c, n: `${n} of ${c.n}`, rows: c.rows.slice(0, +n)} : c }).concat(all.filter(c => !view.split(' + ').some(x => x.split(':')[0] === c.t)));  // then the rest of that screen, so the phone is never half empty
    s.r = [];
    T[tab] = s;
  }
  window.TRYDRAW(biz, tab);
  T[tab] = keep;
}"""


def save(png, name, widths):
    im = Image.open(io.BytesIO(png)).convert("RGB")
    for w in widths:
        im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(OUT / f"{name}-{w}.webp", quality=88, method=6)


def main():
    """An argument that isn't two numbers is a sample to redo, such as roofing."""
    only = sys.argv[1:] if sys.argv[1:] and not sys.argv[1].isdigit() else None
    part, parts = (int(x) for x in sys.argv[1:3]) if len(sys.argv) > 2 and not only else (1, 1)
    OUT.mkdir(parents=True, exist_ok=True)
    todo = [x for i, k in enumerate(dict.fromkeys(v[:2] for v in wanted().values())) if i % parts == part - 1 and (not only or k[1] in only) for x in wanted().items() if x[1][:2] == k]
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        opt = dict(reduced_motion="reduce")
        m = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True, **opt)
        d = b.new_context(viewport={"width": 1280, "height": 720}, device_scale_factor=2, **opt)
        for c in (m, d):
            c.route("**/*", serve)
        g, last = m.new_page(), None
        for name, (kind, key, sel, *view) in todo:
            src = "/assets/v2/sp/app.html#m" if kind == "app" else build.SAMPLES[key][0]
            if (kind, key) != last:
                g.goto("about:blank")
                g.goto("http://site.test" + src)
                g.wait_for_load_state("networkidle")
                g.evaluate("""async()=>{for(let y=0;y<document.documentElement.scrollHeight;y+=600){scrollTo({top:y,behavior:'instant'});await new Promise(r=>setTimeout(r,40))}scrollTo({top:0,behavior:'instant'});await document.fonts.ready}""")
                last = (kind, key)
            if kind == "app":
                g.evaluate(VIEW, [key, sel, "".join(view)])
            elif sel:
                if name in PART:
                    g.evaluate("s=>{const e=document.querySelector(s);e.style.visibility='';e.previousElementSibling.style.visibility='hidden'}", PART[name])
                if "/sp/" in src and not g.evaluate("!!window._bar"):
                    g.add_style_tag(content=BAR)
                    g.evaluate("window._bar=1")
                g.evaluate(FRAME, [PART.get(name, sel), NUDGE.get(name, 0)])
            else:
                g.evaluate("scrollTo({top:0,behavior:'instant'})")
            g.wait_for_timeout(350)
            save(g.screenshot(), name, (600, 1170))
            if sel is None:
                q = d.new_page()
                q.goto("http://site.test" + src)
                q.wait_for_load_state("networkidle")
                q.evaluate("document.fonts.ready.then(()=>1)")
                q.wait_for_timeout(300)
                save(q.screenshot(), name + "-d", (900, 1600))
                q.close()
        b.close()
    print(len(todo), "pictures")


if __name__ == "__main__":
    main()
