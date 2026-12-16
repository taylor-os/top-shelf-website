"""Page checks, one block per built page. Task 3: the home page."""
import html
import json
import re
from pathlib import Path

import pytest

from sitegen import build, check

PER_LINE = re.compile(r"\$99\b.*\bper (phone )?line\b|\bper (phone )?line\b.*\$99\b", re.S | re.I)
OVERAGE = re.compile(r"overage|over \$99", re.I)


def section(path, sid):
    """The <section ... id="sid">...</section> markup of a page."""
    m = re.search(rf'<section\b[^>]*\bid="{re.escape(sid)}"[^>]*>.*?</section>', check.read(path), re.S)
    assert m, f"{path} has no section #{sid}"
    return m.group(0)


def ids(path):
    return re.findall(r'<section[^>]* id="([^"]+)"', check.read(path))


def pbox_markup(sec):
    """The four price boxes of a pricing summary, one string each (the CRM box holds nested <li> tiers)."""
    return ['<li class="pcard pbox' + b for b in sec.split('<li class="pcard pbox')[1:]]


def phone_price_without_overage(html):
    """Every <li> or <p> that shows the $99 per-line phone price must carry the overage note (F6)."""
    return [check.visible_text(m.group(0)) for m in re.finditer(r"<(li|p)\b.*?</\1>", html, re.S)
            if PER_LINE.search(check.visible_text(m.group(0))) and not OVERAGE.search(check.visible_text(m.group(0)))]


def test_home_sections_in_order():
    want = ["products", "crm", "fit", "pairs", "switch", "costs", "team", "setup", "pricing", "faq"]
    assert [i for i in ids("index.html") if i in want] == want


def test_home_four_products():
    sec = section("index.html", "products")
    cards = re.findall(r'<li class="sl-card\b.*?</li>', sec, re.S)
    assert [re.search(r'href="([^"]+)"', c).group(1) for c in cards] == ["crm.html", "websites.html", "phone.html", "ledgerpro.html"]
    for c, price in zip(cards, ["$99", "$499", "$99", "$50"]):
        assert price in check.visible_text(c)
    for c in cards[2:]:
        assert "add to your crm" in check.visible_text(c).lower()
    for c in cards[:2]:
        assert "add to your crm" not in check.visible_text(c).lower()


def test_product_prices_have_one_source():
    """products[] carries no price of its own: it is read from pricing.* (F9)."""
    addons = {a["key"]: a for a in build.C["pricing"]["addons"]}
    assert [a["key"] for a in build.C["pricing"]["addons"]] == ["phone", "ledgerpro"]
    assert (addons["phone"]["price"], addons["ledgerpro"]["price"]) == (99, 50)
    assert "phone_line" not in build.C["pricing"]
    by_key = {p["key"]: p for p in build.C["products"]}
    assert [p["key"] for p in build.C["products"]] == ["crm", "website", "phone", "ledgerpro"]
    assert [by_key[k]["addon"] for k in ("crm", "website", "phone", "ledgerpro")] == [False, False, True, True]
    assert by_key["phone"]["price"] == addons["phone"]["label"] and by_key["ledgerpro"]["price"] == addons["ledgerpro"]["label"]
    assert by_key["crm"]["price"] == build.C["pricing"]["plan"]["tiers"][0]["price"]
    assert by_key["website"]["price"] == build.C["pricing"]["website"]["price"]


def test_home_industries_strip():
    sec = section("index.html", "pairs")
    assert len(re.findall(r'<li class="pair[ "]', sec)) == 12      # the "Everyone else" card is not one of the 12 (F17)
    assert len(re.findall(r'<li class="else-card\b', sec)) == 1
    assert 'href="industries.html#your-business"' in sec and "$99" in check.visible_text(sec)
    assert "everyone else" in check.visible_text(sec).lower()


def test_home_how_it_fits_and_setup():
    fit = check.visible_text(section("index.html", "fit")).lower()
    assert [fit.index(w) for w in ("website", "calls and texts", "booked and paid", "ledgerpro")] == sorted(
        fit.index(w) for w in ("website", "calls and texts", "booked and paid", "ledgerpro"))
    setup = check.visible_text(section("index.html", "setup")).lower()
    for phrase in ("free setup", "import your customers", "keep your number or get a new one"):
        assert phrase in setup


def test_home_cost_example():
    sec = section("index.html", "costs")
    assert "$198" in check.visible_text(sec) and 'href="compare.html"' in sec


def test_home_pricing_summary():
    sec = section("index.html", "pricing")
    boxes = pbox_markup(sec)
    heads = [check.visible_text(re.search(r"<h3>.*?</h3>", b, re.S).group(0)) for b in boxes]
    assert [h.split(" $")[0] for h in heads] == ["Top Shelf CRM", "Top Shelf Phone", "LedgerPro", "Professional website"]
    crm = check.visible_text(boxes[0])
    for t in ("$99", "1 to 10 users", "$199", "11 to 25 users", "Call for pricing"):
        assert t in crm
    assert "$99" in heads[1] and "$50" in heads[2] and "$499" in heads[3]
    assert 'href="pricing.html"' in sec
    for t in build.C["pricing"]["terms"]:
        assert t in check.visible_text(sec)


