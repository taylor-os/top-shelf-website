"""The built search pages: every link lands, every page can be tracked and read by Google.  python -m pytest scripts/tests/test_search_pages.py"""
import html
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
FOLDERS = ("software", "answering", "web-design", "alternatives", "business-phone", "features", "guides", "templates", "bookkeeping")
PAGES = [f for d in FOLDERS for f in sorted((ROOT / d).glob("*.html"))]
MAIN = [f for f in ROOT.glob("*.html") if '<footer class="foot">' in f.read_text(encoding="utf-8")]


def lands(url, base):
    p = url.split("#")[0].split("?")[0]
    if not p:
        return True
    f = ROOT / p.lstrip("/") if p.startswith("/") else base.parent / p
    return f.is_file() or (f / "index.html").is_file() or f.with_name(f.name + ".html").is_file()


@pytest.mark.parametrize("f", PAGES + MAIN, ids=lambda f: str(f.relative_to(ROOT)))
def test_links_land(f):
    s = f.read_text(encoding="utf-8")
    urls = re.findall(r'(?:href|src|data-src)="([^"]+)"', s)
    bad = [html.unescape(u) for u in urls if not re.match(r"(https?:|tel:|sms:|mailto:|data:|//)", u) and not lands(html.unescape(u), f)]
    assert not bad
    for u, frag in re.findall(r'href="(/[^"#?]*)(?:\?[^"#]*)?#([^"]+)"', s):  # jumps on a main page exist
        t = ROOT / (u.lstrip("/") or "index.html")
        if t.name == "site.html":  # the sample picks its business by this word
            assert re.search(rf"\n{frag}:{{(y:'\w+',)?n:", t.with_name("site.js").read_text(encoding="utf-8")), frag
            continue
        if t.is_file():
            assert f'id="{frag}"' in t.read_text(encoding="utf-8"), f"{u}#{frag}"


@pytest.mark.parametrize("f", PAGES, ids=lambda f: str(f.relative_to(ROOT)))
def test_page(f):
    s, u = f.read_text(encoding="utf-8"), "/" + str(f.relative_to(ROOT)).replace("\\", "/")
    u = u.replace("/index.html", "/").removesuffix(".html")
    assert s.count("<h1") == 1 and s.count("<title>") == 1
    assert "G-4QCCJ3HP11" in s and "/assets/events.js" in s and "/assets/site/concierge.js" in s
    assert f'<link rel="canonical" href="https://www.topshelfsolutions.io{u}">' in s
    assert not re.search(r"[–—]", re.sub(r"<script.*?</script>", "", s, flags=re.S).split("<main")[1].split("</main>")[0])
    ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)[1])
    kinds = {x["@type"]: x for x in ld["@graph"]}
    assert "BreadcrumbList" in kinds
    if f.stem != "index":
        assert len(kinds["FAQPage"]["mainEntity"]) == len(re.findall(r'class="h-qa[ "]', s)) >= 6
        inner = set(re.findall(r'href="(/(?:%s)/[a-z0-9-]+)"' % "|".join(FOLDERS), s.split("<main")[1].split("</main>")[0]))
        assert len(inner) >= 8, f"only {len(inner)} links to other search pages"
    assert not re.search(r"\*\*(?!\d\d\*)", s) and "[[" not in s.split("<main")[1].split("</main>")[0]


def test_every_page_is_linked_from_three_others():
    inb = {}
    for f in PAGES:
        for u in set(re.findall(r'href="(/[a-z-]+/[a-z0-9-]+)"', f.read_text(encoding="utf-8").split("<main")[1].split("</main>")[0])):
            inb.setdefault(u, set()).add(f)
    few = [str(f.relative_to(ROOT)) for f in PAGES if f.stem != "index" and len(inb.get("/" + str(f.relative_to(ROOT)).replace("\\", "/")[:-5], ())) < 4]
    assert not few


def test_home_headline_is_in_the_page():
    """The hero is drawn by a script; the same words must also be in the html, once."""
    s = (ROOT / "index.html").read_text(encoding="utf-8")
    intro = json.JSONDecoder().raw_decode(s[s.index("window.HERO=") + 12:])[0]["intro"]
    said = s[s.index('class="vt-said"'):].split("</section>")[0]
    assert s.count("<h1") == 1
    assert all(intro[k] in said for k in ("h1", "price", "lede"))
