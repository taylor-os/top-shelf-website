"""Render the kit screens in the FieldPro look (fp.css) for the research edition.

  python render_fp.py <slug> [<slug> ...]     every *-d.html / *-m.html in ../screens/<slug>

For each screen a temporary copy with fp.css linked after themes.css is written next to it as
_fp-<name>.html (so relative kit and photo paths still resolve), rendered with render.py's
renderer to ../screens-fp/<slug>/<name>.jpg, and copied as webp to
assets/img/crm/industries/<slug>/fp-<name>.webp. Concept B's images are not touched.
"""

import sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
from render import render

KIT = Path(__file__).resolve().parent
IC = KIT.parent
ROOT = IC.parents[1]
LINK = '<link rel="stylesheet" href="../../kit/themes.css">'
# FieldPro desktop pages carry the right phone rail; give it to kit screens drawn without one,
# as the last column of .app (some pages have a side panel or a toast after <main>).
DOCK = """<script>(function () {
  var a = document.querySelector(".app");
  if (!a || a.classList.contains("has-dock")) return;
  a.classList.add("has-dock");
  a.insertAdjacentHTML("beforeend", '<aside class="dock"><span class="ph"><svg class="i"><use href="#phone"/></svg></span></aside>');
})();</script>
"""

def add_dock(html):
    return html.replace("</body>", DOCK + "</body>", 1)

def main(slugs):
    with sync_playwright() as p:
        b = p.chromium.launch()
        for slug in slugs:
            src, out = IC / "screens" / slug, IC / "screens-fp" / slug
            web = ROOT / "assets" / "img" / "crm" / "industries" / slug
            out.mkdir(parents=True, exist_ok=True)
            for page in sorted(src.glob("*.html")):
                if page.stem[-2:] not in ("-d", "-m") or page.name.startswith("_fp-"):
                    continue
                html = page.read_text(encoding="utf-8")
                if page.stem.endswith("-d"):
                    html = add_dock(html)
                assert LINK in html, f"{page} has no themes.css link"
                t = src / ("_fp-" + page.name)
                t.write_text(html.replace(LINK, LINK + '\n<link rel="stylesheet" href="../../kit/fp.css">', 1), encoding="utf-8")
                jpg = out / (page.stem + ".jpg")
                render(b, t, jpg, page.stem[-1], out4k=web / "4k" / f"fp-{page.stem}.webp")
                jpg.with_suffix(".png").unlink(missing_ok=True); t.unlink()
                Image.open(jpg).save(web / f"fp-{page.stem}.webp", "WEBP", quality=84, method=6)
        b.close()

if __name__ == "__main__":
    main(sys.argv[1:] or sys.exit(__doc__))
