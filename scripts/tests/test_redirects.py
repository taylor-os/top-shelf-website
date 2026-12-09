"""Old URLs: every one is kept, 301s to a live page, or 410s; the old site and its generators are gone."""
import re

import pytest

from sitegen import redirects as r, build, check

ROOT = build.ROOT


def parse_mod_alias(path):
    rules = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"(Redirect|RedirectMatch)\s+(?:\d+|gone)\s+(\S+)", line)
        if m:
            rules.append((m.group(1), m.group(2)))
    return rules


def matches(rule, url):
    kind, src = rule
    if kind == "RedirectMatch":
        return re.search(src, url) is not None
    return url == src or url.startswith(src.rstrip("/") + "/")


def test_every_old_url_decided():
    for u in r.OLD_URLS:
        assert r.decide(u)[0] in {"keep", "301", "410"}, u


def test_disk_matches_decisions():
    for u in r.OLD_URLS:
        assert (ROOT / u.lstrip("/")).exists() == (r.decide(u)[0] == "keep"), u


def test_targets_are_live_pages():
    for u in r.OLD_URLS:
        kind, t = r.decide(u)
        if kind == "301":
            assert "#" not in t
            page = t.lstrip("/") or "index.html"
            assert page in check.page_paths(), (u, t)


@pytest.mark.parametrize("old,want", [
    ("/for-hvac-companies.html", ("301", "/industries/home-services-crm.html")),
    ("/crm-for-dentists.html", ("301", "/industries/medical-dental-crm.html")),
    ("/is-a-crm-worth-it-for-a-dental-office.html", ("301", "/industries/medical-dental-crm.html")),
    ("/dentist-website-cost.html", ("301", "/industries/medical-dental-website.html")),
    ("/estate-planning-attorney-website-cost.html", ("301", "/industries/legal-website.html")),
    ("/med-spa-website-cost.html", ("301", "/industries/salon-spa-website.html")),
    ("/commercial-real-estate-website-cost.html", ("301", "/industries/real-estate-website.html")),
    ("/barbershop-answering-service-cost.html", ("301", "/phone.html")),
    ("/ai-receptionist-for-gyms.html", ("301", "/phone.html")),
    ("/ai-receptionist-vs-answering-service.html", ("301", "/compare.html")),
    ("/jobber-alternative.html", ("301", "/compare.html")),
    ("/solution-websites-seo.html", ("301", "/websites.html")),
    ("/answers-crm.html", ("301", "/faq.html")),
    ("/dealers.html", ("301", "/industries/car-lots-crm.html")),
    ("/how-do-plumbers-get-more-customers.html", ("410", None)),
    ("/sample-seo-report.pdf", ("410", None)),
    ("/googled4807f62c9c00ace.html", ("keep", None)),
    ("/index.html", ("keep", None)),
])
def test_known_decisions(old, want):
    assert r.decide(old) == want


def test_why_us():
    assert r.decide("/why-us.html") == ("301", "/about.html" if (ROOT / "about.html").is_file() else "/")


def test_few_go_home():
    assert sum(1 for u in r.OLD_URLS if r.decide(u) == ("301", "/")) <= 7


def test_htaccess_block_is_generated():
    text = (ROOT / ".htaccess").read_text(encoding="utf-8")
    assert r.render_block() in text
    assert "BEGIN crm-website-focus" not in text and "/for-$1.html" not in text


def test_no_rule_hits_a_live_page():
    rules = parse_mod_alias(ROOT / ".htaccess")
    for p in check.page_paths() + ["booking"]:
        url = "/" + p
        hit = [x for x in rules if matches(x, url)]
        assert hit == [], (url, hit)


def test_old_generators_gone():
    pats = ["generate_*.py", "colony_specs_*.py", "pillar_specs_*.py", "vs_specs_*.py", "specs_*.py",
            "corpus_specs.py", "wire_*.py", "focus_*.py", "swap_popup.py", "build_site_update.py"]
    assert [f for pat in pats for f in (ROOT / "scripts").glob(pat)] == []
    assert not (ROOT / "preview").exists() and not (ROOT / "scripts" / "concepts").exists()


def test_robots():
    t = (ROOT / "robots.txt").read_text()
    assert "Disallow: /demo/" in t and "preview" not in t and "Sitemap: https://www.topshelfsolutions.io/sitemap.xml" in t


@pytest.mark.parametrize("path", ["/assets/gap-quiz.js", "/assets/site.js"])
def test_deleted_scripts_are_gone(path):
    assert f"Redirect gone {path}" in r.render_block().splitlines()
