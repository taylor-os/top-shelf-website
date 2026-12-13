"""The animated heroes: the markup is the finished frame, and every timing lands inside its scene."""
import html
import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sitegen import build, check  # noqa: E402

PAGES = {"crm.html": 3, "websites.html": 3, "phone.html": 3, "ledgerpro.html": 3, "pricing.html": 2, "contact.html": 3}


@pytest.mark.parametrize("page", PAGES)
def test_hero_timings_and_final_frame(page):
    doc = check.read(page)
    parts = re.split(r'<div class="hs-st"(?: data-slug="[a-z-]+")? data-dur="([\d.]+)"(?: hidden)?>', doc)[1:]
    assert len(parts) // 2 == PAGES[page] and "assets/site/heroes.js" in doc and "assets/site/heroes.css" in doc
    for dur, body in zip(map(float, parts[::2]), parts[1::2]):
        body = body.split('class="hs-ctl"')[0]
        times = [float(x) for x in re.findall(r'data-(?:at|out|tap)="([\d.]+)"', body)]
        for raw in re.findall(r'data-(?:seq|cls)="([^"]+)"', body):
            times += [s[0] for s in json.loads(html.unescape(raw))]
        assert times and max(times) < dur, page
        for raw, shown in re.findall(r'data-seq="([^"]+)"[^>]*>([^<]*)<', body):
            assert json.loads(html.unescape(raw))[-1][1] == html.unescape(shown)


def test_hero_prices_come_from_the_plan():
    tiers = [str(t["price"]).lstrip("$") for t in build.C["pricing"]["plan"]["tiers"]]
    doc = check.read("pricing.html")
    hero = doc[doc.index('class="hs-seats"'):doc.index('class="hs-ctl"')]
    a, b = re.split(r'class="hs-seats">', hero)[-2:]
    adds = [str(build.ADDON[k]["price"]) for k in ("phone", "phone")] + ["35", str(build.ADDON["ledgerpro"]["price"]), build.SITE_PRICE.lstrip("$")]  # the line, the usage it includes, what the sample month used, the books, the website
    assert re.findall(r"\$(\d+)", check.visible_text(a)) == [tiers[0], tiers[0], *adds, tiers[0], tiers[0]]  # 10 people, the total before any are tapped, the add-ons, the button, then the next tab's "12 on the team, 10 log in? You pay $99."
    assert re.findall(r"\$(\d+)", check.visible_text(b)) == [tiers[1], tiers[1], *adds, tiers[1]]  # 12 people
    assert "Sample data" not in hero


def test_chat_hero_says_ai_and_needs_the_crm():
    doc = check.read("websites.html")
    hero = html.unescape(doc[doc.index("hs hs-web"):doc.index('id="just-a-website"')])
    assert hero.count("I'm the AI assistant") == 3 and hero.count("Add the CRM, from $99 a month, for AI chat") == 3 and hero.count("Add the CRM, $199 a month, for AI chat") == 3  # each team size, three trades
    assert hero.count("$499 site. AI chat comes with the CRM</span>") == 3  # what it rests on
    assert "The AI chat comes with the CRM, $99 a month for 1 to 10 people or $199 for 11 to 25" in hero and "works without it" in hero
