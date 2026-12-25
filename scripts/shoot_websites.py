"""Homepage screenshots of the sample websites for the industry cards, pop-up and concepts.
Usage: python scripts/shoot_websites.py [dir ...]   (opens the static pages as file:// URLs; no server needed)
Writes assets/img/websites/<dir>-home-d.webp (1600x900 view, saved 1200x675, 16:9) and -home-m.webp (390x844 view, 585 wide),
plus 4K copies in assets/img/websites/4k/ (3840 wide desktop, 3840 tall phone)."""
import sys, os
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img", "websites")
dirs = sys.argv[1:] or sorted(d for d in os.listdir(os.path.join(ROOT, "websites")) if os.path.isfile(os.path.join(ROOT, "websites", d, "index.html")))
REVEAL = "[data-reveal],.reveal,.rv{opacity:1!important;transform:none!important}*{animation-duration:0s!important;transition:none!important}"
# the pictures show the design, not a made-up star rating, a stand-in phone number, a scroll hint or Everline's emergency chip
CLEAN = ".hero__rating,.hero__scroll,.hero__meta>span:last-child,.hero__badge:has(.stars),.hero__chips .chip:has([href='#i-phone']){display:none!important}"
CALL = "(()=>{const w=document.createTreeWalker(document.body,4);while(w.nextNode())w.currentNode.data=w.currentNode.data.replace(/(Call )?123-456-7890/,'Call us')})()"
with sync_playwright() as p:
    b = p.chromium.launch()
    for d in dirs:
        for tag, vp, scale, width, w4 in (("d", (1600, 900), 1, 1200, 3840), ("m", (390, 844), 2, 585, 1774)):
            scale = max(scale, w4 / vp[0])  # capture at 4K so the 4K copy is a real render
            pg = b.new_page(viewport={"width": vp[0], "height": vp[1]}, device_scale_factor=scale)
            pg.emulate_media(reduced_motion="reduce")
            pg.goto(Path(ROOT, "websites", d, "index.html").as_uri(), wait_until="load")
            pg.add_style_tag(content=REVEAL + CLEAN); pg.evaluate(CALL); pg.wait_for_timeout(1200)
            raw = os.path.join(OUT, f"_{d}-{tag}.png"); pg.screenshot(path=raw); pg.close()
            full = Image.open(raw).convert("RGB"); os.makedirs(os.path.join(OUT, "4k"), exist_ok=True)
            for wd, dest in ((width, os.path.join(OUT, f"{d}-home-{tag}.webp")), (w4, os.path.join(OUT, "4k", f"{d}-home-{tag}.webp"))):
                full.resize((wd, round(full.height * wd / full.width)), Image.LANCZOS).save(dest, quality=80 if wd == width else 82, method=6)
            os.remove(raw)
        print("ok", d)
    b.close()
