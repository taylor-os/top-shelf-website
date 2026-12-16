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
    assert re.findall(r"\$(\d+)", check.visible_text(a)) == [tiers[0], tiers[0], *adds, tiers[0], adds[-1], tiers[0]]  # 10 people, the total before any are tapped, the add-ons, the button, "Just the website?" under it, then the next tab's "12 on the team, 10 log in? You pay $99."
    assert re.findall(r"\$(\d+)", check.visible_text(b)) == [tiers[1], tiers[1], *adds, tiers[1], adds[-1]]  # 12 people
    assert "Sample data" not in hero


def test_chat_hero_says_ai_and_needs_the_crm():
    doc = check.read("websites.html")
    hero = html.unescape(doc[doc.index("hs hs-web"):doc.index('id="just-a-website"')])
    assert hero.count("I'm the AI assistant") == 3 and hero.count("Add the CRM, from $99 a month, for AI chat") == 3 and hero.count("Add the CRM, $199 a month, for AI chat") == 3  # each team size, three trades
    assert hero.count("$499 site. AI chat comes with the CRM</span>") == 3  # what it rests on
    assert "The AI chat comes with the CRM, $99 a month for 1 to 10 people or $199 for 11 to 25" in hero and "works without it" in hero


@pytest.mark.parametrize("page", PAGES)
def test_saved_frame_is_the_last_frame(page):
    """Without motion or JavaScript a visitor sees the saved markup, so it needs every class the animation ends with."""
    body = (Path(build.__file__).resolve().parents[2] / page).read_text(encoding="utf-8")
    wrong = []
    for tag in re.findall(r"<[a-z0-9]+\b[^>]*\bdata-cls=[^>]*>", body):
        cls = re.search(r'\sclass="([^"]*)"|\sclass=([\w-]+)', tag)
        have = set((cls[1] or cls[2]).split()) if cls else set()
        if "tmp" in have:
            continue  # gone by then
        runs = json.loads(html.unescape(re.search(r'data-cls="([^"]*)"', tag)[1]))
        ends = {c for _, c, *until in runs if not until or until[0] >= 1e8}
        wrong += [(c, "missing", tag[:140]) for c in ends - have]
        wrong += [(c, "left on", tag[:140]) for c in {r[1] for r in runs} - ends if c in have]
    assert not wrong, wrong


def test_one_phone_and_one_laptop_everywhere():
    """Every scene uses the site's own two frames, and no page sets a phone width of its own (only the thumbnails in cards are smaller)."""
    root = Path(build.__file__).resolve().parents[2]
    for page in ("crm.html", "websites.html", "phone.html", "ledgerpro.html"):
        body = (root / page).read_text(encoding="utf-8")
        scenes = body.split('class="hs-st"')[1:]
        assert len(scenes) == 3, page
        for x in scenes:
            x = x.split('class="hs-ctl"')[0]
            assert x.count('class="phone-body"') == 1 and x.count('class="lap-screen"') == 1 and x.count('class="lap-base"') == 1, page
    css = "".join((root / "assets/site" / f).read_text(encoding="utf-8") for f in ("style.css", "classic.css", "heroes.css"))
    own = [m[0] for m in re.finditer(r"([^{}]*\.(?:dev|sc|hero)-phone\s*)\{[^}]*(?<![-\w])width:(?!var\(--dp\))[^}]*\}", css)]
    own = [x for x in own if not re.search(r"\.fan |data-sh|data-ly=", x)]  # the old looks nothing on the site uses
    assert not own, own