def test_home_has_no_website_split_or_phone_section():
    assert "phone" not in ids("index.html") and 'class="fan"' not in check.read("index.html")


def test_phone_price_always_has_overage_note():
    """F6: the home phone card, the pricing summary and every other $99-per-line line say 'overage'."""
    html = check.read("index.html")
    assert phone_price_without_overage(html) == []
    for pg in ("crm.html", "websites.html"):                        # pages that still use the older pricing block
        assert OVERAGE.search(check.visible_text(section(pg, "pricing"))), pg
    card = re.search(r'<li class="sl-card[^"]*">(?:(?!</li>).)*phone\.html.*?</li>', html, re.S).group(0)
    assert PER_LINE.search(check.visible_text(card)) and OVERAGE.search(check.visible_text(card))
    box = pbox_markup(section("index.html", "pricing"))[1]
    assert PER_LINE.search(check.visible_text(box)) and "overage" in box


def test_overage_checker_flags_a_bare_phone_price():
    assert phone_price_without_overage("<li><h3>Phone</h3><b>$99</b> a month per line</li>") != []
    assert phone_price_without_overage("<li><b>$99</b> a month per line. Anything over is billed as overage.</li>") == []


def test_crm_bundle_choices():
    sec = section("crm.html", "bundle")
    t = check.visible_text(sec)
    assert "$99" in t and "per line" in t and "extension" in t.lower() and "$50" in t
    for href in ("phone.html", "ledgerpro.html", "pricing.html"):
        assert f'href="{href}"' in sec
    assert 'id="your-business"' in check.read("crm.html")
    incl = check.visible_text(section("crm.html", "plan"))
    assert "AI receptionist" not in incl


def test_crm_bundle_phone_choice_carries_overage_note():
    """F6: the bundle's phone choice shows the exact overage sentence, and the whole page has no bare phone price."""
    assert build.ADDON["phone"]["overage"] in check.visible_text(section("crm.html", "bundle"))
    assert phone_price_without_overage(check.read("crm.html")) == []


def test_websites_paths():
    s = check.read("websites.html")
    t = check.visible_text(s).lower()
    assert 'href="contact.html?want=website"' in section("websites.html", "just-a-website")
    with_crm = section("websites.html", "with-crm")
    assert 'href="contact.html?want=crm"' in with_crm or "crm.html" in with_crm
    own = check.visible_text(section("websites.html", "ownership")).lower()
    assert "you own" in own and "upkeep" in own and "set" in own
    assert "is there a monthly fee for the website?" in t
    # F7: the facts-backed "isn't an ongoing SEO service" line may stay; only the FAQ question is flag-gated
    assert ("do you do ongoing seo?" in t) == build.C["websites"]["show_ongoing_seo_answer"]
    assert len(re.findall(r'<li class="site\b', section("websites.html", "samples"))) == 13
    assert any("ai chat" in x.lower() and "book" in x.lower() for x in check.sentences(check.visible_text(s)))


def test_websites_ownership_terms_and_standalone():
    s = check.read("websites.html")
    own = check.visible_text(section("websites.html", "ownership"))
    assert "directly" in own and "go over the website terms" in own and "monthly fee to Top Shelf" in own
    assert "on its own" in check.visible_text(section("websites.html", "just-a-website"))
    assert "needs the phone line" in check.visible_text(section("websites.html", "with-crm"))
    assert phone_price_without_overage(s) == []
    assert 'id="faq"' in s and "Who handles the domain" not in s


# ---------- Task 6: the phone page ----------

PHONE_FEATURES = ["access", "numbers", "groups", "flows", "caller", "hours", "voicemail", "blocked",
                  "calling", "transfer", "texts", "usage", "ai-receptionist", "ai-booking", "desk-phones"]


def test_phone_page():
    s = check.read("phone.html")
    t = check.visible_text(s).lower()
    for key in PHONE_FEATURES:
        assert f'id="f-{key}"' in s
    for phrase in ("$99", "per line", "extension", "only with the top shelf crm", "port", "new number",
                   "no setup fee", "overage", "usage", "keypad", "emergency"):
        assert phrase in t, phrase
    assert "telnyx.com/pricing" in s and "prices read" in t
    assert not re.search(r"\b(fax|video calls?|international|barge|queues?|911|analytics)\b", t)
    assert not re.search(r"yealink|grandstream|polycom|cisco|poly\b|ooma|ringcentral", t)


