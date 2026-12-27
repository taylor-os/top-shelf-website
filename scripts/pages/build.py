#!/usr/bin/env python3
"""Builds the standalone search pages from scripts/pages/content/<folder>/<slug>.py (each holds one dict, P).

  python scripts/pages/build.py          every page, for a private preview
  python scripts/pages/build.py --live   leaves out pages marked phone=True (held until a real call and text are tested) and hold=True (waiting on Taylor)
                                         and every link to them, and writes them into sitemap.xml and llms.txt

Text rules inside content: **bold** and [[/address|words]] for a link. Everything else is escaped.
{?A sentence that points at [[/address|a page]].?} is left out while that page is held, and comes back when it goes live.
"""
import datetime
import html
import json
import re
import runpy
import sys
from pathlib import Path

HERE, ROOT, SITE = Path(__file__).parent, Path(__file__).resolve().parents[2], "https://www.topshelfsolutions.io"
LIVE = "--live" in sys.argv
TODAY = datetime.date.today().isoformat()
TEL = '<span class="btn ghost s-cl"><a href="tel:+14698333033">Call</a> or <a href="sms:+14698333033">text</a> <a class="s-num" href="tel:+14698333033">(469)&nbsp;833-3033</a></span>'
HUBS = {  # folder: name in the breadcrumb, title, headline, first lines, product page, what the group links say
    "software": ("Software", "CRM and scheduling software by trade | Top Shelf", "One CRM, set up for your trade.", "Pick your trade or the job you need done. Every page has a working sample you can click through, with no form to fill out.", "/crm.html", "Software for other trades"),
    "answering": ("Answering", "Call answering by trade | Top Shelf", "Hear what your callers would hear.", "Pick your trade to see sample calls and the message your team gets after each one.", "/phone.html", "Call answering for other trades"),
    "web-design": ("Web design", "Web design by trade and city | Top Shelf", "A website built for what you do, $499.", "Pick your trade or city. Each page shows a sample site.", "/websites.html", "Websites for other businesses"),
    "alternatives": ("Alternatives", "Software comparisons and alternatives | Top Shelf", "Side by side, with the prices.", "Prices come from each company's own site, with the date we read them. We also say when the other one is the better buy.", "/compare.html", "More comparisons"),
    "business-phone": ("Business phone", "Business phone, texting and AI answering | Top Shelf", "One phone line, inside your CRM.", "What a line costs, what the AI receptionist says, and what happens to a call you miss.", "/phone.html", "More about the phone line"),
    "features": ("Features", "What the CRM does, one job at a time | Top Shelf", "Look at one part of the CRM at a time.", "Each page takes one job the CRM does and shows it working.", "/crm.html", "More of what the CRM does"),
    "guides": ("Guides", "Cost guides for small businesses | Top Shelf", "What it costs, in plain numbers.", "Straight answers on what a website, a phone line and a CRM cost a small business.", "/pricing.html", "More cost guides"),
    "templates": ("Templates", "Free templates for service businesses | Top Shelf", "Free templates. No form to fill out.", "Work orders, estimates and phone scripts you can fill in here, print, or download for Word and Excel.", "/crm.html", "More free templates"),
    "bookkeeping": ("Bookkeeping", "Bookkeeping for small businesses | Top Shelf", "Books that keep up with the work.", "How to keep the books current in a few minutes a week, and what LedgerPro does for you.", "/ledgerpro.html", "More about bookkeeping"),
}
MAIN = {"/crm.html": "The CRM: click through it", "/phone.html": "Top Shelf Phone", "/websites.html": "Websites, $499", "/ledgerpro.html": "LedgerPro bookkeeping", "/pricing.html": "All prices on one page", "/industries.html": "See your industry", "/compare.html": "Next to the big phone services", "/faq.html": "Common questions", "/contact.html": "Talk to us"}
COL = {"night": "#0B0906", "blue": "#0d2a3f", "slate": "#121a22", "brown": "#2a1c12", "paper": "#ece2cf"}
TRADES = {"hvac": "HVAC", "plumbing": "Plumbing", "electrical": "Electricians", "contractor": "Contractors", "roofing": "Roofing", "solar": "Solar", "pool": "Pool service", "property": "Property managers", "law": "Law firms", "restaurant": "Restaurants", "auto": "Auto repair", "realestate": "Real estate", "home": "Home services", "landscaping": "Landscaping", "salon": "Salons and spas", "dealer": "Car dealers", "clinic": "Clinics and practices", "fitness": "Trainers and gyms"}


def ready(x, off):
    """Drop each {?sentence?} that links to a page in `off`, and take the marks off the rest."""
    if isinstance(x, str):
        s = re.sub(r"\s*\{\?(.*?)\?\}", lambda m: "" if any(u.split("#")[0] in off for u in re.findall(r"\[\[([^|\]]+)\|", m[1])) else m[0].replace("{?", "").replace("?}", ""), x)
        assert s.strip() or not x.strip(), f"nothing left of: {x}"
        return s
    if isinstance(x, dict):
        return {k: ready(v, off) for k, v in x.items()}
    return type(x)(ready(v, off) for v in x) if isinstance(x, (list, tuple)) else x


def load():
    off, pages, order = set(), {}, (HERE / "order.txt").read_text().split()  # most searched first: lists and links follow it
    for f in sorted((HERE / "content").rglob("*.py"), key=lambda f: order.index(f"/{f.parent.name}/{f.stem}") if f"/{f.parent.name}/{f.stem}" in order else 999):
        p = runpy.run_path(str(f))["P"]
        p["u"] = f"/{f.parent.name}/{f.stem}"
        p["folder"] = f.parent.name
        if not (LIVE and (p.get("phone") or p.get("hold"))):
            pages[p["u"]] = p
        else:
            off.add(p["u"])
    return {u: ready(p, off) for u, p in pages.items()}


PAGES = load()


def t(s):
    """Escape, then **bold** and [[/address|words]]. A link to a page that is not in this build keeps its words only."""
    s = html.escape(s, quote=False)

    def link(m):
        u, w = m[1], m[2]
        if u.split("#")[0].split("?")[0] in MAIN or u.split("#")[0] in PAGES or u.strip("/") in HUBS or u.startswith("tel:"):
            return f'<a class="t" href="{u}">{w}</a>'
        if not ((ALL.get(u) or {}).get("phone") or (ALL.get(u) or {}).get("hold")):
            BAD.append(u)
        return w
    s = re.sub(r"\[\[([^|\]]+)\|([^\]]+)\]\]", link, s)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)


def th(s):
    """t() for headings: a word with a hyphen in it stays on one line."""
    return re.sub(r"(?<![\w>/])[\w'’]+(?:-[\w'’]+)+[?.!,:]?(?![^<]*>)", r'<span class="nw">\g<0></span>', t(s))


