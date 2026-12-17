"""Sections lab: three versions of a few home page sections in a Linear-style look, where each feature
is shown as a blown-up crop of the sample app.

  python scripts/sitegen/sectionlab.py           writes sections-lab.html (noindex, not linked)
  python scripts/sitegen/sectionlab.py --shots   also re-renders the crops into assets/img/lab/

The crops come from the same HTML screens as the hero (renders-src/.../home-services and assets/app),
rendered at 3x so they stay sharp when shown larger than life. All words come from content-r.json.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from sitegen import applab, build as b  # noqa: E402

BEATS = "renders-src/industry-crm/screens/home-services/beats/"
OUT = ROOT / "assets/img/lab"
# name: (source page, viewport w, viewport h, crop x, y, w, h in CSS px). The viewport is always the real
# screen (desktop app 1000x562, website 1280x720, phone 390x844) and every crop sits inside it: the fade eats
# the bottom of the real screen, the screen is never made taller to give the fade room.
CROPS = {
    "call": ("assets/app/inbox-d.html", 1000, 562, 222, 10, 716, 450),
    "board": ("assets/app/schedule-d.html", 1000, 562, 210, 6, 734, 530),
    "estimate": (BEATS + "fp-estimate-hub-m.html", 390, 844, 0, 0, 390, 470),
    "paid": (BEATS + "fp-get-paid-m.html", 390, 844, 0, 50, 390, 652),
    "review": (BEATS + "fp-review-request-m.html", 390, 844, 0, 395, 390, 375),
    "today": ("assets/app/today-d.html", 1000, 562, 0, 0, 1000, 562),
    "invoices": ("assets/app/invoices-d.html", 1000, 562, 222, 160, 716, 402),
    "phone": ("assets/app/phone-m.html", 390, 844, 0, 50, 390, 794),
    "ledger": (BEATS + "fp-ledgerpro-bank-d.html", 1000, 562, 0, 0, 1000, 562),
    # tighter cuts for the small "how it fits together" cards: the conversation, and the matched deposit
    "call-fit": ("assets/app/inbox-d.html", 1000, 562, 534, 58, 404, 504),
    "ledger-fit": (BEATS + "fp-ledgerpro-bank-d.html", 1000, 562, 686, 136, 298, 426),
    "site": ("websites/everline-home-services/index.html", 390, 844, 0, 0, 390, 760),
    "site-d": ("websites/everline-home-services/index.html", 1280, 720, 0, 0, 1280, 720),
    "site-p": ("websites/everline-home-services/index.html", 390, 844, 0, 0, 390, 844),  # the whole screen, for Phone C
    # the same two screens for the "Book online" step, with the booking buttons ringed (MARK)
    "book-d": ("websites/everline-home-services/index.html", 1280, 720, 0, 0, 1280, 720),
    "book-p": ("websites/everline-home-services/index.html", 390, 844, 0, 0, 390, 844),
}

# extra CSS put on the page before a crop is taken: rings the site's Book online buttons. The screens show at
# about a third of their size, so the ring is drawn thick (white ring, gold glow).
def ring(w):
    return (f'main a.btn--primary[href="contact.html"],.header__cta a.btn--primary{{outline:{w}px solid #fff;outline-offset:{w}px;'
            f'box-shadow:0 0 0 {w * 2.2:g}px rgb(228 201 138 / .55),0 0 {w * 8}px {w * 2}px rgb(228 201 138 / .6)!important}}')


MARK = {"book-d": ring(7), "book-p": ring(5)}


# where the bottom fade starts (version C). Default 70%; the LedgerPro card sits on a white page, so only the
# strip of page under the card fades, not the card.
SOLID = {"ledger-fit": 88, "book-d": 88}  # book-d: the ringed hero button sits low, keep it out of the fade


def shots():
    from playwright.sync_api import sync_playwright
    from PIL import Image
    import io
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for name, (src, w, h, x, y, cw, ch) in CROPS.items():
            p = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=3).new_page()
            p.goto((ROOT / src).as_uri())
            p.wait_for_timeout(700)
            p.add_style_tag(content="html,body{overflow:visible!important}" + MARK.get(name, ""))
            png = p.screenshot(clip={"x": x, "y": y, "width": cw, "height": ch}, full_page=True)
            Image.open(io.BytesIO(png)).convert("RGB").save(OUT / f"{name}.webp", quality=86, method=6)
            p.context.close()
        br.close()


def box(name):
    """Class for the box a crop sits in."""
    return f'sl-pic-{name}'


def img(name, cls="", alt=""):
    _, _, _, _, _, cw, ch = CROPS[name]
    return (f'<img class="sl-img {cls}" style="--cw:{cw};--ch:{ch}{f';--solid:{SOLID[name]}%' if name in SOLID else ''}" src="{b.ver(f"assets/img/lab/{name}.webp")}" width="{cw}" height="{ch}" '
            f'alt="{b.e(alt)}" loading="lazy" decoding="async">')


ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def head(eyebrow, h, body):
    """Linear's two-tone heading: the claim in white, the explanation in grey right after it."""
    return f'<div class="sl-head">{b.eyebrow(eyebrow)}<h2 class="h2 sl-h2">{b.e(h if h[-1] in ".!?" else h + ".")} <span>{b.e(body)}</span></h2></div>'


