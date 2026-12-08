import re
from pathlib import Path

import pytest

from sitegen import build, check

PENDING = {"phone.html", "ledgerpro.html", "faq.html", "terms.html"}  # each later task deletes its entry


def norm(h):
    return re.split(r"[?#]", re.sub(r"^(\.\./)+", "", h))[0]


def test_every_page_built():
    assert [p for p in check.page_paths() if not (build.ROOT / p).is_file()] == []


@pytest.mark.parametrize("path", check.page_paths())
def test_shell(path):
    s = check.read(path)
    nav = re.search(r'<nav class="nav"[^>]*>(.*?)</nav>', s, re.S).group(1)
    menu = re.search(r'<nav id="menu"[^>]*>(.*?)</nav>', s, re.S).group(1)
    want = [h for h, _ in build.NAV]
    assert [norm(h) for h in re.findall(r'href="([^"]+)"', nav) if not h.startswith("http")] == want
    menu_links = re.findall(r'href="([^"]+)"', menu)
    assert [norm(h) for h in menu_links[:7]] == want
    assert menu_links[7] == build.LOGIN
    assert re.fullmatch(r"(\.\./)?contact\.html\?want=crm", menu_links[8]) and len(menu_links) == 9
    assert 'class="theme-btn"' in menu and ">Try the CRM<" in menu
    assert build.LOGIN in s
    assert re.search(r'class="btn btn-main btn-sm" href="(\.\./)?contact\.html\?want=crm">Try the CRM<', s)
    assert 'aria-controls="menu"' in s and 'aria-expanded="false"' in s
    assert build.GA_ID in s and "assets/events.js" in s
    canon = build.SITE + ("/" if path == "index.html" else "/booking" if path == "booking.html" else "/" + path)
    assert f'<link rel="canonical" href="{canon}">' in s
    assert ("noindex" in s) == (path == "thank-you.html")
    for gone in ("concept-tag", "bg-pick", "Concept B", "design preview"):
        assert gone not in s


@pytest.mark.parametrize("path", check.page_paths())
def test_footer(path):
    foot = re.search(r'<footer class="foot">(.*?)</footer>', check.read(path), re.S).group(1)
    for text in ("(469) 833-3033", "contact@topshelfsolutions.io", "DFW"):
        assert text in foot
    for href in ("crm.html", "websites.html", "phone.html", "ledgerpro.html", "industries.html",
                 "compare.html", "faq.html", "privacy.html", "terms.html"):
        assert href in foot
    assert ("about.html" in foot) == (build.ROOT / "about.html").is_file()


def test_internal_links_resolve():
    # every href/src outside <script> resolves on disk (query and #fragment stripped) or is in PENDING
    missing = []
    for path in check.page_paths():
        page = re.sub(r"<script\b.*?</script>", "", check.read(path), flags=re.S)
        refs = re.findall(r'\b(?:href|src)="([^"]*)"', page)
        assert refs, path
        for ref in refs:
            if re.match(r"(https?:|mailto:|tel:|sms:|data:|//)", ref):
                continue
            target = re.split(r"[?#]", ref)[0]
            if not target:
                continue
            found = (build.ROOT / path).parent / target
            rel = found.resolve().relative_to(build.ROOT.resolve()).as_posix()
            if not found.is_file() and rel not in PENDING:
                missing.append(f"{path} -> {ref}")
    assert missing == []


def test_get_a_website_buttons_tick_the_website_box():
    seen = 0
    for path in check.page_paths():
        for href, text in re.findall(r'<a [^>]*href="([^"]*)"[^>]*>([^<]*)</a>', check.read(path)):
            if text.startswith("Get a website"):
                seen += 1
                assert href.endswith("contact.html?want=website"), (path, href)
    assert seen > 0


def test_build_is_current(tmp_path):
    written = build.main(tmp_path)
    assert [p for p in written if (tmp_path / p).read_bytes() != (build.ROOT / p).read_bytes()] == []


def test_visible_text_breaks_at_blocks_and_keeps_alt_and_meta():
    html_ = ('<meta name="description" content="A &amp; B"><p>One</p><ul><li>Two</li><li>Three</li></ul>'
             '<script>var x = "ignored";</script><img alt="Pic"> tail')
    text = check.visible_text(html_)
    assert check.sentences(text) == ["One", "Two", "Three", "tail", "A & B", "Pic"]


def test_js_strings_strips_comments_but_keeps_urls():
    js = 'var u = "https://x.io/a"; // note\n/* block */ var v = 1;'
    assert check.js_strings(js).replace(" ", "") == 'varu="https://x.io/a";\nvarv=1;'
