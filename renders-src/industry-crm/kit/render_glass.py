"""Every picture of a sample CRM the site shows, in the CRM's glass design (assets/v2/app/glass.css).

  python render_glass.py try [<word> ...]     quick small copies into $GLASS_OUT to look at
  python render_glass.py final [<word> ...]   the real files, in place, with every smaller copy beside them in w/
  <word> keeps the jobs whose file name contains it. Needs Chrome.

Layouts, words and numbers stay the ones in ../screens and assets/v2/app; only the look comes from glass.css.
Not here: customers' own pages (they carry the business's look, not the CRM's) and LedgerPro, which is another app.
Videos: render_glass_video.py.
"""
import io
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

KIT = Path(__file__).resolve().parent
sys.path.insert(0, str(KIT))
import render as R  # noqa: E402

SCREENS = KIT.parent / "screens"
ROOT = KIT.parents[2]
IND = "assets/img/crm/industries/"
APP = ROOT / "assets/v2/app"
THEMES = re.compile(r'<link rel="stylesheet" href="([./]*)kit/themes\.css">')

# an order, fleet or stock number never shows on the site
NO_NUMBERS = r"""()=>{const w=document.createTreeWalker(document.body,4),L=[];while(w.nextNode())L.push(w.currentNode);
for(const n of L){const o=n.data,v=o.replace(/(\s*·\s*)?(Stock )?#\d{2}-\d{4}/g,'').replace(/\b(RO|WO) ?\d{4}\s*·\s*/g,'').replace(/\s*·\s*((RO|WO) ?\d{4}|FL-\d+)/g,'').replace(/\b(RO|WO) ?\d{4}\b|\bFL-\d+/g,'');
if(v!==o){n.data=v;if(!n.parentElement.textContent.trim())n.parentElement.style.display='none'}}}"""