BAD, NOPIC, NOFILE, ALL = [], [], [], {}
for _f in (HERE / "content").rglob("*.py"):
    ALL[f"/{_f.parent.name}/{_f.stem}"] = runpy.run_path(str(_f))["P"]
plain = lambda s: re.sub(r"\*\*|\[\[[^|\]]+\||\]\]", "", s)
a = lambda s: html.escape(s, quote=True)


def cta(p, words=None):
    w = p.get("want", "crm")
    label = words or {"website": "Get a website, $499"}.get(w, "Get my demo")
    return f'<div class="s-ctas"><a class="btn" href="/contact.html?want={w}{ind(p)}#c-move">{label} <span aria-hidden="true">→</span></a>{TEL}</div>'


def crumb(p):
    f = p["folder"]
    return f'<ol class="s-crumb" aria-label="Where you are"><li><a href="/">Top Shelf</a></li><li><a href="/{f}/">{HUBS[f][0]}</a></li><li aria-current="page">{t(p["nav"])}</li></ol>'


# --- devices -----------------------------------------------------------------
def frame(src, w, h, title):
    return f'<iframe data-src="{src}" data-w="{w}" data-h="{h}" title="{a(title)}"></iframe>'


def lap(src, w=960, h=540, title="", pic=""):
    return f'<figure class="h-lap s-lap"><div class="h-bez"><div class="h-scr">{frame(src, w, h, title)}{pic}</div></div><div class="h-base"></div></figure>'


def ph(src, title="", pic=""):
    return f'<figure class="h-ph s-ph"><div class="h-pscr">{frame(src, 390, 844, title)}{pic}</div></figure>'


def still_name(key, sel, view=""):
    """view: what the phone picture opens on when the plain screen doesn't show what the step says, see stills.py."""
    n = re.sub(r"[^a-z0-9]+", "-", f"{sel} {view}".lower().replace("data-sec", "")).strip("-")
    return f"{key}-" + ("top" if n == "hero" else n)


def still(name, alt, wide=False):
    """A picture of the sample, made by stills.py. Phones and tablets show it where a computer shows the live sample."""
    ws, h, size = ((900, 1600), 900, "94vw") if wide else ((600, 1170), 2532, "min(74vw, 300px)")
    src = f"/assets/v2/sp/st/{name}-"
    if not (ROOT / f"{src[1:]}{ws[1]}.webp").is_file():
        NOPIC.append(name)
    return f'<img class="s-still" src="{src}{ws[0]}.webp" srcset="{src}{ws[0]}.webp {ws[0]}w, {src}{ws[1]}.webp {ws[1]}w" sizes="{size}" width="{ws[1]}" height="{h}" alt="{a(alt)}" loading="lazy" decoding="async">'


def stories(p):
    return [b for kind, b in p["body"] if kind == "story"]


SAMPLES = {"law": ("/websites/halcourt-vale/index.html", "Halcourt & Vale"), "restaurant": ("/websites/ember-and-oak/index.html", "Ember & Oak"), "realestate": ("/websites/elena-marsh-realty/index.html", "Elena Marsh Real Estate"), "auto": ("/websites/apex-auto-werks/index.html", "Apex Auto Werks"), "home": ("/websites/everline-home-services/index.html", "Everline Home Services"), "dental": ("/websites/brightwater-dental/index.html", "Brightwater Dental"), "spa": ("/websites/lumen-wellness/index.html", "Lumen Wellness"), "gym": ("/websites/larkspur-strength-club/index.html", "Larkspur Strength Club"), "vet": ("/websites/wellspring-animal-hospital/index.html", "Wellspring Animal Hospital"), "dealer": ("/websites/bramlett-motor-co/index.html", "Bramlett Motor Co."), "detail": ("/websites/kestrel-lane-detail/index.html", "Kestrel Lane Detail"), "shop": ("/websites/field-and-fawn/index.html", "Field & Fawn")}
SAMPLES |= {k: (f"/assets/v2/sp/site.html#{k}", n) for k, n in {"roofing": "Highline Roofing", "plumber": "Copperline Plumbing", "hvac": "Northpoint Air", "construction": "Ridgeway Builders", "plano": "Juniper & Twine", "affordable": "Sunday Crust", "landscaping": "Cedar & Sod", "landscapingold": "Cedar & Sod, before", "electrician": "Brightpath Electric", "therapist": "Quiet Harbor Counseling", "chiropractor": "Straightline Chiropractic", "medical": "Prairie Oak Family Medicine", "accountant": "Hadley & Moss", "trainer": "Groundwork Training", "contractor": "Tillery Home Works", "frisco": "Fernway", "tree": "Tall Timber Tree Care", "dayspa": "Fern & Flannel Day Spa", "salon": "Marlowe Hair", "handyman": "Fix-It Frank", "remodeling": "Halfway House Remodeling", "pest": "Doorstep Pest Control", "insurance": "Birchline Insurance", "mckinney": "Loft & Lumber", "fortworth": "Tin Lantern Taproom", "rockwall": "Harbor Row Tasting Room", "junk": "Gone By Noon", "dallas": "Alder & Pine Tailoring", "arlington": "Six Lug Tire & Alignment", "denton": "Porchlight Coffee", "richardson": "Clearwater Eye Care", "groomer": "Muddy Paws Grooming", "daycare": "Mitten Street Early Learning"}.items()}
# px further down (or up) a sample to stop, when the start of the part hides what the step talks about
LOWER = {("realestate", ".homes"): 360, ("restaurant", ".grid-3"): 250, ("gym", ".steps"): -190}
RIGHT = {"salon", "insurance", "groomer", "accountant"}  # samples with their words on the right, so the phone stands on the left
INDUSTRY = {"law": "legal", "restaurant": "restaurants", "auto": "auto-repair", "realestate": "real-estate", "salon": "salon-spa", "dealer": "car-lots", "clinic": "medical-dental", "fitness": "fitness"}  # the rest of TRADES are home services on the contact form


def ind(p):
    return f'&industry={INDUSTRY.get(p["trade"], "home-services")}' if p.get("trade") else ""


