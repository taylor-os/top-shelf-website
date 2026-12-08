"""Page checks, one block per built page. Task 3: the home page."""
import re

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
    cards = re.findall(r'<li class="prod\b.*?</li>', sec, re.S)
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
    card = re.search(r'<li class="prod prod-addon[^"]*">(?:(?!</li>).)*phone\.html.*?</li>', html, re.S).group(0)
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
