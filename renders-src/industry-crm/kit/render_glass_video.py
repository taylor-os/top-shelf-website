"""The three short clips of a sample CRM, in its glass design, over the files the site plays.

  python render_glass_video.py inbox-home | inbox | getpaid

Same pages, timing and sizes as before (screens/home-services/beats with live.js); only the look comes from glass.css. Needs Chrome and ffmpeg.
"""
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

import render_glass as G

FPS, PARTS, A, BEATS = 30, 3, "assets/v2/a/", G.SCREENS / "home-services/beats"
HOME = """.composer{display:none!important}.th-h small,.th-h b{white-space:nowrap}.th-h{gap:9px!important;padding-left:12px!important;padding-right:12px!important}.th-h .btn{padding:0 10px!important}
.ai-card .chip{padding:2px 8px!important}.ai-card .bd{padding:7px 12px 8px!important;gap:7px!important;font-size:15px!important}.ai-card .chips,.ai-card .bd .flex{gap:6px!important}"""
# page, layout width, (width, height, strip, strip text), css, start second, video files, poster files, poster is the last frame
CLIPS = {
    "inbox-home": ("fp-inbox-open-d", 960, (3840, 2160, 56, 31), HOME, 0, [A + "h9_inbox-d.mp4"], [A + "p_h9_inbox-d.webp"], True),
    "inbox": ("fp-inbox-open-d", 1000, G.LAP, "", 0, [A + "fp-inbox-open-d-4k.mp4"], [A + "p_fp-inbox-open-d-4k.webp"], True),
    "getpaid": ("fp-get-paid-live-m", 390, G.PH, "", 1.6, [A + "fp-get-paid-from450-m-4k.mp4", "assets/v2/ledgerpro/getpaid-1p6-4k.mp4"], [A + "p_fp-get-paid-from450-m-4k.webp", "assets/v2/ledgerpro/getpaid-start.webp"], False),
}


def frames(k, url, w, shape, start, d):
    W, H, s, _ = shape
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        g = b.new_page(viewport={"width": w, "height": round((H - s) * w / W)}, device_scale_factor=W / w)
        g.goto(url, wait_until="networkidle")
        g.evaluate("document.fonts.ready.then(()=>0)")
        n = int((g.evaluate("window.LIVE.dur") - start) * FPS + 1e-6) + 1
        for i in range(k, n, PARTS):
            g.evaluate(f"window.LIVE.frameAt({start + i / FPS})")
            g.screenshot(path=str(d / f"{i:04d}.jpg"), type="jpeg", quality=98)
            if i in (0, n - 1):
                g.screenshot(path=str(d / ("first.png" if i == 0 else "last.png")))
        b.close()
    return n


def main(name):
    stem, w, shape, css, start, videos, posters, last = CLIPS[name]
    W, H, s, fs = shape
    t = G.page(G.job(videos[0], BEATS / f"{stem}.html", w, shape, css, sub=[("</body>", '<script src="live.js"></script></body>')]))
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        try:
            with ThreadPoolExecutor(PARTS) as ex:
                n = list(ex.map(lambda k: frames(k, t.as_uri(), w, shape, start, d), range(PARTS)))[0]
        finally:
            t.unlink()
        still = G.strip(Image.open(d / ("last.png" if last else "first.png")).convert("RGB"), W, H, s, fs)
        still.crop((0, H - s, W, H)).save(d / "strip.png")
        for o in posters:
            p = G.ROOT / o
            size = Image.open(p).size
            (still if size == still.size else still.resize(size, Image.LANCZOS)).save(p, "WEBP", quality=92, method=4)
            for c in (p.parent / "w").glob(f"{p.stem}-*.webp"):
                if re.fullmatch(re.escape(p.stem) + r"-\d{3,4}", c.stem):
                    still.resize(Image.open(c).size, Image.LANCZOS).save(c, "WEBP", quality=86, method=5)
        out = G.ROOT / videos[0]
        new = d / "clip.mp4"
        mix = f"[0]scale={W}:{H - s}:flags=lanczos,format=gbrp,pad={W}:{H}:0:0:color=0x111814[a];[1]format=gbrp[b];[a][b]overlay=0:{H - s}:format=gbrp,scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(d / "%04d.jpg"), "-i", str(d / "strip.png"), "-filter_complex", mix, "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "iec61966-2-1", "-movflags", "+faststart", str(new)], check=True)
        for o in videos:
            (G.ROOT / o).write_bytes(new.read_bytes())
    print(name, n, "frames", out.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    for x in sys.argv[1:]:
        main(x)