def test_phone_features_in_order_and_filled():
    s = check.read("phone.html")
    assert re.findall(r'<article class="inc[^"]*" id="f-([a-z-]+)"', s) == PHONE_FEATURES
    for key in PHONE_FEATURES:
        art = re.search(rf'<article[^>]*id="f-{key}".*?</article>', s, re.S).group(0)
        assert "<h3>" in art and len(re.findall(r"<li\b", art)) >= 3, key


def test_phone_hero_and_price_sentences():
    hero = check.visible_text(section("phone.html", "hero"))
    assert "One business number for your whole team" in hero and "another number is another $99" in hero
    assert "one line covers a team with several extensions" in hero.lower()
    assert build.ADDON["phone"]["overage"] in check.visible_text(check.read("phone.html"))
    assert phone_price_without_overage(check.read("phone.html")) == []
    price = check.visible_text(section("phone.html", "price"))
    for phrase in ("No setup fee", "usage page", "Keep your number or get a new one", "texting registration"):
        assert phrase in price, phrase


def test_phone_rate_table_is_the_cited_compare_table():
    sec = section("phone.html", "rates")
    pl = build.C["compare"]["phone_line"]
    assert sec.count("<tr>") == len(pl["rows"]) + 1
    for row in pl["rows"]:
        assert row[3] in sec and check.visible_text(row[1]) in check.visible_text(sec)
    t = check.visible_text(sec)
    assert f'Prices read {pl["read"]}' in t
    assert all(x in t for x in pl["examples"]) and pl["note"] in t


def test_phone_only_with_crm_faq_and_cta():
    s = check.read("phone.html")
    assert 'href="crm.html"' in section("phone.html", "only-with-crm")
    faq = check.visible_text(re.search(r'<section[^>]* id="faq".*?</section>', s, re.S).group(0))
    assert "isn't for emergency calls" in faq and "never transfers" in faq
    assert len(re.findall(r'href="contact\.html\?want=crm,phone"', s)) >= 2
    assert 'href="contact.html?want=crm"' in s       # the shared header button is unchanged


def test_phone_ai_never_transfers_on_request():
    ai = check.visible_text(re.search(r'<article[^>]*id="f-ai-receptionist".*?</article>', check.read("phone.html"), re.S).group(0))
    assert "It never transfers the call because a caller asked" in ai
    assert "Only a caller who presses an extension on the keypad reaches a person" in ai


# ---------- Task 7: the LedgerPro page ----------

def test_ledgerpro_page():
    s = check.read("ledgerpro.html")
    t = check.visible_text(s).lower()
    assert "$50" in t and "crm" in t
    assert any("quickbooks" in x and re.search(r"\bno\b|doesn't|does not", x) for x in check.sentences(t))
    assert any("tax advice" in x and "not" in x for x in check.sentences(t))
    feed = check.visible_text(section("ledgerpro.html", "feed")).lower()
    for p in build.PAIRS:
        assert p["industry_label"].lower() not in feed
    assert "dealer" not in feed and "fills itself" not in t
    assert ('id="features"' in s) == bool(build.C["ledgerpro"]["features"])
    assert 'href="contact.html?want=crm,ledgerpro"' in s


LP_APPROVED = ("double-entry", "bank", "reconcil", "receipt", "invoice", "mileage", "1099 center", "tax center",
               "read-only", "more than one company", "two-step", "audit log", "backup")  # Taylor, 2026-12-09


def test_ledgerpro_feed_named_without_coming_soon():
    """Only the approved feature list (2026-12-09), each with its + panel. Taylor 2026-12-09: never say LedgerPro is coming soon or rolling out."""
    feats = check.visible_text(section("ledgerpro.html", "features")).lower()
    for w in LP_APPROVED:
        assert w in feats, w
    assert ids("ledgerpro.html") == ["hero", "feed", "features", "isnt", "connects", "faq"]
    assert [p["key"] for p in build.PANELS["ledgerpro"]] == [f["key"] for f in build.C["ledgerpro"]["features"]]
    feed = check.visible_text(section("ledgerpro.html", "feed")).lower()
    assert "crm feed" in feed
    for pg in ("ledgerpro.html", "faq.html"):
        assert not re.search(r"being built|rolling out|coming soon", check.visible_text(check.read(pg)).lower()), pg
    assert not re.search(r"\b(is live|goes live|automatic(ally)?|fills? itself)\b", check.visible_text(check.read("ledgerpro.html")).lower())


def test_ledgerpro_is_add_on_only_and_price_has_one_source():
    t = check.visible_text(check.read("ledgerpro.html"))
    assert "isn't sold on its own" in t and build.ADDON["ledgerpro"]["label"] in t
    assert 'href="contact.html?want=crm"' in check.read("ledgerpro.html")  # the shared header button is unchanged
    assert len(re.findall(r'href="contact\.html\?want=crm,ledgerpro"', check.read("ledgerpro.html"))) >= 2


# ---------- Task 8: industries hub, picker, pair pages, dealer walkthrough ----------