def data():
    s = b.C["home"]["sections"]
    crm = s["crm"]
    cards = {c["title"]: c for c in crm["cards"]}
    # the job told in order (the same order the home page uses), each with its picture
    story = [("call", "The call gets answered", "AI receptionist answered"),
             ("board", "Nobody calls around for the schedule", "Scheduled"),
             ("estimate", "The estimate is in their texts", "Approve"),
             ("paid", "Paid before you leave", "Take the card"),
             ("review", "The review request goes out while the job is fresh", "Delivered")]
    crm_items = [dict(img=i, title=t, body=cards[t]["body"], href="crm.html", tag=tag) for i, t, tag in story]
    pics = {"crm": "today", "website": "site", "phone": "phone", "ledgerpro": "ledger"}
    prods = [dict(img=pics[p["key"]], title=p["name"], body=p["body"], href=p["href"], addon=p["addon"], price=p["price"], period=p["period"],
                  fine=b.ADDON[p["key"]]["overage"] if p["key"] == "phone" else "") for p in b.C["products"]]
    fit_pics = ["site", "call-fit", "invoices", "ledger-fit"]
    fit = [dict(img=fit_pics[i], title=x["title"], body=x["body"], tag=x["pill"]) for i, x in enumerate(s["fit"]["steps"])]
    fit[0]["tag"] = "Book online"  # Taylor's call: the website picture shows the Book online button, not a sent request
    fit[0]["pair"] = True  # Taylor's call: desktop and phone side by side, the booking buttons ringed
    return s, crm_items, prods, fit


def cap(x, link=True):
    a = (f'<a class="sl-go" href="{x["href"]}" aria-label="{b.e(x["title"])}">{ARROW}</a>' if link and x.get("href") else "")
    return f'<div class="sl-cap"><p><b>{b.e(x["title"])}.</b> {b.e(x["body"])}</p>{a}</div>'


# ---------- Version A: bento panels (closest to Linear) ----------
def version_a(s, crm, prods, fit):
    cells = "".join(f'<li class="sl-cell sl-c{i}"><div class="sl-pic {box(x["img"])}">{img(x["img"])}</div>{cap(x)}</li>'
                    for i, x in enumerate(crm))
    pc = "".join(f'<li class="sl-cell"><div class="sl-pic {box(x["img"])}">{img(x["img"])}</div>{cap(x)}</li>' for x in prods)
    steps = "".join(f'<li class="sl-step"><p class="sl-n">0{i + 1}</p><div class="sl-pic {box(x["img"])}">{img(x["img"])}'
                    f'<span class="sl-tag">{b.e(x["tag"])}</span></div>{cap(x, False)}</li>' for i, x in enumerate(fit))
    return f'''<section class="sl-sec">{head(s["crm"]["eyebrow"], s["crm"]["h"], s["crm"]["body"])}
<ul class="sl-bento sl-bento-5">{cells}</ul></section>
<section class="sl-sec">{head(s["products"]["eyebrow"], s["products"]["h"], s["products"]["body"])}
<ul class="sl-bento sl-bento-4">{pc}</ul></section>
<section class="sl-sec">{head(s["fit"]["eyebrow"], s["fit"]["h"], s["fit"]["body"])}
<ol class="sl-flow">{steps}</ol><p class="sl-fine">{b.e(s["fit"]["fine"])}</p></section>'''


# ---------- Version B: one big zoomed stage, the list picks what it shows ----------
def tabs(key, items, numbered=False):
    btns = "".join(f'<li><button type="button" class="sl-tab{" on" if i == 0 else ""}" aria-pressed="{str(i == 0).lower()}" data-i="{i}">'
                   f'{f"<span class=sl-tn>0{i + 1}</span>" if numbered else ""}<b>{b.e(x["title"])}</b><span class="sl-tb"><span>{b.e(x["body"])}</span></span></button></li>'
                   for i, x in enumerate(items))
    pics = "".join(f'<div class="sl-frame {box(x["img"])}{" on" if i == 0 else ""}">{img(x["img"])}'
                   + (f'<span class="sl-tag">{b.e(x["tag"])}</span>' if x.get("tag") else "") + '</div>'
                   for i, x in enumerate(items))
    return f'<div class="sl-stage" data-tabs="{key}"><ul class="sl-tabs">{btns}</ul><div class="sl-view" aria-live="polite">{pics}</div></div>'


def version_b(s, crm, prods, fit):
    return f'''<section class="sl-sec">{head(s["crm"]["eyebrow"], s["crm"]["h"], s["crm"]["body"])}{tabs("crm", crm, True)}</section>
<section class="sl-sec">{head(s["products"]["eyebrow"], s["products"]["h"], s["products"]["body"])}{tabs("prod", prods)}</section>
<section class="sl-sec">{head(s["fit"]["eyebrow"], s["fit"]["h"], s["fit"]["body"])}{tabs("fit", fit, True)}
<p class="sl-fine">{b.e(s["fit"]["fine"])}</p></section>'''


