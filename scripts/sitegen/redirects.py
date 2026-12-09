"""Every URL the old site ever served at the root: keep it, 301 it to the closest live page, or 410 it.

old_urls.txt is the frozen list. The .htaccess block between the markers is generated from decide(),
so the redirects and the tests share one source of truth. Run this file to rewrite the block.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # so `python scripts/sitegen/redirects.py` works
from sitegen import build  # noqa: E402

ROOT = build.ROOT
OLD_URLS = [u for u in (Path(__file__).with_name("old_urls.txt")).read_text(encoding="utf-8").split() if u]
PAIRS = ["home-services", "car-lots", "auto-repair", "auto-detailing", "salon-spa", "fitness", "real-estate",
         "medical-dental", "legal", "restaurants", "retail", "vet"]
BEGIN, END = "# BEGIN site-redesign-2026-12", "# END site-redesign-2026-12"

# Old scripts on origin/main that this branch deletes; the host never deletes files on deploy.
GONE_ASSETS = ["/assets/gap-quiz.js", "/assets/site.js"]

KEEP = {"/booking.html", "/googled4807f62c9c00ace.html"}

# Ordered: the first keyword hit wins.
KEYWORDS = [
    ("auto-detail", "auto-detailing"),
    ("auto-body|auto-repair|mobile-mechanic|tire|transmission", "auto-repair"),
    ("veterinar", "vet"),
    ("real-estate|realtor|mortgage|property-management", "real-estate"),
    ("attorney|lawyer|law-firm|-law|bankruptcy|criminal-defense|estate-planning|immigration|personal-injury", "legal"),
    ("dent|orthodont|chiropract|dermatolog|optomet|physical-therap|urgent-care", "medical-dental"),
    ("salon|barber|spa|massage|nail", "salon-spa"),
    ("gym|yoga|personal-trainer|fitness", "fitness"),
    ("restaurant|-bars", "restaurants"),
    ("retail", "retail"),
    ("appliance|electric|fence|floor|foundation|garage|general-contractor|handyman|home-inspect|clean|hvac|junk"
     "|landscap|locksmith|mover|moving|paint|pest|plumb|pool|pressure|roof|solar|tree|window", "home-services"),
]

_IND = "/industries/"
EXACT = {
    "industry-home-services": _IND + "home-services-crm.html",
    "industry-legal": _IND + "legal-crm.html",
    "industry-medical-dental": _IND + "medical-dental-crm.html",
    "industry-dental": _IND + "medical-dental-crm.html",
    "industry-real-estate": _IND + "real-estate-crm.html",
    "industry-realtor": _IND + "real-estate-crm.html",
    "industry-restaurants": _IND + "restaurants-crm.html",
    "industry-bars": _IND + "restaurants-crm.html",
    "industry-retail": _IND + "retail-crm.html",
    "industry-auto": "/industries.html",
    "industry-salon-spa-fitness": "/industries.html",
    "industry-custom": "/industries.html",
    "crm-by-industry": "/industries.html",
    **{f"solution-{s}": "/crm.html" for s in
       ("crm", "automation", "booking", "payments", "reviews", "marketing", "pos", "memberships")},
    "solution-ai-phone": "/phone.html",
    "solution-websites-seo": "/websites.html",
    "answers": "/faq.html",
    "why-us": "/about.html" if (ROOT / "about.html").is_file() else "/",
    **{s: "/pricing.html" for s in
       ("get-found-package", "get-found-plus", "custom-5-page-website", "one-page-website",
        "take-back-your-website", "website-tune-up", "one-time-services")},
    **{s: "/" for s in
       ("gap-finder-demo", "gap-map-demo", "leak-finder-demo", "leak-map-demo", "preview", "home-centered-review")},
    "dealers": _IND + "car-lots-crm.html",
    "alternatives": "/compare.html",
    "switching-from-hibu-thryv": "/compare.html",
    **{s: None for s in
       ("google-business-profile-fix", "map-pack-push", "review-reply-catch-up", "get-found-listing-reviews",
        "sample-report", "sample-seo-report.pdf", "business-photo-refresh")},
}

_CRM_FOR = re.compile(r"^(?:crm-for|for|marketing-for|automation-for|online-booking-for|review-software-for"
                      r"|best-crm-for)-(.+)$")
_CRM_ANY = re.compile(r"^(?:is-a-crm-worth-it-.+|what-crm-.+|real-estate-crm-cost)$")
_WEB_FOR = re.compile(r"^websites-seo-for-(.+)$|-website-cost$|^how-much-.+-website-costs$")


def pair_of(slug):
    for pattern, pair in KEYWORDS:
        if re.search(pattern, slug):
            return pair
    return None


def _pair_target(slug, text, suffix):
    pair = pair_of(text)
    if pair is None:
        raise ValueError(f"no industry pair for {slug}")
    return f"{_IND}{pair}-{suffix}.html"


def decide(path):
    name = path.lstrip("/")
    if name in build.PAGES or path in KEEP:
        return ("keep", None)
    slug = name[:-5] if name.endswith(".html") else name
    if slug in EXACT:
        t = EXACT[slug]
        return ("301", t) if t else ("410", None)
    if slug.startswith("answers-"):
        return ("301", "/faq.html")
    if re.search(r"-vs-|-alternative$", slug):
        return ("301", "/compare.html")
    if re.search(r"^ai-receptionist-|answering-service|ai-receptionist-cost", slug):
        return ("301", "/phone.html")
    m = _CRM_FOR.match(slug)
    if m:
        return ("301", _pair_target(slug, m.group(1), "crm"))
    if _CRM_ANY.match(slug):
        return ("301", _pair_target(slug, slug, "crm"))
    m = _WEB_FOR.search(slug)
    if m:
        return ("301", _pair_target(slug, m.group(1) or slug, "website"))
    return ("410", None)


def render_block():
    lines = [BEGIN]
    for u in sorted(OLD_URLS):
        kind, target = decide(u)
        if kind == "301":
            lines.append(f"Redirect 301 {u} {target}")
        elif kind == "410":
            lines.append(f"Redirect gone {u}")
    lines += [f"Redirect gone {a}" for a in GONE_ASSETS]
    lines += ["RedirectMatch gone ^/preview/", END]
    return "\n".join(lines)


def write_htaccess(path=ROOT / ".htaccess"):
    text = path.read_text(encoding="utf-8")
    block = render_block()
    if BEGIN in text:
        text = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    else:
        lines = text.rstrip("\n").split("\n")
        at = max(i for i, l in enumerate(lines) if l.startswith("RedirectMatch 404")) + 1
        lines[at:at] = ["", block]
        text = "\n".join(lines) + "\n"
    path.write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    write_htaccess()