def test_industries_picker():
    s = check.read("industries.html")
    grp = re.search(r'role="radiogroup".*?</div>', s, re.S).group(0)
    chips = re.findall(r'<button[^>]*role="radio"[^>]*>', grp)
    assert len(chips) == 12 and 'aria-checked="true"' in chips[0]
    assert all('aria-checked="false"' in c for c in chips[1:])
    for c in chips:
        pics = json.loads(html.unescape(re.search(r'data-pics="([^"]+)"', c).group(1)))  # website, CRM, then both on a phone
        assert len(pics) == 4
        for src, srcset in pics:
            names = [src] + [x.split()[0] for x in srcset.split(", ")]
            assert all((build.ROOT / n.split("?")[0]).is_file() for n in names)
            assert len({Path(n.split("?")[0]).name for n in names}) == 1, "the 4K copy must be the same picture"
    assert 'id="your-business"' in s and 'href="crm.html#your-business"' in s
    assert "assets/site/picker.js" in s
    assert len(re.findall(r'<article class="ind"', s)) == 12            # the no-JS rows stay
    assert re.search(r'<div class="syb" data-picker', s)


def test_industries_picker_panel_is_a_labelled_sample():
    s = check.read("industries.html")
    panel = re.search(r'<div class="syb-show".*?</section>', s, re.S).group(0)
    assert panel.count("<img") == 4 and all(a.startswith("Sample") for a in re.findall(r'<img[^>]*alt="([^"]*)"', panel))
    assert "Sample" in check.visible_text(panel)


def test_picker_js_swaps_images_and_handles_arrow_keys():
    js = (build.ROOT / "assets/site/picker.js").read_text(encoding="utf-8")
    for needle in ("function pick", "ArrowRight", "ArrowLeft", "ArrowUp", "ArrowDown", "Home", "End",
                   "aria-checked", "data-pics", ".srcset", "alt"):
        assert needle in js, needle


def test_pair_pages_sell_the_crm_and_addon():
    for p in build.PAIRS:
        path = f"industries/{p['slug']}-crm.html"
        t = check.visible_text(check.read(path))
        assert "Top Shelf CRM" in t and "$99" in t, path
        assert phone_price_without_overage(check.read(path)) == [], path       # F6
        card = section_card(path)
        assert 'href="../phone.html"' in card and "compare.html#phone-line" not in check.read(path)
        assert build.ADDON["phone"]["overage"] in check.visible_text(card)


def section_card(path):
    return re.search(r'<div class="pcard reveal">.*?</div>', check.read(path), re.S).group(0)


def test_dealer_walkthrough():
    s = check.read("industries/car-lots-crm.html")
    sec = section("industries/car-lots-crm.html", "walkthrough")
    # Three of the eight branch screens show stock, deal or RO numbers or a plate; those were dropped (see the report).
    kept = {"owner": ("desktop", "phone"), "sales": ("phone",)}
    for role, kinds in kept.items():
        for kind in kinds:
            assert f"assets/dealers/{role}-{kind}.webp" in sec
            assert (build.ROOT / f"assets/dealers/{role}-{kind}.webp").is_file()
    for role in ("finance", "service"):
        assert f"assets/dealers/{role}" not in s
    assert sorted(p.name for p in (build.ROOT / "assets/dealers").glob("*.webp")) == \
        ["owner-desktop.webp", "owner-phone.webp", "sales-phone.webp"]
    t = check.visible_text(s)
    assert "Full Suite" not in t and "Basic" not in t and "Sample" in check.visible_text(sec)
    for role in ("owner", "sales", "finance", "service"):
        assert f'id="walkthrough-{role}"' in sec
    assert all(a.startswith("Sample") for a in re.findall(r'<img[^>]*alt="([^"]*)"', sec))


def test_walkthrough_names_the_other_lot_and_makes_no_unfacted_claims():
    t = check.visible_text(section("industries/car-lots-crm.html", "walkthrough"))
    assert "different sample lot, Mesquite Creek Motors" in t
    assert "audit log" not in t and "Cost and gross" not in t


def test_picker_js_restores_hash_and_clears_is_missing():
    js = (build.ROOT / "assets/site/picker.js").read_text(encoding="utf-8")
    assert "location.hash" in js and "scrollIntoView" in js and 'remove("is-missing")' in js


def test_pricing_page():
    s = check.read("pricing.html"); t = check.visible_text(s).lower()
    form = re.search(r'<form id="bundle".*?</form>', s, re.S).group(0)
    assert re.findall(r'<option value="([^"]+)"', form) == ["1-10", "11-25", "26+"]
    for name in ("phone", "lines", "ledgerpro"):
        assert f'name="{name}"' in form
    assert '<output id="bundle-total"' in form and "$99<" in form
    web = check.visible_text(section("pricing.html", "website")).lower()
    assert "$499" in web and "one time" in web and "with or without the crm" in web
    assert "owns it" in web and "upkeep" in web and "set" in web
    for phrase in ("$198", "no setup fee", "no contract", "export", "call for pricing", "overage", "another $99"):
        assert phrase in t
    assert 'href="phone.html' in s and "assets/site/pricing.js" in s
    assert "<noscript>" in s and "$199" in re.search(r"<noscript>.*?</noscript>", s, re.S).group(0)
    assert phone_price_without_overage(s) == []
    assert 'href="contact.html?want=website"' in section("pricing.html", "website") and "Signature" not in s