WIDE = ".dock{display:none!important}.app{--sidebar:222px}.app.collapsed{--sidebar:var(--rail)}.app.has-dock{grid-template-columns:var(--sidebar) minmax(0,1fr)!important}"
CHAIRS = """.app.collapsed{grid-template-columns:var(--rail) 1fr!important}.panel,.dock,.scroll-chip,.ctrl .sp,.ctrl .chip{display:none!important}
.page{padding:8px 18px 0!important}.cal{--slot:26px!important;grid-template-columns:48px repeat(6,minmax(0,1fr))!important}
.band{padding:10px 18px!important}.ev{font-size:12px!important;padding:3px 5px!important}.ev b{font-size:12.5px!important;white-space:nowrap}.ev .stl{font-size:11.5px!important}.cal .ch{padding:0 6px!important}
.cal .ch b{font-size:13px!important}.cal .ch small{font-size:11.5px!important}.ev .proc{font-size:11px!important}.st-legend .chip{font-size:12.5px!important}"""
CHAIRS_4 = CHAIRS + """.cal{--slot:32px!important;grid-template-columns:62px repeat(4,minmax(0,1fr))!important;grid-template-rows:50px repeat(var(--slots),var(--slot))!important}
.cal>[style*="grid-column:6"],.cal>[style*="grid-column:7"]{display:none!important}
.band h1{font-size:26px!important;line-height:32px!important}.sublinks{font-size:15px!important}.band .btn{font-size:15px!important}
.ctrl .btn.sm{font-size:15px!important}.ctrl .day{font-size:17px!important}.datef{font-size:15px!important}
.st-legend .chip{font-size:14px!important}.cal .ch{gap:9px!important;padding:0 10px!important}.cal .ch b{font-size:15px!important;line-height:19px!important}.cal .ch small{font-size:14px!important;line-height:18px!important}
.ev{font-size:14px!important;line-height:18px!important;padding:3px 8px!important}.ev b{font-size:15px!important;line-height:19px!important}.ev .stl{font-size:14px!important}.ev .proc,.dep{font-size:14px!important}.dep{line-height:18px;padding:0 8px!important}
.cal .hr{font-size:14px!important}.now-l{font-size:14px!important;left:-57px!important;top:-10px!important}.cal .now{z-index:1!important}.ev.over{margin-left:47%!important}.ev.over>span:not(.stl){display:none}.pdot{width:10px!important;height:10px!important}"""
REALTOR = """.dock,.pill-tog,.band .toprow .btn:not(.primary),.live{display:none!important}.app,.app.has-dock{grid-template-columns:208px 1fr!important}
.band{padding:12px 20px 8px!important}.band h1{white-space:nowrap}.search{width:236px!important}.page{padding:8px 20px 0!important}
.tile{padding:8px 11px!important;gap:9px!important}.tile .l{font-size:13.5px!important}.tile .s{display:none}
.grid{grid-template-columns:minmax(0,1fr) 262px!important;gap:16px!important}.dl .t{font-size:14.5px!important;flex-basis:60%!important}.dl .when{font-size:15px!important}
.dl .acts .btn:nth-child(3){display:none}.dl .s{flex-basis:56%!important}
.calls .row{padding:9px 12px!important;align-items:flex-start!important}.calls .av,.calls .bt .btn:nth-child(3),.calls .chk{display:none!important}.calls .why{font-size:13.2px!important;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.calls .name{font-size:15px!important}.sec-h .sp{display:none}.cal-it{font-size:13px!important}.rc .chip,.rc .card-h .count-pill{display:none}.rc .card-h{white-space:nowrap}.rc .card:first-child .card-h .r,.rc:first-child .card-h .r{display:none!important}"""
REALTOR_BIG = REALTOR + """.calls .bt .btn,.dl .acts .btn{font-size:14px!important;padding:0 11px!important}.rc a,.rc .card-h *{font-size:14px!important}.calls .name{white-space:nowrap}.calls .chip{font-size:13px!important;padding:2px 9px!important}
.cal-it>:first-child{white-space:nowrap;flex:0 0 66px!important;width:66px!important}.grid{grid-template-columns:minmax(0,1fr) 256px!important;gap:12px!important}
.band .sub,.band p{font-size:15px!important}.calls .why{font-size:14px!important;line-height:18px!important}.cal-it,.cal-it *{font-size:14px!important;line-height:19px!important}
.tile .l{font-size:14.5px!important}.chip,.count-pill{font-size:13.5px!important}.nav .sec{font-size:13.5px!important}.side small{font-size:14px!important}.nav a,.side-foot a,.side .brand{font-size:15px!important}.rc p,.rc .s{font-size:14px!important;line-height:19px!important}"""
REALTOR_JS = "document.querySelectorAll('.dl')[1].remove();const s=[...document.querySelectorAll('.nav .sec')].find(e=>/talk/i.test(e.textContent));while(s&&s.nextElementSibling)s.nextElementSibling.remove();s&&s.remove()"
REALTOR_SUB = [("<b>2 contract deadlines in the next 48 hours</b>", "<b>1 contract deadline</b>"), ('<span class="count-pill red">2</span>', '<span class="count-pill red">1</span>')]
PHONE_360 = "html,body,.phone,.phone .tabs{width:360px!important;max-width:360px!important;min-width:0!important}"
SALON_PHONE = PHONE_360 + """.m-bar .clock{font-size:14px!important}.who-bar{padding:0 12px 10px!important;gap:8px!important}.picker,.nextc .hd b,.procband{white-space:nowrap}.nextc .btn{padding:0 13px!important}.nextc{padding:10px 10px 10px 12px!important;gap:6px!important}.nextc .hd{gap:6px!important}
.picker{font-size:13.5px!important;padding:5px 8px!important;gap:5px!important}.who-bar .sum{font-size:13px!important;letter-spacing:-.02em;white-space:nowrap}
.lastv,.lab,.formula,.note{display:none!important}.svc{font-size:14px!important}.procband{font-size:13px!important}.ph3{grid-template-columns:1fr 1fr!important}.ph3 .add{display:none!important}.ph3>div{height:64px!important}.ph3 span{font-size:12.5px!important;padding:1px 8px!important}
.acts .btn,.nextc .btn{font-size:14.5px!important}.nextc .xs{font-size:13px!important}.warn,.chip{font-size:13.2px!important}.cr{font-size:14px!important;padding:8px 12px!important}.cr .n small{font-size:13px!important}.cr .t{width:40px}
.tabs a:not(.mid){font-size:13.2px!important}.m-bar small{font-size:13px!important}"""
REALTOR_PHONE = PHONE_360 + """.band .chip{font-size:13.2px!important}.callrow{grid-template-columns:1.35fr .85fr 1.1fr!important;gap:6px!important}.callrow .btn{font-size:14px!important;padding:6px 6px!important;white-space:nowrap}.callrow .btn.primary small{font-size:13.2px!important}
.facts{font-size:14px!important}.facts .pa .r{font-size:13.2px!important}.facts .pa .k{font-size:13.2px!important}.kick,.wl .lab{font-size:13.2px!important}.past,.wl .kick span{display:none!important}
.sh .t{font-size:15px!important}.sh .tag .chip{font-size:13.2px!important}.sh .bt .btn{font-size:13.8px!important;white-space:nowrap;padding:6px 4px!important}.wl .ln{font-size:14px!important}.tg span{font-size:13px!important}.page>.mc:last-child{display:none!important}.tg.no span em{font-size:12px!important}
.tabs a:not(.mid){font-size:13.2px!important}"""

