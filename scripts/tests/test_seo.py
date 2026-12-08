"""JSON-LD, llms.txt and the sitemap: they describe only the four products, and match the pages."""
import html
import json
import re

from build_sitemap import entries  # noqa: F401  (scripts/ is on sys.path via conftest)
from sitegen import build, check

ROOT = build.ROOT
SITE = build.SITE
PRICE_KEYS = {"price", "lowPrice", "highPrice"}


def blocks(p):
    return [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', check.read(p), re.S)]


def walk_prices(node):
    """Every price / lowPrice / highPrice value under node, with "$" and ".00" stripped."""
    out = []
    if isinstance(node, dict):
        for k, v in node.items():
            if k in PRICE_KEYS:
                out.append(re.sub(r"\.00$", "", str(v).lstrip("$")))
            else:
                out += walk_prices(v)
    elif isinstance(node, list):
        for v in node:
            out += walk_prices(v)
    return out


def find_type(node, t):
    """Every dict under node whose @type is t, in document order."""
    out = []
    if isinstance(node, dict):
        if node.get("@type") == t:
            out.append(node)
        for v in node.values():
            out += find_type(v, t)
    elif isinstance(node, list):
        for v in node:
            out += find_type(v, t)
    return out


def test_jsonld_parses_and_prices():
    for p in check.page_paths():
        bs = blocks(p)
        assert bs, p
        for b in bs:
            prices = walk_prices(b)
            assert set(prices) <= {"99", "199", "50", "499"}, (p, prices)
            assert "Signature" not in json.dumps(b) and "audit" not in json.dumps(b).lower()
    assert {"99", "199", "50", "499"} <= set(walk_prices(blocks("pricing.html")))


def test_every_page_has_a_breadcrumb():
    for p in check.page_paths():
        assert any(find_type(b, "BreadcrumbList") for b in blocks(p)), p


def test_home_has_organization_and_website():
    bs = blocks("index.html")
    org = next(o for b in bs for o in find_type(b, "Organization"))
    assert org["@id"] == SITE + "/#business" and org["telephone"] == "+14698333033" and org["areaServed"] == "US"
    assert org["email"] == build.B["email"] and org["url"] == SITE
    assert any(find_type(b, "WebSite") for b in bs)


def test_phone_offer_carries_overage_note():
    phone = next(pr for b in blocks("pricing.html") for pr in find_type(b, "Product") if pr["name"] == "Top Shelf Phone")
    assert re.search(r"overage|over \$99", json.dumps(phone))


def test_faq_jsonld_matches_page():
    faq = next(b for b in blocks("faq.html") if "FAQPage" in json.dumps(b))
    assert [q["name"] for q in find_type(faq, "Question")] == [html.unescape(q) for q in re.findall(r"<summary>(.*?)</summary>", check.read("faq.html"))]


def test_llms():
    t = (ROOT / "llms.txt").read_text(encoding="utf-8")
    for price in ("$99", "$199", "$50", "$499"):
        assert price in t
    assert re.search(r"overage|over \$99", t)
    urls = re.findall(r"\((https://www\.topshelfsolutions\.io/[^)]*)\)", t)
    assert urls
    for url in urls:
        path = url.split(".io/")[1] or "index.html"
        assert path in check.page_paths() or path == "booking", url
    assert SITE + "/booking" in t and "thank-you" not in t


def test_sitemap_is_exactly_the_site():
    locs = re.findall(r"<loc>([^<]+)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))
    want = {SITE + "/" if p == "index.html" else SITE + "/booking" if p == "booking.html" else f"{SITE}/{p}"
            for p in check.page_paths() if p != "thank-you.html"}
    assert set(locs) == want and len(locs) == len(want)


def test_website_machine_text_ties_crm_link_to_having_the_crm():
    line = next(ln for ln in (ROOT / "llms.txt").read_text(encoding="utf-8").splitlines() if ln.startswith("- [Website]"))
    prod = next(pr for b in blocks("pricing.html") for pr in find_type(b, "Product") if pr["name"] == "Website")
    for text in (line.split(" Price:")[0], prod["description"]):
        assert "sends every request" not in text
        assert re.search(r"with the CRM, every request", text)
        assert not re.search(r"(?<!with )the CRM", text), text
