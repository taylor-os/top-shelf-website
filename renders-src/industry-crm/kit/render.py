"""Render a kit page to the site's screenshot format.

  python render.py <page.html> <out.jpg> d|m      one page (d = desktop 1600x900 @2x, 16:9, m = phone 390x844 @3x)
  python render.py --all <folder>                 every *-d.html / *-m.html in <folder>, written beside it as .jpg
  add --no-strip to skip the sample strip (used for side-by-side checks against the real captures)

The raw PNG is kept beside the JPEG (<out>.png). A dark strip reading
"Sample screens · sample data, not a real business" is appended below the page:
the viewport is shortened by the strip height, so nothing on the page is covered.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

FINAL = {"d": (1600, 900), "m": (585, 1266)}
STRIP = {"d": 24, "m": 30}  # final-image pixels (phone: 20 CSS px at 1.5 final px per CSS px)
CSS_STRIP = {"d": 24, "m": 20}
DEVICES = {
    "d": dict(viewport={"width": 1600, "height": 900}, device_scale_factor=2),
    "m": dict(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True),
}
STRIP_TEXT = "Sample screens \u00b7 sample data, not a real business"
FONTS = ["C:/Windows/Fonts/segoeui.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]


def font(size):
    for f in FONTS:
        if Path(f).exists():
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


# 4K copies (served to large and high-density screens through srcset): desktop 3840x2160, phone 3840 tall.
FINAL_4K = {"d": (3840, 2160), "m": (1774, 3840)}


def render(browser, page_path: Path, out: Path, device: str, strip: bool = True, out4k: Path = None) -> None:
    opts = dict(DEVICES[device])
    if out4k:  # capture at least 4K, so the 4K copy is a real render, not an upscale
        opts["device_scale_factor"] = max(opts["device_scale_factor"], FINAL_4K[device][1] / opts["viewport"]["height"],
                                          FINAL_4K[device][0] / opts["viewport"]["width"])
    if strip:
        vp = opts["viewport"]
        opts["viewport"] = {"width": vp["width"], "height": vp["height"] - CSS_STRIP[device]}
    ctx = browser.new_context(**opts)
    page = ctx.new_page()
    page.goto(page_path.resolve().as_uri(), wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(250)
    raw = out.with_suffix(".png")
    page.screenshot(path=str(raw))
    ctx.close()

    src = Image.open(raw).convert("RGB")
    sizes = [(FINAL[device], out)] + ([(FINAL_4K[device], out4k)] if out4k else [])
    for (w, h), dest in sizes:
        k = w / FINAL[device][0]
        s = round(STRIP[device] * k) if strip else 0
        final = Image.new("RGB", (w, h), (17, 24, 20))
        final.paste(src.resize((w, h - s), Image.LANCZOS), (0, 0))
        if strip:
            d = ImageDraw.Draw(final)
            f = font(round((13 if device == "d" else 14) * k))
            tw = d.textlength(STRIP_TEXT, font=f)
            d.text(((w - tw) / 2, h - s / 2), STRIP_TEXT, font=f, fill=(214, 226, 219), anchor="lm")
        if dest == out:
            final.save(out, "JPEG", quality=85, optimize=True)
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            final.save(dest, "WEBP", quality=82, method=6)
        print(dest, final.size)


def main(argv):
    strip = "--no-strip" not in argv
    argv = [a for a in argv if a != "--no-strip"]
    if argv and argv[0] == "--all":
        folder = Path(argv[1])
        jobs = [(p, p.with_suffix(".jpg"), p.stem[-1]) for p in sorted(folder.glob("*.html")) if p.stem[-2:] in ("-d", "-m")]
    elif len(argv) == 3 and argv[2] in FINAL:
        jobs = [(Path(argv[0]), Path(argv[1]), argv[2])]
    else:
        sys.exit(__doc__)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for src, out, dev in jobs:
            render(b, src, out, dev, strip)
        b.close()


if __name__ == "__main__":
    main(sys.argv[1:])
