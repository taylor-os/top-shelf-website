"""Record the live screen videos (home steps 01 Inbox, 02 Schedule, 03 Estimate, 04 Get paid, 05 Review request; LedgerPro reconcile).

  python render_live.py            records every page in LIVE
  python render_live.py <stem>     just that one

Each page's markup is the last frame; live.js redraws it for any time t. We step t at FPS, screenshot each
frame at 2x, add the same "sample data" strip as the stills (kit/render.py) and encode an MP4 (H.264, plays
everywhere) with ffmpeg into assets/video/crm/home-services/. The still of the same page (render_beats.py)
is the video's poster, so the last frame and the poster match. Needs ffmpeg on PATH.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
IC = HERE.parents[2]
ROOT = IC.parents[1]
sys.path.insert(0, str(IC / "kit"))
import render as R  # noqa: E402
from render_beats import THEMES, EXTRA  # noqa: E402

LIVE = ["fp-inbox-open-d", "fp-schedule-d", "fp-estimate-hub-live-m", "fp-get-paid-live-m", "fp-review-request-m", "fp-ledgerpro-bank-live-d"]
FPS, SCALE = 30, 2
OUT = ROOT / "assets" / "video" / "crm" / "home-services"


def strip_png(path, w, s, dev):
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (w, s), (17, 24, 20))
    d = ImageDraw.Draw(im)
    f = R.font(round((13 if dev == "d" else 14) * w / R.FINAL[dev][0]))
    d.text(((w - d.textlength(R.STRIP_TEXT, font=f)) / 2, s / 2), R.STRIP_TEXT, font=f, fill=(214, 226, 219), anchor="lm")
    im.save(path)


def record(browser, stem):
    page_src = HERE / f"{stem}.html"
    html = page_src.read_text(encoding="utf-8")
    tmp = HERE / f"_live-{stem}.html"
    tmp.write_text(html.replace(THEMES, EXTRA, 1).replace("</body>", '<script src="live.js"></script>\n</body>', 1), encoding="utf-8")
    dev = stem[-1]
    if dev == "d":  # the desktop beats' 1000x547 layout (render_beats.py), shown at 1600x900 like the stills
        vw, vh, mobile = 1000, 547, False
        w, h, s = 1600, 876, 24
    else:
        vw, vh, mobile = R.DEVICES["m"]["viewport"]["width"], R.DEVICES["m"]["viewport"]["height"] - R.CSS_STRIP["m"], True
        w, h, s = vw * SCALE, vh * SCALE, R.CSS_STRIP["m"] * SCALE
    try:
        ctx = browser.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=SCALE, is_mobile=mobile, has_touch=mobile)
        page = ctx.new_page()
        page.goto(tmp.as_uri(), wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        dur = page.evaluate("window.LIVE.dur")
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            n = round(dur * FPS)
            for k in range(n + 1):
                page.evaluate(f"window.LIVE.frameAt({k / FPS})")
                page.screenshot(path=str(d / f"{k:04d}.png"))
            ctx.close()
            strip_png(d / "strip.png", w, s, dev)
            OUT.mkdir(parents=True, exist_ok=True)
            vf = f"[0]scale={w}:{h}:flags=lanczos,pad={w}:{h + s}:0:0:color=0x111814[a];[a][1]overlay=0:{h}"
            base = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(d / "%04d.png"), "-i", str(d / "strip.png"),
                    "-filter_complex", vf, "-an"]
            subprocess.run(base + ["-c:v", "libx264", "-preset", "slow", "-crf", "24", "-pix_fmt", "yuv420p",
                                   "-movflags", "+faststart", str(OUT / f"{stem}.mp4")], check=True)
    finally:
        tmp.unlink(missing_ok=True)
    f = OUT / f"{stem}.mp4"
    print(f, f"{f.stat().st_size // 1024} KB", f"{dur}s")


def main():
    from playwright.sync_api import sync_playwright
    only = sys.argv[1:]
    with sync_playwright() as p:
        b = p.chromium.launch()
        for stem in LIVE:
            if not only or stem in only:
                record(b, stem)
        b.close()


if __name__ == "__main__":
    main()