BIZ = {"hvac": "Northpoint Air", "plumbing": "Copperline Plumbing", "electrical": "Brightpath Electric", "contractor": "Ridgeway Builders", "solar": "Sunfield Solar", "pool": "Clearwater Pool Co.", "property": "Larkfield Property Management", "maintenance": "Tri-County Facility Services", "home-services": "Everline Home Services", "legal": "Halcourt & Vale", "restaurants": "Ember & Oak", "auto-repair": "Apex Auto Werks", "real-estate": "Elena Marsh Real Estate", "salon-spa": "Lumen Wellness", "roofing": "Highline Roofing", "landscaping": "Cedar & Sod", "car-lots": "Bramlett Motor Co.", "medical-dental": "Brightwater Dental", "vet": "Wellspring Animal Hospital", "auto-detailing": "Kestrel Lane Detail", "retail": "Field & Fawn", "fitness": "Larkspur Strength Club", "garage": "Oak & Iron Garage Doors", "cleaning": "Bright Corner Cleaning", "painting": "Foxglove Painting", "pest": "Sentry Oak Pest Control", "tree": "Longbranch Tree Care", "wash": "Clear Creek Exterior", "junk": "Haul & Holler", "moving": "Two Ladders Moving", "appliance": "Redbird Appliance Repair", "flooring": "Plankwell Floors", "restoration": "Harbor Dry Restoration", "events": "Saffron & Slate Events", "mechanic": "Roadside Wrench Mobile Mechanic", "pets": "Maple & Mutt", "groom": "Maple & Mutt", "studio": "Saffron & Slate Events", "insurance": "Birchline Insurance", "immigration": "Alder Gate Immigration"}


def app(biz):
    return lap("/assets/v2/sp/app.html#d", 960, 540, f"Sample CRM for {BIZ[biz]} on a computer. Use its menu to look around.") + ph("/assets/v2/sp/app.html#m", f"Sample CRM for {BIZ[biz]} on a phone. Use the tabs along the bottom to look around.")


def site(key):
    src, n = SAMPLES[key]
    return lap(src, 1280, 720, f"Sample website for {n} on a computer. Scroll it.", still(still_name(key, "top") + "-d", f"Sample website for {n} on a computer", True)) + ph(src, f"Sample website for {n} on a phone. Scroll it.", still(still_name(key, "top"), f"Sample website for {n} on a phone").replace("min(74vw, 300px)", "27vw"))


def takes(c):
    """c = dict(biz, takes=[dict(tab, lines=[('ai'|'cl', text)], title, sub, msg=[(k, v)], next)])"""
    ini = c["biz"][0]
    chips = "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}">{t(k["tab"])}</button>' for i, k in enumerate(c["takes"]))
    out = []
    for i, k in enumerate(c["takes"]):
        li = "".join(f'<li class="{w}">{t(x)}</li>' for w, x in k["lines"])
        dl = "".join(f"<div><dt>{t(x)}</dt><dd>{t(y)}</dd></div>" for x, y in k["msg"])
        out.append(f'<div class="s-take"{" hidden" if i else ""}><figure class="h-ph" aria-label="Sample call, written out"><div class="h-pscr"><div class="s-cs"><div class="s-ct"><i aria-hidden="true">{ini}</i><b>{t(c["biz"])}</b><span>AI receptionist, {t(k["when"])}</span></div><ol class="s-tr">{li}</ol><div class="s-end"><span class="a">Call ended, message saved</span><span class="b">On the call now</span></div></div></div></figure>'
                   f'<div class="s-msg"><h3>{t(k["title"])}</h3><p>{t(k.get("sub", "What your team sees in the app"))}</p><dl>{dl}</dl><p class="s-nx">{t(k["next"])}</p></div></div>')
    return f'<div class="s-call">{f"""<div class="s-chips" role="group" aria-label="Pick a sample call">{chips}</div>""" if len(c["takes"]) > 1 else ""}{"".join(out)}<p class="s-note">Sample {"calls" if len(c["takes"]) > 1 else "call"} for a made-up company.</p></div>'


def pick(c):
    return f'<div class="s-pick{" two" if len(c) == 2 else ""}">' + "".join(f'<div class="{"us" if x.get("us") else ""}"><h2>{t(x["h"])}</h2><p class="pp">{t(x["price"])}</p><p>{t(x["p"])}</p></div>' for x in c) + "</div>"


def sheet(c):
    """A form people fill in on the page, print, or take as a file. sheets.py makes the files from the same dict.
    c = dict(file, doc, biz, no, fields=[(label, sample)], cols=(work, qty, price), rows=[(work, qty, price)], tax, checks=[(group, [line])], notes=[(label, sample)], sign=[who], foot)"""
    fld = lambda lab, v, area=False: f'<label><span>{t(lab)}</span>' + (f'<textarea rows="{2 if area else 1}" data-v="{a(v)}">{t(v)}</textarea>' if area or len(v) > 24 else f'<input value="{a(v)}" data-v="{a(v)}">') + "</label>"
    money = ""
    if c.get("rows"):
        w, q, pr = c["cols"]
        li = "".join(f'<li><textarea class="d" rows="1" aria-label="{a(w)}" data-v="{a(d)}">{t(d)}</textarea><input class="q" aria-label="{a(q)}" inputmode="decimal" value="{n}" data-v="{n}"><input class="p" aria-label="{a(pr)}" inputmode="decimal" value="{m}" data-v="{m}"><b></b></li>' for d, n, m in c["rows"])
        money = f'<div class="ln"><p class="lh"><span>{t(w)}</span><span>{t(q)}</span><span>{t(pr)}</span><span>Amount</span></p><ol>{li}</ol><button type="button" class="add">Add a line</button></div><div class="tt"><p><span>Subtotal</span><b data-t="sub"></b></p><p><label><span>Tax %</span><input class="x" inputmode="decimal" value="{c.get("tax", "8.25")}" data-v="{c.get("tax", "8.25")}"></label><b data-t="tax"></b></p><p class="g"><span>Total</span><b data-t="tot"></b></p></div>'
    ck = "".join(f'<fieldset><legend>{t(g)}</legend>' + "".join(f'<label class="c"><input type="checkbox"><span>{t(x)}</span></label>' for x in xs) + "</fieldset>" for g, xs in c.get("checks", []))
    f = f"/assets/v2/sp/files/{c['file']}"
    for x in ("pdf", "docx", "xlsx"):
        if not (ROOT / f"{f[1:]}.{x}").is_file():
            NOFILE.append(c["file"])
    return f'''<div class="s-sheet"><div class="bar"><button type="button" class="btn" data-do="print">Print or save as PDF</button><button type="button" class="lk" data-do="blank" data-back="Bring back the sample">Start with a blank one</button><p>Download it blank: <a href="{f}.pdf" download>PDF</a> <a href="{f}.docx" download>Word</a> <a href="{f}.xlsx" download>Excel</a></p></div>
<form class="pg" autocomplete="off"><div class="top"><label class="bz"><span>Your business</span><input value="{a(c["biz"])}" data-v="{a(c["biz"])}"></label><p class="dc">{t(c["doc"])}<label><span>No.</span><input value="{a(c["no"])}" data-v="{a(c["no"])}"></label></p></div>
<div class="fs">{"".join(fld(*x) for x in c["fields"])}</div>{f'<div class="ck">{ck}</div>' if ck else ""}{money}<div class="nt">{"".join(fld(*x, True) for x in c.get("notes", []))}</div><div class="sg">{"".join(f"<p><i></i>{t(x)}</p>" for x in c.get("sign", []))}</div>{f'<p class="ft">{t(c["foot"])}</p>' if c.get("foot") else ""}</form><p class="s-note">What you type stays on this page. We never see it, and it clears when you leave.</p></div>'''