LAP, PH = (3840, 2160, 58, 31), (1774, 3840, 91, 42)  # picture width, height, sample strip, strip text
BIG_PH = (2340, 5065, 121, 58)


def job(out, src, w, shape, css="", js="0", sub=(), small=None, live=False):
    return dict(out=out if isinstance(out, list) else [out], src=src, w=w, shape=shape, css=css, js=js, sub=sub, small=small, live=live)


def jobs():
    wide = {
        "auto-repair/1-owner-home-d": "", "car-lots/1-home-d": "", "auto-detailing/1-owner-home-d": "", "salon-spa/1-owner-today-d": "", "medical-dental/3-front-desk-d": "", "retail/2-hold-shelf-d": ".nav a:last-child{display:none!important}",
        "auto-repair/2-shop-board-d": ".kcard .top b,.kcard{overflow-wrap:normal}",
        "restaurants/2-floor-plan-d": ".rail{display:none!important}.page{grid-template-columns:minmax(0,1fr)!important}.band h1{white-space:nowrap}.band{padding:12px 20px!important}.counts>*:last-child{display:none!important}.fp{zoom:1.262}",
        "fitness/2-classes-week-d": ".split{grid-template-columns:minmax(0,1fr)!important}.card.pan,.wk .dh em{display:none!important}.band.slim{display:none!important}.wk-sw{white-space:nowrap}.page{padding-top:16px!important}",
        "legal/2-matters-d": ".split{grid-template-columns:minmax(0,1fr) 400px!important}.kanban>.col:nth-child(4),.filters .div,.filters .div~*{display:none!important}.kanban{grid-template-columns:repeat(3,minmax(0,1fr))!important}.band h1~p,.band p{white-space:nowrap}.left{min-width:0;overflow:hidden}.band .right .btn:not(.primary){display:none!important}",
        "vet/1-today-d": ".bt th:nth-child(4),.bt td:nth-child(4){display:none!important}.low .card-h .chip:last-of-type{display:none}.low>*:last-child .card-h .r,.low>*:last-child .card-h .chip:nth-of-type(n+3){display:none!important}",
    }
    J = []
    for k, css in wide.items():
        s, n = k.split("/")
        J.append(job(f"{IND}{s}/4k/fx-{n}.webp", SCREENS / s / f"{n}.html", 1180, LAP, WIDE + css, "document.querySelector('.cub.sel .till').textContent='Till 12/13'" if s == "retail" else "0"))
    J.append(job(f"{IND}salon-spa/4k/fx-2-day-by-chair-d.webp", SCREENS / "salon-spa/2-day-by-chair-d.html", 960, LAP, CHAIRS))
    J.append(job(f"{IND}real-estate/4k/fx-1-today-d.webp", SCREENS / "real-estate/1-today-d.html", 960, LAP, REALTOR, REALTOR_JS, REALTOR_SUB))
    J.append(job("assets/v2/a/h9_salon-chairs-d.webp", SCREENS / "salon-spa/2-day-by-chair-d.html", 960, LAP, CHAIRS_4))
    J.append(job("assets/v2/a/h9_re-today-d.webp", SCREENS / "real-estate/1-today-d.html", 960, LAP, REALTOR_BIG, REALTOR_JS, REALTOR_SUB))
    J.append(job("assets/v2/a/h9_salon-calendar-m.webp", SCREENS / "salon-spa/4-stylist-calendar-m.html", 360, BIG_PH, SALON_PHONE))
    J.append(job("assets/v2/a/h9_re-buyer-m.webp", SCREENS / "real-estate/4-buyer-m.html", 360, BIG_PH, REALTOR_PHONE, sub=[(" · MLS # 20455188", "")]))
    for s, n in [("auto-repair", "4-tech-my-jobs-m"), ("car-lots", "4-my-day-m")]:
        J.append(job(f"{IND}{s}/4k/fx-{n}.webp", SCREENS / s / f"{n}.html", 390, PH, ".page{zoom:.95}"))
    for s, n in [("fitness", "4-coach-roster-m"), ("legal", "4-back-from-court-m"), ("medical-dental", "4-my-chair-m"), ("real-estate", "4-buyer-m"), ("restaurants", "4-my-tables-m"), ("retail", "3-customer-card-m"), ("salon-spa", "4-stylist-calendar-m"), ("vet", "4-drop-offs-m")]:
        sub = [(" · MLS # 20455188", "")] if s == "real-estate" else []
        css = {"retail": ".page{zoom:.935}.actbar{bottom:86px!important;border:0!important;background:none!important}", "legal": ".page{zoom:.945}", "fitness": ".page{zoom:.94}", "salon-spa": ".page{zoom:.95}"}.get(s, "")
        o = [f"{IND}{s}/4k/fp-{n}.webp"] + (["assets/v2/a/r5_re-buyer-m.webp"] if s == "real-estate" else [])
        J.append(job(o, SCREENS / s / f"{n}.html", 390, PH, css, sub=sub, small=f"{IND}{s}/fp-{n}.webp"))
    hs, beats = IND + "home-services/", SCREENS / "home-services/beats"
    for n in ("fp-schedule-d", "fp-team-access-d"):
        J.append(job(f"{hs}4k/{n}.webp", beats / f"{n}.html", 1000, LAP, small=f"{hs}{n}.webp"))
    J.append(job("assets/img/pricing/schedule-board-d.webp", beats / "fp-schedule-d.html", 1000, LAP, js="window.LIVE.frameAt(0)", sub=[("</body>", '<script src="live.js"></script></body>')]))  # the board before the 8:00 job lands
    for n in ("fp-get-paid-m", "fp-get-paid-live-m", "fp-texts-m"):
        o = [f"{hs}4k/{n}.webp"] + (["assets/v2/a/p_fp-get-paid-live-m-4k.webp"] if "live" in n else [])
        J.append(job(o, beats / f"{n}.html", 390, PH, small=f"{hs}{n}.webp"))
    app_ph = (2340, 5154, 110, 54)
    J += [job(["assets/v2/a/s4_today-d.webp", hs + "4k/today-d.webp"], APP / "today-d.html", 960, LAP), job("assets/v2/a/s4_today-m.webp", APP / "today-m.html", 390, app_ph), job("assets/v2/a/s4_phone-m.webp", APP / "phone-m.html", 390, app_ph),
          job("assets/v2/crm/img/today-d-4k.webp", APP / "today-d.html", 960, (3840, 2160, 0, 0), small="assets/v2/crm/img/today-d.webp"),
          job("assets/v2/a/s4_today-d-live.webp", APP / "today-d.html", 960, (3840, 2160, 0, 0), live=True), job("assets/v2/a/s4_today-m-live.webp", APP / "today-m.html", 390, (2340, 5154, 0, 0), live=True)]
    return J


