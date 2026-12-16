"""Site generator: writes every page of the Top Shelf site at the repo root.

Reads renders-src/site-content/content-r.json, renders-src/industry-crm/pairs.json and
renders-src/industry-crm/captions.json. Deterministic: same inputs, same bytes out.
Never deletes anything.

    python scripts/sitegen/build.py
"""
import json
import os
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
try:
    from . import heroes
except ImportError:  # run as a script
    import heroes
ROOT = HERE.parents[1]
SITE = "https://www.topshelfsolutions.io"
LOGIN = "https://crm.topshelfsolutions.io/login"
GA_ID = "G-4QCCJ3HP11"

C = json.loads((ROOT / "renders-src/site-content/content-r.json").read_text(encoding="utf-8"))
PAIRS = json.loads((ROOT / "renders-src/industry-crm/pairs.json").read_text(encoding="utf-8"))
CAPS = json.loads((ROOT / "renders-src/industry-crm/captions.json").read_text(encoding="utf-8"))
B = C["brand"]
ADDON = {a["key"]: a for a in C["pricing"]["addons"]}
for _a in ADDON.values():  # the price is stored once, as a number; the label is derived (a bare "$50" string would trip the LedgerPro-only rule)
    _a["label"] = f"${_a['price']}"

SITE_PRICE = C["pricing"]["website"]["price"]
B_CRM = f'${C["pricing"]["plan"]["tiers"][0]["price"]}' if isinstance(C["pricing"]["plan"]["tiers"][0]["price"], int) else C["pricing"]["plan"]["tiers"][0]["price"]


def _product_price(key):
    pr = C["pricing"]
    if key == "crm":
        t = pr["plan"]["tiers"][0]
        return t["price"], f'{t["period"]}, {t["users"]}'
    src = pr["website"] if key == "website" else ADDON[key]
    return src.get("label", src.get("price")), src["period"]


for _p in C["products"]:  # products carry no price of their own: pricing.* is the only source
    _p["price"], _p["period"] = _product_price(_p["key"])

# Shared captions that claim things the facts file doesn't cover (tips). Fixed here, not in captions.json.
CAP_FIX = {
    ("salon-spa", "3-checkout-d.webp"): "The ticket by person, deposit taken off, book the next visit.",
}
for (_slug, _file), _cap in CAP_FIX.items():
    next(s for s in CAPS[_slug]["screens"] if s["file"] == _file)["caption"] = _cap

# Home services uses real Top Shelf CRM (FieldPro) captures from a local sandbox with sample
# customers (2026-12-01, Taylor: "use field pro for a lot of these renders"; later "make the business look busy").
CAPS["home-services"]["screens"] = [
    {"file": "fp-today-d.webp", "device": "desktop", "role": "Owner · Today",
     "caption": "The owner's day at a glance: every job on the board, what's been collected, and who still needs a reply."},
    {"file": "fp-inbox-open-d.webp", "device": "desktop", "role": "Owner · Inbox",
     "caption": "The whole day's calls and texts in one list, with one customer's thread open: the 2:14 AM call, the confirmation text and her reply."},
    {"file": "fp-schedule-d.webp", "device": "desktop", "role": "Office · Day schedule",
     "caption": "One row per tech. Drag a visit to change the time or hand it to someone else."},
    {"file": "fp-get-paid-m.webp", "device": "phone", "role": "Technician · Record payment",
     "caption": "Paid at the door: the tech records the card payment, and the customer can add a tip."},
    {"file": "fp-estimates-m.webp", "device": "phone", "role": "Owner · Estimates",
     "caption": "Estimates waiting on an answer, with a call or text one tap away."},
    {"file": "fp-estimate-hub-m.webp", "device": "phone", "role": "Homeowner · Estimate",
     "caption": "The company's own estimate page, with options to choose from and a signature to approve."},
    {"file": "fp-texts-m.webp", "device": "phone", "role": "Owner · Customer texts",
     "caption": "The invoice, the payment confirmation and the review request, all by text, and the customer's reply."},
    {"file": "fp-reviews-d.webp", "device": "desktop", "role": "Owner · Reviews",
     "caption": "Finished jobs and whether each review request went out, with your Google review link saved once."},
    {"file": "fp-receipt-m.webp", "device": "phone", "role": "Homeowner · Receipt",
     "caption": "The receipt the customer sees, with the company's name and number on it."},
]
# Every other industry uses its kit screens restyled to the FieldPro look (kit/fp.css, rendered by
# kit/render_fp.py as fp-<name>.webp).
for _slug, _v in CAPS.items():
    if _slug == "home-services":
        continue
    for _s in _v.get("screens", []):
        if (ROOT / "assets/img/crm/industries" / _slug / ("fp-" + _s["file"])).exists():
            _s["file"] = "fp-" + _s["file"]
CAPS["home-services"]["built_around"] = "Built around the day schedule, getting paid at the door, and estimates the homeowner picks from."
CAPS["salon-spa"]["built_around"] = "Built around each person's chair, color processing time, the ticket and rebooking."

def ver(src):
    """Asset URL with a short content hash, so a changed CSS/JS file is never served stale from a browser cache."""
    import hashlib
    f = ROOT / src
    return f"{src}?v={hashlib.sha1(f.read_bytes()).hexdigest()[:8]}" if f.is_file() else src


GSAP = "https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"
ST = "https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"
LENIS = "https://cdn.jsdelivr.net/npm/lenis@1.1.20/dist/lenis.min.js"
FONTS = "https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=DM+Serif+Display:ital@0;1&display=swap"

e = escape  # every content string goes through this


def site_base(p):
    return os.path.basename(p["website_dir"])


def screens(slug):
    return CAPS.get(slug, {}).get("screens", [])


def first_desktop(slug):
    return next((s for s in screens(slug) if s["device"] == "desktop"), None)


class Ctx:
    """Relative path helpers for a page at a given folder depth below the site root."""

    def __init__(self, depth):
        self.pre = "../" * depth            # to the site root

    def crm_img(self, slug, file):
        return self.pre + ver(f"assets/img/crm/industries/{slug}/{file}")

    def web_img(self, p, kind="d"):
        return self.pre + ver(f"assets/img/websites/{site_base(p)}-home-{kind}.webp")

    def live(self, p):
        return f"{self.pre}{p['website_dir']}/index.html"


# ---------- small building blocks ----------

def split_words(text):
    words = e(text).split(" ")
    return " ".join(f'<span class="wl"><span class="w">{w}</span></span>' for w in words)


def k4(src):
    """The 4K copy of a render (same folder, /4k/), or None. 4K: 3840 wide desktop, 3840 tall phone."""
    path = src.split("?")[0].lstrip("./")
    d, f = os.path.split(path)
    return f"{d}/4k/{f}" if (ROOT / d / "4k" / f).is_file() else None


def img(src, alt, w, h, lazy=True, sizes=None):
    """A render. Large and high-density screens get its 4K copy through srcset."""
    big, srcset = k4(src), ""
    if big:
        pre = src[:len(src) - len(src.lstrip("./"))]
        sizes = sizes or ("(min-width:960px) 50vw, 92vw" if w > h else "(min-width:960px) 300px, 46vw")
        srcset = f' srcset="{src} {w}w, {pre}{ver(big)} {3840 if w > h else 1774}w" sizes="{sizes}"'
    return (f'<img src="{src}"{srcset} alt="{e(alt)}" width="{w}" height="{h}"'
            f'{" loading=\"lazy\"" if lazy else ""} decoding="async"'
            ' onerror="this.closest(\'.dev\').classList.add(\'is-missing\')">')


# Laptop C / Phone C, the owner's approved frames. The label is a chip under the device, never on the screen.
def laptop(kind, src, alt, w, h, label, lazy, cls, sizes=None, extra=""):
    lab = f'<figcaption class="chip">{e(label)}</figcaption>' if label else ""
    return (f'<figure class="dev dev-lap {kind} {cls}" data-missing="{e(alt)}">'
            f'<div class="lap-screen">{img(src, alt, w, h, lazy, sizes)}{extra}</div><div class="lap-base" aria-hidden="true"></div>{lab}</figure>')


def desk(src, alt, label="", lazy=True, cls="", sizes=None, w=1600, h=900, extra=""):
    return laptop("dev-desk", src, alt, w, h, label, lazy, cls, sizes, extra)


def phone(src, alt, label="", lazy=True, cls="", sizes=None, extra=""):
    lab = f'<figcaption class="chip">{e(label)}</figcaption>' if label else ""
    return (f'<figure class="dev dev-phone {cls}" data-missing="{e(alt)}">'
            f'<div class="phone-body">{img(src, alt, 585, 1266, lazy, sizes)}{extra}</div>{lab}</figure>')


# Some screens play a short muted recording (beats/render_live.py) over a still of its last frame.
# The still is all a visitor sees without JS, with reduced motion, or before it plays.
BEAT_VIDEO = {"fp-inbox-open-d.webp": "fp-inbox-open-d", "fp-schedule-d.webp": "fp-schedule-d",
              "fp-estimate-hub-m.webp": "fp-estimate-hub-live-m",
              "fp-get-paid-m.webp": "fp-get-paid-live-m", "fp-review-request-m.webp": "fp-review-request-m"}
# Gloria's own phone getting the review request (not in the CRM screen gallery)
REVIEW_TEXT = {"file": "fp-review-request-m.webp", "device": "phone", "role": "Homeowner · Review request text"}


VID_FROM = {"fp-inbox-open-d": 2.6}  # skip the empty panel before the call opens, so it never starts looking unfinished


def live_vid(cx, stem):
    return (f'<video class="beat-vid" muted playsinline preload="none" aria-hidden="true" tabindex="-1"{f' data-from="{VID_FROM[stem]}"' if stem in VID_FROM else ""}>'
            f'<source src="{cx.pre}{ver(f"assets/video/crm/home-services/{stem}.mp4")}" type="video/mp4"></video>')


def live_shot(cx, stem, device, role, cls="", lazy=True):
    """A home-services screen with its recording over the still (same name, .webp)."""
    biz = next(p["business"] for p in PAIRS if p["slug"] == "home-services")
    f = desk if device == "desktop" else phone
    return f(cx.crm_img("home-services", stem + ".webp"), f"Sample screen: {biz}, {role}", "Sample screens · " + role,
             lazy, cls, extra=live_vid(cx, stem))


def browser(src, alt, label="", lazy=True, cls="", sizes=None):
    return laptop("dev-browser", src, alt, 1200, 675, label, lazy, cls, sizes)


def shot(cx, slug, s, lazy=True, cls=""):
    biz = next(p["business"] for p in PAIRS if p["slug"] == slug)
    alt = f"Sample screen: {biz}, {s['role']}"
    f = desk if s["device"] == "desktop" else phone
    return f(cx.crm_img(slug, s["file"]), alt, "Sample screens · " + s["role"], lazy, cls)


def by(d, key):
    """Words that follow the trade picked in a scene (heroes.js swaps the text)."""
    return f' data-by="{e(json.dumps(d[key]))}"' if d.get(key) else ""


def by_trade(cx, home, **files):
    """The picture right below an animated hero follows the trade picked in it (heroes.js shows one; a trade with no file keeps the first)."""
    return f'<div data-for="home-services">{home}</div>' + "".join(
        f'<div data-for="{s}" hidden>{shot(cx, s, next(x for x in screens(s) if x["file"] == f))}</div>' for s, f in ((k.replace("_", "-"), v) for k, v in files.items()))


def hero_stage(cx, slug, d, m):
    """The product shot right under the hero, desk + phone, Linear style. Empty if a screen is missing."""
    if not (d and m):
        return ""
    return (f'<div class="hero-stage" aria-label="Sample screens">{shot(cx, slug, d, False, "hero-desk")}'
            f'{shot(cx, slug, m, False, "hero-phone")}</div>')


def ctas(cx, note=True, site=False, crm_href=None):
    """site=True is for website buyers: the website button leads, Try the CRM comes second. Same form.
    crm_href swaps the Try the CRM link, so the phone page can tick the phone box too."""
    crm, website = cx.pre + (crm_href or B["cta_primary_href"]), cx.pre + B["cta_website_href"]
    if site:
        main, main_href, ghost, ghost_href, msg = B["cta_website"], website, B["cta_primary"], crm, B["cta_website_note"]
    else:
        main, main_href, ghost, ghost_href, msg = B["cta_primary"], crm, B["cta_secondary"], B["phone_href"], B["cta_primary_note"]
    n = f'<p class="cta-note">{e(msg)}</p>' if note else ""
    return (f'<div class="ctas"><a class="btn btn-main" href="{main_href}">{e(main)}</a>'
            f'<a class="btn btn-ghost" href="{ghost_href}">{e(ghost)}</a></div>{n}')


def eyebrow(t):
    return f'<p class="eyebrow">{e(t)}</p>'