# ---------- Version C: editorial rows, the picture bleeds off the page edge ----------
# The home page uses c_cards and c_time (Taylor picked C on 2026-12-16; the CRM section keeps its own layout there).
def pic(x):
    """The picture for a card. The website shows the desktop site with the phone site beside it, like the hero."""
    if x["img"] == "site" and x.get("duo"):
        return f'<div class="sl-pic sl-duo">{img("site-d", "sl-duo-d")}<div class="sl-duo-p">{img("site-p", "sl-duo-m")}</div></div>'
    if x.get("pair"):  # the Book online step: desktop and phone side by side, booking buttons ringed
        return f'<div class="sl-pic sl-duo sl-pair">{img("book-d", "sl-duo-d")}<div class="sl-duo-p">{img("book-p", "sl-duo-m")}</div></div>'
    return f'<div class="sl-pic {box(x["img"])}">{img(x["img"])}</div>'


def idattr(sid):
    return f' id="{sid}"' if sid else ""


def c_rows(s, crm):
    rows = "".join(f'''<li class="sl-row{" sl-flip" if i % 2 else ""} reveal"><div class="sl-copy"><p class="sl-n">0{i + 1}</p>
<h3 class="sl-h3">{b.e(x["title"])}</h3><p>{b.e(x["body"])}</p><a class="sl-more" href="{x["href"]}">{b.e(s["crm"]["link_label"])} {ARROW}</a></div>
<div class="sl-bleed {box(x["img"])}">{img(x["img"])}<span class="sl-tag">{b.e(x["tag"])}</span></div></li>''' for i, x in enumerate(crm))
    return f'<section class="sl-sec">{head(s["crm"]["eyebrow"], s["crm"]["h"], s["crm"]["body"])}<ol class="sl-rows">{rows}</ol></section>'


def c_cards(s, prods, sid=""):
    pc = "".join(f'''<li class="sl-card reveal">{pic(dict(x, duo=True))}
<p class="sl-pk">{b.e(s["products"]["add_label"]) if x["addon"] else "&nbsp;"}</p><h3 class="sl-h3"><a href="{x["href"]}">{b.e(x["title"])}</a> <span class="sl-pp"><b>{b.e(x["price"])}</b> {b.e(x["period"])}</span></h3>
<p>{b.e(x["body"])}</p>{f'<p class="sl-pf">{b.e(x["fine"])}</p>' if x["fine"] else ""}</li>''' for x in prods)
    return f'<section class="sl-sec"{idattr(sid)}>{head(s["products"]["eyebrow"], s["products"]["h"], s["products"]["body"])}<ul class="sl-cards">{pc}</ul></section>'


def c_time(s, fit, sid=""):
    tl = "".join(f'''<li class="sl-tl reveal"><span class="sl-dot" aria-hidden="true"></span><div class="sl-copy"><span class="sl-tag">{b.e(x["tag"])}</span>
<h3 class="sl-h3">{b.e(x["title"])}</h3><p>{b.e(x["body"])}</p></div>{pic(x)}</li>''' for x in fit)
    return f'''<section class="sl-sec"{idattr(sid)}>{head(s["fit"]["eyebrow"], s["fit"]["h"], s["fit"]["body"])}<ol class="sl-time">{tl}</ol>
<p class="sl-fine">{b.e(s["fit"]["fine"])}</p></section>'''


def version_c(s, crm, prods, fit):
    return c_rows(s, crm) + c_cards(s, prods) + c_time(s, fit)


VERSIONS = [("a", "Version A", "Bento panels", version_a),
            ("b", "Version B", "One big zoomed screen, the list picks what it shows", version_b),
            ("c", "Version C", "Editorial rows, pictures bleed off the page", version_c)]


def page():
    cx = b.Ctx(0)
    parts = data()
    nav = "".join(f'<a href="#v-{k}">{n}</a>' for k, n, _, _ in VERSIONS)
    vs = "".join(f'''<div class="sl-v sl-v-{k}" id="v-{k}"><p class="sl-vlabel"><b>{n}</b> {t}</p>{fn(*parts)}</div>''' for k, n, t, fn in VERSIONS)
    body = f'''<link rel="stylesheet" href="{b.ver("assets/site/sections-lab.css")}">
<nav class="sl-switch" aria-label="Versions">{nav}</nav>
<div class="sl-lab">{vs}</div>'''
    return b.shell(cx, "sections-lab.html", "Sections lab: three versions", b.C["home"]["sub"], body, "index.html",
                   robots="noindex,nofollow", scripts=("assets/site/sections-lab.js",))


def main():
    if "--shots" in sys.argv or not OUT.exists():
        shots()
    html = page()
    for bad in ("—", "–"):
        assert bad not in html
    (ROOT / "sections-lab.html").write_text(html, encoding="utf-8", newline="\n")
    print("sections-lab.html:", len(CROPS), "crops")


if __name__ == "__main__":
    main()