def page(j):
    """A temporary copy beside the source with fp.css and glass.css linked, so its own relative paths still work."""
    h = j["src"].read_text(encoding="utf-8")
    for a, b in j["sub"]:
        assert a in h, (j["src"].name, a)
        h = h.replace(a, b)
    if APP not in j["src"].parents:
        m = THEMES.search(h)
        up = m[1]
        beat = "beats" in j["src"].parts
        h = h.replace(m[0], f'{m[0]}\n<link rel="stylesheet" href="{up}kit/fp.css">' + ('\n<link rel="stylesheet" href="everline-dark.css">' if beat else ""), 1)
        site = os.path.relpath(APP, j["src"].parent).replace("\\", "/")
        h = h.replace("</head>", f'<link rel="stylesheet" href="{site}/glass.css">\n</head>', 1).replace("</body>", f'<script src="{site}/glass-bar.js"></script>\n</body>', 1)
    h = h.replace("</head>", f"<style>{j['css']}</style>\n</head>", 1)
    t = j["src"].with_name(f"_glass-{os.getpid()}-{Path(j['out'][0]).stem}-{j['src'].name}")
    t.write_text(h, encoding="utf-8")
    return t


def strip(im, w, h, s, fs):
    if not s:
        return im.resize((w, h), Image.LANCZOS) if im.size != (w, h) else im
    f = Image.new("RGB", (w, h), (17, 24, 20))
    f.paste(im.resize((w, h - s), Image.LANCZOS) if im.size != (w, h - s) else im, (0, 0))
    ImageDraw.Draw(f).text((w / 2, h - s / 2), R.STRIP_TEXT, font=R.font(fs), fill=(214, 226, 219), anchor="mm")
    return f