def call_scene(sc, biz):
    """Home hero: a 9pm call on the phone line becomes a job on the CRM schedule. The markup is the
    final frame, so it reads fine without JS or with reduced motion; motion.js plays it from the dial."""
    who = {"ai": sc["ai"], "caller": sc["caller"]}
    lines = "".join(f'<li class="sc-b sc-{x["who"]}"><span class="vh">{e(who[x["who"]])}: </span>{e(x["text"])}</li>'
                    for x in sc["lines"])
    c, j, t = sc["crm"], sc["crm"]["job"], sc["crm"]["toast"]
    span = len(c["hours"]) - 1  # hours on the board; jobs sit at their real start and length
    pos = lambda x: f'style="--s:{x["s"] / span:.4f};--d:{x["d"] / span:.4f}"'
    card = lambda x, cls="": (f'<p class="sc-job{cls}" {pos(x)}><b>{e(x["time"])}</b>'
                              f'<span class="sc-jn">{e(x["name"])}</span><span>{e(x["need"])}</span></p>')
    nav = "".join(f'<li{" class=is-on" if n == c["title"] else ""}><i style="--ic:url(../icons/{ic}.svg)"></i>{e(n)}</li>'
                  for n, ic in c["nav"])
    hours = "".join(f'<span style="--s:{i / span:.4f}">{e(h)}</span>' for i, h in enumerate(c["hours"]))
    rows = ""
    for tech in c["techs"]:
        mine = tech["name"] == j["tech"]
        slot = (f'<p class="sc-slot" {pos(j)}>{e(c["open"])}</p>' + card(j, " sc-new") +
                f'<span class="sc-tag" {pos(j)}>{e(j["tag"])}</span>') if mine else ""
        rows += (f'<div class="sc-row"><p class="sc-tech">{e(tech["name"])}<span>{e(tech["role"])}</span></p>'
                 f'<div class="sc-lane">{"".join(card(x) for x in tech["jobs"])}{slot}</div></div>')
    kyle = next(x for x in c["techs"] if x["name"] == j["tech"])["jobs"]
    items = sorted(kyle + [dict(j, new=True)], key=lambda x: x["s"])
    lst = "".join(f'<li class="{"sc-li sc-li-new" if x.get("new") else "sc-li"}"><b>{e(x["time"])}</b>'
                  f'<span class="sc-jn">{e(x["name"])}</span><span>{e(x["need"])}</span>'
                  + (f'<em>{e(j["tag"])}</em>' if x.get("new") else "") + "</li>" for x in items)
    views = "".join(f'<span{" class=is-on" if i == 0 else ""}>{e(v)}</span>' for i, v in enumerate(c["views"]))
    initial = biz[0]
    return f'''<div class="hero-stage scene-call" role="group" aria-label="{e(sc["label"])}, {e(biz)}">
  <div class="sc-grid">
    <figure class="dev dev-phone sc-phone"><div class="phone-body"><div class="sc-ph" data-fit="236">
      <div class="sc-status" aria-hidden="true"><span class="sc-clock">{e(sc["time"].split()[0])}</span>
        <span class="sc-icons"><span class="sc-sig"><i></i><i></i><i></i><i></i></span><span class="sc-bat"></span></span></div>
      <div class="sc-call"><span class="sc-avatar" aria-hidden="true">{e(initial)}</span><p class="sc-biz">{e(biz)}</p>
        <p class="sc-state"><span class="sc-in">{e(sc["incoming"])}</span><span class="sc-on"><i aria-hidden="true"></i>{e(sc["answered"])} · <span class="sc-timer">{e(sc["duration"])}</span></span></p></div>
      <p class="sc-tx">{e(sc["transcript"])}</p>
      <ol class="sc-chat">{lines}<li class="sc-typing" aria-hidden="true"><i></i><i></i><i></i></li></ol>
      <p class="sc-end">{e(sc["ended"])}</p>
      <div class="sc-keys" aria-hidden="true"><span></span><span></span><span></span><span class="sc-hang"></span></div>
    </div></div><figcaption class="chip sc-cap">{e(sc["label"])}</figcaption></figure>
    <figure class="dev dev-lap dev-desk sc-lap"><div class="lap-screen"><div class="sc-app" aria-hidden="true" data-fit="1000">
      <div class="sc-bar"><span class="sc-dots"><i></i><i></i><i></i></span><span>{e(c["window"])}</span></div>
      <div class="sc-body">
        <div class="sc-side"><p class="sc-co"><span>{e(initial)}</span>{e(biz)}</p><ul class="sc-nav">{nav}</ul></div>
        <div class="sc-main">
          <div class="sc-top"><p class="sc-search"><i></i>{e(c["search"])}</p><span class="sc-bell"></span></div>
          <div class="sc-head"><p class="sc-h">{e(c["title"])} <span>{e(c["day"])}</span></p><p class="sc-views">{views}</p></div>
          <div class="sc-board"><div class="sc-hours"><span class="sc-tech"></span><div class="sc-lane">{hours}</div></div>{rows}</div>
        </div>
      </div>
      <div class="sc-mini"><p class="sc-mini-h">{e(c["list_h"])}</p><ol class="sc-list">{lst}</ol></div>
      <div class="sc-toast"><p class="sc-toast-h">{e(t["h"])} <span>{e(t["time"])}</span></p><p>{e(t["body"])}</p></div>
    </div></div><div class="lap-base" aria-hidden="true"></div></figure>
  </div>
</div>'''


def flow(items, h, sid, eb, body, fine):
    """How it fits together: four connected nodes; a light runs the line and each node lights as it passes."""
    li = "".join(f'''<li class="fnode"><div class="fn-card"><span class="fn-n">{e(i["step"])}</span>
<p class="fn-pill"><i aria-hidden="true"></i>{e(i["pill"])}</p></div><h3>{e(i["title"])}</h3><p>{e(i["body"])}</p></li>''' for i in items)
    return (f'<section class="sec fit" id="{sid}"><div class="wrap">{eyebrow(eb)}<h2 class="h2 reveal">{e(h)}</h2>'
            f'<p class="lede reveal">{e(body)}</p><div class="flow"><div class="flow-track" aria-hidden="true">'
            f'<span class="flow-fill"></span><span class="flow-dot"></span></div><ol class="flow-nodes">{li}</ol></div>'
            f'<p class="fine reveal">{e(fine)}</p></div></section>')


def faq(items, h="Straight answers", sub="", sid="faq"):
    more = lambda q: f'<p><a class="more" href="{q["more"]["href"]}">{e(q["more"]["text"])} →</a></p>' if q.get("more") else ""
    rows = "".join(f'<details class="qa reveal"><summary>{e(q["q"])}</summary><p>{e(q["a"])}</p>{more(q)}</details>' for q in items)
    s = f'<p class="lede">{e(sub)}</p>' if sub else ""
    return f'<section class="sec faq" id="{sid}"><div class="wrap narrow"><h2 class="h2 reveal">{e(h)}</h2>{s}<div class="qas">{rows}</div></div></section>'


def steps(items, h, sid="", eb="", body="", fine="", cls=""):
    li = "".join(f'<li class="step reveal"><span class="step-n">{e(i["step"])}</span><h3>{e(i["title"])}</h3><p>{e(i["body"])}</p></li>' for i in items)
    lede = f'<p class="lede reveal">{e(body)}</p>' if body else ""
    note = f'<p class="fine reveal">{e(fine)}</p>' if fine else ""
    return (f'<section class="sec{cls}"{f" id={chr(34)}{sid}{chr(34)}" if sid else ""}><div class="wrap">{eyebrow(eb) if eb else ""}'
            f'<h2 class="h2 reveal">{e(h)}</h2>{lede}<ol class="steps">{li}</ol>{note}</div></section>')


def pricing(cx, h=None, body=None, focus="plan"):
    pr = C["pricing"]
    plan, line, web = pr["plan"], ADDON["phone"], pr["website"]
    h = h or C["home"]["sections"]["pricing"]["h"]
    body = body or C["home"]["sections"]["pricing"]["body"]
    tiers = "".join(f'<li class="tier"><span class="tier-p">{e(t["price"])}</span><span class="tier-per">{e(t["period"])}</span><span class="tier-u">{e(t["users"])}</span></li>' for t in plan["tiers"])
    terms = "".join(f"<li>{e(t)}</li>" for t in pr["terms"])
    mega_price, mega_label = (web["price"], f'{web["name"]}, {web["period"]}') if focus == "website" else (plan["tiers"][0]["price"], f'{plan["name"]}, {plan["tiers"][0]["period"]}, {plan["tiers"][0]["users"]}')
    return f'''<section class="sec price" id="pricing" aria-labelledby="price-h">
<div class="price-glow" aria-hidden="true"></div>
<div class="wrap">
  <h2 class="h2 center reveal" id="price-h">{e(h)}</h2>
  <p class="lede center reveal">{e(body)}</p>
  <p class="mega" aria-hidden="true"><span class="mega-n">{e(mega_price)}</span></p>
  <p class="mega-label center">{e(mega_label)}</p>
  <div class="price-grid">
    <div class="pcard pcard-plan reveal">
      <h3>{e(plan["name"])}</h3><p>{e(plan["summary"])}</p>
      <ul class="tiers">{tiers}</ul>
    </div>
    <div class="pcard reveal"><h3>{e(line["name"])}</h3><p class="pcard-p"><b>{e(line["label"])}</b> {e(line["period"])}</p><p>{e(line["body"])}</p><p>{e(line["overage"])}</p></div>
    <div class="pcard reveal"><h3>{e(web["name"])}</h3><p class="pcard-p"><b>{e(web["price"])}</b> {e(web["period"])}</p><p>{e(web["body"])}</p></div>
  </div>
  <ul class="terms reveal">{terms}</ul>
  <p class="example center reveal">{e(C["home"]["sections"]["pricing"]["example"])}</p>
  <p class="example addons center reveal">{e(C["home"]["sections"]["pricing"]["addons"])}</p>
  <div class="center reveal">{ctas(cx, note=False, site=focus == "website")}</div>
</div></section>'''


def pricing_summary(cx):
    """The four prices in four boxes (CRM, Phone, LedgerPro, Website), the terms and a link to the pricing page."""
    pr, sec = C["pricing"], C["home"]["sections"]
    plan, web, phone_, ledger = pr["plan"], pr["website"], ADDON["phone"], ADDON["ledgerpro"]
    add = e(C["home"]["sections"]["products"]["add_label"])
    tiers = "".join(f'<li class="tier"><span class="tier-p">{e(t["price"])}</span><span class="tier-per">{e(t["period"])}</span><span class="tier-u">{e(t["users"])}</span></li>' for t in plan["tiers"])

    def box(h, price, body, extra="", tag=""):
        p = f' <span class="pbox-p"><b>{e(price[0])}</b> {e(price[1])}</span>' if price else ""
        return f'<li class="pcard pbox reveal">{tag}<h3>{e(h)}{p}</h3><p>{e(body)}</p>{extra}</li>'

    boxes = (
        box(plan["name"], None, plan["summary"], f'<ul class="tiers">{tiers}</ul>').replace('pcard pbox', 'pcard pbox pcard-plan', 1)
        + box(phone_["name"], (phone_["label"], phone_["period"]), phone_["body"], f'<p class="pbox-fine">{e(phone_["overage"])}</p>', f'<p class="pbox-add">{add}</p>')
        + box(ledger["name"], (ledger["label"], ledger["period"]), ledger["body"], tag=f'<p class="pbox-add">{add}</p>')
        + box(web["name"], (web["price"], web["period"]), web["body"])
    )
    terms = "".join(f"<li>{e(t)}</li>" for t in pr["terms"])
    return f'''<section class="sec price" id="pricing" aria-labelledby="price-h">
<div class="price-glow" aria-hidden="true"></div>
<div class="wrap">
  <h2 class="h2 center reveal" id="price-h">{e(sec["pricing"]["h"])}</h2>
  <p class="lede center reveal">{e(sec["pricing"]["body"])}</p>
  <ul class="price-grid price-4">{boxes}</ul>
  <ul class="terms reveal">{terms}</ul>
  <p class="example center reveal">{e(sec["pricing"]["example"])}</p>
  <p class="center reveal"><a class="more" href="pricing.html">{e(sec["pricing"]["link_label"])} →</a></p>
  <div class="center reveal">{ctas(cx, note=False)}</div>
</div></section>'''


def closing(cx, blk, site=False, crm_href=None):
    note = f'<p class="cta-note">{e(blk["note"])}</p>' if blk.get("note") else ""
    return f'''<section class="sec closing"><div class="wrap narrow center">
<h2 class="h2 reveal">{e(blk["h"])}</h2><p class="lede reveal">{e(blk["body"])}</p>
<div class="reveal">{ctas(cx, site=site, crm_href=crm_href)}</div>{note}</div></section>'''


def ticks(items):
    return "".join(f'<li class="reveal"><span class="tick" aria-hidden="true"></span>{e(m)}</li>' for m in items)


def stat(st):
    """A market number with its source and year always on the page."""
    return (f'<figure class="stat reveal"><p class="stat-n">{e(st["n"])}</p><figcaption><p class="stat-t">{e(st["text"])}</p>'
            f'<p class="src">Source: <a href="{e(st["href"])}" rel="noopener">{e(st["src"])}</a></p></figcaption></figure>')


PANELS = C["panels"]


def more_btn(pid, name):
    """The + on a card. It opens that card's side panel."""
    lab = e(PANELS["more_label"].replace("{name}", name))
    return (f'<button class="more-btn" type="button" data-sp="sp-{pid}" aria-haspopup="dialog" aria-controls="sp-{pid}"'
            f' aria-label="{lab}" title="{lab}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg></button>')


def side_panel(cx, pid, d, lead):
    """A side panel: the render on top, then what the card is about, then a link to the full page."""
    where, file, kind = d["img"]
    src = cx.pre + ver(f"assets/img/websites/{file}") if where.startswith("web:") else cx.crm_img(where, file)
    vid = ""
    if d.get("live"):  # the recording plays over its own still, so img must be that still
        assert (where, file) == ("home-services", d["live"] + ".webp"), d["h"]
        vid = live_vid(cx, d["live"])
    if kind == "m":
        vis = phone(src, d["cap"], d["cap"], True, "sp-dev", "(min-width:640px) 260px, 60vw", extra=vid)
    elif where.startswith("web:"):
        vis = browser(src, d["cap"], d["cap"], True, "sp-dev", "(min-width:640px) 560px, 92vw")
    else:
        vis = desk(src, d["cap"], d["cap"], True, "sp-dev", "(min-width:640px) 560px, 92vw", extra=vid)
    items = "".join(f"<li>{e(i)}</li>" for i in d["items"])
    fine = f'<p class="sp-fine">{e(d["fine"])}</p>' if d.get("fine") else ""
    href, label = d["link"]
    return (f'<dialog class="sp" id="sp-{pid}" aria-labelledby="sp-{pid}-h" data-lenis-prevent><div class="sp-in">'
            f'<button class="sp-x" type="button" data-sp-close aria-label="{e(PANELS["close_label"])}">'
            f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>'
            f'<div class="sp-vis sp-vis-{kind}">{vis}</div><h2 class="sp-h" id="sp-{pid}-h">{e(d["h"])}</h2>'
            f'<p class="sp-lead">{e(lead)}</p><ul class="sp-list">{items}</ul>{fine}'
            f'<a class="btn btn-main sp-go" href="{cx.pre}{href}">{e(label)} →</a></div></dialog>')