def scripts(c):
    """c = dict(fill=[(key, label, sample)], groups=[(tab, [(title, text)])]); {key} in a text becomes what they typed."""
    inp = "".join(f'<label><span>{t(lab)}</span><textarea rows="1" data-k="{k}">{t(v)}</textarea></label>' for k, lab, v in c["fill"])
    val = {k: v for k, _, v in c["fill"]}
    sub = lambda x: re.sub(r"\{(\w+)\}", lambda m: f'<mark data-k="{m[1]}">{t(val[m[1]])}</mark>', t(x))
    chips = "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}">{t(g)}</button>' for i, (g, _) in enumerate(c["groups"]))
    gs = "".join(f'<div class="gp"{" hidden" if i else ""}>' + "".join(f'<article><h3>{t(h)}</h3><p class="tx">{sub(x)}</p><p class="ac"><button type="button" data-do="copy">Copy</button><button type="button" data-do="say">Hear it</button></p></article>' for h, x in xs) + "</div>" for i, (_, xs) in enumerate(c["groups"]))
    return f'<div class="s-scr"><div class="fl">{inp}</div><div class="s-chips" role="group" aria-label="Pick a situation">{chips}</div>{gs}</div>'


def review():
    """The Google review link maker. review.js does the work, on the page."""
    return '''<div class="s-rev"><div class="in"><label><span>Your business name</span><input class="bz" autocomplete="organization" placeholder="Copperline Plumbing"></label><label><span>Your Place ID, or the review link from your Google profile</span><input class="id" autocomplete="off" spellcheck="false" placeholder="ChIJ..."></label><p class="er" role="status"></p><p class="nt">Made on this page. We never see what you type.</p></div>
<div class="out"><p class="wt">Your link, your code and a card for the counter show up here.</p><div class="rs"><p class="tg">Your review link</p><a class="ln" target="_blank" rel="noopener"></a><p class="ac"><button type="button" data-do="link">Copy the link</button><button type="button" data-do="msg">Copy a ready message</button></p><p class="ms"></p></div>
<div class="cd"><b class="q">How did we do?</b><div class="qr"></div><p>Point your camera here to leave <span class="nm">us</span> a Google review.</p></div><p class="ac pr"><button type="button" data-do="print">Print the card</button><button type="button" data-do="save">Save the code</button></p></div></div>'''


# --- hero --------------------------------------------------------------------
def hero(p):
    h = p["hero"]
    k = h["kind"]
    head, lede = f'<h1 class="s-h1{" long" if len(h["h1"]) > 54 and re.search(r"\w{11}", h["h1"]) else ""}">{re.sub(r"^([^:<]+:) (.+)$", r"\1 <span>\2</span>", th(h["h1"]))}</h1>', f'<p class="s-hl">{t(h["lede"])}</p>'
    price = f'<p class="s-hp">{t(h["price"])}</p>'
    note = f'<p class="s-cn">{t(h.get("note", "Fill out a short form. We call you to talk it through." if p.get("want") == "website" else "Free setup. No contract. We call you, then send a demo." if p.get("phone") else "Free setup, no contract. Texting customers adds the phone line, $99 a month."))}</p>'
    act = price + cta(p) + note
    if k == "app":
        inner = f'<div class="s-in"><div class="s-top"><div>{crumb(p)}{head}</div><div class="s-r">{lede}{act}</div></div><div class="s-dev">{app(h["biz"])}</div><p class="s-cap">Go ahead, click around. {t(BIZ[h["biz"]])} is a made-up company with made-up numbers.</p></div>'
        attr = f' data-demo="app" data-biz="{h["biz"]}" data-tab="{a(h.get("tab", "Today"))}"'
    elif k == "call":
        inner = f'<div class="s-in s-split"><div>{crumb(p)}{head}{lede}{act}</div>{takes(h)}</div>'
        attr = ""
    elif k == "site":
        inner = f'<div class="s-in s-split"><div>{crumb(p)}{head}{lede}{act}</div><div><div class="s-site{" l" if h["site"] in RIGHT else ""}">{site(h["site"])}</div><p class="s-cap"><span class="s-big">Scroll either screen. </span>{t(SAMPLES[h["site"]][1])} is a sample we made up. <a href="{SAMPLES[h["site"]][0]}" target="_blank" rel="noopener nofollow">Open the full sample</a></p></div></div>'
        attr = ' data-demo="site"'
    elif k in ("sheet", "scripts", "review"):
        inner = f'<div class="s-in"><div class="s-top"><div>{crumb(p)}{head}</div><div class="s-r">{lede}{act}</div></div>{sheet(h["sheet"]) if k == "sheet" else scripts(h["scripts"]) if k == "scripts" else review()}</div>'
        attr = ""
    else:  # pick
        inner = f'<div class="s-in"><div class="s-top"><div>{crumb(p)}{head}</div><div class="s-r">{lede}{act}</div></div>{pick(h["pick"])}<div class="s-dev" style="margin-top:44px">{app(h["biz"])}</div><p class="s-cap">Top Shelf, the one we make. Use its menu to look around. {t(BIZ[h["biz"]])} is a made-up company with made-up numbers.</p></div>'
        attr = f' data-demo="app" data-biz="{h["biz"]}" data-tab="{a(h.get("tab", "Today"))}"'
    return f'<section class="s-hero s-h-{k}" data-bg="#0B0906"{attr}>{inner}</section>'


# --- blocks ------------------------------------------------------------------
def top(b):
    eb = f'<p class="h-eb">{t(b["eb"])}</p>' if b.get("eb") else ""
    ld = f'<p class="s-lede">{t(b["lede"])}</p>' if b.get("lede") else ""
    return f'<div class="h-rv">{eb}<h2 class="h-h2">{th(b["h"])}</h2>{ld}</div>'


