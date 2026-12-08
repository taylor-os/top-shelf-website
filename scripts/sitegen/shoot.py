"""Full-page screenshots of every top-level page plus two industry pages, both themes, desktop and phone, into .shots/.
Serves the repo root on port 8765. Run: python scripts/sitegen/shoot.py"""
import functools
import http.server
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # so `python scripts/sitegen/shoot.py` works
from sitegen import build, check  # noqa: E402

PORT = 8765
OUT = build.ROOT / ".shots"
SIZES = {"d": (1440, 900), "m": (390, 844)}
PAGES = [p for p in check.page_paths() if "/" not in p] + ["industries/home-services-crm.html", "industries/home-services-website.html"]
REVEAL = "[data-reveal],.reveal,.rv{opacity:1!important;transform:none!important}*{animation-duration:0s!important;transition:none!important}"


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def main():
    OUT.mkdir(exist_ok=True)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(Quiet, directory=str(build.ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            for page in PAGES:
                for theme in ("light", "dark"):
                    for tag, (w, h) in SIZES.items():
                        pg = b.new_page(viewport={"width": w, "height": h})
                        pg.emulate_media(reduced_motion="reduce")
                        # the spend quiz opens itself on scroll; mark it dismissed so it does not cover the shot (its tab stays)
                        pg.add_init_script("try { localStorage.setItem('ts_sq_dismissed', String(Date.now())); } catch (e) {}")
                        pg.goto(f"http://127.0.0.1:{PORT}/{page}#theme={theme}", wait_until="load")
                        pg.add_style_tag(content=REVEAL)
                        # lazy images stay blank in a full-page shot unless forced to load
                        pg.evaluate("async () => { const im = [...document.images]; im.forEach(i => { i.loading = 'eager'; });"
                                    " await Promise.all(im.map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))); }")
                        # scroll the whole page once so scroll-triggered images and reveals fire, then back to the top
                        pg.evaluate("async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) {"
                                    " window.scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } window.scrollTo(0, 0); }")
                        pg.wait_for_timeout(700)
                        name = page.replace("/", "_").removesuffix(".html")
                        pg.screenshot(path=str(OUT / f"{name}-{theme}-{tag}.png"), full_page=True)
                        pg.close()
                print("ok", page)
            b.close()
    finally:
        srv.shutdown()
        srv.server_close()


if __name__ == "__main__":
    main()