def team(cx, h, body, eb="", cls=""):
    tp = PANELS["team"]
    assert [p["h"] for p in tp] == [c["title"] for c in C["team"]["cards"]], "team panels out of step with the team cards"
    cards = "".join(f'<li class="role reveal">{more_btn(f"team-{i}", c["title"])}<h3>{e(c["title"])}</h3><p>{e(c["body"])}</p></li>'
                    for i, c in enumerate(C["team"]["cards"]))
    panels = "".join(side_panel(cx, f"team-{i}", tp[i], c["body"]) for i, c in enumerate(C["team"]["cards"]))
    return (f'<section class="sec team{cls}" id="team"><div class="wrap">{eyebrow(eb) if eb else ""}<h2 class="h2 reveal">{e(h)}</h2>'
            f'<p class="lede reveal">{e(body)}</p><ul class="roles">{cards}</ul>{panels}</div></section>')


def table(t, head):
    """A cited price table. Rows end with (source label, url); stacks into cards on a phone."""
    th = "".join(f'<th scope="col">{e(x)}</th>' for x in head)
    rows = []
    for r in t["rows"]:
        *cells, src, href = r
        tds = "".join(f'<td data-l="{e(head[i])}">{e(c)}</td>' for i, c in enumerate(cells))
        rows.append(f'<tr>{tds}<td data-l="{e(head[-1])}"><a href="{e(href)}" rel="noopener">{e(src)}</a></td></tr>')
    foot = (f'<tfoot><tr><th scope="row">Total, estimate</th><td data-l="Math">{e(t["math"])}</td>'
            f'<td data-l="Monthly"><b>{e(t["total"])}</b></td><td class="empty"></td></tr></tfoot>') if "total" in t else ""
    return (f'<div class="tbl reveal"><table class="cmp"><caption>{e(t["h"])}. Prices read {e(t.get("read", "November 30, 2026"))}.</caption>'
            f'<thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody>{foot}</table></div>')


# ---------- page shell ----------

NAV = [("crm.html", "CRM"), ("websites.html", "Websites"), ("phone.html", "Phone"), ("ledgerpro.html", "LedgerPro"),
       ("industries.html", "Industries"), ("pricing.html", "Pricing"), ("contact.html", "Contact")]
OG_IMAGE = f"{SITE}/assets/logo-full.png"
NO_QUIZ = {"contact.html", "thank-you.html", "booking.html", "privacy.html", "terms.html"}  # no spend quiz pop-up here
CANONICAL = {"index.html": "/", "booking.html": "/booking"}  # every other page is "/" + its path

GA = f"""<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GA_ID}');
</script>"""


SAMPLE_PAGES = {"index.html", "crm.html", "industries.html", "websites.html"}