def story(b, p):
    demo = "site" if b.get("site") else "app"
    key, name = (b["site"], SAMPLES[b["site"]][1]) if demo == "site" else (b["biz"], BIZ[b["biz"]])
    pic = lambda s: f'<figure class="h-ph s-sph"><div class="h-pscr">{still(still_name(key, *s[2:]), f"{name}, sample {'website' if demo == 'site' else 'CRM'} on a phone: {plain(s[0])}")}</div></figure>'
    li = "".join(f'<li data-{"sel" if demo == "site" else "tab"}="{a(s[2])}"{f' data-dy="{LOWER[b["site"], s[2]]}"' if (b.get("site"), s[2]) in LOWER else ""}><button type="button" aria-expanded="false">{t(s[0])}</button><div><div class="s-sb"><p>{t(s[1])}</p>{pic(s)}</div></div><i aria-hidden="true"></i></li>' for s in b["steps"])
    dev = site(b["site"]) if demo == "site" else app(b["biz"])
    attr = 'data-demo="site"' if demo == "site" else f'data-demo="app" data-biz="{b["biz"]}" data-tab="{a(b["steps"][0][2])}"'
    full = f'{"" if name.endswith(".") else "."} <a href="{SAMPLES[b["site"]][0]}" target="_blank" rel="noopener nofollow">Open the full sample</a>' if demo == "site" else ""
    line = '<p class="s-note">Calls and texts in this sample use the phone line, $99 a month more.</p>' if demo == "app" and not p.get("phone") and any(s[2] in ("Inbox", "Automations") for s in b["steps"]) else ""
    return f'<div class="s-story" {attr}>{top(b)}<div class="s-g"><ol class="s-steps">{li}</ol><div class="s-stage">{dev}<p class="s-cap">Sample {"website" if demo == "site" else "CRM"}, {t(name)}{full}</p></div></div>{line}</div>'


def shot(b, p):
    w = "/assets/v2/ledgerpro/w/bank-2left-d-4k-"
    return top(b) + f'<figure class="h-lap s-shot"><div class="h-bez"><div class="h-scr"><picture><source media="(max-width:760px)" srcset="{w}phone.webp" width="1200" height="2469"><img src="{w}1600.webp" srcset="{w}1200.webp 1200w, {w}1600.webp 1600w" sizes="(min-width:1100px) 1000px, 92vw" width="1600" height="900" alt="{a(b["alt"])}" loading="lazy" decoding="async"></picture></div></div><div class="h-base"></div></figure><p class="s-cap">{t(b["cap"])}</p>'


def thread(b, p):
    li = "".join(f'<li class="{ {"us": "", "me": "me", "wh": "wh"}[w] }">{t(x)}</li>' for w, x in b["msgs"])
    ph_ = f'<figure class="h-ph s-thread{" web" if b.get("web") else ""}" aria-label="Sample {"website chat" if b.get("web") else "text messages"}"><div class="h-pscr"><div class="s-th"><header>{t(b["who"])}<small>{"Website chat" if b.get("web") else "Text messages"}</small></header><ol>{li}</ol></div></div></figure>'
    ls = "".join(f"<li>{t(x)}</li>" for x in b.get("list", []))
    copy = top(b) + (f'<ul class="s-rows h-rv" style="grid-template-columns:1fr;margin-top:30px">{ls}</ul>' if ls else "")
    if not p.get("phone"):  # no text leaves an account without a phone line
        copy += '<p class="s-note">' + ("Texting customers takes the CRM and the phone line, $99 a month each." if p.get("want") == "website" else "Shown with the phone line on, $99 a month more.") + "</p>"
    return f'<div class="s-txt{" fl" if b.get("flip") else ""}" style="margin:0 auto"><div>{copy}</div>{ph_}</div>'


def rows(b, p):
    return top(b) + '<ul class="s-rows h-rv">' + "".join(f"<li><h3>{t(x)}</h3><p>{t(y)}</p></li>" for x, y in b["rows"]) + "</ul>"


def answer(b, p):
    ps = "".join(f"<h3>{t(x[3:])}</h3>" if x.startswith("## ") else f"<p>{t(x)}</p>" for x in b["ps"])
    bx = b["box"]
    return f'<div class="s-ans"><div class="c h-rv"><h2 class="h-h2">{th(b["h"])}</h2>{ps}</div><aside class="s-box{" no" if bx.get("no") else ""} h-rv"><h3>{t(bx["h"])}</h3><ul>{"".join(f"<li>{t(x)}</li>" for x in bx["li"])}</ul></aside></div>'


def calc(b, p):
    k = b.get("k", "crew")
    if k == "calls":
        left = f'<label>Calls the AI answers in a month<output></output><input type="range" name="calls" min="10" max="400" step="10" value="{b.get("calls", 80)}"></label><label>Minutes a call<output></output><input type="range" name="mins" min="1" max="8" step="1" value="{b.get("mins", 3)}"></label><label>People on your team<output></output><input type="range" name="people" min="1" max="25" value="{b.get("people", 4)}"></label>'
        li = '<li data-l="crm"><span>Top Shelf CRM</span><b></b></li><li data-l="phone"><span>Phone line</span><b></b></li><li data-l="min"><span>AI minutes used, 250 included</span><b></b></li><li data-l="over"><span>Extra AI minutes at 10¢</span><b></b></li>'
        base, unit = 198, "a month"
    elif k == "site":
        left = f'<label>People on your team<output></output><input type="range" name="people" min="1" max="25" value="{b.get("people", 3)}"></label><label class="k"><input type="checkbox" name="crm"><span>Add the CRM, so {"clients can book online" if p.get("trade") == "salon" else "website requests land in it"}</span></label><label class="k"><input type="checkbox" name="phone"><span>Add a phone line, $99 a month (needs the CRM)</span></label>'
        li = '<li data-l="site"><span>Website</span><b></b></li><li data-l="crm" hidden><span>Top Shelf CRM</span><b></b></li><li data-l="phone" hidden><span>Phone line</span><b></b></li><li><span>Monthly fee to Top Shelf for the site</span><b>$0</b></li><li><span>Hosting and your web address</span><b>You pay direct</b></li>'
        base, unit = 499, "one time"
    else:
        c = b.get("on", [])
        ck = lambda n: " checked" if n in c else ""
        left = f'<label>People on your team<output></output><input type="range" name="people" min="1" max="25" value="{b.get("people", 5)}"></label><label class="k"><input type="checkbox" name="phone"{ck("phone")}><span>Add a phone line for the whole team, $99 a month</span></label><label class="k"><input type="checkbox" name="books"{ck("books")}><span>Add LedgerPro bookkeeping, $50 a month</span></label><label class="k"><input type="checkbox" name="site"{ck("site")}><span>Add a website, $499 one time</span></label>'
        li = '<li data-l="crm"><span>Top Shelf CRM</span><b></b></li><li data-l="phone"><span>Phone line</span><b></b></li><li data-l="books"><span>LedgerPro</span><b></b></li><li data-l="site"><span>Website</span><b></b></li>'
        base, unit = 99 + 99 * ("phone" in c) + 50 * ("books" in c), "a month" + (", plus $499 once" if "site" in c else "")
    fine = {"calls": "The line also includes 1,000 talk minutes and 2,000 texts a month. Past that it's 2.5¢ a talk minute and 1.5¢ a text. 26 or more people, call for pricing.", "site": "We go over hosting with you before you buy. The CRM is $99 a month for 1 to 10 people and $199 for 11 to 25.", "crew": "Only people who log in count. 26 or more, or more than one location: call for pricing. Any text to a customer, automatic or typed, uses the phone line. A phone line includes 1,000 talk minutes, 2,000 texts and 250 AI receptionist minutes a month, then 2.5¢, 1.5¢ and 10¢."}[k]
    return f'<div class="s-calc" data-k="{k}"><div>{left}</div><div class="s-tot"><p>Your price</p><p class="n" aria-live="polite">${base}</p><p class="u">{unit}</p><ul>{li}</ul><a class="btn" href="/contact.html?want={p.get("want", "crm")}{ind(p)}#c-move">{"Get a website" if p.get("want") == "website" else "Get my demo"} <span aria-hidden="true">→</span></a></div></div><p class="s-note">{fine}</p>'