def test_pricing_page_call_note_and_website_box():
    s = check.read("pricing.html")
    assert "call $" not in check.visible_text(s).lower()
    assert f'<a href="{build.B["phone_href"]}">{build.B["phone"]}</a> and we' in s
    assert "feeds the crm" not in check.visible_text(section("pricing.html", "website")).lower()
    assert "Top Shelf Phone: " in re.search(r"<noscript>.*?</noscript>", s, re.S).group(0)


def test_compare_switching():
    t = check.visible_text(section("compare.html", "switching")).lower()
    for phrase in ("import", "port", "30 days", "no contract", "export"):
        assert phrase in t


def test_faq_has_every_question_once():
    c = build.C; s = check.read("faq.html")
    qs = [html.unescape(q) for q in re.findall(r"<summary>(.*?)</summary>", s)]  # F4: compare unescaped
    assert len(qs) == len(set(qs))
    for key, src in (("crm", "crm"), ("websites", "websites"), ("phone", "phone"), ("ledgerpro", "ledgerpro"), ("pricing", "pricing_page")):
        for q in c[src]["faq"]:
            if key == "websites" and q["q"] == build.ONGOING_SEO_Q and not c["websites"]["show_ongoing_seo_answer"]:
                continue
            assert build.faq_fill(key, q["q"]) in qs


def test_faq_ledgerpro_group_uses_ledgerpro_price():
    t = check.visible_text(section("faq.html", "faq-ledgerpro"))
    assert build.ADDON["ledgerpro"]["label"] in t and "$99" not in t


# Open for the owner: pricing.faq "Is there a setup fee?" stresses setup + list import; the kept phone answer stresses texting registration. Both true, different claims.
OPEN_DUPES = {("pricing", "Is there a setup fee?")}


def test_faq_duplicates_agree_with_the_kept_answer():
    kept, raw = {}, {"crm": build.C["crm"]["faq"], "websites": build.C["websites"]["faq"], "phone": build.C["phone"]["faq"],
                     "ledgerpro": build.C["ledgerpro"]["faq"], "pricing": build.C["pricing_page"]["faq"]}
    for key, items in build.faq_groups():
        kept.update({q["q"]: q["a"] for q in items})
    for key, items in raw.items():
        for q in items:
            qq = build.faq_fill(key, q["q"])
            if qq in kept and (key, qq) not in OPEN_DUPES:
                assert build.faq_fill(key, q["a"]) == kept[qq], (key, qq)


def test_faq_groups_and_phone_group_is_exercised():
    from test_rules import FAQ_PHONE
    assert [i for i in ids("faq.html") if i.startswith("faq-")] == ["faq-crm", "faq-websites", "faq-phone", "faq-ledgerpro", "faq-pricing"]
    m = FAQ_PHONE.search(check.read("faq.html"))
    assert m and "Top Shelf Phone" in m.group(0) and "keep my number" in m.group(0) and "faq-ledgerpro" not in m.group(0)


def test_faq_and_compare_phone_price_carries_overage():
    assert phone_price_without_overage(check.read("faq.html")) == []
    assert phone_price_without_overage(check.read("compare.html")) == []


def test_popups_swapped():
    no_quiz = {"contact.html", "thank-you.html", "booking.html", "privacy.html", "terms.html"}
    for p in check.page_paths():
        s = check.read(p)
        assert "gap-quiz.js" not in s and "see-your-business.js" not in s
        assert ("assets/site/spend-quiz.js" in s) == (p not in no_quiz)
        if p not in no_quiz:  # the quiz reuses the price table, so pricing.js loads first, once
            assert s.count("assets/site/pricing.js") == 1
            assert s.index("assets/site/pricing.js") < s.index("assets/site/spend-quiz.js")


def test_spend_quiz_copy():
    """F8: the percent and savings checks run over the quiz copy, not the whole JS file (F10: no copied prices)."""
    copy = json.dumps(build.C["spend_quiz"])
    blocks = [re.search(r'<script type="application/json" id="spend-quiz-copy">(.*?)</script>', check.read(p), re.S)
              for p in ("index.html", "crm.html")]
    assert all(blocks) and all(b.group(1) == blocks[0].group(1) for b in blocks)
    for text in (copy, blocks[0].group(1)):
        assert "%" not in text and not re.search(r"sav(e|es|ings)", text, re.I)
    js_src = check.read("assets/site/spend-quiz.js")
    assert not re.search(r"(99|199|499)", check.js_strings(js_src))