def shell(cx, path, title, desc, body, active, *, robots="index,follow", jsonld=(), scripts=()):
    """One page. `scripts` are site-relative paths of extra scripts, loaded after the shared ones."""
    pre = cx.pre
    canon = SITE + CANONICAL.get(path, "/" + path)
    cur = lambda h: ' aria-current="page"' if h == active else ""
    nav = "".join(f'<a href="{pre}{h}"{cur(h)}>{t}</a>' for h, t in NAV)
    menu = "".join(f'<a href="{pre}{h}"{cur(h)}>{t}</a>' for h, t in NAV)
    try_crm = f'<a class="btn btn-main btn-sm" href="{pre}{B["cta_primary_href"]}">{e(B["cta_primary"])}</a>'
    switch = '<button class="theme-btn" type="button"><span class="theme-dot" aria-hidden="true"></span><span class="theme-l">Light</span></button>'
    products = [("crm.html", "CRM"), ("websites.html", "Websites"), ("phone.html", "Phone"), ("ledgerpro.html", "LedgerPro")]
    more = [("industries.html", "Industries"), ("compare.html", "Compare")]
    if (ROOT / "about.html").is_file():
        more.append(("about.html", "About"))
    more += [("faq.html", "FAQ"), ("privacy.html", "Privacy"), ("terms.html", "Terms")]
    foot_nav = "".join(f'<a href="{pre}{h}">{t}</a>' for h, t in products + more)
    ld = "".join('<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>\n"
                 for d in [breadcrumb(path, title, canon), *jsonld])
    # The sample-data note shows only where sample screens or sample sites are on the page.
    sample_note = f'<p class="wrap fine">{e(C["sample_note"])}</p>' if path in SAMPLE_PAGES or path.startswith("industries/") else ""
    quiz = ""
    if path not in NO_QUIZ:  # the spend quiz reuses pricing.js, so it loads first (once) and the quiz after it
        sq = json.dumps(C["spend_quiz"], ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        scripts = [*scripts, *(["assets/site/pricing.js"] if "assets/site/pricing.js" not in scripts else []), "assets/site/spend-quiz.js"]
        quiz = f'<script type="application/json" id="spend-quiz-copy">{sq}</script>\n'
    hs = '<div class="hero-stage hs ' in body
    if hs:
        scripts = [*scripts, "assets/site/heroes.js"]
    extra = quiz + "".join(f'<script src="{pre}{ver(src)}" defer></script>\n' for src in scripts)
    return f'''<!doctype html>
<html lang="en" class="classic">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="{robots}">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(B["name"])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{OG_IMAGE}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<script src="{pre}{ver("assets/site/theme.js")}"></script>
<link rel="stylesheet" href="{pre}{ver("assets/site/style.css")}">
<link rel="stylesheet" href="{pre}{ver("assets/site/classic.css")}">{f'{chr(10)}<link rel="stylesheet" href="{pre}{ver("assets/site/heroes.css")}">' if hs else ""}
<link rel="icon" href="{pre}assets/logo-mark.png">
{GA}
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap top-in">
    <a class="logo" href="{pre}index.html"><img src="{pre}assets/logo-mark.png" alt="" width="34" height="34"><span>Top Shelf</span></a>
    <nav class="nav" aria-label="Main">{nav}</nav>
    <a class="top-login" href="{LOGIN}">Log in</a>
    {switch}
    {try_crm}
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu"><span class="menu-bars" aria-hidden="true"><i></i><i></i><i></i></span>Menu</button>
  </div>
  <nav id="menu" class="menu-panel" aria-label="Menu" hidden>
    <div class="wrap">{menu}<a href="{LOGIN}">Log in</a>
    <div class="menu-actions">{switch}<a class="btn btn-main" href="{pre}{B["cta_primary_href"]}">{e(B["cta_primary"])}</a></div></div>
  </nav>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <div class="wrap foot-in">
    <div><a class="logo" href="{pre}index.html"><img src="{pre}assets/logo-mark.png" alt="" width="34" height="34"><span>{e(B["name"])}</span></a>
      <p>{e(B["based_in"])}</p>
      <p><a href="{B["phone_href"]}">{e(B["phone"])}</a> · <a href="mailto:{e(B["email"])}">{e(B["email"])}</a></p></div>
    <nav class="foot-nav" aria-label="Footer">{foot_nav}</nav>
  </div>
  {sample_note}
</footer>
<script src="{GSAP}" defer></script>
<script src="{ST}" defer></script>
<script src="{LENIS}" defer></script>
<script src="{pre}{ver("assets/site/motion.js")}" defer></script>
<script src="{pre}{ver("assets/site/menu.js")}" defer></script>
<script src="{pre}{ver("assets/site/concierge.js")}" defer></script>
<script src="{pre}assets/events.js?v=1" defer></script>
{extra}</body>
</html>
'''


# ---------- pages ----------

STAGE = [  # the five beats of one job, told with Everline's screens
    ("A call comes in", 0, "fp-inbox-open-d.webp"),
    ("It's booked", 3, "fp-schedule-d.webp"),
    ("The estimate goes out", 2, "fp-estimate-hub-m.webp"),
    ("Paid before the truck leaves", 1, "fp-get-paid-m.webp"),
    ("Review request sent", 4, "fp-review-request-m.webp"),
]


def home():
    cx = Ctx(0)
    h = C["home"]
    s = h["sections"]
    hs = "home-services"
    caps = {x["file"]: x for x in screens(hs)}
    caps[REVIEW_TEXT["file"]] = REVIEW_TEXT  # step 05 only
    proof = "".join(f"<li>{e(p)}</li>" for p in h["proof_points"])
    hero_vis = call_scene(h["scene"], PAIRS[0]["business"])

    beats, rail = [], []
    for i, (title, card, file) in enumerate(STAGE):
        sc = caps.get(file)
        cd = s["crm"]["cards"][card]
        stem = BEAT_VIDEO.get(file)
        fig = (live_shot(cx, stem, sc["device"], sc["role"], "beat-dev") if stem else shot(cx, hs, sc, True, "beat-dev")) if sc else ""
        beats.append(f'''<li class="beat"><div class="beat-copy"><p class="beat-n">0{i + 1}</p>
<h3 class="beat-h">{e(title)}</h3><p class="beat-sub">{e(cd["title"])}</p><p>{e(cd["body"])}</p></div>
<div class="beat-shot">{fig}</div></li>''')
        rail.append(f'<li><p class="rail-h"><span>0{i + 1}</span>{e(title)}</p>'
                    f'<div class="rail-more"><div><p class="rail-sub">{e(cd["title"])}</p><p>{e(cd["body"])}</p></div></div></li>')

    cards = []
    for p in PAIRS:
        d = first_desktop(p["slug"])
        crm = desk(cx.crm_img(p["slug"], d["file"]), f'Sample CRM: {p["business"]}', s["pairs"]["card_crm_label"], cls="pair-crm") if d \
            else f'<figure class="dev dev-desk pair-crm is-missing" data-missing="{e(p["business"])}"></figure>'
        web = phone(cx.web_img(p, "m"), f'Sample website: {p["business"]}', s["pairs"]["card_website_label"], cls="pair-web")
        cards.append(f'''<li class="pair reveal"><div class="pair-vis">{crm}{web}</div>
<p class="pair-ind">{e(p["industry_label"])}</p><h3 class="pair-biz"><a href="industries.html#{p["slug"]}">{e(p["business"])}</a></h3>
<p class="pair-tags">{e(s["pairs"]["card_website_label"])} · {e(s["pairs"]["card_crm_label"])}</p>
<p class="pair-link" aria-hidden="true">{e(s["pairs"]["card_link_label"])} →</p></li>''')
    ee = s["pairs"]["everyone_else"]
    cards.append(f'''<li class="else-card reveal">{eyebrow(ee["eyebrow"])}<h3 class="pair-biz"><a href="industries.html#your-business">{e(ee["h"])}</a></h3>
<p>{e(ee["body"])}</p><p class="pair-link" aria-hidden="true">{e(ee["link_label"])} →</p></li>''')

    pd = s["products"]
    prods = "".join(f'''<li class="prod{" prod-addon" if p["addon"] else ""} reveal">{more_btn(p["key"], p["name"])}{f'<p class="prod-tag">{e(pd["add_label"])}</p>' if p["addon"] else ""}
<h3 class="prod-h"><a href="{p["href"]}">{e(p["name"])} <span class="prod-p"><b>{e(p["price"])}</b> {e(p["period"])}</span></a></h3>
<p>{e(p["body"])}</p>{f'<p class="prod-fine">{e(ADDON[p["key"]]["overage"])}</p>' if p["key"] == "phone" else ""}
<span class="prod-link" aria-hidden="true">{e(pd["link_label"])} →</span></li>''' for p in C["products"])
    prod_panels = "".join(side_panel(cx, p["key"], PANELS["products"][p["key"]], PANELS["products"][p["key"]]["lead"]) for p in C["products"])
    fit = [dict(st, step=str(i + 1)) for i, st in enumerate(s["fit"]["steps"])]
    setup = [dict(st, step=str(i + 1)) for i, st in enumerate(s["setup"]["items"])]

    picks = [q for q in C["crm"]["faq"] if q["q"] in s["faq"]["pick"]]
    assert len(picks) == len(s["faq"]["pick"]), "a home FAQ pick has no matching answer"
    sw = "".join(f'''<li class="sw reveal"><p class="sw-n">0{i + 1}</p><h3 class="sw-h">{e(x["label"])}</h3>
<p class="sw-l">What owners run into</p><p class="sw-q">{e(x["problem"])}</p>
<p class="sw-l sw-l-a">With Top Shelf</p><p class="sw-a">{e(x["answer"].replace("{phone_price}", ADDON["phone"]["label"]).replace("{ledger_price}", ADDON["ledgerpro"]["label"]))}</p></li>''' for i, x in enumerate(s["switch"]["items"]))
    cost_rows = "".join(f'<li class="cost{" cost-ours" if r.get("ours") else ""} reveal"><h3>{e(r["name"])}</h3>'
                        f'<p class="cost-p">{e(r["price"])}</p><p>{e(r["note"])}</p></li>' for r in s["costs"]["rows"])

    body = f'''
<section class="hero hero-split hero-call">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in">
    {eyebrow(h["eyebrow"])}
    <h1 class="h1 h-split">{split_words(h["h1"])}</h1>
    <div class="hero-side"><p class="lede hero-sub">{e(h["sub"])}</p>
    {ctas(cx)}</div>
    <ul class="proof">{proof}</ul>
  </div>
  {hero_vis}
</section>

<section class="sec products" id="products">
  <div class="wrap">
    {eyebrow(pd["eyebrow"])}
    <h2 class="h2 reveal">{e(pd["h"])}</h2>
    <p class="lede reveal">{e(pd["body"])}</p>
    <ul class="prod-grid">{prods}</ul>
    {prod_panels}
  </div>
</section>

<section class="sec stage" id="crm" aria-labelledby="stage-h">
  <div class="wrap">
    {eyebrow(s["crm"]["eyebrow"])}
    <h2 class="h2" id="stage-h">{e(s["crm"]["h"])}</h2>
    <p class="lede">{e(s["crm"]["body"])}</p>
    <p class="sample-tag">Sample screens · {e(PAIRS[0]["business"])}</p>
  </div>
  <div class="stage-pin">
    <ol class="rail" aria-hidden="true">{"".join(rail)}</ol>
    <ol class="beats wrap">{"".join(beats)}</ol>
  </div>
  <div class="wrap"><a class="more" href="crm.html">{e(s["crm"]["link_label"])} →</a></div>
</section>

{flow(fit, s["fit"]["h"], "fit", s["fit"]["eyebrow"], s["fit"]["body"], s["fit"]["fine"])}

<section class="sec pairs" id="pairs">
  <div class="wrap">
    {eyebrow(s["pairs"]["eyebrow"])}
    <h2 class="h2 reveal">{e(s["pairs"]["h"])}</h2>
    <p class="lede reveal">{e(s["pairs"]["body"])}</p>
    <ul class="pair-grid">{"".join(cards)}</ul>
  </div>
</section>

<section class="sec switch" id="switch">
  <div class="wrap">
    {eyebrow(s["switch"]["eyebrow"])}
    <h2 class="h2 reveal">{e(s["switch"]["h"])}</h2>
    <p class="lede reveal">{e(s["switch"]["body"])}</p>
    <ol class="sw-grid">{sw}</ol>
    <p class="fine reveal">{e(s["switch"]["fine"])}</p>
  </div>
</section>

<section class="sec costs-sec" id="costs">
  <div class="wrap">
    {eyebrow(s["costs"]["eyebrow"])}
    <h2 class="h2 reveal">{e(s["costs"]["h"])}</h2>
    <p class="lede reveal">{e(s["costs"]["body"])}</p>
    <ul class="costs">{cost_rows}</ul>
    <p class="fine reveal">{e(s["costs"]["fine"])}</p>
    <a class="more" href="compare.html">{e(s["costs"]["link_label"])} →</a>
  </div>
</section>

{team(cx, s["team"]["h"], s["team"]["body"], s["team"]["eyebrow"])}

{steps(setup, s["setup"]["h"], "setup", s["setup"]["eyebrow"], s["setup"]["body"])}

{pricing_summary(cx)}
{faq(picks, s["faq"]["h"], s["faq"]["body"])}
{closing(cx, s["closing"])}
'''
    return shell(cx, "index.html", "Top Shelf CRM: one flat plan price, no contract, built for your team", h["sub"], body, "index.html", jsonld=home_jsonld())


HINT = {"ai-call-texts": "fp-inbox-open-d.webp", "text-thread": "fp-texts-m.webp", "tech-get-paid": "fp-get-paid-m.webp",
        "customer-pay": "fp-get-paid-m.webp", "customer-estimate": "fp-estimate-hub-m.webp",
        "estimates-awaiting": "fp-estimates-m.webp", "owner-home": "fp-today-d.webp", "dispatch-board": "fp-schedule-d.webp",
        "review-request": REVIEW_TEXT["file"]}


def crm():
    cx = Ctx(0)
    c = C["crm"]
    hs = "home-services"
    by_n = {x["file"]: x for x in screens(hs)}
    by_n[REVIEW_TEXT["file"]] = REVIEW_TEXT
    cp = PANELS["crm"]
    assert [p["h"] for p in cp] == [g["title"] for g in c["benefit_groups"]], "crm panels out of step with the benefit groups"
    groups = []
    for gi, g in enumerate(c["benefit_groups"]):
        # a hint with a recording first
        hints = [b["screen_hint"] for b in g["benefits"]]
        hint = next((h for h in hints if HINT.get(h) in BEAT_VIDEO), None) or hints[0]
        sc = by_n.get(HINT.get(hint))
        if sc and sc["file"] in BEAT_VIDEO:
            vis = live_shot(cx, BEAT_VIDEO[sc["file"]], sc["device"], sc["role"])
            vis = by_trade(cx, vis, salon_spa="fp-3-checkout-d.webp", auto_repair="fp-3-repair-order-d.webp") if not gi else vis
        elif sc:
            vis = shot(cx, hs, sc)
        elif hint in ("website", "booking-page"):
            vis = phone(cx.web_img(PAIRS[0], "m"), f'Sample website: {PAIRS[0]["business"]}', "Sample website · " + PAIRS[0]["business"])
        else:  # "industry": a small wall of other trades
            wall = "".join(desk(cx.crm_img(p["slug"], first_desktop(p["slug"])["file"]), f'Sample CRM: {p["business"]}')
                           for p in PAIRS if p["slug"] in ("auto-repair", "salon-spa", "restaurants", "legal") and first_desktop(p["slug"]))
            vis = f'<div class="wall">{wall}</div><p class="sample-tag">Sample screens</p>'
        bens = "".join(f'<li class="reveal"><h4>{e(b["title"])}</h4><p>{e(b["body"])}</p></li>' for b in g["benefits"])
        stats = f'<div class="stats">{"".join(stat(x) for x in g["stats"])}</div>' if g.get("stats") else ""
        groups.append(f'''<article class="group{" flip" if gi % 2 else ""}">
<div class="group-copy"><p class="beat-n">0{gi + 1}</p><div class="group-h reveal"><h3 class="h3"{by(g, "title_by")}>{e(g["title"])}</h3>{more_btn(f"crm-{gi}", g["title"])}</div><p class="lede reveal">{e(g["intro"])}</p>{stats}<ul class="bens">{bens}</ul></div>
<div class="group-vis">{vis}</div></article>''')
    panels = "".join(side_panel(cx, f"crm-{gi}", cp[gi], cp[gi].get("lead", g["intro"])) for gi, g in enumerate(c["benefit_groups"]))
    moments, day, trap = ticks(c["phone_moments"]["items"]), ticks(c["day_one"]["items"]), ticks(c["anti_trap"]["items"])
    sec = c["security"]
    safe = "".join(f'<li class="inc reveal"><h3>{e(i["title"])}</h3><p>{e(i["body"])}</p></li>' for i in sec["items"])
    incl = "".join(f"<li>{e(i)}</li>" for i in C["pricing"]["plan"]["includes"])
    bd, ph, lp = c["bundle"], ADDON["phone"], ADDON["ledgerpro"]
    bundle = f'''<section class="sec" id="bundle"><div class="wrap"><h2 class="h2 reveal">{e(bd["h"])}</h2><p class="lede reveal">{e(bd["body"])}</p>
  <ul class="price-grid">
    <li class="pcard pbox reveal"><h3>{e(ph["name"])} <span class="pbox-p"><b>{e(ph["label"])}</b> {e(ph["period"])}</span></h3><p>{e(ph["body"])}</p><p class="pbox-fine">{e(ph["overage"])}</p><p><a class="more" href="phone.html">{e(bd["phone_cta"])} →</a></p></li>
    <li class="pcard pbox reveal"><h3>{e(lp["name"])} <span class="pbox-p"><b>{e(lp["label"])}</b> {e(lp["period"])}</span></h3><p>{e(lp["body"])}</p><p><a class="more" href="ledgerpro.html">{e(bd["ledgerpro_cta"])} →</a></p></li>
  </ul>
  <p class="center reveal"><a class="more" href="pricing.html">{e(bd["total_cta"])} →</a></p></div></section>'''
    body = f'''
<section class="hero hero-page hero-split">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in">{eyebrow(c["eyebrow"])}<h1 class="h1 h-split" data-by="{e(json.dumps(c["h1_by"]))}">{split_words(c["h1"])}</h1>
  <div class="hero-side"><p class="lede hero-sub" data-by="{e(json.dumps(c["sub_by"]))}">{e(c["sub"])}</p>{ctas(cx, note=False)}</div></div>
  {heroes.crm()}
</section>
<section class="sec groups"><div class="wrap">{"".join(groups)}{panels}</div></section>
<section class="sec"><div class="wrap two">
  <div><h2 class="h2 reveal">{e(c["phone_moments"]["h"])}</h2><ul class="ticks">{moments}</ul></div>
  <div><h2 class="h2 reveal">{e(c["day_one"]["h"])}</h2><p class="lede reveal">{e(c["day_one"]["body"])}</p><ul class="ticks">{day}</ul></div>
</div></section>
{team(cx, C["team"]["crm_h"], C["team"]["crm_body"], cls=" team-alt")}
{steps(c["how_it_works"], "How it works")}
<section class="sec" id="plan"><div class="wrap two">
  <div class="trap"><h2 class="h2 reveal">{e(c["anti_trap"]["h"])}</h2><ul class="ticks">{trap}</ul><p class="fine">{e(c["anti_trap"]["fine_print"])}</p></div>
  <div class="incl"><h2 class="h3 reveal">{e(C["pricing"]["plan"]["name"])}</h2><p>{e(C["pricing"]["plan"]["summary"])}</p><ul class="incl-list">{incl}</ul></div>
</div></section>
{bundle}
<section class="sec security" id="security"><div class="wrap">{eyebrow(sec["eyebrow"])}<h2 class="h2 reveal">{e(sec["h"])}</h2>
  <p class="lede reveal">{e(sec["body"])}</p><ul class="incs incs-4">{safe}</ul></div></section>
<section class="sec closing" id="your-business"><div class="wrap narrow center"><h2 class="h2 reveal">{e(C["custom"]["h"])}</h2><p class="lede reveal">{e(C["custom"]["body"])}</p></div></section>
{pricing_summary(cx)}
{faq(c["faq"])}
{closing(cx, c["closing"])}
'''
    return shell(cx, "crm.html", "The Top Shelf CRM: every benefit, price and answer", c["sub"], body, "crm.html")


def compare():
    cx = Ctx(0)
    c = C["compare"]
    o1, o2, ours, pl = c["option1"], c["option2"], c["ours"], c["phone_line"]
    head = ["Piece", "Tool and plan", "Monthly", "Source"]
    people = []
    for opt, monthly, covers, srcs in o2["rows"]:
        links = "<br>".join(f'<a href="{e(h)}" rel="noopener">{e(t)}</a>' for t, h in srcs)
        people.append(f'<tr><th scope="row">{e(opt)}</th><td data-l="Monthly">{e(monthly)}</td>'
                      f'<td data-l="What it covers">{e(covers)}</td><td data-l="Source">{links}</td></tr>')
    ph = "".join(f'<th scope="col">{x}</th>' for x in ("Option", "Monthly", "What it covers", "Source"))
    cav = "".join(f'<li class="reveal">{e(x)}</li>' for x in c["caveats"]["items"])
    body = f'''
<section class="hero hero-page">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in">{eyebrow(c["eyebrow"])}<h1 class="h1 h1-s h-split">{split_words(c["h1"])}</h1>
  <p class="lede hero-sub">{e(c["sub"])}</p>{ctas(cx)}</div>
</section>
<section class="sec cmp-intro"><div class="wrap two">
  <div><h2 class="h2 reveal">{e(c["business"]["h"])}</h2><p class="lede reveal">{e(c["business"]["body"])}</p></div>
  <div class="pcard pcard-plan cmp-ours reveal"><h3>{e(ours["name"])}</h3><p class="pcard-p"><b>{e(ours["price"])}</b></p>
    <p>{e(ours["math"])}</p><ul class="ticks">{ticks(ours["items"])}</ul></div>
</div></section>
<section class="sec cmp-sec" id="phone-line"><div class="wrap">
  <h2 class="h2 reveal">{e(pl["h"])}</h2><p class="lede reveal">{e(pl["body"])}</p>
  {table(pl, ["What", "Telnyx rate", "Source"])}
  <ul class="ticks">{ticks(pl["examples"])}</ul>
  <p class="cmp-note reveal">{e(pl["note"])}</p>
</div></section>
<section class="sec cmp-sec" id="pieces"><div class="wrap">
  <h2 class="h2 reveal">{e(o1["h"])}</h2><p class="lede reveal">{e(o1["body"])}</p>
  <h3 class="h3 cmp-h reveal">{e(o1["typical"]["h"])}: {e(o1["typical"]["total"].lower())}</h3>{table(o1["typical"], head)}
  <h3 class="h3 cmp-h reveal">{e(o1["cheapest"]["h"])}: {e(o1["cheapest"]["total"].lower())}</h3>{table(o1["cheapest"], head)}
  <p class="cmp-note reveal">{e(o1["cheapest"]["note"])}</p>
</div></section>
<section class="sec" id="people"><div class="wrap">
  <h2 class="h2 reveal">{e(o2["h"])}</h2><p class="lede reveal">{e(o2["body"])}</p>
  <div class="tbl reveal"><table class="cmp cmp-people"><caption>{e(o2["h"])}. Prices read November 30, 2026.</caption>
  <thead><tr>{ph}</tr></thead><tbody>{"".join(people)}</tbody></table></div>
  <p class="cmp-note reveal">{e(o2["note"])}</p>
</div></section>
<section class="sec" id="caveats"><div class="wrap narrow">
  <div class="trap"><h2 class="h3 reveal">{e(c["caveats"]["h"])}</h2><ol class="cav">{cav}</ol></div>
</div></section>
<section class="sec" id="switching"><div class="wrap narrow">
  <h2 class="h2 reveal">{e(c["switching"]["h"])}</h2><p class="lede reveal">{e(c["switching"]["body"])}</p><ul class="ticks">{ticks(c["switching"]["items"])}</ul>
</div></section>
{closing(cx, c["closing"])}
'''
    return shell(cx, "compare.html", "What it costs to do this another way: the math", c["sub"], body, "compare.html")


PHONE_WANT = "contact.html?want=crm,phone"  # the contact form ticks the CRM and the phone box


def phone_page():
    cx = Ctx(0)
    ph = C["phone"]
    px = lambda t: t.replace("{price}", ADDON["phone"]["label"])   # the phone price is stored once, in pricing.addons
    overage = e(ADDON["phone"]["overage"])
    hs = "home-services"
    by_n = {s["file"]: s for s in screens(hs)}
    pp = PANELS["phone"]
    assert [p["key"] for p in pp] == [f["key"] for f in ph["features"]], "phone panels out of step with the features"

    def feat(f):
        pill, body = more_btn("phone-" + f["key"], f["title"]), f'<h3>{e(f["title"])}</h3><ul class="ticks">{ticks([px(i) for i in f["items"]])}</ul>'
        if f["key"] == "texts":  # the shared text inbox card shows the team's texts on a phone
            return f'<article class="inc inc-vis reveal" id="f-texts">{pill}<div>{body}</div>{shot(cx, hs, by_n["fp-texts-m.webp"])}</article>'
        return f'<article class="inc reveal" id="f-{f["key"]}">{pill}{body}</article>'
    feats = "".join(feat(f) for f in ph["features"])
    panels = "".join(side_panel(cx, "phone-" + p["key"], {**p, "items": [px(i) for i in p["items"]]}, p["lead"]) for p in pp)
    inbox = by_n["fp-inbox-open-d.webp"]  # the AI receptionist answers a call, books it, the confirmation goes out
    only = ph["only_with_crm"]
    rates = table({**C["compare"]["phone_line"], "h": ph["rates_h"]}, ["What", "Telnyx rate", "Source"])
    pl = C["compare"]["phone_line"]
    small, big = (px(ph[k]).split(". ", 1) for k in ("price_note", "price_big"))  # the total in bold, then what the line includes
    cost = f'<b data-big="{e(big[0])}.">{e(small[0])}.</b> <span data-big="{e(big[1])}">{e(small[1])}</span> <span class="hs-no-m">{e(ph["example_120"])}</span>'
    body = f'''
<section class="hero hero-page hero-split" id="hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in">{eyebrow(ph["eyebrow"])}<h1 class="h1 h-split" data-by="{e(json.dumps(ph["h1_by"]))}">{split_words(ph["h1"])}</h1>
  <div class="hero-side"><p class="lede hero-sub">{e(ph["sub"])}</p><p class="cta-note hs-cost">{cost}</p>{ctas(cx, note=False, crm_href=PHONE_WANT)}</div></div>
  {heroes.phone_line()}
  <div class="hs-usage"><p><b>{e(ph["usage_lead"])}</b> {e(ph["usage_over"])}</p><ul>{"".join(f"<li><b>{e(a)}</b>{e(b)}</li>" for a, b in ph["usage_month"])}</ul><p>{e(px(ph["hero_note"]))}</p></div>
</section>
<section class="sec" id="covers"><div class="wrap two"><div><h2 class="h2 reveal">{e(ph["covers_h"])}</h2><ul class="ticks">{ticks([px(i) for i in ph["covers"]])}</ul></div>
  <div class="group-vis">{by_trade(cx, live_shot(cx, "fp-inbox-open-d", inbox["device"], inbox["role"]), salon_spa="fp-6-text-thread-m.webp", auto_repair="fp-6-ai-call-thread-m.webp")}</div></div></section>
<section class="sec" id="features"><div class="wrap"><h2 class="h2 reveal">{e(ph["features_h"])}</h2><p class="lede reveal">{e(ph["features_sub"])}</p>
  <div class="incs">{feats}</div>{panels}</div></section>
<section class="sec" id="price"><div class="wrap narrow"><h2 class="h2 reveal">{e(px(ph["price_h"]))}</h2>
  <p class="lede reveal">{overage}</p><ul class="ticks">{ticks([px(i) for i in ph["price_items"]])}</ul></div></section>
<section class="sec cmp-sec" id="rates"><div class="wrap"><h2 class="h2 reveal">{e(ph["rates_h"])}</h2><p class="lede reveal">{e(ph["rates_body"])}</p>
  {rates}<ul class="ticks">{ticks(pl["examples"])}</ul><p class="cmp-note reveal">{e(pl["note"])}</p></div></section>
<section class="sec" id="only-with-crm"><div class="wrap narrow"><h2 class="h2 reveal">{e(only["h"])}</h2><p class="lede reveal">{e(only["body"])}</p>
  <p class="reveal"><a class="more" href="crm.html">See the CRM →</a></p></div></section>
{faq([{"q": px(q["q"]), "a": px(q["a"])} for q in ph["faq"]])}
{closing(cx, ph["closing"], crm_href=PHONE_WANT)}
'''
    return shell(cx, "phone.html", f'Top Shelf Phone: one business number for your team, {ADDON["phone"]["label"]} a line', ph["h1"] + " " + ADDON["phone"]["overage"], body, "phone.html")


LEDGER_WANT = "contact.html?want=crm,ledgerpro"  # the contact form ticks the CRM and LedgerPro


def ledgerpro():
    cx = Ctx(0)
    lp = C["ledgerpro"]
    px = lambda t: t.replace("{price}", ADDON["ledgerpro"]["label"])   # the price is stored once, in pricing.addons
    lpp = PANELS["ledgerpro"]
    assert [p["key"] for p in lpp] == [f["key"] for f in lp["features"]], "ledgerpro panels out of step with the features"
    cards = "".join(f'<article class="inc reveal" id="f-{f["key"]}">{more_btn("lp-" + f["key"], f["title"])}<h3>{e(f["title"])}</h3><p>{e(f["body"])}</p></article>'
                    for f in lp["features"])
    panels = "".join(side_panel(cx, "lp-" + p["key"], p, p["lead"]) for p in lpp)
    # Taylor approved the feature list 2026-12-09 (facts file); each card opens its panel
    feats = (f'<section class="sec" id="features"><div class="wrap"><h2 class="h2 reveal">What LedgerPro does</h2>'
             f'<div class="incs incs-2">{cards}</div>{panels}</div></section>')
    body = f'''
<section class="hero hero-page hero-split" id="hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in">{eyebrow(lp["eyebrow"])}<h1 class="h1 h-split"{by(lp, "h1_by")}>{split_words(lp["h1"])}</h1>
  <div class="hero-side"><p class="lede hero-sub" data-big="{e(px(lp["sub_big"]))}">{e(px(lp["sub"]))}</p>{ctas(cx, crm_href=LEDGER_WANT)}</div></div>
  {heroes.ledgerpro(e(lp["hero_note"]))}
</section>
<section class="sec" id="feed"><div class="wrap narrow"><h2 class="h2 reveal">{e(lp["feed"]["h"])}</h2><p class="lede reveal">{e(lp["feed"]["body"])}</p></div></section>
{feats}
<section class="sec" id="isnt"><div class="wrap narrow"><h2 class="h2 reveal">{e(lp["isnt"]["h"])}</h2><ul class="ticks">{"".join(f'<li><span class="x" aria-hidden="true"></span><span>{e(i)}</span></li>' for i in lp["isnt"]["items"])}</ul></div></section>
<section class="sec" id="connects"><div class="wrap two"><div><h2 class="h2 reveal">{e(lp["connects"]["h"])}</h2><p class="lede reveal">{e(lp["connects"]["body"])}</p>
  <p class="reveal"><a class="more" href="crm.html">See the CRM →</a></p></div>
  <div class="group-vis">{live_shot(cx, "fp-ledgerpro-bank-live-d", "desktop", "LedgerPro · Banking")}</div></div></section>
{faq([{"q": px(q["q"]), "a": px(q["a"])} for q in lp["faq"]])}
{closing(cx, lp["closing"], crm_href=LEDGER_WANT)}
'''
    return shell(cx, "ledgerpro.html", f'LedgerPro: bookkeeping for Top Shelf CRM customers, {ADDON["ledgerpro"]["label"]} a month', px(lp["h1"] + " " + lp["sub"]), body, "ledgerpro.html")


ONGOING_SEO_Q = "Do you do ongoing SEO?"  # shown only when websites.show_ongoing_seo_answer is true (waiting on Taylor)


def websites():
    cx = Ctx(0)
    w = C["websites"]
    web_price = SITE_PRICE
    wp = PANELS["websites"]
    assert [p["h"] for p in wp] == [i["title"] for i in w["includes"]] + [w["ownership"]["h"]], "website panels out of step with the includes"
    inc = "".join(f'<li class="inc reveal">{more_btn("web-" + p["key"], i["title"])}<h3>{e(i["title"])}</h3><p>{e(i["body"])}</p></li>'
                  for i, p in zip(w["includes"], wp))
    panels = "".join(side_panel(cx, "web-" + p["key"], p, p["lead"]) for p in wp)
    sched = next(s for s in screens("home-services") if s["file"] == "fp-schedule-d.webp")  # a booked job lands on the board
    cards = []
    extra = {"business": "Linewright Mobile Dent Co.", "website_dir": "websites/linewright-mobile-dent", "industry_label": "Auto", "slug": ""}
    for p in PAIRS + [extra]:
        links = f'<a href="{cx.live(p)}">Open the live sample site</a>'
        if p["slug"]:
            links += f'<a href="industries/{p["slug"]}-website.html">Website page</a><a href="industries/{p["slug"]}-crm.html">Its CRM</a>'
        cards.append(f'''<li class="site reveal">{browser(cx.web_img(p, "d"), f'Sample website: {p["business"]}', "Sample website")}
<p class="pair-ind">{e(p["industry_label"])}</p><h3 class="pair-biz">{e(p["business"])}</h3><p class="site-links">{links}</p></li>''')
    body = f'''
<section class="hero hero-page hero-split" id="hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in">{eyebrow(w["eyebrow"])}<h1 class="h1 h-split"{by(w, "h1_by")}>{split_words(w["h1"])}</h1>
  <div class="hero-side"><p class="lede hero-sub">{e(w["sub"])}</p>{ctas(cx, site=True)}</div></div>
  {heroes.websites(lambda f: cx.pre + ver("assets/img/heroes/" + f), e(w["chat_note"].format(crm=B_CRM, big=C["pricing"]["plan"]["tiers"][1]["price"], site=web_price)), e(web_price), e(B_CRM), e(C["pricing"]["plan"]["tiers"][1]["price"]))}
</section>
<section class="sec" id="just-a-website"><div class="wrap narrow"><h2 class="h2 reveal">{e(w["standalone"]["h"])}</h2><p class="lede reveal">{e(w["standalone"]["body"])}</p>{ctas(cx, note=False, site=True)}</div></section>
<section class="sec"><div class="wrap"><h2 class="h2 reveal">What the {e(web_price)} site includes</h2><ul class="incs">{inc}</ul>{panels}</div></section>
<section class="sec" id="with-crm"><div class="wrap two">
  <div><h2 class="h2 reveal">{e(w["with_crm"]["h"])}</h2><p class="lede reveal">{e(w["with_crm"]["body"])}</p><p class="reveal"><a class="more" href="crm.html">See the CRM →</a></p></div>
  <div class="group-vis">{live_shot(cx, "fp-schedule-d", sched["device"], sched["role"])}</div></div></section>
<section class="sec" id="ownership"><div class="wrap narrow"><div class="group-h reveal"><h2 class="h2">{e(w["ownership"]["h"])}</h2>{more_btn("web-own", w["ownership"]["h"])}</div><p class="lede reveal">{e(w["ownership"]["body"])}</p></div></section>
{steps(w["how_it_works"], "How it works")}
<section class="sec" id="samples"><div class="wrap">
  <h2 class="h2 reveal">{e(w["samples"]["h"])}</h2><p class="lede reveal">{e(w["samples"]["body"])}</p>
  <ul class="site-grid">{"".join(cards)}</ul><p class="fine">{e(w["samples"]["extra_note"])}</p>
</div></section>
{pricing_summary(cx)}
{faq([q for q in w["faq"] if w["show_ongoing_seo_answer"] or q["q"] != ONGOING_SEO_Q])}
{closing(cx, w["closing"], site=True)}
'''
    return shell(cx, "websites.html", f"Top Shelf websites: {web_price} one time, every lead into your CRM when you have one", w["sub"], body, "websites.html")


def pricing_page():
    cx = Ctx(0)
    pp, pr = C["pricing_page"], C["pricing"]
    bd = pp["bundle"]
    fill = lambda t: (t.replace("{phone}", ADDON["phone"]["label"]).replace("{ledgerpro}", ADDON["ledgerpro"]["label"])
                      .replace("{office}", f'<a href="{B["phone_href"]}">{B["phone"]}</a>'))
    opts = "".join(f'<option value="{e(v)}">{e(bd["users"][v])}</option>' for v in ("1-10", "11-25", "26+"))
    first = pr["plan"]["tiers"][0]["price"]
    ns = "".join(f"<li>{e(t)}</li>" for t in (
        f'{pr["plan"]["name"]}: {pr["plan"]["tiers"][0]["price"]} a month for 1 to 10 users, {pr["plan"]["tiers"][1]["price"]} a month for 11 to 25 users, call for pricing at 26 or more users or more than one location.',
        f'{bd["phone_label"]}: ' + fill(bd["phone_body"]), fill(bd["ledgerpro_body"]),
        f'Website: {pr["website"]["price"]} {pr["website"]["period"]}, with or without the CRM.'))
    wb, us = pp["website"], pp["usage"]
    terms = "".join(f"<li>{e(t)}</li>" for t in pr["terms"])
    names = {p["key"]: p["name"] for p in C["products"]}
    plus = lambda k: more_btn("price-" + k, names[k])  # a + sits beside the checkbox, never inside its label
    panels = "".join(side_panel(cx, "price-" + k, PANELS["products"][k], PANELS["products"][k]["lead"]) for k in ("crm", "phone", "ledgerpro", "website"))
    paid = next(s for s in screens("home-services") if s["file"] == "fp-get-paid-m.webp")  # card at the door, with a tip
    body = f'''
<section class="hero hero-page" id="hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="hero-duo hero-team"><div class="wrap hero-in">{eyebrow(pp["eyebrow"])}<h1 class="h1 h-split">{split_words(pp["h1"])}</h1>
  <p class="lede hero-sub"{by(pp, "sub_by")}>{e(pp["sub"])}</p><p class="ctas"><a class="btn btn-ghost" href="{B["phone_href"]}">{e(B["cta_secondary"])}</a></p></div>{heroes.pricing(*(t["price"] for t in pr["plan"]["tiers"][:2]), ADDON["phone"]["label"], ADDON["ledgerpro"]["label"], SITE_PRICE, pp["usage_short"], pp["covers"], pp["covers_by"], pp["total_cta"])}</div>
</section>
<section class="sec" id="bundle-sec"><div class="wrap narrow"><details class="bmore"><summary><h2 class="h2" id="bundle-h">{e(bd["h"])}</h2></summary>
  <p class="lede reveal">{e(bd["crm_note"])}</p>
  <form id="bundle" class="bundle reveal" aria-labelledby="bundle-h">
    <div class="bopt bopt-plan"><div class="bopt-h"><p class="bopt-name">{e(pr["plan"]["name"])}</p>{plus("crm")}</div>
      <div class="bf"><label for="b-users">{e(bd["users_label"])}</label><select id="b-users" name="users">{opts}</select></div></div>
    <div class="bopt"><div class="bopt-h"><label class="chk"><input type="checkbox" name="phone"><span>{e(bd["phone_label"])}</span></label>{plus("phone")}</div>
      <p>{e(fill(bd["phone_body"]))}</p>
      <div class="bf"><label for="b-lines">{e(bd["lines_label"])}</label><input id="b-lines" type="number" name="lines" min="1" max="20" value="1" disabled></div></div>
    <div class="bopt"><div class="bopt-h"><label class="chk"><input type="checkbox" name="ledgerpro"><span>{e(bd["ledgerpro_label"])}</span></label>{plus("ledgerpro")}</div>
      <p>{e(fill(bd["ledgerpro_body"]))}</p></div>
    <p class="btotal"><output id="bundle-total" aria-live="polite">{e(first)}</output> <span>{e(bd["total_label"])}</span></p>
    <p><a class="btn btn-main" href="contact.html?want=crm" data-go>Start with this total</a></p>
  </form>{panels}
  <noscript><ul class="ticks">{ns}</ul></noscript>
  <p class="fine reveal">{e(bd["total_note"])}</p>
  <p class="example reveal">{e(bd["example"])}</p>
  <p class="fine reveal">{fill(e(bd["call_note"]))}</p></details>
</div></section>
<section class="sec" id="website"><div class="wrap narrow">
  <div class="group-h reveal"><h2 class="h2">{e(wb["h"])}</h2>{plus("website")}</div><p class="lede reveal">{e(wb["lede"])}</p>
  <p class="reveal">{e(wb["body"])}</p><p class="reveal">{e(wb["ownership"])}</p>
  {ctas(cx, note=False, site=True)}
</div></section>
<section class="sec" id="usage"><div class="wrap narrow"><h2 class="h2 reveal">{e(us["h"])}</h2><p class="lede reveal">{e(us["body"])}</p>
  <p class="reveal"><a class="more" href="phone.html">{e(us["link"])} →</a></p></div></section>
<section class="sec" id="terms"><div class="wrap two">
  <div><h2 class="h2 reveal">{e(pp["terms_h"])}</h2><p class="lede reveal">{e(pp["terms_lede"])}</p><ul class="terms terms-l reveal">{terms}</ul></div>
  <div class="group-vis">{live_shot(cx, "fp-get-paid-live-m", paid["device"], paid["role"])}</div></div></section>
{faq(pp["faq"])}
{closing(cx, pp["closing"])}
'''
    return shell(cx, "pricing.html", pp["title"], pp["desc"], body, "pricing.html", scripts=["assets/site/pricing.js"], jsonld=pricing_jsonld())


# The industries hub shows each industry's first computer screen, except where that one carries
# something the site must not show (fitness: membership dollars). The pair pages are unchanged.
HUB_CRM = {"fitness": "fp-2-classes-week-d.webp", "home-services": "fp-schedule-d.webp", "auto-repair": "fp-2-shop-board-d.webp"}
PICK_CRM = {"salon-spa": "fp-2-day-by-chair-d.webp"}  # the picker alone: that industry's row below already opens this one in its panel
# The picker zooms in on one readable part of that screen: how far, then the left and top edge (0 to 1) of what shows.
PICK_CRM_M = {"home-services": "fp-texts-m.webp", "auto-repair": "fp-5-customer-estimate-m.webp"}  # on a phone: the booking at 2 AM and everything after it; the estimate the customer approves, not the mechanic's clock
HUB_ZOOM = {"home-services": (1.33, .213, 0), "car-lots": (2.6, .165, .24), "auto-repair": (2.1, .168, .13), "auto-detailing": (2.1, .16, .335),
            "real-estate": (1.93, .17, .17), "fitness": (2.39, .17, .186), "salon-spa": (2.1, .51, .02), "restaurants": (2.35, .172, .24),
            "medical-dental": (2.5, .178, .335), "legal": (3.6, .475, .325), "retail": (2.05, .174, .26), "vet": (2.25, .172, .47)}


def hub_desktop(slug):
    f = HUB_CRM.get(slug)
    return next(s for s in screens(slug) if s["file"] == f) if f else first_desktop(slug)


def ind_line(slug):
    """"Auto repair: every car on one board, every estimate by text" without the industry name."""
    t = C["industries"]["per_industry"][slug]["headline"].split(": ", 1)[1]
    return t[0].upper() + t[1:] + "."


def ind_panel(cx, p):
    """The + panel on an industry row: that industry's own screen (or its website on a phone when no
    screen is clean), bullets from its existing copy, and a link to its CRM page."""
    d = PANELS["industries"][p["slug"]]
    where, file, _ = d["img"]
    if where.startswith("web:"):
        cap = f'Sample website · {p["business"]}, on a phone'
    else:
        assert where == p["slug"], p["slug"]
        cap = f'Sample CRM · {p["business"]}, ' + next(s["role"] for s in screens(where) if s["file"] == file)
    return side_panel(cx, "ind-" + p["slug"], {**d, "cap": cap, "link": [f'industries/{p["slug"]}-crm.html', d["link_label"]]},
                      CAPS[p["slug"]]["built_around"])


# the headline for a trade picked elsewhere; the long names stay "your business"
trade_h1 = lambda k, key: {key + "_by": {**{s: k[key].replace("your business", "your " + n) for s, n in NOUN.items() if not n.endswith("business")}, **k[key + "_by"]}}
NOUN = {"home-services": "home services business", "car-lots": "car lot", "auto-repair": "auto shop", "auto-detailing": "detail shop", "real-estate": "real estate business", "fitness": "gym", "salon-spa": "salon", "restaurants": "restaurant", "medical-dental": "practice", "legal": "law firm", "retail": "store", "vet": "vet clinic"}  # "See it set up for your law firm."
AI_SHOWN = ("home-services", "restaurants", "medical-dental", "legal", "vet")  # their sample screens show the AI answering calls

# one thing worth pointing at in each of those crops: x, y, width, height (parts of the whole screen), and what it is
TIPS = {"home-services": (.275, .395, .22, .16, "Booked by AI"), "car-lots": (.424, .286, .12, .08, "Who to call about a payment"),
        "auto-repair": (.489, .168, .143, .287, "Waiting on a part, with the day it lands"), "auto-detailing": (.175, .545, .462, .115, "Sent, waiting on their OK"),
        "real-estate": (.176, .2, .506, .1, "Deadlines, soonest first"), "fitness": (.286, .296, .08, .074, "On now, and full"),
        "salon-spa": (.775, .076, .081, .032, "Deposit paid before she sits down"), "restaurants": (.4085, .41, .087, .19, "Full at 7:00 and 7:30"),
        "medical-dental": (.187, .578, .26, .054, "An open hour to fill"), "legal": (.481, .391, .259, .076, "Missed call, texted back"),
        "retail": (.565, .322, .085, .05, "Send a pay link"), "vet": (.18, .637, .43, .054, "Missed call, then booked")}


# a second thing to look at a few seconds later: on the laptop (TWO) or on the phone (TWO_M), same shape as TIPS and TIPS_M
TWO = {"salon-spa": (.722, .287, .235, .08, "Her color formula, saved from last time")}
TWO_M = {"home-services": (0, .13, .628, .85, .12, "Paid by card, receipt sent")}
BACK = {"auto-repair"}  # these pull back to the whole screen at the end


def zoom_css(slug):
    z, x, y = HUB_ZOOM[slug]
    def ring(a, b, w, h, n=""):
        l, t, w, h = (round(v * z * 100, 2) for v in (a - x, b - y, w, h))
        return f"--rl{n}:{l}%;--rt{n}:{t}%;--rw{n}:{w}%;--rh{n}:{h}%;--tl{n}:{min(max(l + w / 2, 26), 74)}%;"
    def ring_m(mx, mt, mw, mh, n=""):
        return f"--ml{n}:{mx * 100:g}%;--mt{n}:{mt * 100:.1f}%;--mw{n}:{mw * 100:g}%;--mh{n}:{mh * 100:.1f}%;"
    return (f"--z:{z};--x:{x};--y:{y};" + ring(*TIPS[slug][:4]) + ring_m(*TIPS_M[slug][1:5])
            + (ring(*TWO[slug][:4], n="2") if slug in TWO else "") + (ring_m(*TWO_M[slug][1:5], n="2") if slug in TWO_M else "")).rstrip(";")


# the same on the phone screen, which shows the whole picture: (unused), then x, y, width, height (parts of the whole picture) and what it is
TIPS_M = {"home-services": (0, .13, .146, .85, .156, "Booked at 2:17 AM, while you slept"), "car-lots": (0, .035, .12, .93, .105, "A lead nobody has called yet"),
          "auto-repair": (.12, .035, .297, .925, .247, "They approve it job by job"), "auto-detailing": (0, .055, .303, .89, .062, "The clock on this job"),
          "real-estate": (0, .05, .42, .46, .06, "One tap to the buyer"), "fitness": (0, .03, .192, .94, .058, "Someone's first class"),
          "salon-spa": (0, .06, .292, .88, .095, "The client's color formula, saved"), "restaurants": (.1, .03, .35, .94, .056, "An allergy, seen before they order"),
          "medical-dental": (0, .06, .2, .88, .07, "Next visit, booked before they leave"), "legal": (0, .03, .1, .94, .165, "Booked while you were in court"),
          "retail": (.18, .035, .546, .93, .064, "A gift idea, held with one tap"), "vet": (.1, .3, .463, .66, .04, "The pay link they asked for")}


def srcset_of(tag):
    return re.search(r'srcset="([^"]+)"', tag).group(1)


def picker(cx):
    """The "See your business" picker: 12 radio chips and a sample website and CRM that swap in place (assets/site/picker.js)."""
    pk = C["industries"]["picker"]
    chips, first = [], None
    for p in PAIRS:
        d = hub_desktop(p["slug"])
        if not d:
            continue
        d = next((s for s in screens(p["slug"]) if s["file"] == PICK_CRM.get(p["slug"])), d)
        web, crm = cx.web_img(p, "d"), cx.crm_img(p["slug"], d["file"])
        ms = next(s for s in screens(p["slug"]) if s["device"] == "phone" and PICK_CRM_M.get(p["slug"], s["file"]) == s["file"])
        four = [browser(web, f'Sample website: {p["business"]}', pk["website_label"], False, "syb-web"),
                desk(crm, f'Sample CRM: {p["business"]}, {d["role"]}', pk["crm_label"], False, "syb-crm", sizes="95vw", extra='<span class="syb-ring" aria-hidden="true"></span>'),
                phone(cx.web_img(p, "m"), f'Sample website on a phone: {p["business"]}', pk["website_label"], True, "syb-web-m"),
                phone(cx.crm_img(p["slug"], ms["file"]), f'Sample CRM on a phone: {p["business"]}, {ms["role"]}', pk["crm_label"], True, "syb-crm-m", extra='<span class="syb-ring" aria-hidden="true"></span>')]
        pics = [[re.search(r'<img src="([^"]+)"', f).group(1), srcset_of(f)] for f in four]
        line = ind_line(p["slug"])
        first = first or (p, four, line)
        chips.append(f'<button type="button" class="syb-chip" role="radio" aria-checked="{"true" if len(chips) == 0 else "false"}" '
                     f'tabindex="{0 if len(chips) == 0 else -1}" data-slug="{p["slug"]}" data-noun="{NOUN[p["slug"]]}" data-business="{e(p["business"])}" '
                     f'data-line="{e(line)}" data-tip="{e(TIPS[p["slug"]][4])}" data-tip-m="{e(TIPS_M[p["slug"]][5])}"{f' data-tip2="{e(TWO[p["slug"]][4])}"' if p["slug"] in TWO else ""}{f' data-tip-m2="{e(TWO_M[p["slug"]][5])}"' if p["slug"] in TWO_M else ""}{" data-back" if p["slug"] in BACK else ""}{" data-ai" if p["slug"] in AI_SHOWN else ""} data-zoom="{zoom_css(p["slug"])}" data-pics="{e(json.dumps(pics))}">{e(p["industry_label"])}</button>')
    p, four, line = first
    return f'''<section class="sec syb-sec" id="see-your-business" aria-labelledby="syb-h" hidden><div class="wrap">
<h2 class="vh" id="syb-h">{e(pk["h"])}</h2>
<div class="syb" data-picker>
  <p class="syb-l" id="syb-l"><span class="vh">{e(pk["label"])}</span><select class="syb-sel" aria-label="{e(pk["label"])}">{"".join(f'<option value="{i}">{x}</option>' for i, x in enumerate(re.findall(r">([^<]+)</button>", "".join(chips))))}</select><button type="button" class="syb-play" hidden>Show all 12</button></p>
  <div class="syb-chips" role="radiogroup" aria-label="{e(pk["label"])}">{"".join(chips)}</div>
  <div class="syb-show" aria-live="polite">
    <div class="syb-top"><p class="syb-biz"><span class="h3" data-biz>{e(p["business"])}</span> <span data-line>{e(line)}</span></p>
      <div class="ctas"><a class="btn btn-main" href="{B["cta_primary_href"]}">{e(B["cta_primary"])}</a><a class="more" data-crm-link href="industries/{p["slug"]}-crm.html"><span data-ind>See the {e(p["industry_label"])} CRM →</span></a></div>
      <p class="syb-ai">{e(pk["ai_note"])}</p></div>
    <div class="syb-shots" style="{zoom_css(p["slug"])}"><p class="syb-tip"><b>{e(TIPS[p["slug"]][4])}</b><b>{e(TIPS_M[p["slug"]][5])}</b></p>
      {"".join(four)}
    </div>
    <div class="syb-site"><p class="h3">{e(pk["site_h"])}</p><p>{e(pk["site_body"])}</p><p class="ctas"><a class="btn btn-ghost" href="{B["cta_website_href"]}">{e(B["cta_website"])}</a><a class="more" data-web-link href="industries/{p["slug"]}-website.html">{e(pk["website_link"])} →</a></p></div>
  </div>
</div>
</div></section>'''


def industries():
    cx = Ctx(0)
    ind = C["industries"]
    rows = []
    for p in PAIRS:
        pi = ind["per_industry"][p["slug"]]
        d = hub_desktop(p["slug"])
        if p["slug"] == "home-services":  # "from the 2 AM call to the paid invoice": the tech's phone takes the payment
            paid = next(s for s in screens("home-services") if s["file"] == "fp-get-paid-m.webp")
            crm = live_shot(cx, "fp-get-paid-live-m", "phone", paid["role"], "ind-crm")
        elif d:
            crm = desk(cx.crm_img(p["slug"], d["file"]), f'Sample CRM: {p["business"]}', "Sample CRM", cls="ind-crm")
        else:
            crm = f'<figure class="dev dev-desk ind-crm is-missing" data-missing="{e(p["business"])}"></figure>'
        rows.append(f'''<article class="ind" id="{p["slug"]}" aria-labelledby="h-{p["slug"]}">
<div class="ind-head"><p class="pair-ind">{e(p["industry_label"])} · {e(p["business"])}</p><div class="group-h"><h2 class="h3" id="h-{p["slug"]}">{e(pi["headline"])}</h2>{more_btn("ind-" + p["slug"], "t" + PANELS["industries"][p["slug"]]["h"][1:])}</div></div>
<div class="ind-vis">{browser(cx.web_img(p, "d"), f'Sample website: {p["business"]}', "Sample website", cls="ind-web")}{crm}</div>
<p class="ind-links"><a class="btn btn-ghost btn-sm" href="industries/{p["slug"]}-website.html">The website</a><a class="btn btn-ghost btn-sm" href="industries/{p["slug"]}-crm.html">The CRM</a><a class="ind-live" href="{cx.live(p)}">Open the live sample site →</a></p>
{ind_panel(cx, p)}</article>''')
    yb = ind["your_business"]
    rows.append(f'''<article class="ind ind-else" id="your-business" aria-labelledby="h-your-business">
<div class="ind-head">{eyebrow(yb["eyebrow"])}<h2 class="h3" id="h-your-business">{e(C["custom"]["h"])}</h2><p class="lede">{e(C["custom"]["body"])}</p>
<p><a class="more" href="crm.html#your-business">{e(yb["link_label"])} →</a></p>{ctas(cx)}</div>
</article>''')
    pick, price = ind["line"].format(crm=B_CRM, big=C["pricing"]["plan"]["tiers"][1]["price"], site=SITE_PRICE).split(". ", 1)
    body = f'''
<section class="hero hero-page hero-split hero-pick">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in">{eyebrow("Industries")}<h1 class="h1 h-split">{split_words(ind["h1"])}</h1>
  <p class="lede hero-sub"><span class="pk-pick">{e(pick)}. </span><span class="pk-price">{e(price)}</span></p></div>
</section>
{picker(cx)}
<section class="sec inds"><div class="wrap">{"".join(rows)}</div></section>
'''
    return shell(cx, "industries.html", "Industries: one business, one website, one CRM", ind["sub"], body, "industries.html", scripts=("assets/site/picker.js",))


def walkthrough(cx):
    """The dealer walkthrough on the car-lots CRM page: one block per role, each screen labelled Sample."""
    w = C["dealers_walkthrough"]
    blocks = []
    for r in w["roles"]:
        figs = "".join(f'<li class="reveal">{(desk(f"{cx.pre}assets/dealers/{sc["file"]}", sc["alt"], "Sample screens · " + sc["role"], cls="wt-desktop", w=1280, h=800) if sc["kind"] == "desktop" else phone(f"{cx.pre}assets/dealers/{sc["file"]}", sc["alt"], "Sample screens · " + sc["role"], cls="wt-phone"))}'
                       f'<p class="cap">{e(sc["caption"])}</p></li>' for sc in r["screens"])
        shots = f'<ul class="wt-shots">{figs}</ul>' if figs else ""
        blocks.append(f'''<article class="wt" id="walkthrough-{r["key"]}" aria-labelledby="wt-h-{r["key"]}">{eyebrow(r["eyebrow"])}
<h3 class="h3" id="wt-h-{r["key"]}">{e(r["h"])}</h3><p class="lede">{e(r["intro"])}</p>{shots}</article>''')
    return (f'<section class="sec" id="walkthrough" aria-labelledby="wt-h"><div class="wrap">{eyebrow(w["eyebrow"])}<h2 class="h2 reveal" id="wt-h">{e(w["h"])}</h2>'
            f'<p class="lede reveal">{e(w["body"])}</p><p class="sample-tag">Sample screens · {e(w["lot"])}</p>'
            f'<p class="fine">{e(w["demo_note"])}</p>{"".join(blocks)}</div></section>')


def ind_crm(p):
    cx = Ctx(1)
    phone_ = ADDON["phone"]
    pi = C["industries"]["per_industry"][p["slug"]]
    cap = CAPS.get(p["slug"], {})
    sc = screens(p["slug"])
    hd = first_desktop(p["slug"])
    hm = next((s for s in sc if s["device"] == "phone"), None)
    stage = hero_stage(cx, p["slug"], hd, hm)
    if stage:  # the hero shows these two; the gallery shows the rest
        sc = [s for s in sc if s not in (hd, hm)]
    desks = "".join(f'<li class="reveal">{shot(cx, p["slug"], s)}<p class="cap">{e(s["caption"])}</p></li>' for s in sc if s["device"] == "desktop")
    phones = "".join(f'<li class="reveal">{shot(cx, p["slug"], s)}<p class="cap">{e(s["caption"])}</p></li>' for s in sc if s["device"] == "phone")
    gets = "".join(f'<li class="reveal"><span class="tick" aria-hidden="true"></span>{e(g)}</li>' for g in pi["what_owners_get"])
    gallery = (f'<ul class="shots-d">{desks}</ul><ul class="shots-m">{phones}</ul>' if sc
               else '<p class="lede">The sample screens for this business are still being made.</p>')
    built = f'<p class="lede reveal">{e(cap["built_around"])}</p>' if cap.get("built_around") else ""
    body = f'''
<section class="hero hero-page hero-split">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in"><p class="eyebrow"><a href="../industries.html#{p["slug"]}">{e(p["industry_label"])}</a> · Sample CRM</p>
  <h1 class="h1 h1-s h-split">{split_words(pi["headline"])}</h1>
  <div class="hero-side"><p class="lede hero-sub">{e(pi["crm_intro"])}</p>{ctas(cx)}</div></div>
  {stage}
</section>
<section class="sec"><div class="wrap">
  <p class="sample-tag">Sample screens · {e(p["business"])}</p>{built}
  {gallery}
</div></section>
{walkthrough(cx) if p["slug"] == "car-lots" else ""}
<section class="sec"><div class="wrap two">
  <div><h2 class="h2 reveal">What {e(p["business"])} gets</h2><ul class="ticks">{gets}</ul></div>
  <div class="pcard reveal"><h3>{e(C["pricing"]["plan"]["name"])}</h3><p class="pcard-p"><b>{e(C["pricing"]["plan"]["tiers"][0]["price"])}</b> {e(C["pricing"]["plan"]["tiers"][0]["period"])}, {e(C["pricing"]["plan"]["tiers"][0]["users"])}</p>
  <p class="pcard-line">Add a phone line, {e(phone_["label"])} {e(phone_["period"])}, with AI call answering and booking and call recordings included. {e(phone_["overage"])} <a href="../phone.html">About the phone line</a></p>
  <p>{e(C["custom"]["body"])}</p><p class="ind-links"><a class="btn btn-ghost btn-sm" href="{p["slug"]}-website.html">See its website</a><a class="btn btn-ghost btn-sm" href="../crm.html">Everything the CRM does</a></p></div>
</div></section>
{faq(pi["owners_ask"], C["industries"]["owners_ask_h"])}
{closing(cx, C["crm"]["closing"])}
'''
    return shell(cx, f'industries/{p["slug"]}-crm.html', f'{p["business"]} sample CRM, {p["industry_label"]}', pi["crm_intro"], body, "industries.html")


def ind_web(p):
    cx = Ctx(1)
    pi = C["industries"]["per_industry"][p["slug"]]
    inc = "".join(f'<li class="inc reveal"><h3>{e(i["title"])}</h3><p>{e(i["body"])}</p></li>' for i in C["websites"]["includes"])
    web = C["pricing"]["website"]
    body = f'''
<section class="hero hero-page">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in"><p class="eyebrow"><a href="../industries.html#{p["slug"]}">{e(p["industry_label"])}</a> · Sample website</p>
  <h1 class="h1 h1-s h-split">{split_words(p["business"])}</h1>
  <p class="lede hero-sub">{e(pi["website_intro"])}</p>
  {ctas(cx, site=True)}
  <p class="ind-links"><a class="btn btn-ghost btn-sm" href="{cx.live(p)}">Open the live sample site</a><a class="btn btn-ghost btn-sm" href="{p["slug"]}-crm.html">See its CRM</a></p></div>
</section>
<section class="sec"><div class="wrap web-pair">
  {browser(cx.web_img(p, "d"), f'Sample website: {p["business"]}, home page on a computer', "Sample website · desktop", cls="web-d")}
  {phone(cx.web_img(p, "m"), f'Sample website: {p["business"]}, home page on a phone', "Sample website · phone", cls="web-m")}
</div></section>
<section class="sec"><div class="wrap"><h2 class="h2 reveal">What your {e(web["price"])} site includes</h2><ul class="incs">{inc}</ul></div></section>
<section class="sec price price-s"><div class="price-glow" aria-hidden="true"></div><div class="wrap narrow center">
  <p class="mega" aria-hidden="true"><span class="mega-n">{e(web["price"])}</span></p>
  <h2 class="h2">{e(web["name"])}, {e(web["period"])}</h2><p class="lede">{e(web["body"])}</p>{ctas(cx, site=True)}
</div></section>
'''
    return shell(cx, f'industries/{p["slug"]}-website.html', f'{p["business"]} sample website, {p["industry_label"]}', pi["website_intro"], body, "industries.html")


def faq_fill(key, t):
    """{price} means the group's own add-on price: phone on the phone group, LedgerPro on its group (as on their own pages)."""
    return t.replace("{price}", ADDON[key]["label"]) if key in ("phone", "ledgerpro") else t


def faq_groups():
    """[(key, deduped filled items)] in page order; the first group to ask a question keeps it."""
    w = C["websites"]
    raw = [("crm", C["crm"]["faq"]), ("websites", [q for q in w["faq"] if w["show_ongoing_seo_answer"] or q["q"] != ONGOING_SEO_Q]),
           ("phone", C["phone"]["faq"]), ("ledgerpro", C["ledgerpro"]["faq"]), ("pricing", C["pricing_page"]["faq"])]
    seen, out = set(), []
    for key, items in raw:
        items = [{**q, "q": faq_fill(key, q["q"]), "a": faq_fill(key, q["a"])} for q in items]
        items = [q for q in items if q["q"] not in seen]
        seen.update(q["q"] for q in items)
        out.append((key, items))
    return out


def breadcrumb(path, title, canon):
    """BreadcrumbList for every page: Home, then Industries for the sample pages, then the page itself."""
    trail = [("Home", SITE + "/")]
    if path.startswith("industries/"):
        trail.append(("Industries", f"{SITE}/industries.html"))
    if path != "index.html":
        trail.append((title, canon))
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(trail, 1)]}


