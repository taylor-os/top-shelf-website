"""Copy rules for the whole site: built pages, content-r.json, assets/site/*.js and (from Task 15) llms.txt."""
import json
import re

from sitegen import build, check

OLD_PRICE = re.compile(r"\$(299|899|2,500|599|795|1,995|345|1,250|1,500|495)\b")
OLD_NAMES = re.compile(r"\b(Signature|Essentials|Platinum|Get Found|Gap Finder|Map Pack|[A-Z]\w* Blend)\b")
OLD_OFFER = re.compile(r"\bfree audit\b|\baudits?\b(?! log)|\blocal SEO\b|\bSEO (audit|report|job|package)s?\b"
                       r"|\bGoogle Business Profile (fix|optimi[sz]ation)\b", re.I)
LEAK = ["the leak", "money leak", "leaking customers", "leaking money", "plug the leak",
        "plugs the leak", "plugging the leak", "find the leak"]          # facts file banned_phrases
AI_ANSWER = re.compile(r"AI (receptionist|call answering|phone answering)|answers (calls )?24/7", re.I)
PHONE_PLAN = re.compile(r"phone (line|plan)|Top Shelf Phone|per line|Phone add-on", re.I)
HANDOFF = re.compile(r"hand(s|ed|ing)? (it|the call|calls|callers?)\b|transfer|put (you|them|callers?) through"
                     r"|to a (real )?person|to someone", re.I)
NEGATION = re.compile(r"extension|keypad|never|doesn't|does not|won't|\bnot\b", re.I)
DOC_NO = re.compile(r"\b(Invoice|Estimate|INV|EST|Order|Deal|Stock|RO|WO)\s*(#|No\.?)\s*\d+")
NO_911 = re.compile(r"\b(911|E911|933)\b")
DASHES = ("—", "–", "&mdash;", "&ndash;")

CONTENT = json.loads((build.ROOT / "renders-src/site-content/content-r.json").read_text(encoding="utf-8"))
JS_FILES = sorted((build.ROOT / "assets/site").glob("*.js"))
FAQ_PHONE = re.compile(r'<(\w+)\b[^>]*\bid="faq-phone"[^>]*>.*?</\1>', re.S)  # the phone FAQ group
CMP = re.compile(r'<table class="cmp".*?</table>', re.S)   # cited competitor tables (F3, F5)


def walk(node, path=""):
    """Yield (dotted path, string) for every string in the content tree."""
    if isinstance(node, dict):
        for k, v in node.items():
            yield from walk(v, f"{path}.{k}" if path else k)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from walk(v, f"{path}[{i}]")
    elif isinstance(node, str):
        yield path, node


def cited(path):
    """Cited market rows: competitor and Telnyx price rows, and the phone-line compare block (F3, F5)."""
    return bool(re.match(r"compare\.(option1|option2|phone_line)\b", path))


def ai_exempt(path):
    return path == "phone" or path.startswith("phone.") or cited(path)


def page_texts(strip_tables=False, skip=()):
    for p in check.page_paths():
        if p in skip:
            continue
        html = check.read(p)
        yield p, check.visible_text(CMP.sub(" ", html) if strip_tables else html)


def content_strings(skip_cited=False):
    for path, s in walk(CONTENT):
        if path == "_note" or (skip_cited and cited(path)):
            continue
        yield "content-r.json:" + path, s


def scan_files():
    """Raw text of everything the dash and 911 rules cover."""
    for p in check.page_paths():
        yield p, check.read(p)
    for path, s in walk(CONTENT):
        yield "content-r.json:" + path, s
    for f in JS_FILES:
        yield f.name, check.js_strings(f.read_text(encoding="utf-8"))
    yield "llms.txt", (build.ROOT / "llms.txt").read_text(encoding="utf-8")


def all_visible():
    """Visible page text, content strings and JS strings, each as (where, text)."""
    yield from page_texts()
    yield from content_strings()
    for f in JS_FILES:
        yield f.name, check.js_strings(f.read_text(encoding="utf-8"))


def test_scans_have_something_to_scan():
    assert len(check.page_paths()) > 5 and list(content_strings()) and JS_FILES


def test_no_old_prices():
    bad = [(w, m.group(0)) for w, t in page_texts(strip_tables=True) for m in OLD_PRICE.finditer(t)]
    bad += [(w, m.group(0)) for w, s in content_strings(skip_cited=True) for m in OLD_PRICE.finditer(s)]
    bad += [(f.name, m.group(0)) for f in JS_FILES for m in OLD_PRICE.finditer(f.read_text(encoding="utf-8"))]
    assert bad == []