def test_spend_quiz_phone_note_and_hints():
    q = build.C["spend_quiz"]
    assert OVERAGE.search(q["phone_note"]) and "sold with the crm" in q["phone_note"].lower()
    assert "add-on to the CRM" in q["accounting_note"] and "divide by 12" in q["website_hint"].lower()


def test_spend_quiz_stays_closed_after_dismiss():
    """Open from the tab, close it, scroll past 45%: it must not come back (needs Playwright + Chromium)."""
    sync_api = pytest.importorskip("playwright.sync_api")
    with sync_api.sync_playwright() as pw:
        try:
            b = pw.chromium.launch()
        except Exception as ex:  # browser not installed
            pytest.skip(str(ex))
        pg = b.new_page()
        pg.goto((build.ROOT / "index.html").as_uri())
        pg.click(".sq-tab")
        pg.keyboard.press("Escape")
        pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        pg.wait_for_timeout(300)
        shown = pg.is_visible(".sq")
        b.close()
    assert not shown


def test_concierge_fallback():
    js_ = check.read("assets/site/concierge.js"); strings = check.js_strings(js_)
    for price in ("$99", "$199", "$499", "$50"):
        assert price in strings
    assert re.search(r"\$50[^'\"]*LedgerPro|LedgerPro[^'\"]*\$50", strings)
    assert "source: 'website-chat'" in js_
    assert "https://top-shelf-production.up.railway.app" in js_
    assert "chatCrmUrl('/api/website-lead', location)" in js_ and "chatCrmUrl('/api/website-chat', location)" in js_
    assert all("assets/site/concierge.js" in check.read(p) for p in check.page_paths())
    # F12: one yes/no SMS consent step, the Contact form's 10DLC wording, sent as a boolean
    for text in ("Message frequency varies", "Msg &amp; data rates may apply", "Reply STOP", "HELP",
                 "Consent is not a condition of purchase"):
        assert text in js_
    assert "privacy.html#sms-terms" in js_
    assert re.search(r"sms_consent\s*[:=]\s*(lead\.sms|!!|\w+\s*===)", js_) and "payload.sms_consent" in js_
    # F6: a phone price in a scripted reply carries the overage line
    bad = [s for s in check.sentences(strings) if PER_LINE.search(s) and not OVERAGE.search(s)]
    assert bad == []


# ---------- Task 14: privacy and terms ----------

TEN_DLC = ["Message frequency varies", "Msg & data rates may apply", "Reply STOP", "HELP",
           "Consent is not a condition of purchase", "not be shared with third parties"]


def test_privacy():
    s = check.read("privacy.html"); t = check.visible_text(s)
    assert 'id="sms-terms"' in s
    for x in TEN_DLC + ["(469) 833-3033", "contact@topshelfsolutions.io", "Top Shelf CRM", "LedgerPro"]:
        assert x in t, x
    low = t.lower()
    for x in ("Google Analytics", "cookies", "quiz answers (for the session)", "service that runs our chat assistant", "jsdelivr"):
        assert x.lower() in low, x
    assert "correct or delete" not in low


def test_terms():
    s = check.read("terms.html"); t = check.visible_text(s).lower()
    for i in ("services", "crm", "phone", "website", "ledgerpro", "sms", "changes", "contact"):
        assert f'id="{i}"' in s
    for phrase in ("30 days", "export", "per line", "extension", "overage", "emergency", "you own",
                   "upkeep", "tax advice", "quickbooks", "go over these website terms"):
        assert phrase in t, phrase
    for x in TEN_DLC:
        assert x.lower() in t
    assert "in writing" not in t


def test_legal_pages_dated_and_phone_price_has_overage():
    for p in ("privacy.html", "terms.html"):
        assert "Last updated: December 7, 2026" in check.visible_text(check.read(p))
        assert phone_price_without_overage(check.read(p)) == []


def test_about_only_with_taylors_words():
    has = bool(json.loads((build.ROOT / "renders-src/site-content/content-r.json").read_text(encoding="utf-8")).get("about"))
    assert (build.ROOT / "about.html").is_file() == has
    assert all(("about.html" in check.read(p)) == has for p in check.page_paths())


SAMPLE_PAGES = ["index.html", "crm.html", "industries.html", "websites.html"]


def test_sample_note_only_where_samples_show():
    """C2: the made-up-data note sits on pages with sample screens or sites, never on pricing, terms or the like."""
    note = build.C["sample_note"]
    assert "made-up" in note and "sample screens" in note.lower()
    for p in check.page_paths():
        has = note in check.read(p)
        assert has == (p in SAMPLE_PAGES or p.startswith("industries/")), p