def _offer(price, desc, month=True):
    o = {"@type": "Offer", "price": str(price), "priceCurrency": "USD", "description": desc,
         "priceSpecification": {"@type": "UnitPriceSpecification", "price": str(price), "priceCurrency": "USD"}}
    if month:
        o["priceSpecification"]["unitText"] = "MONTH"
    return o


def home_jsonld():
    return [{"@context": "https://schema.org", "@type": "Organization", "@id": SITE + "/#business", "name": B["name"], "url": SITE,
             "logo": OG_IMAGE, "telephone": "+14698333033", "email": B["email"], "areaServed": "US"},
            {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "name": B["name"], "url": SITE,
             "publisher": {"@id": SITE + "/#business"}}]


def pricing_jsonld():
    pr, tiers = C["pricing"], C["pricing"]["plan"]["tiers"]
    prod = {p["key"]: p for p in C["products"]}
    price = lambda v: re.sub(r"\D", "", str(v))

    def product(key, offers, desc=None):
        return {"@context": "https://schema.org", "@type": "Product", "name": prod[key]["name"], "description": desc or prod[key]["body"],
                "brand": {"@type": "Brand", "name": B["name"]}, "offers": offers}
    return [product("crm", [_offer(price(t["price"]), f'{pr["plan"]["name"]}, {t["users"]}, {t["period"]}') for t in tiers[:2]]),
            product("phone", _offer(ADDON["phone"]["price"], f'${ADDON["phone"]["price"]} {ADDON["phone"]["period"]}. {ADDON["phone"]["overage"]}'),
                    f'{prod["phone"]["body"]} {ADDON["phone"]["overage"]}'),
            product("ledgerpro", _offer(ADDON["ledgerpro"]["price"], f'${ADDON["ledgerpro"]["price"]} {ADDON["ledgerpro"]["period"]}, with the CRM')),
            product("website", _offer(price(pr["website"]["price"]), f'{pr["website"]["price"]} {pr["website"]["period"]}', month=False), WEBSITE_MACHINE_DESC)]


