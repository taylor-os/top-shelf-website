"""The animated heroes: the markup is the finished frame, and every timing lands inside its scene."""
import html
import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sitegen import build, check  # noqa: E402

PAGES = {"crm.html": 2, "websites.html": 2, "phone.html": 1, "ledgerpro.html": 1, "pricing.html": 1, "contact.html": 1}


@pytest.mark.parametrize("page", PAGES)
def test_hero_timings_and_final_frame(page):
    doc = check.read(page)
    parts = re.split(r'<div class="hs-st" data-dur="([\d.]+)"(?: hidden)?>', doc)[1:]
    assert len(parts) // 2 == PAGES[page] and "assets/site/heroes.js" in doc and "assets/site/heroes.css" in doc
    for dur, body in zip(map(float, parts[::2]), parts[1::2]):
        body = body.split('class="hs-ctl"')[0]
        times = [float(x) for x in re.findall(r'data-(?:at|out|tap)="([\d.]+)"', body)]
        for raw in re.findall(r'data-(?:seq|cls|num)="([^"]+)"', body):
            times += [s[0] for s in json.loads(html.unescape(raw))]
        assert times and max(times) < dur, page
        for raw, shown in re.findall(r'data-seq="([^"]+)"[^>]*>([^<]*)<', body):
            assert json.loads(html.unescape(raw))[-1][1] == html.unescape(shown)


def test_hero_prices_come_from_the_plan():
    tiers = [str(t["price"]).lstrip("$") for t in build.C["pricing"]["plan"]["tiers"]]
    doc = check.read("pricing.html")
    hero = doc[doc.index('class="hs-price"'):doc.index('class="hs-ctl"')]
    assert re.findall(r"\$(\d+)", hero) == tiers[:2]


def test_chat_hero_says_ai_and_needs_the_crm():
    doc = check.read("websites.html")
    hero = html.unescape(doc[doc.index("hs hs-web"):doc.index('id="just-a-website"')])
    assert hero.count("I'm the AI assistant") == 2 and hero.count("With the CRM") == 2
    assert "The AI chat comes with the CRM" in hero and "works without it" in hero