def compare(b, p):
    """Two samples side by side, as still pictures: b = dict(h, lede, before=site, after=site, bcap, acap)"""
    def one(k, name, cap):
        im = still(still_name(k, "top") + "-d", f"{name}: sample website for {SAMPLES[k][1].split(',')[0]}", True)
        return f'<div><p class="tg">{name}</p><figure class="h-lap s-lap"><div class="h-bez"><div class="h-scr">{im}</div></div><div class="h-base"></div></figure><p class="cp">{t(cap)}</p></div>'
    return top(b) + f'<div class="s-two h-rv">{one(b["before"], "Before", b["bcap"])}{one(b["after"], "After", b["acap"])}</div>'


def table(b, p):
    us = b.get("us")  # index of our column, counted from 0 after the row label
    hd = "".join(f'<th scope="col"{" class=us" if i == us else ""}>{t(x)}</th>' for i, x in enumerate(b["cols"]))
    tr = "".join(f'<tr><th scope="row">{t(r[0])}</th>' + "".join(f'<td data-l="{a(plain(b["cols"][i]))}" class="{"us" * (i == us)}{" mt" * (not x.strip())}"><span>{t(x)}</span></td>' for i, x in enumerate(r[1:])) + "</tr>" for r in b["rows"])
    cap = f'<caption>{t(b["cap"])}</caption>' if b.get("cap") else ""
    src = f'<p class="s-src">{b_src(b["src"])}</p>' if b.get("src") else ""
    nt = f'<p class="s-note">{t(b["note"])}</p>' if b.get("note") else ""
    return top(b) + f'<div class="s-tw h-rv"><table>{cap}<thead><tr><td></td>{hd}</tr></thead><tbody>{tr}</tbody></table></div>{nt}{src}'


def b_src(s):
    return "Sources: " + ", ".join(f'<a href="{a(u)}" rel="nofollow noopener">{html.escape(n)}</a>' for n, u in s) + "."


def steps(b, p):
    return top(b) + '<ol class="s-123 h-rv">' + "".join(f"<li><h3>{t(x)}</h3><p>{t(y)}</p></li>" for x, y in b["steps"]) + "</ol>"


BLOCK = {"shot": (shot, "blue"), "story": (story, "blue"), "texts": (thread, "night"), "rows": (rows, "brown"), "answer": (answer, "paper"), "calc": (lambda b, p: top(b) + calc(b, p), "night"), "table": (table, "slate"), "steps": (steps, "blue"), "calls": (lambda b, p: top(b) + '<div style="height:34px"></div>' + takes(b), "night"), "pick": (lambda b, p: top(b) + pick(b["pick"]), "night"), "compare": (compare, "slate"), "sheet": (lambda b, p: top(b) + sheet(b["sheet"]), "slate"), "scripts": (lambda b, p: top(b) + scripts(b["scripts"]), "slate")}


# --- links -------------------------------------------------------------------
def kin_of(p):
    """The other pages for the same trade: the ones it names itself first, then its neighbours in the plan, so links spread over all of them."""
    kin = [q for q in PAGES.values() if p.get("trade") and q.get("trade") == p["trade"]]
    i = kin.index(p) if p in kin else 0
    return sorted(kin[i + 1:] + kin[:i], key=lambda q: q["u"] not in p.get("more", []))


def switch(p):
    tr, kin = p.get("trade"), kin_of(p)[:13]
    if not kin:
        return ""
    kin.append(p)
    kin.sort(key=lambda q: (q is not p, list(HUBS).index(q["folder"])))
    return f'<div class="s-sw"><nav aria-label="More for {a(TRADES[tr])}"><b>{TRADES[tr]}</b>' + "".join(f'<a href="{q["u"]}"{" aria-current=page" if q is p else ""}>{t(q["nav"])}</a>' for q in kin) + ('<a class="mr" href="#more">More</a>' if len(kin) > 6 else "") + "</nav></div>"


def dig(p, bg_from):
    seen, groups = {p["u"]}, []

    def grp(name, us, n):
        li = []
        for u in us:
            if u in seen or (u not in PAGES and u not in MAIN) or len(li) >= n:
                continue
            seen.add(u)
            li.append(f'<li><a href="{u}">{t(PAGES[u]["nav"]) if u in PAGES else MAIN[u]}</a></li>')
        if li:
            groups.append(f"<div><h3>{name}</h3><ul>{''.join(li)}</ul></div>")
    tr = p.get("trade")
    grp("People looking at this also open", p.get("more", []), 6)
    if tr:
        grp(f"For {TRADES[tr].lower() if tr != 'hvac' else 'HVAC'}", [q["u"] for q in kin_of(p)], 6)
    same = [q["u"] for q in PAGES.values() if q["folder"] == p["folder"]]
    i = same.index(p["u"])
    grp(HUBS[p["folder"]][5], same[i + 1:] + same[:i], 6)
    hub = HUBS[p["folder"]][4]
    near = {"guides": "web-design", "features": "software", "templates": "features", "bookkeeping": "features"}.get(p["folder"])  # small folders borrow a big neighbour's pages
    if near:
        grp(HUBS[near][5], [q["u"] for q in PAGES.values() if q["folder"] == near], 6)
    grp("Prices and products", [hub, "/pricing.html"] + [m for m in ("/crm.html", "/websites.html", "/phone.html", "/ledgerpro.html", "/industries.html") if m != hub], 6)
    return f'<section class="h-sec s-pad s-dig" id="more" data-bg="#0B0906" style="--from:{bg_from};background:linear-gradient({bg_from},#0B0906 24vh)"><div class="s-in"><div class="h-rv"><h2 class="h-h2">{th(p.get("dig", "Keep looking around"))}</h2></div><div class="g n{len(groups)} h-rv">{"".join(groups)}</div></div></section>'