def shoot(browser, j, final):
    w, (W, H, s, fs) = j["w"], j["shape"]
    d = W / w if final else (1 if w > 500 else 1.5)
    t = page(j)
    try:
        c = browser.new_context(viewport={"width": w, "height": round((H - s) * w / W)}, device_scale_factor=d, reduced_motion="reduce" if j["live"] else "no-preference")
        g = c.new_page()
        bad = []
        g.on("requestfailed", lambda q: bad.append(q.url))
        g.on("pageerror", lambda e: bad.append(str(e)))
        g.goto(t.as_uri(), wait_until="networkidle")
        g.evaluate(NO_NUMBERS)
        g.evaluate(j["js"])
        g.add_style_tag(content="*{animation:none!important;transition:none!important}" + ("" if j["live"] else ".ts-tip{display:none!important}"))
        if APP in j["src"].parents:
            g.wait_for_timeout(1500)
            if not j["live"]:
                g.evaluate("document.querySelectorAll('.ts-hint').forEach(a=>a.classList.remove('ts-hint'))")
        g.evaluate("document.fonts.ready.then(()=>0)")
        g.wait_for_timeout(300)
        words = g.evaluate("document.body.innerText")
        im = Image.open(io.BytesIO(g.screenshot())).convert("RGB")
        c.close()
    finally:
        t.unlink()
    assert not re.search(r"\b(RO|WO) ?\d{4}|#\d\d-\d{4}|FL-\d{2}", words), f"{j['out'][0]} shows an order number"
    return im, bad


def save(j, im):
    W, H, s, fs = j["shape"]
    im = strip(im, W, H, s, fs)
    for o in j["out"]:
        p = ROOT / o
        im.save(p, "WEBP", quality=90, method=4)
        for c in sorted((p.parent / "w").glob(f"{p.stem}-*.webp")):  # the sized copies pages load through srcset
            if re.fullmatch(re.escape(p.stem) + r"-\d{3,4}", c.stem):
                cw = int(c.stem.rsplit("-", 1)[1])
                im.resize((cw, Image.open(c).height), Image.LANCZOS).save(c, "WEBP", quality=86, method=5)
    if j["small"]:
        p = ROOT / j["small"]
        im.resize(Image.open(p).size, Image.LANCZOS).save(p, "WEBP", quality=84, method=6)


def run(part, final):
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        for j in part:
            im, bad = shoot(b, j, final)
            if final:
                save(j, im)
            else:
                im.save(Path(os.environ["GLASS_OUT"]) / (j["out"][0].replace("assets/", "").replace("img/crm/industries/", "").replace("/", "_").replace(".webp", ".png")))
            print(j["out"][0], im.size, bad or "", flush=True)
        b.close()


if __name__ == "__main__":
    mode, words = sys.argv[1], sys.argv[2:]
    L = [j for j in jobs() if not words or any(x in o for x in words for o in j["out"])]
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(lambda k: run(L[k::3], mode == "final"), range(3)))