def faq_jsonld():
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q["q"], "acceptedAnswer": {"@type": "Answer", "text": q["a"]}}
                           for _, items in faq_groups() for q in items]}


def faq_page():
    cx = Ctx(0)
    fp = C["faq_page"]
    secs = [faq(items, fp["groups"][key], sid=f"faq-{key}") for key, items in faq_groups()]
    body = f'''
<section class="hero hero-page" id="hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in">{eyebrow(fp["eyebrow"])}<h1 class="h1 h-split">{split_words(fp["h1"])}</h1>
  <p class="lede hero-sub">{e(fp["sub"])}</p>{ctas(cx)}</div>
</section>
{"".join(secs)}
{closing(cx, fp["closing"])}
'''
    return shell(cx, "faq.html", fp["title"], fp["desc"], body, "faq.html", jsonld=[faq_jsonld()])


def reach(t):
    """Fills {phone} and {email} in a content string with links to the office number and mailbox, escaped."""
    return (e(t).replace("{phone}", f'<a href="{B["phone_href"]}">{e(B["phone"])}</a>')
            .replace("{email}", f'<a href="mailto:{e(B["email"])}">{e(B["email"])}</a>'))


LEAD_URL = "https://top-shelf-production.up.railway.app/api/website-lead"


def contact():
    cx = Ctx(0)
    k, bd = C["contact"], C["pricing_page"]["bundle"]
    opt = f' <span class="opt">({e(k["optional"])})</span>'
    field = lambda fid, label, inner, optional=False: f'<div class="cf"><label for="{fid}">{e(label)}{opt if optional else ""}</label>{inner}</div>'
    industries = f'<option value="">{e(k["industry_empty"])}</option>' + "".join(
        f'<option value="{e(p["slug"])}">{e(p["industry_label"])}</option>' for p in PAIRS) + f'<option value="other">{e(k["industry_other"])}</option>'
    users = "".join(f'<option value="{v}">{e(bd["users"][v])}</option>' for v in ("1-10", "11-25", "26+"))
    boxes = "".join(f'<label class="chk"><input type="checkbox" name="interests" value="{i["value"]}"><span>{e(i["label"])}</span></label>' for i in k["interests"])
    form = f'''<form id="contact-form" class="cform" action="{LEAD_URL}" method="post">
  <input type="hidden" name="source" value="website-form">
  <p class="cf-build" hidden></p>
  <div class="cf-two">{field("c-name", k["name"], '<input id="c-name" name="name" autocomplete="name" required>')}
  {field("c-business", k["business"], '<input id="c-business" name="business" autocomplete="organization">')}</div>
  <div class="cf-two">{field("c-phone", k["phone"], '<input id="c-phone" name="phone" type="tel" autocomplete="tel" required>')}
  {field("industry", k["industry"], f'<select id="industry" name="industry">{industries}</select>')}</div>
  <fieldset class="cf"><legend>{e(k["interests_h"])}</legend><div class="cf-checks">{boxes}</div></fieldset>
  <details class="cf-more"><summary>{e(k["more"])}</summary>
  <div class="cf-two">{field("c-email", k["email"], '<input id="c-email" name="email" type="email" autocomplete="email">', True)}
  {field("users", k["users"], f'<select id="users" name="users">{users}</select>')}</div>
  {field("need", k["need"], f'<textarea id="need" name="need" placeholder="{e(k["need_ph"])}" data-ph="{e(json.dumps(k["need_by"]))}"></textarea>', True)}</details>
  <p class="cf-opt">{e(k["texts_opt"])}</p>
  <div class="cf-consent"><input type="checkbox" id="sms-consent" name="sms_consent" value="yes"><label for="sms-consent">{e(k["consent"])} {e(k["consent_see"])} <a href="privacy.html">{e(k["consent_privacy"])}</a>, <a href="terms.html">{e(k["consent_terms"])}</a> {e(k["consent_and"])} <a href="privacy.html#sms-terms">{e(k["consent_sms"])}</a>.</label></div>
  <button type="submit" class="btn btn-main">{e(k["submit"])}</button><p class="cf-safe">{e(k["fine"])}</p>
  <p id="form-error" class="cf-error" role="alert" hidden><span id="form-error-lead"></span> {reach(k["error_tail"])}</p>
</form>'''
    cp = PANELS["contact"]
    assert [p["h"] for p in cp] == [i["title"] for i in k["next"]], "contact panels out of step with What happens next"
    li = "".join(f'<li class="step reveal">{more_btn("next-" + i["step"], i["title"])}<span class="step-n">{e(i["step"])}</span><h3>{e(i["title"])}</h3><p>{e(i["body"])}</p></li>' for i in k["next"])
    panels = "".join(side_panel(cx, f"next-{i['step']}", p, p["lead"]) for i, p in zip(k["next"], cp))
    est = next(s for s in screens("home-services") if s["file"] == "fp-estimate-hub-m.webp")  # the customer's side
    cu = k["customer"]
    shots = "".join(f'<img src="{cx.pre}{ver(f"assets/img/heroes/{f}-d.webp")}" alt="Sample website for {e(b)}" width="1632" height="2520" loading="lazy" data-slug="{s}"{" hidden" if i else ""}>'
                    for i, (s, f, b) in enumerate((("home-services", "everline", "a home services company"), ("salon-spa", "lumen", "a salon"), ("auto-repair", "apex", "an auto shop"))))
    shots += "".join(f'<img src="{cx.web_img(p, "d")}" alt="Sample website: {e(p["business"])}" loading="lazy" data-slug="{p["slug"]}" hidden>' for p in PAIRS if p["slug"] not in heroes.TRADES)
    body = f'''
<section class="hero hero-page" id="hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap contact-top"><div class="hero-in">{eyebrow(k["eyebrow"])}<h1 class="h1 h-split for-crm"{by(trade_h1(k, "h1"), "h1_by")}>{split_words(k["h1"])}</h1><p class="h1 for-web" role="heading" aria-level="1"{by(trade_h1(k, "h1_web"), "h1_web_by")}>{e(k["h1_web"])}</p>
  <p class="lede hero-sub for-crm">{e(k["sub"])}</p><p class="lede hero-sub for-web">{e(k["sub_web"].format(site=SITE_PRICE))}</p><div class="ctas"><a class="btn btn-ghost" href="{B["phone_href"]}">{e(B["cta_secondary"])}</a><a class="btn btn-ghost" href="booking.html">{e(k["book_link"][0].upper() + k["book_link"][1:])}</a></div>
  <p class="contact-move for-crm"{by(k, "list_by")}>{e(k["list_note"])}</p><p class="contact-safe">{e(k["fine"])}</p></div>
  <figure class="contact-shot for-web"><div class="lap-screen">{shots}</div><div class="lap-base" aria-hidden="true"></div><figcaption>Sample website</figcaption></figure>{heroes.contact()}<div id="form">{form}</div></div>
</section>
<section class="sec" id="next"><div class="wrap">
  <div class="contact-aside">
    <div class="contact-direct reveal"><h2 class="h3">{e(k["direct_h"])}</h2><p>{reach(k["direct_body"])}</p>
      <p>{e(k["book_lead"])} <a href="booking.html">{e(k["book_link"])}</a></p></div>
    <div><h2 class="h3 reveal">{e(k["next_h"])}</h2><ol class="steps">{li}</ol>{panels}
      <p class="fine reveal"><a href="pricing.html">{e(k["pricing_link"])}</a></p></div>
  </div>
</div></section>
<section class="sec" id="customer-side"><div class="wrap two">
  <div><h2 class="h2 reveal">{e(cu["h"])}</h2><p class="lede reveal"{by(cu, "body_by")}>{e(cu["body"])}</p><p class="reveal"><a class="more" href="crm.html">{e(cu["link"])} →</a></p></div>
  <div class="group-vis">{by_trade(cx, live_shot(cx, "fp-estimate-hub-live-m", est["device"], est["role"]), salon_spa="fp-5-booking-m.webp", auto_repair="fp-5-customer-estimate-m.webp")}</div></div></section>
'''
    return shell(cx, "contact.html", k["title"], k["desc"], body, "contact.html", scripts=["assets/site/contact.js"])