# --- page --------------------------------------------------------------------
def shell(title, desc, url, body, ld, trade=""):
    src = (ROOT / "faq.html").read_text(encoding="utf-8")
    hdr = re.search(r'<header class="hd">.*?</header>', src, re.S)[0].replace(' aria-current="page"', "")
    ftr = re.search(r'<footer class="foot">.*?</footer>', src, re.S)[0]
    fix = lambda s: re.sub(r'(href|src|srcset)="(?!https?:|/|#|tel:|mailto:)([^"]*)"', lambda m: f'{m[1]}="' + ", ".join("/" + x.strip() for x in m[2].split(",")) + '"', s).replace('"/index.html"', '"/"')
    tag = re.search(r'<script async src="https://www.googletagmanager.*?</script>\s*<script>.*?</script>', src, re.S)[0]
    v = lambda n: int((ROOT / n).stat().st_mtime) % 1000000
    return f'''<!doctype html><html lang="en" class="hpast"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="index,follow">
<title>{a(title)}</title>
<meta name="description" content="{a(desc)}">
<link rel="canonical" href="{SITE}{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Top Shelf Business Solutions">
<meta property="og:title" content="{a(title)}">
<meta property="og:description" content="{a(desc)}">
<meta property="og:url" content="{SITE}{url}">
<meta property="og:image" content="{SITE}/assets/logo-full.png">
<link rel="icon" href="/assets/logo-mark.png">
{tag}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")}</script>
<link rel="preload" href="/assets/v2/a/dmsans.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/assets/v2/engine.css"><link rel="stylesheet" href="/assets/v2/home/home.css"><link rel="stylesheet" href="/assets/v2/site/menu.css"><link rel="stylesheet" href="/assets/v2/sp/page.css"><link rel="stylesheet" href="/assets/v2/site/chat.css"><link rel="stylesheet" href="/assets/v2/site/quiz.css"></head><body{f' data-trade="{trade}"' if trade else ""}>
{fix(hdr)}
<main class="h-main s-main" id="main">
{body}
</main>
{fix(ftr)}
<script src="/assets/v2/sp/page.js"></script>{"<script src=/assets/v2/sp/review.js></script>" if 'class="s-rev"' in body else ""}<script src="/assets/v2/site/menu.js"></script>
<script src="/assets/site/concierge.js?v=1233" defer></script>
<script src="/assets/events.js?v=2" defer></script>
<script src="/assets/v2/site/chat-dodge.js" defer></script>
<script src="/assets/v2/site/quiz.js" defer></script>
</body></html>
'''


OFFERS = {"crm": ("Top Shelf CRM", "99.00", "BusinessApplication"), "website": ("Website design", "499.00", None), "crm,phone": ("Top Shelf CRM with a phone line", "198.00", "BusinessApplication"), "crm,ledgerpro": ("Top Shelf CRM with LedgerPro", "149.00", "BusinessApplication")}
ORG = {"@type": "Organization", "name": "Top Shelf Business Solutions", "url": SITE + "/", "telephone": "+1-469-833-3033", "email": "contact@topshelfsolutions.io"}


def ld(p):
    f, n = p["folder"], OFFERS[p.get("want", "crm")]
    offer = {"@type": "Offer", "price": n[1], "priceCurrency": "USD", "url": SITE + p["u"]}
    thing = {"@type": "SoftwareApplication", "name": n[0], "applicationCategory": n[2], "operatingSystem": "Web", "offers": offer, "provider": ORG} if n[2] else {"@type": "Service", "name": plain(p["nav"]), "serviceType": n[0], "areaServed": p.get("area", "United States"), "provider": ORG, "offers": offer}
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": x, "item": SITE + y} for i, (x, y) in enumerate([("Home", "/"), (HUBS[f][0], f"/{f}/"), (plain(p["nav"]), p["u"])])]},
        {"@type": "WebPage", "name": p["title"], "url": SITE + p["u"], "description": p["desc"], "dateModified": TODAY, "publisher": ORG},
        thing,
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(x)}} for q, x in p["faq"]]}]}


def page(p):
    acc = p.get("acc", "201 168 106")
    out, prev = [hero(p), switch(p)], COL["night"]
    for kind, b in p["body"]:
        fn, bg = BLOCK[kind]
        bg = b.get("bg", bg)
        c = COL[bg]
        out.append(f'<section class="h-sec s-pad s-{bg}{" s-ap" if prev == COL["paper"] else ""}" data-bg="{c}"{" data-light=1" if bg == "paper" else ""} style="--from:{prev}"{f""" id="{b["id"]}" """ if b.get("id") else ""}><div class="s-in">{fn(b, p)}</div></section>')
        prev = c
    qa = "".join(f'<details class="h-qa h-rv"{" open" if i == 0 else ""}><summary>{t(q)}</summary><p>{t(x)}</p></details>' for i, (q, x) in enumerate(p["faq"]))
    out.append(f'<section class="h-sec h-flow h-faq{" s-ap" if prev == COL["paper"] else ""}" id="faq" data-bg="#121a22" style="--from:{prev}"><div class="h-wrap h-narrow"><div class="h-rv"><h2 class="h-h2">{th(p.get("faqh", "Questions people ask first"))}</h2></div><div class="h-qas">{qa}</div></div></section>')
    out.append(dig(p, COL["slate"]))
    c = p["close"]
    out.append(f'<section class="h-sec h-close" id="start" data-bg="#C9A86A" data-light="1" style="--from:#0B0906"><div class="h-wrap" style="padding-top:clamp(120px,15vh,170px);padding-bottom:clamp(90px,12vh,130px)"><div class="s-end-in h-rv"><h2 class="h-h2">{th(c["h"])}</h2><p class="s-lede">{t(c["p"])}</p>{cta(p)}</div></div></section>')
    body = "\n".join(x for x in out if x)
    return shell(p["title"], p["desc"], p["u"], f'<div style="--ac:{acc}">{body}</div>', ld(p), p.get("trade", ""))