def test_no_old_names_or_offer():
    bad = [(w, m.group(0)) for w, t in all_visible() for m in OLD_NAMES.finditer(t)]
    bad += [(w, m.group(0)) for w, t in all_visible() for m in OLD_OFFER.finditer(t)]
    assert bad == []


def test_gap_not_leak():
    bad = [(w, ph) for w, t in all_visible() for ph in LEAK if ph in t.lower()]
    assert bad == []


def test_fifty_dollars_is_only_ledgerpro():
    bad = [(w, s) for w, t in all_visible() for s in check.sentences(t)
           if re.search(r"\$50\b", s) and not re.search(r"LedgerPro|bookkeeping", s)]
    assert bad == []


def test_ai_answering_needs_phone_line():
    bad = []
    for p in check.page_paths():
        if p == "phone.html":
            continue
        html = CMP.sub(" ", check.read(p))
        if p == "faq.html":  # only the id="faq-phone" group is exempt (F5); Task 10 adds it
            html = FAQ_PHONE.sub(" ", html)
        bad += [(p, s) for s in check.sentences(check.visible_text(html))
                if AI_ANSWER.search(s) and not PHONE_PLAN.search(s)]
    bad += [(w, s) for w, c in content_strings() if not ai_exempt(w.split(":", 1)[1])
            for s in check.sentences(c) if AI_ANSWER.search(s) and not PHONE_PLAN.search(s)]
    bad += [(f.name, s) for f in JS_FILES for s in check.sentences(check.js_strings(f.read_text(encoding="utf-8")))
            if AI_ANSWER.search(s) and not PHONE_PLAN.search(s)]
    assert bad == []


def handoff_violations(text):
    """HANDOFF sentences with no NEGATION, when the sentence or the one before it (same block) names the AI."""
    bad = []
    for block in text.split("\n"):
        prev = ""
        for s in check.sentences(block):
            ai = re.search(r"\bAI\b|receptionist", s) or re.search(r"\bAI\b|receptionist", prev)
            if ai and HANDOFF.search(s) and not NEGATION.search(s):
                bad.append(s)
            prev = s
    return bad


def test_ai_never_transfers_on_request():
    bad = [(w, s) for w, t in all_visible() for s in handoff_violations(t)]
    assert bad == []


def test_handoff_checker_flags_pronoun_handoff():
    old = ("Yes. With a phone line, the AI receptionist answers 24/7 and books the appointment. "
           "It can also hand the call to someone at the front desk.")
    assert handoff_violations(old) == ["It can also hand the call to someone at the front desk."]
    new = old.replace("It can also hand the call to someone at the front desk.",
                      "It takes a message, and only a keypad extension reaches someone at the front desk.")
    assert handoff_violations(new) == []


def test_no_dashes():
    bad = [(w, d) for w, t in scan_files() for d in DASHES if d in t]
    assert bad == []


def test_no_911():
    bad = [(w, m.group(0)) for w, t in scan_files() for m in NO_911.finditer(t)]
    assert bad == []


def test_no_document_numbers():
    bad = [(w, m.group(0)) for w, t in page_texts() for m in DOC_NO.finditer(t)]
    assert bad == []


def test_samples_labelled():
    fig = re.compile(r'<figure class="dev\b[^"]*".*?</figure>', re.S)
    bad = []
    for p in check.page_paths():
        html = check.read(p)
        figs = fig.findall(html)
        for f in figs:
            bad += [(p, a) for a in re.findall(r'<img\b[^>]*?\balt="([^"]*)"', f) if not a.startswith("Sample")]
            if "<img" in f and not re.search(r'\balt="', f):
                bad.append((p, "img without alt"))
        if figs and not re.search(r"\bSample\b", check.visible_text(html)):
            bad.append((p, "no visible 'Sample'"))
    assert bad == []


CALLS_ANSWERED = re.compile(r"calls?\b[^.]*\banswered|\banswered\b[^.]*\bcalls?\b|callers? (get|gets) answered|after[- ]hours? calls?\b[^.]*\b(appointments?|booked)|booked when you can't answer", re.I)


def test_crm_pages_tie_answered_calls_to_phone_line():
    """On the CRM page and the industry CRM pages, a sentence or list item saying calls are answered must say 'phone line'."""
    pages = ["crm.html"] + [p for p in check.page_paths() if p.startswith("industries/") and p.endswith("-crm.html")]
    bad = []
    for p in pages:
        html = FAQ_PHONE.sub(" ", CMP.sub(" ", check.read(p)))
        text = check.visible_text(html)
        for s in check.sentences(text):
            if CALLS_ANSWERED.search(s) and not s.rstrip().endswith("?") and not re.search(r"phone line", s, re.I):
                bad.append((p, s))
    assert bad == []
