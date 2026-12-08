"""Task 11: the Contact form, the thank-you page and the booking page."""
import re

from sitegen import build, check

PAIRS = build.PAIRS
LEAD_FIELDS = {"name", "business", "email", "phone", "industry", "need", "sms_consent", "source", "interests", "users"}
CONSENT = ["Message frequency varies", "Msg &amp; data rates may apply", "Reply STOP", "HELP",
           "Consent is not a condition of purchase"]


def test_contact_form():
    s = check.read("contact.html")
    attrs, form = re.search(r"<form\b([^>]*)>(.*?)</form>", s, re.S).groups()
    assert 'action="https://top-shelf-production.up.railway.app/api/website-lead"' in attrs
    fields = {re.search(r'name="([^"]+)"', t).group(1): t for t in re.findall(r"<(?:input|select|textarea)\b[^>]*>", form) if 'name="' in t}
    assert set(fields) <= LEAD_FIELDS
    assert "required" in fields["name"] and "required" in fields["phone"] and "required" not in fields["email"]
    assert re.findall(r'name="interests" value="([^"]+)"', form) == ["crm", "website", "phone", "ledgerpro"]
    assert re.search(r'name="source" value="website-form"', form)
    assert re.findall(r'<option value="([^"]*)"', re.search(r'id="industry".*?</select>', form, re.S).group(0)) == ["", *[p["slug"] for p in PAIRS], "other"]
    assert re.findall(r'value="([^"]+)"', re.search(r'id="users".*?</select>', form, re.S).group(0)) == ["1-10", "11-25", "26+"]
    assert "required" not in fields["sms_consent"]
    for text in CONSENT:
        assert text in form
    assert 'href="privacy.html#sms-terms"' in form and 'href="terms.html' in form
    assert 'href="booking.html"' in s or 'href="/booking"' in s
    assert "assets/site/contact.js" in s


def test_contact_copy_says_call_then_demo():
    t = check.visible_text(check.read("contact.html")).lower()
    assert "we call you" in t and "demo" in t


def test_booking_page():
    s = check.read("booking.html")
    js_ = check.js_strings(check.read("assets/site/booking.js"))
    assert "audit" not in (check.visible_text(s) + js_).lower()
    assert 'name="sms_consent"' in js_ and "sms_consent:" in js_
    for text in CONSENT:
        assert text in js_
    assert "demo" in check.visible_text(s).lower()
    assert "assets/site/booking.js" in s and 'id="bk-widget"' in s
    assert "/api/booking/slots" in js_ and "/api/booking'" in js_ + "'"


def test_thank_you():
    s = check.read("thank-you.html")
    assert 'content="noindex,follow"' in s
    t = check.visible_text(s)
    assert not re.search(r"\$\d", t)  # no prices beyond the facts


def test_forms_have_no_old_offer_words():
    for p in ("contact.html", "thank-you.html", "booking.html"):
        assert not re.search(r"\baudit|Signature", check.visible_text(check.read(p)), re.I), p


def test_thank_you_claims_nothing_received():
    t = check.visible_text(check.read("thank-you.html")).lower()
    assert "we have your request" not in t and "received" not in t and "we call you" in t and "demo" in t


def test_booking_faq_has_no_unsourced_claims():
    t = check.visible_text(check.read("booking.html")).lower()
    assert "15 to 20" not in t and "really free" not in t