def hub(f):
    n, title, h1, lede, prod, _ = HUBS[f]
    ps = [q for q in PAGES.values() if q["folder"] == f]
    li = "".join(f'<li><a href="{q["u"]}"><span>{t(q["nav"])}<small>{t(q["hub"])}</small></span></a></li>' for q in ps)
    half = (len(ps) + 1) // 2
    items = re.findall(r"<li>.*?</li>", li, re.S)
    others = "".join(f'<li><a href="/{x}/">{HUBS[x][0]}</a></li>' for x in HUBS if x != f and any(q["folder"] == x for q in PAGES.values()))
    p = {"want": "website" if f in ("web-design", "guides") else "crm,phone" if f in ("answering", "business-phone") else "crm"}
    trail = f'<ol class="s-crumb" aria-label="Where you are"><li><a href="/">Top Shelf</a></li><li aria-current="page">{n}</li></ol><h1 class="s-h1">{h1}</h1>'
    if p["want"] == "website":
        key = "home" if f == "web-design" else "affordable"
        top_ = f'<section class="s-hero s-h-site" data-bg="#0B0906" data-demo="site"><div class="s-in s-split"><div>{trail}<p class="s-hl">{lede}</p>{cta(p)}</div><div><div class="s-site">{site(key)}</div><p class="s-cap"><span class="s-big">Scroll either screen. </span>{SAMPLES[key][1].replace("&", "&amp;")} is a sample we made up.</p></div></div></section>'
    else:
        tab = {"answering": "Inbox", "business-phone": "Inbox", "features": "Automations", "templates": "Estimates", "bookkeeping": "Invoices"}.get(f, "Today")
        biz = "hvac" if tab == "Inbox" else "home-services"  # Everline's inbox shows a call the AI booked, which it doesn't do
        top_ = f'<section class="s-hero s-h-app" data-bg="#0B0906" data-demo="app" data-biz="{biz}" data-tab="{tab}"><div class="s-in"><div class="s-top"><div>{trail}</div><div class="s-r"><p class="s-hl">{lede}</p>{cta(p)}</div></div><div class="s-dev">{app(biz)}</div><p class="s-cap">Go ahead, click around. {BIZ[biz]} is a made-up company with made-up numbers.</p></div></section>'
    body = f'''{top_}
<section class="h-sec s-dig hub" data-bg="#0B0906" style="padding:56px 0 90px"><div class="s-in"><div class="g" style="margin-top:0"><ul>{"".join(items[:half])}</ul><ul>{"".join(items[half:])}</ul></div></div></section>
<section class="h-sec s-pad s-dig s-slate" data-bg="#121a22"><div class="s-in"><h2 class="h-h2">Or start somewhere else</h2><div class="g"><div><h3>By subject</h3><ul>{others}</ul></div><div><h3>Products</h3><ul>{"".join(f'<li><a href="{m}">{MAIN[m]}</a></li>' for m in ("/crm.html", "/websites.html", "/phone.html", "/ledgerpro.html"))}</ul></div><div><h3>Before you decide</h3><ul>{"".join(f'<li><a href="{m}">{MAIN[m]}</a></li>' for m in ("/pricing.html", "/industries.html", "/faq.html", "/contact.html"))}</ul></div></div></div></section>'''
    data = {"@context": "https://schema.org", "@graph": [{"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": n, "item": f"{SITE}/{f}/"}]},
            {"@type": "CollectionPage", "name": title, "url": f"{SITE}/{f}/", "publisher": ORG, "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + q["u"], "name": plain(q["nav"])} for i, q in enumerate(ps)]}}]}
    return shell(title, lede, f"/{f}/", body, data)


def stamp():
    """The footer list of search pages, on every main page. The search pages copy their footer from faq.html."""
    cols = ""
    for f, h in HUBS.items():
        ps = [q for q in PAGES.values() if q["folder"] == f][:5]
        if ps:
            cols += f'<div><a href="/{f}/"><b>{h[0]}</b></a>' + "".join(f'<a href="{q["u"]}">{t(q["nav"])}</a>' for q in ps) + "</div>"
    block = f'<!-- search pages --><nav class="wrap foot-more" aria-label="More pages">{cols}</nav><!-- /search pages -->' if cols else ""
    for f in sorted(ROOT.glob("*.html")):
        s = f.read_text(encoding="utf-8")
        if '<footer class="foot">' not in s:
            continue
        head, foot = s.split('<footer class="foot">')
        foot = re.sub(r"<!-- search pages -->.*?<!-- /search pages -->", "", foot, flags=re.S)
        assert '<p class="wrap fine"' in foot, f
        f.write_text(head + '<footer class="foot">' + foot.replace('<p class="wrap fine"', block + '<p class="wrap fine"', 1), encoding="utf-8", newline="\n")


def main():
    stamp()
    done = []
    for f in HUBS:
        d = ROOT / f
        if not any(q["folder"] == f for q in PAGES.values()):
            continue
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(hub(f), encoding="utf-8", newline="\n")
        done.append(f"/{f}/")
    for u, p in PAGES.items():
        (ROOT / (u[1:] + ".html")).write_text(page(p), encoding="utf-8", newline="\n")
        done.append(u)
    left = [f"/{f}/{x.stem}" for f in HUBS for x in sorted((ROOT / f).glob("*.html")) if x.stem != "index" and f"/{f}/{x.stem}" not in PAGES]
    if left:
        print("files here that are not part of this build, so do not publish this folder as it is:", left)
    if NOPIC:
        sys.exit(f"no picture for {sorted(set(NOPIC))}: run scripts/pages/stills.py")
    if NOFILE:
        sys.exit(f"no download files for {sorted(set(NOFILE))}: run scripts/pages/sheets.py")
    if BAD:
        sys.exit(f"links to pages that don't exist: {sorted(set(BAD))}")
    if LIVE:
        sm = ROOT / "sitemap.xml"
        s = re.sub(r"  <!-- search pages -->.*?<!-- /search pages -->\n", "", sm.read_text(encoding="utf-8"), flags=re.S)
        rows_ = "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.6</priority></url>\n" for u in done)
        sm.write_text(s.replace("</urlset>", f"  <!-- search pages -->\n{rows_}  <!-- /search pages -->\n</urlset>"), encoding="utf-8")
        lt = ROOT / "llms.txt"
        s = re.sub(r"\n## Search pages\n.*", "", lt.read_text(encoding="utf-8"), flags=re.S).rstrip("\n")
        lt.write_text(s + "\n\n## Search pages\n\n" + "".join(f"- [{plain(PAGES[u]['title'])}]({SITE}{u}): {PAGES[u]['desc']}\n" for u in PAGES), encoding="utf-8")
    print(f"{len(PAGES)} pages and {len(done) - len(PAGES)} hubs" + (" for go-live" if LIVE else " for preview"))


if __name__ == "__main__":
    main()