def thank_you():
    cx = Ctx(0)
    k = C["thank_you"]
    body = f'''
<section class="hero hero-page" id="hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in">{eyebrow(k["eyebrow"])}<h1 class="h1 h-split">{split_words(k["h1"])}</h1>
  <p class="lede hero-sub">{e(k["sub"])}</p></div>
</section>
{steps(k["next"], k["next_h"])}
<section class="sec"><div class="wrap narrow"><h2 class="h3 reveal">{e(k["sooner_h"])}</h2><p class="lede reveal">{reach(k["sooner_body"])}</p>
  <div class="ctas reveal"><a class="btn btn-main" href="booking.html">{e(k["book_link"])}</a><a class="btn btn-ghost" href="index.html">{e(k["home_link"])}</a></div></div></section>
'''
    return shell(cx, "thank-you.html", k["title"], k["desc"], body, "", robots="noindex,follow")


def booking():
    cx = Ctx(0)
    k = C["booking"]
    ns = reach(k["noscript"])
    phone = lambda t: t.replace("{phone}", B["phone"])
    body = f'''
<section class="hero hero-page" id="hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in">{eyebrow(k["eyebrow"])}<h1 class="h1 h-split">{split_words(k["h1"])}</h1>
  <p class="lede hero-sub">{e(k["sub"])}</p></div>
</section>
<section class="sec" id="calendar"><div class="wrap">
  <h2 class="h2 reveal">{e(k["widget_h"])}</h2><p class="lede reveal">{e(k["widget_note"])}</p>
  <div class="bk-card reveal"><div id="bk-widget">
    <div class="bk-state"><div class="bk-spin" role="status" aria-label="Loading available times"></div><p>Loading available times…</p></div>
  </div><noscript><p>{ns}</p></noscript></div>
  <p class="fine reveal">{reach(k["direct"])}</p>
</div></section>
{steps(k["expect"], k["expect_h"])}
{faq([{"q": q["q"], "a": phone(q["a"])} for q in k["faq"]], k["faq_h"], sid="faq")}
'''
    return shell(cx, "booking.html", k["title"], k["desc"], body, "", scripts=["assets/site/booking.js"])