def test_website_crm_link_only_with_the_crm():
    """I1: no page says the website sends/feeds requests to the CRM unless 'with the CRM' is in the same sentence."""
    bad = re.compile(r"sends every (request|lead) to your CRM|feeds the CRM", re.I)
    for p in check.page_paths():
        for s in re.split(r"(?<=[.!?])\s+", check.visible_text(check.read(p))):
            assert not bad.search(s) or "with the crm" in s.lower(), (p, s)


def test_every_phone_price_answer_and_meta_has_overage():
    """I6: each FAQ answer (also quoted alone in the FAQPage JSON-LD) and each meta description that gives the $99 line price carries the overage note."""
    price = re.compile(r"\$99 (a month )?(a|per|for each) (phone )?line|\bline (is|costs) \$99|another \$99", re.I)
    for _, items in build.faq_groups():
        for q in items:
            assert not price.search(q["a"]) or OVERAGE.search(q["a"]), q["q"]
    for p in check.page_paths():
        m = re.search(r'<meta name="description" content="([^"]*)"', check.read(p))
        assert not (m and price.search(m.group(1))) or OVERAGE.search(m.group(1)), p


def test_every_side_panel_opens_with_a_render():
    for pg, n in (("index.html", 4), ("crm.html", 12)):  # home product cards link to their pages, no side panels (version C)
        html = check.read(pg)
        dialogs = re.findall(r'<dialog class="sp".*?</dialog>', html, re.S)
        assert len(dialogs) == n == html.count("data-sp=\"sp-"), pg
        for d in dialogs:
            assert re.search(r'^<dialog[^>]*>\s*<div class="sp-in">\s*<button[^>]*sp-x.*?</button>\s*<div class="sp-vis[^"]*">.*?<img ', d, re.S), d[:120]


def test_srcset_files_exist_at_their_stated_width():
    from pathlib import Path
    from PIL import Image
    root = Path(build.ROOT)
    for pg in ("index.html", "crm.html"):
        for ss in re.findall(r'srcset="([^"]+)"', check.read(pg)):
            for part in ss.split(","):
                url, w = part.split()
                f = root / url.split("?")[0]
                assert f.is_file(), url
                assert Image.open(f).width == int(w[:-1]), url


def test_home_step_videos_exist_with_a_still_of_their_last_frame():
    from pathlib import Path
    root, html = Path(build.ROOT), check.read("index.html")
    vids = re.findall(r'<img src="([^"?]+)[^>]*>(<video class="beat-vid" muted playsinline[^>]*><source src="([^"?]+)[^"]*" type="video/mp4"></video>)', html)
    assert len(vids) == len(build.BEAT_VIDEO) == 5, vids
    for still, _, mp4 in vids:
        assert (root / still).is_file() and (root / mp4).is_file(), (still, mp4)
        assert Path(still).stem == Path(mp4).stem, (still, mp4)


LIVE_VID = re.compile(r'<img src="([^"?]+)[^>]*>(<video class="beat-vid" muted playsinline[^>]*><source src="([^"?]+)[^"]*" type="video/mp4"></video>)')


@pytest.mark.parametrize("pg", ["crm.html", "phone.html", "ledgerpro.html",
                                "websites.html", "industries.html", "pricing.html", "contact.html"])
def test_main_page_has_a_recording_and_every_plus_has_its_panel(pg):
    from pathlib import Path
    root, html = Path(build.ROOT), check.read(pg)
    vids = LIVE_VID.findall(html)
    assert vids, f"{pg} has no recording"
    for still, _, mp4 in vids:
        assert (root / still).is_file() and (root / mp4).is_file(), (still, mp4)
        assert Path(still).stem == Path(mp4).stem, (still, mp4)
    opens = re.findall(r'data-sp="(sp-[^"]+)"', html)
    dialogs = re.findall(r'<dialog class="sp" id="(sp-[^"]+)"', html)
    assert opens and sorted(opens) == sorted(set(opens)) == sorted(dialogs), pg


def test_crm_page_recordings_are_its_feature_groups_and_never_repeat_a_screen():
    """Each recording sits in the feature group it shows, and no screen shows twice outside the side panels."""
    from pathlib import Path
    doc = check.read("crm.html")
    groups = re.findall(r'<article class="group.*?</article>', doc, re.S)
    want = {"Never miss a job": "fp-inbox-open-d", "Get paid from the customer's phone": "fp-get-paid-live-m",
            "Estimates people can read": "fp-estimate-hub-live-m", "One schedule board": "fp-schedule-d",
            "More reviews": "fp-review-request-m"}
    for title, stem in want.items():
        g = next(g for g in groups if f">{html.escape(title, quote=True)}<" in g)
        assert [Path(m).stem for _, _, m in LIVE_VID.findall(g)] == [stem], title
    page = re.sub(r'<dialog class="sp".*?</dialog>', "", doc, flags=re.S)
    shown = [Path(u).stem for u in re.findall(r'<img src="[^"]*/crm/industries/[^"?]+?/([^"/?]+)\.webp', page)]
    assert len(shown) >= 10 and len(shown) == len(set(shown)), shown


