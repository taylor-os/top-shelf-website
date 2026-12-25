"""Tests for the site's JS, run through node. Skipped when node isn't installed."""
import json
import re
import shutil
import subprocess

import pytest

from sitegen import build

pytestmark = pytest.mark.skipif(shutil.which("node") is None, reason="node is not installed")


def js(module, call):
    """Require `module` (a path from the repo root) in node and return JSON.parse of m.<call>."""
    path = (build.ROOT / module).as_posix()
    out = subprocess.run(["node", "-e", f"const m=require({json.dumps(path)});console.log(JSON.stringify(m.{call}))"],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


@pytest.mark.parametrize("args,total", [
    ({"users": "1-10"}, 99),
    ({"users": "1-10", "phone": True, "lines": 1}, 198),
    ({"users": "1-10", "phone": True, "lines": 1, "ledgerpro": True}, 248),
    ({"users": "11-25", "phone": True, "lines": 2, "ledgerpro": True}, 447),
    ({"users": "11-25", "ledgerpro": True}, 249),
    ({"users": "1-10", "phone": True, "lines": 0}, 198),
    ({"users": "1-10", "phone": True, "lines": -3}, 198),
    ({"users": "1-10", "phone": True, "lines": "2.7"}, 297),
    ({"users": "1-10", "phone": True, "lines": 20}, 99 + 99 * 20),
    ({"users": "1-10", "phone": True, "lines": 21}, None),      # over 20 lines is a call, never a clamped total
    ({"users": "1-10", "phone": True, "lines": 99}, None),
    ({"users": "1-10", "phone": False, "lines": 99}, 99),
    ({"users": "1-10", "phone": False, "lines": 5}, 99),
    ({"users": "26+", "phone": True}, None),
    ({"users": "lots"}, None),
])
def test_bundle_total(args, total):
    assert js("assets/site/pricing.js", f"bundleTotal({json.dumps(args)})") == total


def test_prices_match_content():
    """pricing.js carries the price table once (Task 12 reuses it); it must equal the content values."""
    pr = build.C["pricing"]
    money = lambda s: int(re.sub(r"\D", "", s))
    tiers = pr["plan"]["tiers"]
    addons = {a["key"]: a["price"] for a in pr["addons"]}
    assert js("assets/site/pricing.js", "PRICES") == {
        "crm": {"1-10": money(tiers[0]["price"]), "11-25": money(tiers[1]["price"])},
        "phone": addons["phone"], "ledgerpro": addons["ledgerpro"], "website": money(pr["website"]["price"])}


@pytest.mark.parametrize("raw,n", [(0, 1), (-3, 1), ("2.7", 2), ("x", 1), (99, 20), (7, 7)])
def test_clamp_lines(raw, n):
    assert js("assets/site/pricing.js", f"clampLines({json.dumps(raw)})") == n


def test_lead_payload():
    f = {"name": " Pat ", "business": "Pat Co", "phone": "9405550100", "email": "", "industry": "vet",
         "users": "11-25", "need": "hi", "sms_consent": "yes", "interests": ["crm", "phone"]}
    got = js("assets/site/contact.js", f"leadPayload({json.dumps(f)}, {{\"crm\":120}}, '/contact.html')")
    assert got == {"name": "Pat", "business": "Pat Co", "email": "", "phone": "9405550100",
                   "need": "Users: 11-25\nhi", "industry": "vet", "sms_consent": True, "source": "website-form",
                   "interests": ["crm", "phone"], "page": "/contact.html", "spend": {"crm": 120}}
    bare = js("assets/site/contact.js", "leadPayload({\"name\":\"A\",\"phone\":\"1\",\"users\":\"1-10\"}, null, '/c')")
    assert bare["interests"] == [] and "spend" not in bare and bare["sms_consent"] is False and bare["need"] == "Users: 1-10"


@pytest.mark.parametrize("spend,want", [
    ({"crm": 250000, "junk": 1}, None),                       # over the CRM's 100000 limit, and an unknown key
    ({"crm": 100000, "website": 0}, {"crm": 100000, "website": 0}),
    ({"crm": 120, "phone": "x", "accounting": None}, {"crm": 120}),
    ({"crm": -1, "website": float("inf")}, None),
    ({}, None),
])
def test_lead_payload_sanitizes_spend(spend, want):
    spend_js = json.dumps(spend).replace("Infinity", "1e999")
    got = js("assets/site/contact.js", f"leadPayload({{\"name\":\"A\",\"phone\":\"1\",\"users\":\"1-10\"}}, {spend_js}, '/c')")
    assert got.get("spend") == want and ("spend" in got) == (want is not None)


@pytest.mark.parametrize("q,want", [("?want=crm,ledgerpro", ["crm", "ledgerpro"]), ("?want=website", ["website"]),
                                    ("?want=bogus", []), ("", []),
                                    ("?want=%E0%A4%A", []), ("?want=CRM, phone", ["crm", "phone"]),
                                    ("?want=%20Website%20,LedgerPro", ["website", "ledgerpro"])])
def test_want_from_query(q, want):
    assert js("assets/site/contact.js", f"wantFromQuery({json.dumps(q)})") == want


def test_non_json_200_is_not_ok():
    path = (build.ROOT / "assets/site/contact.js").as_posix()
    code = (f"const m=require({json.dumps(path)});"
            "m.readReply({ok:true,json:()=>Promise.reject(new Error('x'))}).then(d=>console.log(JSON.stringify(d)));")
    out = subprocess.run(["node", "-e", code], capture_output=True, text=True, check=True).stdout
    assert json.loads(out) == {"ok": False}
    assert "ok: r.ok" not in (build.ROOT / "assets/site/booking.js").read_text(encoding="utf-8")


@pytest.mark.parametrize("answers,opts,want", [
    ({"crm": "150", "phone": "$80", "accounting": "60"}, {"users": "1-10"}, (290, 248, 42, 3)),
    ({"crm": "50"}, {"users": "1-10"}, (50, 99, -49, 1)),
    ({"crm": "", "phone": "abc", "accounting": "-5"}, {"users": "1-10"}, (0, 0, 0, 0)),
    ({"crm": "1,200"}, {"users": "26+"}, (1200, None, None, 1)),
    ({"website": "45"}, {"users": "1-10"}, (0, 0, 0, 1)),
    ({"crm": "150", "website": "40", "phone": "60", "accounting": "30"}, {"users": "1-10"}, (240, 248, -8, 4)),  # total leaves the website out; the copy says so
    ({"phone": "100"}, {"users": "1-10", "lines": 2}, (100, 297, -197, 1)),     # phone alone still needs the $99 CRM
    ({"phone": "100"}, {"users": "1-10"}, (100, 198, -98, 1)),
    ({"accounting": "60"}, {"users": "1-10"}, (60, 149, -89, 1)),
    ({"phone": "150", "accounting": "60"}, {"users": "1-10"}, (210, 248, -38, 2)),
    ({"phone": "150"}, {"users": "26+"}, (150, None, None, 1)),
    ({"phone": "150"}, {"users": "1-10", "lines": 21}, (150, None, None, 1)),
])
def test_spend_compare(answers, opts, want):
    r = js("assets/site/spend-quiz.js", f"spendCompare({json.dumps(answers)}, {json.dumps(opts)})")
    assert (r["theirsMonthly"], r["oursMonthly"], r["diff"], r["answered"]) == want


def test_website_row_is_one_time():
    r = js("assets/site/spend-quiz.js", 'spendCompare({"website":"45"},{"users":"1-10"})')
    assert r["rows"] == [{"key": "website", "theirs": 45, "ours": None, "oneTime": 499}]


@pytest.mark.parametrize("raw,want", [("$1,200", 1200), (" 80 ", 80), ("", None), ("abc", None), ("-5", None), ("12.5", 12.5), ("$1,200.50", 1200.5), ("1e5", None), ("  ", None), ("9" * 400, None)])
def test_parse_money(raw, want):
    assert js("assets/site/spend-quiz.js", f"parseMoney({json.dumps(raw)})") == want


CONCIERGE = "assets/site/concierge.js"


@pytest.mark.parametrize("text,want", [
    ("Does the AI do booking?", False),
    ("Yes, is that included?", False),
    ("Can I leave a review on your site?", False),
    ("Are you interested in my industry?", False),
    ("Can someone call me?", True),
    ("Please contact me tomorrow", True),
    ("I want to get a demo", True),
    ("sign me up", True),
    ("Request a call", True),
    ("Don't call me, just email", True),
])
def test_concierge_wants_capture(text, want):
    assert js(CONCIERGE, f"wantsCapture({json.dumps(text)})") is want


@pytest.mark.parametrize("text,want", [
    ("469 555 0100", "4695550100"),
    ("(469) 555-0100", "4695550100"),
    ("+1 469.555.0100", "+14695550100"),
    ("call me at 5 on 12 of 2025", ""),
    ("my number is 4695550100", ""),
    ("12345", ""),
    ("1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6", ""),
])
def test_concierge_clean_phone(text, want):
    assert js(CONCIERGE, f"cleanPhone({json.dumps(text)})") == want


def _reply(spec):
    path = (build.ROOT / CONCIERGE).as_posix()
    code = (f"const m=require({json.dumps(path)});"
            f"m.readReply({spec}).then(d=>console.log(JSON.stringify(d)));")
    return json.loads(subprocess.run(["node", "-e", code], capture_output=True, text=True, check=True).stdout)


def test_concierge_reply_reader():
    assert _reply("{ok:true,json:()=>Promise.reject(new Error('x'))}") == {"ok": False}
    assert _reply("{ok:true,json:()=>Promise.resolve({ok:true})}") == {"ok": True}
    assert _reply("{ok:true,json:()=>Promise.resolve('hi')}") == {"ok": False}
    assert _reply("{ok:false,json:()=>Promise.resolve({ok:true})}") == {"ok": False}


@pytest.mark.parametrize("sms,want", [(False, False), (True, True), (None, False), ("yes", False)])
def test_concierge_lead_payload(sms, want):
    lead = {"name": "Sam", "business": "Roofing", "contact": "4695550100", "need": "x", "sms": sms}
    p = js(CONCIERGE, f"leadPayload({json.dumps(lead)}, 'https://x.test/a')")
    assert p["sms_consent"] is want and p["source"] == "website-chat" and p["phone"] == "4695550100" and "email" not in p
    e = js(CONCIERGE, f"leadPayload({json.dumps({**lead, 'contact': '', 'email': 'a@b.co'})}, 'x')")
    assert e["email"] == "a@b.co" and "phone" not in e and "other_phones" not in e


def test_concierge_lead_with_two_numbers():
    """The best number is the phone; the rest go along, and in the note too for a CRM that has no place for them."""
    lead = {"name": "Sam", "contact": "9725550122", "phones": ["9405550100", "9725550122"], "need": "CRM", "back": "Call"}
    p = js(CONCIERGE, f"leadPayload({json.dumps(lead)}, 'x')")
    assert p["phone"] == "9725550122" and p["other_phones"] == ["9405550100"]
    assert p["need"] == "Best number: (972) 555-0122. Other number: (940) 555-0100\nCRM\nCall back"
    long = js(CONCIERGE, f"leadPayload({json.dumps({**lead, 'need': 'x' * 1500, 'labels': {'9405550100': 'office'}})}, 'x')")["need"]
    assert len(long) <= 1000 and "(940) 555-0100 (office)" in long and long.endswith("Call back")


@pytest.mark.parametrize("text,want", [
    ("940-555-0100", ["9405550100"]),
    ("cell 940-555-0100 or work (972) 555-0122", ["9405550100", "9725550122"]),
    ("940-555-0100 972-555-0122", ["9405550100", "9725550122"]),
    ("940-555-0100, that's +1 940 555 0100", ["9405550100"]),
    ("is 469-833-3033 your number?", []),
    ("+44 20 7946 0958", ["+442079460958"]),
    ("we did 12 jobs in 2025", []),
])
def test_concierge_every_number_in_a_message(text, want):
    assert js(CONCIERGE, f"phones({json.dumps(text)})") == want


@pytest.mark.parametrize("text,want", [
    ("(972) 555-0122", 1), ("the second one", 1), ("the 972 one", 1), ("the one ending in 0122", 1), ("the new one", 1), ("2", 1), ("the other one", 1),
    ("the first one", 0), ("940", 0), ("either", 0), ("doesn't matter", 0),
    ("the second one first", 1), ("the second one, any time", 1), ("try the second one first", 1), ("both work but the second is best", 1),
    ("either works but the second one is better", 1), ("the 2nd one is my office, call it any time", 1), ("the 2nd one is my cell", None), ("office", 1), ("my office", 1), ("the office number please", 1),
    ("my work one", 1), ("the cell", 0), ("mobile", 0), ("both work", 0), ("any of them work", 0), ("972-555-0122 any time", 1),
    ("the new one, the old one is dead", None), ("the first one is my office, use the second", None), ("don't use 972-555-0122", None), ("any time after 5", None),
    ("yes", None), ("not the first one", None), ("555", None), ("469-555-0133", None),
])
def test_concierge_which_number_is_best(text, want):
    phones = ["9405550100", "9725550122"]
    assert js(CONCIERGE, f"pickPhone({json.dumps(text)}, {json.dumps(phones)}, {{'9405550100':'cell','9725550122':'office'}})") == ("" if want is None else phones[want])


@pytest.mark.parametrize("text,want", [
    ("my cell is 940-555-0100 and my office is 972-555-0122", {"9405550100": "cell", "9725550122": "office"}),
    ("940-555-0100 (cell), 972-555-0122 is the office", {"9405550100": "cell", "9725550122": "office"}),
    ("a website for my shop, call 940-555-0100 or 972-555-0122", {}), ("940-555-0100", {}),
])
def test_concierge_what_they_call_each_number(text, want):
    assert js(CONCIERGE, f"labels({json.dumps(text)})") == want


@pytest.mark.parametrize("text,want", [
    ("940-555-0100 or 972-555-0122", ""), ("Jane Owner, 940-555-0100 or 972-555-0122", "Jane Owner"), ("Roofing, 940-555-0100 / 972-555-0122", "Roofing"),
    ("my numbers are 940-555-0100 and 972-555-0122", ""), ("cell 940-555-0100 or work 972-555-0122", ""), ("Jane Owner cell 940-555-0100 work 972-555-0122", "Jane Owner"),
    ("Jane at 940-555-0100", "Jane"), ("it is 940-555-0100", ""), ("940-555-0100, this is Jane", "Jane"), ("940-555-0100 Jane Owner", "Jane Owner"), ("940-555-0100 after 5", ""),
    ("Dallas Home, 940-555-0100", "Dallas Home"), ("Smith & Sons, Inc., 940-555-0100", "Smith & Sons, Inc."),
    ("940-555-0100 or jane@x.com", ""), ("940-555-0100 thanks", ""),
    ("Jane Owner, 940-555-0100", "Jane Owner"), ("Jane, call me at 940-555-0100", "Jane"), ("Jane and my number is 940-555-0100", "Jane"),
    ("940-555-0100", ""), ("my cell is 940-555-0100", ""), ("Joe's Plumbing jane@x.com", "Joe's Plumbing"), ("Cell Phone Repair Shop", "Cell Phone Repair Shop"),
])
def test_concierge_name_typed_with_a_number(text, want):
    assert js(CONCIERGE, f"withoutContact({json.dumps(text)})") == want


@pytest.mark.parametrize("host,origin,want", [
    ("localhost", "http://localhost:8000", "http://localhost:8000/api/website-lead"),
    ("127.0.0.1", "http://127.0.0.1:9", "http://127.0.0.1:9/api/website-lead"),
    ("www.topshelfsolutions.io", "https://www.topshelfsolutions.io", "https://top-shelf-production.up.railway.app/api/website-lead"),
])
def test_forms_post_same_origin_only_on_localhost(host, origin, want):
    """I5: contact.js and concierge.js never post a local run's lead to production; production is unchanged."""
    loc = json.dumps({"hostname": host, "origin": origin})
    prod = "https://top-shelf-production.up.railway.app/api/website-lead"
    assert js("assets/site/contact.js", f"leadUrl({json.dumps(prod)}, {loc})") == want
    assert js("assets/site/concierge.js", f"crmUrl('/api/website-lead', {loc})") == want


@pytest.mark.parametrize("host,live", [
    ("topshelfsolutions.io", True), ("www.topshelfsolutions.io", True),
    ("localhost", False), ("127.0.0.1", False), ("", False),
    ("topshelfsolutions.io.example.com", False), ("eviltopshelfsolutions.io", False),
])
def test_contact_form_sends_only_from_the_live_site(host, live):
    assert js("assets/site/contact.js", f"isLiveHost({json.dumps(host)})") is live


def test_concierge_phrases():
    """Buyers are never joked at, consoled or refused; crisis, off-topic and wrong-price replies are caught."""
    faq = (build.ROOT / "faq.html").read_text(encoding="utf-8")
    ld = [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', faq, re.S)]
    items = [n for d in ld for n in (d.get("@graph") or [d]) if n.get("@type") == "FAQPage"][0]["mainEntity"]
    pairs = [{"q": i["name"], "a": i["acceptedAnswer"]["text"]} for i in items]
    out = subprocess.run(["node", (build.ROOT / "scripts/tests/chat_phrases.js").as_posix()], input=json.dumps(pairs),
                         capture_output=True, text=True, encoding="utf-8")
    assert out.returncode == 0, out.stdout + out.stderr


@pytest.mark.parametrize("text", [
    "we tried the other CRM, yours looks better", "actually the last company we used ripped us off", "we use the other guys right now",
    "I want the new phone line too, call it a deal", "we call our customers from the office", "I only use texts at the office", "can I text the office?",
])
def test_concierge_chat_is_not_a_switch(text):
    assert js(CONCIERGE, f"onlyPicks({json.dumps(text)})") is False


@pytest.mark.parametrize("text", ["use the office one instead", "call me at the office number instead", "can you call the second one?", "actually 972-555-0122 is better"])
def test_concierge_a_switch(text):
    assert js(CONCIERGE, f"onlyPicks({json.dumps(text)})") is True


@pytest.mark.parametrize("text,want", [
    ("Smith Auto Shop 940-555-0100", "Smith Auto Shop"), ("Jane Best 940-555-0100", "Jane Best"), ("my shop 940-555-0100", ""),
    ("my personal number is 940-555-0100", ""), ("ask for Bob 940-555-0100", "Bob"),
])
def test_concierge_names_that_end_like_a_label(text, want):
    assert js(CONCIERGE, f"withoutContact({json.dumps(text)})") == want


@pytest.mark.parametrize("text", ["What does the CRM do?", "How does the phone line work?", "what is ledgerpro"])
def test_concierge_product_question_is_not_a_yes_or_no_faq(text):
    faq = [{"q": "Do I need the CRM?", "a": "Yes."}, {"q": "Does it work on my phone?", "a": "Yes."}, {"q": "How much is LedgerPro?", "a": "$50"}]
    assert js(CONCIERGE, f"faqMatch({json.dumps(text)}, {json.dumps(faq)})") is None