def legal(key, path):
    """Privacy and Terms: one hero, then one <section id> per content block (paragraphs, bullets, an SMS note, a link)."""
    cx = Ctx(0)
    k = C[key]
    secs = ""
    for b in k["sections"]:
        ps = "".join(f'<p class="reveal">{reach(t)}</p>' for t in b.get("p", []))
        ul = f'<ul class="ticks reveal">{"".join(f"<li>{reach(t)}</li>" for t in b["ul"])}</ul>' if b.get("ul") else ""
        note = f'<p class="reveal"><strong>{e(b["note"])}</strong></p>' if b.get("note") else ""
        link = f'<p class="reveal"><a href="privacy.html#sms-terms">{e(b["link"])}</a></p>' if b.get("link") else ""
        secs += f'<section class="sec" id="{b["id"]}"><div class="wrap narrow"><h2 class="h3 reveal">{e(b["h"])}</h2>{ps}{ul}{note}{link}</div></section>\n'
    body = f'''
<section class="hero hero-page" id="hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in">{eyebrow(k["eyebrow"])}<h1 class="h1 h-split">{split_words(k["h1"])}</h1>
  <p class="lede hero-sub">{e(k["sub"])}</p></div>
</section>
<section class="sec"><div class="wrap narrow"><p class="fine">{e(k["updated"])}</p><p class="reveal">{reach(k["intro"])}</p></div></section>
{secs}'''
    return shell(cx, path, k["title"], k["desc"], body, "")


def privacy():
    return legal("privacy", "privacy.html")


def terms():
    return legal("terms", "terms.html")


PAGES = {"index.html": home, "crm.html": crm, "compare.html": compare, "websites.html": websites, "phone.html": phone_page, "ledgerpro.html": ledgerpro, "pricing.html": pricing_page, "industries.html": industries, "faq.html": faq_page,
         "contact.html": contact, "thank-you.html": thank_you, "booking.html": booking, "privacy.html": privacy, "terms.html": terms}
for _p in PAIRS:
    PAGES[f'industries/{_p["slug"]}-crm.html'] = lambda p=_p: ind_crm(p)
    PAGES[f'industries/{_p["slug"]}-website.html'] = lambda p=_p: ind_web(p)


# Machine-readable wording only (llms.txt and the pricing JSON-LD): the CRM link applies only when they have the CRM.
WEBSITE_MACHINE_DESC = "A custom site that works on a phone; with the CRM, every request lands in it. Buy it on its own or with the CRM."


def llms():
    """llms.txt: the four products with prices, the page list and the plain rules, all taken from content and PAGES."""
    pr, ph, lp, wb = C["pricing"], ADDON["phone"], ADDON["ledgerpro"], C["pricing"]["website"]
    t = pr["plan"]["tiers"]
    prices = {"crm": f'{t[0]["price"]} a month for 1 to 10 users, {t[1]["price"]} a month for 11 to 25 users, call for pricing at 26 or more users or more than one location',
              "website": f'{wb["price"]} {wb["period"]}, with or without the CRM',
              "phone": f'{ph["label"]} {ph["period"]}, includes up to {ph["label"]} of phone usage a month; anything over is billed as overage',
              "ledgerpro": f'{lp["label"]} {lp["period"]}, only with the CRM'}
    products = "\n".join(f'- [{p["name"]}]({SITE}/{p["href"]}): {WEBSITE_MACHINE_DESC if p["key"] == "website" else p["body"]} Price: {prices[p["key"]]}.' for p in C["products"])
    pages = "\n".join(f'- [{n}]({SITE}/{"" if n == "index.html" else "booking" if n == "booking.html" else n})' for n in PAGES if n != "thank-you.html")
    return f"""# {B["name"]}

> {C["home"]["sub"]}

Top Shelf sells four products: the Top Shelf CRM, a website, Top Shelf Phone and LedgerPro. Month to month, no contract. Phone {B["phone"]}, email {B["email"]}.

## Products and prices

{products}

## Good to know

- AI call answering and AI phone booking come only with the Top Shelf Phone line.
- AI booking also works from the chat on the website.
- LedgerPro is only sold with the CRM.
- Top Shelf Phone is only sold with the CRM.
- The website can be bought with or without the CRM.
- The customer owns the website and pays its upkeep, such as the server, directly.

## Pages

{pages}
"""


def main(out=ROOT):
    """Write every page under `out`. Returns the site-relative paths written. Never deletes anything."""
    out = Path(out)
    written = []
    for name, fn in PAGES.items():
        html = fn()
        assert "\u2014" not in html, f"em dash in {name}"
        assert "\u2013" not in html, f"en dash in {name}"
        (out / name).parent.mkdir(parents=True, exist_ok=True)
        (out / name).write_text(html, encoding="utf-8", newline="\n")
        written.append(name)
    (out / "llms.txt").write_text(llms(), encoding="utf-8", newline="\n")
    written.append("llms.txt")  # so test_build_is_current covers it
    return written


if __name__ == "__main__":
    pages = main()
    print(f"wrote {len(pages)} pages to {ROOT}")