def test_websites_page_recording_pills_and_no_repeat_screen():
    """The CRM pairing section plays the booked-job board; each include and the ownership block open a panel; no screen shows twice."""
    from pathlib import Path
    doc = check.read("websites.html")
    assert [Path(m).stem for _, _, m in LIVE_VID.findall(section("websites.html", "with-crm"))] == ["fp-schedule-d"]
    assert len(re.findall(r'<li class="inc reveal"><button class="more-btn"', doc)) == len(build.C["websites"]["includes"])
    assert 'data-sp="sp-web-own"' in section("websites.html", "ownership")
    page = re.sub(r'<dialog class="sp".*?</dialog>', "", doc, flags=re.S)
    shown = re.findall(r'<img src="(assets/img/[^"?]+)', page)
    assert len(shown) == len(set(shown)), shown
    for d in re.findall(r'<dialog class="sp".*?</dialog>', doc, re.S):
        assert "Sample website · " in html.unescape(d), d[:120]


def test_industries_page_recording_pills_and_no_repeat_screen():
    """Home services plays the paid-at-the-door recording; each industry row opens its own panel with its own picture; no screen shows twice."""
    from pathlib import Path
    doc = check.read("industries.html")
    rows = re.findall(r'<article class="ind" id="([^"]+)".*?</article>', doc, re.S)
    assert rows == [p["slug"] for p in build.PAIRS]
    for slug in rows:
        art = re.search(rf'<article class="ind" id="{slug}".*?</article>', doc, re.S).group(0)
        assert f'data-sp="sp-ind-{slug}"' in art and f'<dialog class="sp" id="sp-ind-{slug}"' in art, slug
        dlg = re.search(r'<dialog class="sp".*?</dialog>', art, re.S).group(0)
        assert f'href="industries/{slug}-crm.html"' in dlg and len(re.findall(r"<li>", dlg)) == 3, slug
        assert re.search(r'alt="Sample (CRM|website) · ', html.unescape(dlg)), slug
        if slug == "home-services":
            assert [Path(m).stem for _, _, m in LIVE_VID.findall(art)] == ["fp-get-paid-live-m"]
    assert not re.search(r'data-sp="[^"]*"', section("industries.html", "see-your-business"))
    rest = doc.replace(section("industries.html", "see-your-business"), "")  # the picker mirrors whichever row is picked
    shown = re.findall(r'<img src="(assets/img/[^"?]+)', rest)  # panels included: no picture twice
    assert len(shown) == len(set(shown)), [s for s in shown if shown.count(s) > 1]


def test_pricing_page_recording_pills_and_no_repeat_screen():
    """'On every plan' plays the card-at-the-door recording; the plan, each add-on and the website open a panel;
    the + sits beside each checkbox, never inside its label; no screen shows twice."""
    from pathlib import Path
    doc = check.read("pricing.html")
    assert [Path(m).stem for _, _, m in LIVE_VID.findall(section("pricing.html", "terms"))] == ["fp-get-paid-live-m"]
    form = re.search(r'<form id="bundle".*?</form>', doc, re.S).group(0)
    assert re.findall(r'data-sp="(sp-[^"]+)"', form) == ["sp-price-crm", "sp-price-phone", "sp-price-ledgerpro"]
    assert not re.search(r'<label[^>]*>(?:(?!</label>).)*more-btn', form, re.S)
    assert 'data-sp="sp-price-website"' in section("pricing.html", "website")
    shown = re.findall(r'<img src="(assets/img/[^"?]+)', doc)  # panels included
    assert len(shown) == len(set(shown)), [s for s in shown if shown.count(s) > 1]


def test_contact_page_recording_pills_and_form_untouched():
    """Each What happens next step opens a panel; the customer's side plays below the form; the form still posts the same fields."""
    from pathlib import Path
    doc = check.read("contact.html")
    assert [Path(m).stem for _, _, m in LIVE_VID.findall(section("contact.html", "customer-side"))] == ["fp-estimate-hub-live-m"]
    assert doc.index('id="contact-form"') < doc.index('class="beat-vid"')
    assert re.findall(r'data-sp="(sp-[^"]+)"', doc) == [f"sp-next-{i['step']}" for i in build.C["contact"]["next"]]
    form = re.search(r'<form id="contact-form".*?</form>', doc, re.S).group(0)
    assert 'action="https://top-shelf-production.up.railway.app/api/website-lead" method="post"' in form
    assert sorted(set(re.findall(r'name="([^"]+)"', form))) == ["business", "email", "industry", "interests", "name", "need", "phone", "sms_consent", "source", "users"]
    assert "more-btn" not in form and "<video" not in form
    shown = re.findall(r'<img src="(assets/img/[^"?]+)', doc)
    assert len(shown) == len(set(shown)), [s for s in shown if shown.count(s) > 1]
