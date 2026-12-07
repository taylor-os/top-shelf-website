# Top Shelf site redesign (four products) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the ~770-page old-offer site with the Concept R design grown into a 33-page site that sells only Top Shelf CRM, Websites, Top Shelf Phone and LedgerPro, with every old URL either 301'd to its closest new page or 410 Gone.

**Architecture:** The Concept R generator (`scripts/concepts/r/build.py` + `renders-src/site-content/content-r.json`) moves to `scripts/sitegen/` and writes straight to the repo root. Hand-written site JS/CSS lives in `assets/site/` (the old `assets/site.css` stays for `demo/`). A second module, `scripts/sitegen/redirects.py`, owns a frozen list of every old URL, decides 301/410/keep for each, and writes one generated block into `.htaccess`. Every rule in the spec's section 12 that can be automated is a pytest test in `scripts/tests/`; pure JS logic (bundle total, spend quiz, lead payload) is tested by calling `node` from pytest.

**Tech Stack:** Python 3.13 generators, pytest 9, static HTML/CSS/vanilla JS (GSAP 3.12.5, Lenis 1.1.20 from CDN, as R), Node 26 for JS unit checks, Python Playwright for screenshots, Apache `.htaccess` (mod_alias) on Hostinger.

**Spec:** `docs/superpowers/specs/2026-12-06-site-redesign-four-products-design.md` (approved by Taylor 2026-12-07; section 2 decisions are final). Facts: `C:\Users\taylo\Agentic-OS\vault\platter\facts\top-shelf-business-solutions.json` (read `_note`, 2026-12-06/07 entries). Phone features: `C:\Users\taylo\top-shelf-crm-phone-design\docs\superpowers\specs\2026-12-06-phone-system-design.md` sections 5 and 6a.

**Branch:** in this worktree (`C:\Users\taylo\top-shelf-website-redesign`), `git switch -c feat/site-four-products` from `docs/site-redesign`; push with `git push -u origin feat/site-four-products`. Never merge to `main`.

**Companion plan (must merge and deploy first):** `docs/superpowers/plans/2026-12-07-crm-site-prerequisites.md`. Until it is live, every Contact form lead triggers the CRM's free-audit text.

## Global Constraints

- Nothing goes to `main` (the live site) without Taylor's go. Deploy is not a task here; the plan ends at "ready for Taylor's go".
- Never touch production or FieldPro production. No form posts to `top-shelf-production.up.railway.app` before the go; local checks intercept the request.
- Claims about Top Shelf come only from the facts file. Market numbers only from R's approved list, with source and year on the page.
- No em dashes or en dashes in public copy (`—`, `–`, `&mdash;`, `&ndash;`).
- Humanizer pass (the `humanizer` skill) on all visible copy you add or change, using R's existing copy in `content-r.json` as the voice sample. Prose only: never code, numbers, link targets. It must not add any stat, name, date or claim.
- "Find the gap", never "the leak".
- Every sample screen and sample site is labelled Sample; fictional businesses only.
- No document numbers (invoice, estimate, deal, stock, order numbers) on customer-facing samples.
- No "Signature" plan name anywhere: the plan is "Top Shelf CRM"; Phone and LedgerPro are add-ons picked as a bundle.
- The AI receptionist never transfers to a person on request; only an extension picked on the keypad reaches a person.
- AI call answering is sold only with the phone line ($99/mo per line). AI booking is also available from the website's AI chat.
- LedgerPro is never offered on its own; the phone is never offered without the CRM; the website is sold with or without the CRM.
- Nothing about 911 anywhere on the site; the Phone FAQ says the line is not for emergency calls.
- Prices (verbatim, spec section 3): CRM $99/mo 1 to 10 users, $199/mo 11 to 25, 26+ and multi-location call for pricing; Phone $99/mo per line (one number with several extensions included; each new number another $99); LedgerPro $50/mo; Website $499 one time. Static HTML may only show dollar figures already in the facts file's `stats` (e.g. $99, $199, $50, $499, $198, $120, $21); runtime-computed totals are fine.
- Commit and push the feature branch after each task: `git add <files>`, then `git commit -m "<message>" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"`, then `git push`.
- Test command for every task: `python -m pytest scripts/tests -q` from the repo root. The build: `python scripts/sitegen/build.py`.
- Do not name any page `*-review.html` (an `.htaccess` catch-all 301s them home) and keep `googled4807f62c9c00ace.html` (Search Console verification).

## Review Focus

- A new page's URL matched by a generated 301/410 rule (Apache `Redirect` matches path prefixes): every new page must still answer 200. Test: Task 16 `test_no_rule_hits_a_live_page`.
- Pricing picker fed blank, zero, negative or fractional line counts, or 26+ users: the total must stay a whole dollar amount with lines clamped to 1..20, and 26+ must read "Call for pricing", never a dollar total. Test: Task 9 `test_bundle_total`.
- Spend quiz answered with "$1,200", "abc", a negative, or nothing, or where ours costs more: bad input is ignored, "$1,200" reads as 1200, and the result shows both numbers with no savings line when ours is higher. Test: Task 12 `test_spend_compare`.
- An industry page FAQ that mentions the AI receptionist without the phone line, or says the AI "can hand the call to a person": both are anti-goals. Test: Task 2 `test_ai_answering_needs_phone_line`, `test_ai_never_transfers_on_request`.
- The phone-width menu drifting from the desktop nav (a missing Phone or LedgerPro link at 390 px). Test: Task 1 `test_shell` asserts the menu panel carries the same seven links plus Log in and Try the CRM.

---

### Task 1: Generator at the site root, shared shell, mobile menu

**Files:**
- Move: `scripts/concepts/r/build.py` → `scripts/sitegen/build.py`; `scripts/concepts/r/style.css` → `assets/site/style.css`; `scripts/concepts/r/site.js` → `assets/site/motion.js`; `scripts/concepts/r/theme.js` → `assets/site/theme.js` (all `git mv`)
- Create: `scripts/sitegen/__init__.py` (empty), `scripts/sitegen/check.py`, `assets/site/menu.js`, `scripts/tests/test_site.py`
- Modify: `.gitignore` (add `.shots/`)
- Delete: `scripts/tests/test_focus.py` (guards the old site; its checks are replaced by Tasks 2 and 16)

**Interfaces:**
- Produces `scripts/sitegen/build.py`:
  - `ROOT: Path` (repo root), `SITE = "https://www.topshelfsolutions.io"`
  - `class Ctx(depth: int)` with `.pre` (`"../" * depth`); `crm_img`, `web_img`, `live` now resolve from `.pre` (no `.repo`).
  - `NAV = [("crm.html","CRM"),("websites.html","Websites"),("phone.html","Phone"),("ledgerpro.html","LedgerPro"),("industries.html","Industries"),("pricing.html","Pricing"),("contact.html","Contact")]`
  - `LOGIN = "https://crm.topshelfsolutions.io/login"`, `GA_ID = "G-4QCCJ3HP11"`
  - `shell(cx: Ctx, path: str, title: str, desc: str, body: str, active: str, *, robots: str = "index,follow", jsonld: list[dict] = (), scripts: tuple[str, ...] = ()) -> str`
  - `PAGES: dict[str, Callable[[], str]]` keyed by site-relative path (`"index.html"`, `"industries/vet-crm.html"`, ...)
  - `main(out: Path = ROOT) -> list[str]` writes every `PAGES` entry under `out` and returns the paths. Never deletes anything.
- Produces `scripts/sitegen/check.py`: `page_paths() -> list[str]` (sorted `build.PAGES` keys), `read(path: str) -> str`, `visible_text(html: str) -> str` (text with script/style removed, entities unescaped, plus `<title>`, meta description and every `alt`), `sentences(text: str) -> list[str]`, `js_strings(js: str) -> str` (JS with comments stripped).
- Content: `brand.cta_primary_href` becomes `"contact.html?want=crm"`, `brand.cta_website_href` (new) `"contact.html?want=website"`.

- [ ] **Step 1: Write the failing tests** in `scripts/tests/test_site.py`

```python
from sitegen import build, check

PENDING = {"phone.html", "ledgerpro.html", "faq.html", "terms.html"}  # each later task deletes its entry

def test_every_page_built():
    assert [p for p in check.page_paths() if not (build.ROOT / p).is_file()] == []

@pytest.mark.parametrize("path", check.page_paths())
def test_shell(path):
    s = check.read(path)
    nav = re.search(r'<nav class="nav"[^>]*>(.*?)</nav>', s, re.S).group(1)
    menu = re.search(r'<nav id="menu"[^>]*>(.*?)</nav>', s, re.S).group(1)
    want = [h for h, _ in build.NAV]
    for block in (nav, menu):
        assert [norm(h) for h in re.findall(r'href="([^"]+)"', block) if not h.startswith("http")][:7] == want
    assert build.LOGIN in nav + s and build.LOGIN in menu
    assert re.search(r'class="btn btn-main btn-sm" href="(\.\./)?contact\.html\?want=crm">Try the CRM<', s)
    assert 'aria-controls="menu"' in s and 'aria-expanded="false"' in s
    assert build.GA_ID in s and "assets/events.js" in s
    canon = build.SITE + ("/" if path == "index.html" else "/" + path)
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
    # every href/src outside <script> in every built page resolves on disk (query and #fragment stripped)
    # or is in PENDING; http(s)/mailto/tel/sms/data links are skipped
    ...

def test_build_is_current(tmp_path):
    written = build.main(tmp_path)
    assert [p for p in written if (tmp_path / p).read_bytes() != (build.ROOT / p).read_bytes()] == []
```

`norm(h)` strips leading `../` and any `?`/`#` part.

- [ ] **Step 2: Run** `python -m pytest scripts/tests/test_site.py -q`. Expected: FAIL (`No module named 'sitegen'`).

- [ ] **Step 3: Rework `scripts/sitegen/build.py`**
  - `OUT` and `shutil.rmtree` go; `main(out)` writes `PAGES` with `newline="\n"`, keeping the em/en dash asserts.
  - `TAG` goes from every title; `noindex,nofollow` becomes the `robots` argument (`"noindex,follow"` only for `thank-you.html`, Task 11).
  - `shell()` adds: canonical, `og:title`/`og:description`/`og:image` (`{SITE}/assets/logo-full.png`), the GA4 snippet for `GA_ID` (copy from the current `contact.html` head), `assets/site/theme.js` in head, `assets/site/style.css`, nav from `NAV` plus a Log in link to `LOGIN`, a `<button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">` shown under 960 px, and `<nav id="menu" class="menu-panel" aria-label="Menu" hidden>` with the same `NAV` links, Log in, the Light/Dark switch and Try the CRM. Footer per spec section 6 (the four products, Industries, Compare, FAQ, Privacy, Terms, About only when `about.html` is built). Scripts at the end: GSAP, ScrollTrigger, Lenis (as R), `assets/site/motion.js`, `assets/site/menu.js`, `assets/events.js`, then `scripts`.
  - `PAGES` holds R's 29 pages at their R paths; page functions receive nothing and build their own `Ctx`.
  - Remove the `<p class="concept-tag">` element.
- [ ] **Step 4: Strip the design-preview controls from `assets/site/theme.js`** (background and photo-hero pickers, `HEROS`, `BGS`, `data-bg`/`data-hero` handling); keep Light/Dark, saved choice and the `#theme=` hash. Remove the matching `.bg-pick`, `.pick-row`, `.concept-tag`, `[data-bg]` and `[data-hero]` rules from `assets/site/style.css`.
- [ ] **Step 5: Write `assets/site/menu.js`**: toggles `hidden` and `aria-expanded`; Escape closes and returns focus to the button; a link click closes; crossing 960 px closes. Add `.menu-btn` / `.menu-panel` styles to `style.css` (hide `.nav` and the header Log in below 960 px).
- [ ] **Step 6: Build and test.** `python scripts/sitegen/build.py`, then `python -m pytest scripts/tests -q`. Expected: PASS (`test_concepts.py` still passes against the untouched `preview/`).
- [ ] **Step 7: Commit** `feat(site): generator writes to the site root with the shared shell and phone menu`.

### Task 2: Copy rules and the R copy brought into line

**Files:**
- Create: `scripts/tests/test_rules.py`
- Modify: `renders-src/site-content/content-r.json`, `scripts/sitegen/build.py` (hard-coded strings only)

**Interfaces:**
- Consumes `check.page_paths`, `check.visible_text`, `check.sentences`, `check.js_strings`.
- Produces content: `pricing.plan.name == "Top Shelf CRM"`; the AI receptionist line leaves `pricing.plan.includes` (it moves to the Phone add-on in Task 4).

- [ ] **Step 1: Write the failing tests** in `scripts/tests/test_rules.py`. Each test runs over: the visible text of every built page; every string value in `content-r.json`; `check.js_strings()` of `assets/site/*.js`; and `llms.txt` once it exists.

```python
OLD_PRICE = re.compile(r"\$(299|899|2,500|599|795|1,995|345|1,250|1,500|495)\b")
OLD_NAMES = re.compile(r"\b(Signature|Essentials|Platinum|Get Found|Gap Finder|Map Pack|[A-Z]\w* Blend)\b")
OLD_OFFER = re.compile(r"\bfree audit\b|\baudits?\b(?! log)|\blocal SEO\b|\bSEO (audit|report|job|package)s?\b|\bGoogle Business Profile (fix|optimi[sz]ation)\b", re.I)
LEAK = ["the leak", "money leak", "leaking customers", "leaking money", "plug the leak",
        "plugs the leak", "plugging the leak", "find the leak"]          # facts file banned_phrases
AI_ANSWER = re.compile(r"AI (receptionist|call answering|phone answering)|answers (calls )?24/7", re.I)
PHONE_PLAN = re.compile(r"phone (line|plan)|Top Shelf Phone|per line|Phone add-on", re.I)
HANDOFF = re.compile(r"hand(s|ed|ing)? (it|the call|calls|callers?)\b|transfer|put (you|them|callers?) through|to a (real )?person|to someone", re.I)
NEGATION = re.compile(r"extension|keypad|never|doesn't|does not|won't|\bnot\b", re.I)
DOC_NO = re.compile(r"\b(Invoice|Estimate|INV|EST|Order|Deal|Stock|RO|WO)\s*(#|No\.?)\s*\d+")

def test_no_old_prices(): ...            # OLD_PRICE finds nothing
def test_no_old_names_or_offer(): ...    # OLD_NAMES (case-sensitive) and OLD_OFFER find nothing
def test_gap_not_leak(): ...             # no LEAK phrase, case-insensitive
def test_fifty_dollars_is_only_ledgerpro():
    # every sentence containing r"\$50\b" also contains "LedgerPro" or "bookkeeping"
def test_ai_answering_needs_phone_line():
    # every sentence matching AI_ANSWER on any page except phone.html also matches PHONE_PLAN
def test_ai_never_transfers_on_request():
    # every sentence containing "AI" or "receptionist" and matching HANDOFF also matches NEGATION
def test_no_dashes(): ...                # "—", "–", "&mdash;", "&ndash;" absent from page files, content-r.json, assets/site/*.js, llms.txt
def test_no_911(): ...                   # re r"\b(911|E911|933)\b" absent everywhere above
def test_no_document_numbers(): ...      # DOC_NO absent from visible text
def test_samples_labelled():
    # every <img> inside <figure class="dev ..."> has alt starting "Sample";
    # every page with such a figure shows the word "Sample" in visible text
```

- [ ] **Step 2: Run** `python -m pytest scripts/tests/test_rules.py -q`. Expected: FAIL (Signature, "can hand the call to a person", AI answers 24/7 on industry FAQs without the line).
- [ ] **Step 3: Fix `content-r.json`.** "Signature plan" becomes "Top Shelf CRM" (or "the CRM") everywhere; "Not part of the Signature plan" becomes the website being sold on its own or with the CRM; every "can hand the call to a person" line is rewritten to the 2026-12-06 rule (the AI takes a message; only a keypad extension reaches a person); every "The AI receptionist answers 24/7" owners-ask answer names the Top Shelf Phone line; remove "An AI receptionist that answers 24/7 and books jobs, included with each phone line" from `pricing.plan.includes`. Keep the AI chat on the customer's website (booking from the website is allowed without the phone). Mirror the same fixes in any hard-coded string in `build.py`.
- [ ] **Step 4: Humanizer pass** on every string changed in Step 3.
- [ ] **Step 5: Build, run all tests.** Expected: PASS.
- [ ] **Step 6: Commit** `copy(site): no Signature name, AI answering only with the phone line, no AI hand-off on request`.

### Task 3: Home page

**Files:**
- Modify: `scripts/sitegen/build.py` (`home()`, new `pricing_summary(cx)`), `content-r.json` (`products`, `home.sections.fit`, `home.sections.setup`, `home.sections.pairs.everyone_else`)
- Create: `scripts/tests/test_pages.py`

**Interfaces:**
- Produces `pricing_summary(cx: Ctx) -> str`: section `id="pricing"` with four boxes in order CRM (three tiers), Phone (add-on), LedgerPro (add-on), Website, the terms list and a link to `pricing.html`. Task 4 reuses it.
- Produces content `products`: list of 4 `{key, name, price, period, href, body, addon}`; keys `crm`, `website`, `phone`, `ledgerpro`; hrefs `crm.html`, `websites.html`, `phone.html`, `ledgerpro.html`; `addon` true for phone and ledgerpro.

- [ ] **Step 1: Write the failing tests**

```python
def ids(path): return re.findall(r'<section[^>]* id="([^"]+)"', check.read(path))

def test_home_sections_in_order():
    want = ["products", "crm", "fit", "pairs", "switch", "costs", "team", "setup", "pricing", "faq"]
    got = [i for i in ids("index.html") if i in want]
    assert got == want

def test_home_four_products():
    sec = section("index.html", "products")
    cards = re.findall(r'<li class="prod\b.*?</li>', sec, re.S)
    assert [re.search(r'href="([^"]+)"', c).group(1) for c in cards] == ["crm.html", "websites.html", "phone.html", "ledgerpro.html"]
    for c, price in zip(cards, ["$99", "$499", "$99", "$50"]):
        assert price in check.visible_text(c)
    for c in cards[2:]:
        assert "add to your crm" in check.visible_text(c).lower()

def test_home_industries_strip():
    sec = section("index.html", "pairs")
    assert len(re.findall(r'<li class="pair\b', sec)) == 12
    assert 'href="industries.html#your-business"' in sec and "$99" in check.visible_text(sec)

def test_home_cost_example():
    sec = section("index.html", "costs")
    assert "$198" in check.visible_text(sec) and 'href="compare.html"' in sec
```

`section(path, id)` returns the `<section ... id="...">...</section>` markup (helper in `test_pages.py`).

- [ ] **Step 2: Run, expect FAIL** (no `products` section).
- [ ] **Step 3: Rebuild `home()`** to the spec's ten sections in order: hero (R's three-fears headline, proof chips: flat plan price, no contract, free setup, we move your customer list); `products`; R's Center stage (`id="crm"`); `fit` (one flow: website brings the lead, phone and texts land in the CRM, job booked and paid, LedgerPro books the money); `pairs` (12 pairs plus an "Everyone else" card: built for your business at the same $99, linking `industries.html#your-business`); `switch`; `costs` (R's cited comparison, $99 plan + $99 line = $198, link to Compare); `team`; `setup` (free setup, we import your customers, port your number); `pricing_summary`; FAQ (R's picks, trimmed); closing CTA. Drop the home's website split and phone-line sections (that copy lives on Websites and Phone). Facts used: prices, no contract, free setup and import, port or new number.
- [ ] **Step 4: Humanizer pass** on new strings. **Step 5: Build, run all tests, expect PASS.**
- [ ] **Step 6: Commit** `feat(site): home sells the four products`.

### Task 4: CRM page

**Files:** Modify `scripts/sitegen/build.py` (`crm()`), `content-r.json` (`crm.bundle`, `pricing.addons`). Test: `scripts/tests/test_pages.py`.

**Interfaces:**
- Produces content `pricing.addons`: `[{"key":"phone","name":"Top Shelf Phone","price":99,"label":"$99","period":"a month per line","body":...},{"key":"ledgerpro","name":"LedgerPro","price":50,"label":"$50","period":"a month","body":...}]`. Tasks 3, 9 and 15 read it.
- Produces section ids on `crm.html`: `bundle`, `your-business` (R's "built for your trade" custom block, `C["custom"]`).

- [ ] **Step 1: Failing test**

```python
def test_crm_bundle_choices():
    sec = section("crm.html", "bundle")
    t = check.visible_text(sec)
    assert "$99" in t and "per line" in t and "extension" in t.lower() and "$50" in t
    for href in ("phone.html", "ledgerpro.html", "pricing.html"):
        assert f'href="{href}"' in sec
    assert 'id="your-business"' in check.read("crm.html")
    incl = check.visible_text(section("crm.html", "plan"))
    assert "AI receptionist" not in incl
```

- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Update `crm()`** to R's section list (spec section 6, CRM) with the plan block given `id="plan"`, a `bundle` section (Phone and LedgerPro as the add-ons you pick, each linking its page, plus "see the total" linking Pricing), `id="your-business"` on the custom block, and `pricing_summary(cx)` replacing R's `pricing(cx)`.
- [ ] **Step 4: Humanizer, build, test PASS.** **Step 5: Commit** `feat(site): CRM page shows the add-on bundle`.

### Task 5: Websites page

**Files:** Modify `build.py` (`websites()`), `content-r.json` (`websites.standalone`, `websites.with_crm`, `websites.ownership`, `websites.show_ongoing_seo_answer: false`, `websites.faq`). Test: `test_pages.py`.

**Interfaces:** Produces section ids `just-a-website`, `with-crm`, `ownership`, `samples` on `websites.html`.

- [ ] **Step 1: Failing test**

```python
def test_websites_paths():
    s = check.read("websites.html"); t = check.visible_text(s).lower()
    assert 'href="contact.html?want=website"' in section("websites.html", "just-a-website")
    assert 'href="contact.html?want=crm"' in section("websites.html", "with-crm") or "crm.html" in section("websites.html", "with-crm")
    own = check.visible_text(section("websites.html", "ownership")).lower()
    assert "you own" in own and "upkeep" in own and "set" in own
    assert "is there a monthly fee for the website?" in t
    assert ("ongoing seo" in t) == content()["websites"]["show_ongoing_seo_answer"]
    assert len(re.findall(r'<li class="site\b', section("websites.html", "samples"))) == 13
    assert any("ai chat" in x.lower() and "book" in x.lower() for x in check.sentences(check.visible_text(s)))
```

- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Build the page**: R's Websites page plus "Just want a website?" (bought on its own, Get a website button), "Pair it with the CRM", ownership (customer owns it, pays the upkeep such as the server directly, we set everything up), the 13-site Sample gallery, the AI chat that books into the CRM. FAQ adds "you don't need the CRM to buy it" and "Is there a monthly fee for the website?" (no fee to Top Shelf; you pay the upkeep directly). The "Do you do ongoing SEO? No." answer renders only when `show_ongoing_seo_answer` is true (still awaiting Taylor).
- [ ] **Step 4: Humanizer, build, test PASS.** **Step 5: Commit** `feat(site): websites page with a stand-alone path and ownership terms`.

### Task 6: Phone page (new)

**Files:** Modify `build.py` (new `phone()`, add to `PAGES`), `content-r.json` (new `phone` block). Test: `test_pages.py`. Remove `"phone.html"` from `PENDING` in `test_site.py`.

**Interfaces:**
- Content `phone`: `{eyebrow, h1, sub, covers: [...], features: [{key, title, items: [...]}], only_with_crm, faq: [...], closing}`.
- Feature keys (each rendered as `<article id="f-<key>">`): `access`, `numbers`, `groups`, `flows`, `caller`, `hours`, `voicemail`, `blocked`, `calling`, `transfer`, `texts`, `usage`, `ai-receptionist`, `ai-booking`, `desk-phones`.

- [ ] **Step 1: Failing test**

```python
FEATURES = ["access", "numbers", "groups", "flows", "caller", "hours", "voicemail", "blocked",
            "calling", "transfer", "texts", "usage", "ai-receptionist", "ai-booking", "desk-phones"]

def test_phone_page():
    s = check.read("phone.html"); t = check.visible_text(s).lower()
    for key in FEATURES:
        assert f'id="f-{key}"' in s
    for phrase in ("$99", "per line", "extension", "only with the top shelf crm", "port", "new number",
                   "no setup fee", "overage", "usage", "keypad", "emergency"):
        assert phrase in t, phrase
    assert "telnyx.com/pricing" in s and "prices read" in t
    assert not re.search(r"\b(fax|video call|international|barge|queue|911)\b", t)
```

- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Write `phone()` and the `phone` copy** from the phone design (sections 5 and 6a) and the facts file only. Hero: one business number for the whole team, inside the CRM, $99/mo per line; one line covers a team with several extensions; another number is another $99. Features (spec section 6, Phone): per-person access; numbers, port or new; ring groups (all at once, in order, take turns); call flows with menus and extensions; checking the caller (known client, their assigned person, tag, pipeline stage); hours and holidays; voicemail with transcription; blocked numbers; calling from the app or ringing your cell; hold and transfer (cold and warm); the shared text inbox with assign and done; the usage page; the AI receptionist (answers, asks the business's questions, books, sends summaries; only extensions picked on the keypad reach a person); AI booking; desk phones. You may add other items from design sections 5 and 6a (listen in and whisper, voicemail by email, after-hours auto-reply, caller pop-up, test a flow before it goes live, ring whoever is working today). Never list the parked items (fax, video calls, international numbers), the "only if customers ask" extras (queues, barge-in, analytics) or in-app billing, and say nothing about 911. Then: what the $99 covers (usage up to $99, overage billed, the usage page, no setup fee, keep your number or get a new one, texting registration handled); R's Telnyx rate table via `table()` from `compare.phone_line` with its read date and worked example; "Only with the Top Shelf CRM"; FAQ (includes "not for emergency calls"); CTA `contact.html?want=crm,phone`. No brand names for desk phones.
- [ ] **Step 4: Humanizer, build, test PASS.** **Step 5: Commit** `feat(site): phone page with the full planned feature set`.

### Task 7: LedgerPro page (new)

**Files:** Modify `build.py` (new `ledgerpro()`, add to `PAGES`), `content-r.json` (new `ledgerpro` block with `"features": []`). Test: `test_pages.py`. Remove `"ledgerpro.html"` from `PENDING`.

**Interfaces:** Content `ledgerpro`: `{eyebrow, h1, sub, feed, features, isnt, connects, faq, closing}`. Section ids: `feed`, `features` (only when `features` is non-empty), `isnt`, `connects`.

- [ ] **Step 1: Failing test**

```python
def test_ledgerpro_page():
    s = check.read("ledgerpro.html"); t = check.visible_text(s).lower()
    assert "$50" in t and "crm" in t
    assert any("quickbooks" in x and re.search(r"\bno\b|doesn't|does not", x) for x in check.sentences(t))
    assert any("tax advice" in x and "not" in x for x in check.sentences(t))
    feed = check.visible_text(section("ledgerpro.html", "feed")).lower()
    for p in PAIRS:
        assert p["industry_label"].lower() not in feed
    assert "dealer" not in feed and "fills itself" not in t
    assert ('id="features"' in s) == bool(content()["ledgerpro"]["features"])
    assert 'href="contact.html?want=crm,ledgerpro"' in s
```

- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Write the page**: hero (bookkeeping that connects to your Top Shelf CRM, $50/mo, added to the CRM); `feed` (the CRM feed is being built for every CRM customer and is rolling out; name no industry); `features` only when `ledgerpro.features` is filled (the candidate list in spec section 6 needs Taylor's approval and a facts-file entry first; leave it empty); `isnt` (no QuickBooks sync, not tax advice); `connects` (CRM payments and invoices flow into the books); FAQ; CTA Try the CRM (LedgerPro is added during setup).
- [ ] **Step 4: Humanizer, build, test PASS.** **Step 5: Commit** `feat(site): LedgerPro page, add-on only, feed rolling out`.

### Task 8: Industries hub, "See your business" picker, pair pages, dealer walkthrough

**Files:**
- Modify: `build.py` (`industries()`, `ind_crm()`, `ind_web()`), `content-r.json` (`industries.your_business`, `industries.picker`, `dealers_walkthrough`)
- Create: `assets/site/picker.js`; `assets/dealers/{owner,sales,finance,service}-{desktop,phone}.webp` (from `origin/feat/dealers-walkthrough`)
- Test: `test_pages.py`

**Interfaces:**
- Produces on `industries.html`: `<div class="syb" data-picker>` with `role="radiogroup"` holding 12 `role="radio"` chips, each with `data-web` and `data-crm` image paths and `aria-checked` (first `true`); the 12 `<article id="<slug>">` rows stay as the no-JS fallback; a 13th card `id="your-business"` linking `crm.html#your-business`.
- `picker.js`: `pick(i: number)` swaps the panel images, alt text and labels; arrow keys move between chips (port `pick()` and the chip keyboard handling from `assets/see-your-business.js`).
- Produces `industries/car-lots-crm.html` section `id="walkthrough"`.

- [ ] **Step 1: Failing tests**

```python
def test_industries_picker():
    s = check.read("industries.html")
    grp = re.search(r'role="radiogroup".*?</div>', s, re.S).group(0)
    chips = re.findall(r'<button[^>]*role="radio"[^>]*>', grp)
    assert len(chips) == 12 and 'aria-checked="true"' in chips[0]
    for c in chips:
        for attr in ("data-web", "data-crm"):
            assert (ROOT / re.search(attr + r'="([^"]+)"', c).group(1)).is_file()
    assert 'id="your-business"' in s and 'href="crm.html#your-business"' in s
    assert "assets/site/picker.js" in s

def test_pair_pages_sell_the_crm_and_addon():
    for p in PAIRS:
        t = check.visible_text(check.read(f"industries/{p['slug']}-crm.html"))
        assert "Top Shelf CRM" in t and "$99" in t

def test_dealer_walkthrough():
    s = check.read("industries/car-lots-crm.html")
    sec = section("industries/car-lots-crm.html", "walkthrough")
    for role in ("owner", "sales", "finance", "service"):
        for kind in ("desktop", "phone"):
            assert f"assets/dealers/{role}-{kind}.webp" in sec
    t = check.visible_text(s)
    assert "Full Suite" not in t and "Basic" not in t and "Sample" in check.visible_text(sec)
```

- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Bring the dealer screens over**: `git checkout origin/feat/dealers-walkthrough -- assets/dealers/owner-desktop.webp assets/dealers/owner-phone.webp assets/dealers/sales-desktop.webp assets/dealers/sales-phone.webp assets/dealers/finance-desktop.webp assets/dealers/finance-phone.webp assets/dealers/service-desktop.webp assets/dealers/service-phone.webp` (not the PDF, not `dealers.html`). Open each image and look: fictional business only, no deal, stock or invoice numbers visible. Drop any image that fails and adjust the test's role list, noting it in the commit.
- [ ] **Step 4: Build**: the hub keeps R's 12 rows, adds the `your-business` card and the picker (default the first pair; images from `web_img(p,"d")` and the pair's first desktop CRM screen; every image Sample-labelled). Pair CRM pages: the price card reads Top Shelf CRM $99 a month with the phone line as an add-on. `car-lots-crm.html` gains `walkthrough`: one block per role with its desktop and phone screen, labelled Sample, one caption each describing only what the screen shows (port the role intros from `git show origin/feat/dealers-walkthrough:dealers.html`; drop the Basic / Full Suite plan table, which conflicts with "it's just the CRM").
- [ ] **Step 5: Humanizer, build, test PASS.** **Step 6: Commit** `feat(site): industries hub with the in-page picker; dealer walkthrough on the car-lots CRM page`.

### Task 9: Pricing page and bundle picker

**Files:** Modify `build.py` (new `pricing_page()` writing `pricing.html`, replacing the old file), `content-r.json` (`pricing_page`). Create `assets/site/pricing.js`, `scripts/tests/test_js.py`. Test also in `test_pages.py`.

**Interfaces:**
- `assets/site/pricing.js` exports (via `if (typeof module === "object" && module.exports) module.exports = { bundleTotal }`; DOM wiring only runs when `document` exists):
  `bundleTotal({ users: "1-10"|"11-25"|"26+", phone: boolean, lines: any, ledgerpro: boolean }) -> number | null`. CRM 99 / 199 / null for 26+ or an unknown value; phone adds `99 * lines` when `phone` is true, `lines = parseInt(lines)` clamped to 1..20 (NaN or <1 becomes 1); ledgerpro adds 50; the website is never added.
- `scripts/tests/test_js.py` helper `js(module: str, call: str) -> Any`: runs `node -e "const m=require(<abs path>);console.log(JSON.stringify(m.<call>))"` and parses the output; skips the module's tests when `shutil.which("node")` is None.
- Page markup: `<form id="bundle">` with `<select name="users">` (`1-10`, `11-25`, `26+`), `<input type="checkbox" name="phone">`, `<input type="number" name="lines" min="1" max="20" value="1">`, `<input type="checkbox" name="ledgerpro">`, `<output id="bundle-total">$99</output>`; website box `id="website"`.

- [ ] **Step 1: Failing tests**

```python
@pytest.mark.parametrize("args,total", [
    ({"users": "1-10"}, 99),
    ({"users": "1-10", "phone": True, "lines": 1}, 198),
    ({"users": "1-10", "phone": True, "lines": 1, "ledgerpro": True}, 248),
    ({"users": "11-25", "phone": True, "lines": 2, "ledgerpro": True}, 447),
    ({"users": "11-25", "ledgerpro": True}, 249),
    ({"users": "1-10", "phone": True, "lines": 0}, 198),
    ({"users": "1-10", "phone": True, "lines": -3}, 198),
    ({"users": "1-10", "phone": True, "lines": "2.7"}, 297),
    ({"users": "1-10", "phone": True, "lines": 99}, 99 + 99 * 20),
    ({"users": "1-10", "phone": False, "lines": 5}, 99),
    ({"users": "26+", "phone": True}, None),
    ({"users": "lots"}, None),
])
def test_bundle_total(args, total):
    assert js("assets/site/pricing.js", f"bundleTotal({json.dumps(args)})") == total

def test_pricing_page():
    s = check.read("pricing.html"); t = check.visible_text(s).lower()
    form = re.search(r'<form id="bundle".*?</form>', s, re.S).group(0)
    assert re.findall(r'<option value="([^"]+)"', form) == ["1-10", "11-25", "26+"]
    for name in ("phone", "lines", "ledgerpro"):
        assert f'name="{name}"' in form
    assert '<output id="bundle-total"' in form and "$99<" in form
    web = check.visible_text(section("pricing.html", "website")).lower()
    assert "$499" in web and "one time" in web and "with or without the crm" in web
    for phrase in ("$198", "no setup fee", "no contract", "export", "call for pricing", "overage"):
        assert phrase in t
    assert 'href="phone.html' in s and "assets/site/pricing.js" in s
```

- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Write `pricing.js`** (pure `bundleTotal` plus wiring: on any `input`/`change` in `#bundle`, write `"$" + total` or "Call for pricing" into `#bundle-total`; enable `lines` only while `phone` is ticked) **and the page**: CRM by team size, the two add-ons to tick (Phone $99/mo per line, extensions included; LedgerPro $50/mo), the running monthly total, the $499 website beside it (`id="website"`, with or without the CRM), the $198 example (CRM + one phone line), no setup fee / no contract / no export fee, the phone overage explainer linking Phone, multi-location and 26+ call for pricing, the pricing FAQ. A `<noscript>` line lists the prices so the page reads without JS.
- [ ] **Step 4: Humanizer, build, test PASS.** **Step 5: Commit** `feat(site): pricing page with the CRM plus add-on bundle total`.

### Task 10: Compare (with Switching folded in) and FAQ

**Files:** Modify `build.py` (`compare()`, new `faq_page()`), `content-r.json` (`compare.switching` grows; `faq_page` headings). Test: `test_pages.py`. Remove `"faq.html"` from `PENDING`.

**Interfaces:** `compare.html` section `id="switching"`. `faq.html` sections `id="faq-crm"`, `faq-websites`, `faq-phone`, `faq-ledgerpro`, `faq-pricing`, built from `crm.faq`, `websites.faq`, `phone.faq`, `ledgerpro.faq`, `pricing_page.faq` (deduplicated by question, first group wins). Task 15 adds its FAQPage JSON-LD.

- [ ] **Step 1: Failing tests**

```python
def test_compare_switching():
    t = check.visible_text(section("compare.html", "switching")).lower()
    for phrase in ("import", "port", "30 days", "no contract"):
        assert phrase in t

def test_faq_has_every_question_once():
    c = content(); s = check.read("faq.html")
    qs = re.findall(r"<summary>(.*?)</summary>", s)
    assert len(qs) == len(set(qs))
    for key in (("crm", "faq"), ("websites", "faq"), ("phone", "faq"), ("ledgerpro", "faq"), ("pricing_page", "faq")):
        for q in c[key[0]][key[1]]:
            assert html.escape(q["q"], quote=False) in qs
```

- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Implement.** Switching folds into Compare (the spec allows it; the facts are thin: we import your customers, port your number, 30 days' notice, no contract), so no `switching.html` exists. FAQ page groups every product's FAQ.
- [ ] **Step 4: Humanizer, build, test PASS.** **Step 5: Commit** `feat(site): switching folded into compare; one FAQ page`.

### Task 11: Contact form, thank-you, booking

**Files:**
- Modify: `build.py` (new `contact()`, `thank_you()`, `booking()` replacing the hand-written files), `content-r.json` (`contact`, `thank_you`, `booking`)
- Create: `assets/site/contact.js`, `assets/site/booking.js` (the current `booking.html` script, moved, with copy repointed), `scripts/tests/test_forms.py`
- Test: `scripts/tests/test_js.py`

**Interfaces:**
- `contact.js` exports `leadPayload(fields: object, spend: object|null, page: string) -> object` and `wantFromQuery(search: string) -> string[]`. Payload keys: `name, business, email, phone` (trimmed), `need` (`"Users: " + users` plus `"\n" + note` when a note exists), `industry`, `sms_consent` (boolean), `source: "website-form"`, `interests` (array, order crm/website/phone/ledgerpro), `page`, and `spend` only when `spend` is a non-empty object. DOM wiring: ticks the boxes from `wantFromQuery(location.search)`, reads `sessionStorage.ts_spend` inside try/catch (blocked storage means no spend), posts JSON to the form action, goes to `thank-you.html` only on `{ok:true}`, otherwise shows the call/text/email fallback (keep the current wording rule: never say it went through unless it did).
- Form posts to `https://top-shelf-production.up.railway.app/api/website-lead` (unchanged endpoint). `source` is `website-form`, which the CRM already accepts (the old `try-crm` value is silently stored as `website-chat`).

- [ ] **Step 1: Failing tests** (`test_forms.py` and `test_js.py`)

```python
LEAD_FIELDS = {"name", "business", "email", "phone", "industry", "need", "sms_consent", "source", "interests"}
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

def test_booking_page():
    s = check.read("booking.html"); js_ = check.js_strings(check.read("assets/site/booking.js"))
    assert "audit" not in (check.visible_text(s) + js_).lower()
    assert 'name="sms_consent"' in js_ and "sms_consent:" in js_
    assert "demo" in check.visible_text(s).lower()

def test_thank_you(): assert "noindex" in check.read("thank-you.html")

def test_lead_payload():
    f = {"name": " Pat ", "business": "Pat Co", "phone": "9405550100", "email": "", "industry": "vet",
         "users": "11-25", "need": "hi", "sms_consent": "yes", "interests": ["crm", "phone"]}
    got = js("assets/site/contact.js", f"leadPayload({json.dumps(f)}, {{\"crm\":120}}, '/contact.html')")
    assert got == {"name": "Pat", "business": "Pat Co", "email": "", "phone": "9405550100",
                   "need": "Users: 11-25\nhi", "industry": "vet", "sms_consent": True, "source": "website-form",
                   "interests": ["crm", "phone"], "page": "/contact.html", "spend": {"crm": 120}}
    bare = js("assets/site/contact.js", "leadPayload({\"name\":\"A\",\"phone\":\"1\",\"users\":\"1-10\"}, null, '/c')")
    assert bare["interests"] == [] and "spend" not in bare and bare["sms_consent"] is False and bare["need"] == "Users: 1-10"

@pytest.mark.parametrize("q,want", [("?want=crm,ledgerpro", ["crm", "ledgerpro"]), ("?want=website", ["website"]),
                                    ("?want=bogus", []), ("", [])])
def test_want_from_query(q, want):
    assert js("assets/site/contact.js", f"wantFromQuery({json.dumps(q)})") == want
```

- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Build Contact** per spec section 6 (name, business, phone, email, industry, number of users, the four interest boxes, message, SMS consent; beside it phone, email, the booking link and what happens next: we call you, then send a demo). The consent label keeps today's wording minus "audit". **Thank-you** in the new shell (`robots="noindex,follow"`, next steps, no prices beyond facts). **Booking**: move the current `booking.html` widget script verbatim into `assets/site/booking.js` (same `/api/booking/slots` and `/api/booking` calls and local-host switch), repoint copy to a demo call, add an SMS consent checkbox to its form with the same 10DLC wording and send `sms_consent` in the JSON body (the CRM ignores it until the companion plan's Task 5 merges).
- [ ] **Step 4: Humanizer, build, test PASS.** **Step 5: Commit** `feat(site): contact form with product interests and SMS consent; booking repointed to a demo call`.

### Task 12: Spend quiz pop-up (replaces the gap quiz and "See your business")

**Files:** Create `assets/site/spend-quiz.js`. Modify `build.py` (shell loads it), `content-r.json` (`spend_quiz` labels; JS reads them from a `<script type="application/json" id="spend-quiz-copy">` block the shell writes). Test: `test_js.py`, `test_pages.py`.

**Interfaces:**
- `spendCompare(answers: {crm?, website?, phone?, accounting?}, opts: {users: string, lines?: any}) -> { rows: [{key, theirs, ours, oneTime}], theirsMonthly: number, oursMonthly: number|null, diff: number|null, answered: number }`.
  - `parseMoney(v) -> number|null`: strips `$`, `,` and spaces; blank, non-numeric or negative is `null` (not answered).
  - Ours: crm 99 (`1-10`), 199 (`11-25`), `null` (`26+`); phone `99 * lines` (lines clamped 1..20, default 1); accounting 50 (LedgerPro); website `{ours: null, oneTime: 499}`.
  - Monthly totals add only answered crm, phone and accounting, on both sides; the website row is shown alone and never summed. `diff = theirsMonthly - oursMonthly`, `null` when any answered row has `ours === null`.
- Pop-up rules (port from `assets/see-your-business.js`): opens at 45% scroll or exit intent, once per session, a 7-day dismiss, plus an always-visible "What do you pay now?" tab; `role="dialog"`, `aria-modal`, focus trap, Escape closes. Results store `{crm, website, phone, accounting}` numbers in `sessionStorage.ts_spend` and end at Try the CRM (`contact.html?want=crm`). Not loaded on `contact.html`, `thank-you.html`, `booking.html`, `privacy.html`, `terms.html`.

- [ ] **Step 1: Failing tests**

```python
@pytest.mark.parametrize("answers,opts,want", [
    ({"crm": "150", "phone": "$80", "accounting": "60"}, {"users": "1-10"}, (290, 248, 42, 3)),
    ({"crm": "50"}, {"users": "1-10"}, (50, 99, -49, 1)),
    ({"crm": "", "phone": "abc", "accounting": "-5"}, {"users": "1-10"}, (0, 0, 0, 0)),
    ({"crm": "1,200"}, {"users": "26+"}, (1200, None, None, 1)),
    ({"website": "45"}, {"users": "1-10"}, (0, 0, 0, 1)),
    ({"phone": "100"}, {"users": "1-10", "lines": 2}, (100, 198, -98, 1)),
])
def test_spend_compare(answers, opts, want):
    r = js("assets/site/spend-quiz.js", f"spendCompare({json.dumps(answers)}, {json.dumps(opts)})")
    assert (r["theirsMonthly"], r["oursMonthly"], r["diff"], r["answered"]) == want

def test_website_row_is_one_time():
    r = js("assets/site/spend-quiz.js", 'spendCompare({"website":"45"},{"users":"1-10"})')
    assert r["rows"] == [{"key": "website", "theirs": 45, "ours": None, "oneTime": 499}]

def test_popups_swapped():
    no_quiz = {"contact.html", "thank-you.html", "booking.html", "privacy.html", "terms.html"}
    for p in check.page_paths():
        s = check.read(p)
        assert "gap-quiz.js" not in s and "see-your-business.js" not in s
        assert ("assets/site/spend-quiz.js" in s) == (p not in no_quiz)
    strings = check.js_strings(check.read("assets/site/spend-quiz.js"))
    assert "%" not in strings and not re.search(r"\bsav(e|es|ings)\b", strings, re.I)
```

- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Write `spend-quiz.js`**: four money questions (CRM, website, phone system, accounting) plus team size; the result lists each answered row next to our price, both monthly totals, and one plain sentence from `diff` (positive: how much less a month ours is than what they pay; zero or negative: just the two totals); the website row says $499 one time and that they pay their own upkeep. Only their numbers and our prices; no market stats.
- [ ] **Step 4: Humanizer on the quiz copy, build, test PASS.** **Step 5: Commit** `feat(site): spend quiz pop-up replaces the gap quiz`.

### Task 13: Concierge chat widget, fallback script rewritten

**Files:** Create `assets/site/concierge.js` (ported from `assets/site.js`: the concierge shell, the retrieval engine and the lead-capture + AI hand-over blocks only). Modify `assets/site/style.css` (port the `.tsc-*` rules from `assets/site.css`, restyled to R's tokens, light and dark), `build.py` (shell loads it on every page). Test: `test_pages.py`.

**Interfaces:** Unchanged contract with the CRM: `LEAD_ENDPOINT` `https://top-shelf-production.up.railway.app/api/website-lead` with `source: 'website-chat'`, `CHAT_ENDPOINT` `.../api/website-chat`; the AI answers come from the CRM (`AiReceptionist::chatInstructions()`, rewritten by the companion plan). The `[data-open-chat]` hook stays.

- [ ] **Step 1: Failing test**

```python
def test_concierge_fallback():
    js_ = check.read("assets/site/concierge.js"); strings = check.js_strings(js_)
    for price in ("$99", "$199", "$499", "$50"):
        assert price in strings
    assert re.search(r"\$50[^'\"]*LedgerPro|LedgerPro[^'\"]*\$50", strings)
    assert "source: 'website-chat'" in js_
    assert "https://top-shelf-production.up.railway.app/api/website-lead" in js_
    assert "https://top-shelf-production.up.railway.app/api/website-chat" in js_
    assert all("assets/site/concierge.js" in check.read(p) for p in check.page_paths())
```

(`test_rules.py` already sweeps this file for Signature, `$50` lines, audits, dashes and AI hand-off.)
- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Port and rewrite** the scripted `INTENTS`: hello; price (CRM $99/mo 1 to 10 users, $199/mo 11 to 25, call for 26+; Phone $99/mo per line with extensions, an add-on to the CRM; LedgerPro $50/mo, an add-on; website $499 one time, on its own or with the CRM); who we are; how it works (request, we call, demo); contact (we call you back); services (the four products); phone (AI answering comes with the phone line; AI booking also from the website chat); LedgerPro (CRM add-on only, not tax advice, no QuickBooks sync). Keep the "only say you're all set on a 2xx" behaviour.
- [ ] **Step 4: Humanizer on the reply strings, build, test PASS.** **Step 5: Commit** `feat(site): concierge chat ported with a four-product fallback script`.

### Task 14: Privacy and Terms drafts (About only with Taylor's words)

**Files:** Modify `build.py` (new `privacy()`, `terms()`, `about()` registered in `PAGES` only when `C.get("about")` is truthy), `content-r.json` (`privacy`, `terms` section lists; no `about` key until Taylor writes it). Test: `test_pages.py`. Remove `"terms.html"` from `PENDING`.

**Interfaces:** `privacy.html` has `id="sms-terms"`; `terms.html` sections `id="services"`, `crm`, `phone`, `website`, `ledgerpro`, `sms`, `changes`, `contact`.

- [ ] **Step 1: Failing tests**

```python
TEN_DLC = ["Message frequency varies", "Msg & data rates may apply", "Reply STOP", "HELP",
           "Consent is not a condition of purchase", "not be shared with third parties"]

def test_privacy():
    s = check.read("privacy.html"); t = check.visible_text(s)
    assert 'id="sms-terms"' in s
    for x in TEN_DLC + ["(469) 833-3033", "contact@topshelfsolutions.io", "Top Shelf CRM", "LedgerPro"]:
        assert x in t, x

def test_terms():
    s = check.read("terms.html"); t = check.visible_text(s).lower()
    for i in ("services", "crm", "phone", "website", "ledgerpro", "sms", "changes", "contact"):
        assert f'id="{i}"' in s
    for phrase in ("30 days", "export", "per line", "extension", "overage", "emergency", "you own",
                   "upkeep", "tax advice", "quickbooks"):
        assert phrase in t, phrase
    for x in TEN_DLC:
        assert x.lower() in t

def test_about_only_with_taylors_words():
    has = bool(content().get("about"))
    assert (ROOT / "about.html").is_file() == has
    assert all(("about.html" in check.read(p)) == has for p in check.page_paths())
```

- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Draft both** from the current `privacy.html` (read it first): privacy rewritten for the four products (what we collect from the forms, chat and booking; how it's used; texting only with consent; no selling; mobile numbers and SMS consent never shared with third parties for marketing; choices; security; contact). Terms new: the four products and their terms from the facts file (CRM month to month, 30 days' notice, free export, no setup fee; Phone $99/mo per line with extensions, overage billed and shown on the usage page, keep or port your number, texting registration handled by Top Shelf, not for emergency calls; Website $499 one time, the customer owns it and pays its upkeep directly, Top Shelf sets it up, and these website terms are stated in writing at delivery; LedgerPro CRM add-on only, not tax advice, no QuickBooks sync), the SMS program terms, changes, contact. No lawyer is lined up (Taylor 2026-12-07): ship the drafts. "Last updated" uses the build date written as a fixed string in content. About is not built.
- [ ] **Step 4: Humanizer, build, test PASS.** **Step 5: Commit** `feat(site): privacy and terms drafts with SMS/10DLC language`.

### Task 15: JSON-LD, llms.txt, sitemap

**Files:** Modify `build.py` (`jsonld` per page; `llms()` writing `llms.txt` from content inside `main`), `scripts/build_sitemap.py` (rewrite). Create `scripts/tests/test_seo.py`. Regenerate `sitemap.xml`, `llms.txt`.

**Interfaces:**
- Every page: `BreadcrumbList`. `index.html`: `Organization` (`@id` `{SITE}/#business`, name, url, logo, telephone `+14698333033`, email, areaServed `US`) and `WebSite`. `pricing.html`: one `Product` (or `Service`) per product with `offers`: CRM 99 and 199 (`priceCurrency` USD, `UnitPriceSpecification` unitText `MONTH`), Top Shelf Phone 99 (per line, MONTH), LedgerPro 50 (MONTH), Website 499. `faq.html`: `FAQPage` from its visible questions.
- `main()` also writes `llms.txt` (so `test_build_is_current` covers it): the four products and prices, the page list (absolute `SITE` URLs of `PAGES` minus `thank-you.html`), and the notes: AI answering only with the phone line, AI booking also from the website chat, LedgerPro only with the CRM, the phone only with the CRM, the website with or without the CRM, the customer owns the website and pays its upkeep.
- `scripts/build_sitemap.py`: `entries() -> list[tuple[str, str, str, str]]` from `sitegen.build.PAGES` minus `thank-you.html`; `index.html` → `{SITE}/`, `booking.html` → `{SITE}/booking`; lastmod = file mtime as today.

- [ ] **Step 1: Failing tests**

```python
def blocks(p): return [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', check.read(p), re.S)]

def test_jsonld_parses_and_prices():
    for p in check.page_paths():
        bs = blocks(p); assert bs, p
        for b in bs:
            prices = walk_prices(b)            # price / lowPrice / highPrice values, "$" and ".00" stripped
            assert set(prices) <= {"99", "199", "50", "499"}, (p, prices)
            assert "Signature" not in json.dumps(b) and "audit" not in json.dumps(b).lower()
    assert {"99", "199", "50", "499"} <= set(walk_prices(blocks("pricing.html")))

def test_faq_jsonld_matches_page():
    faq = next(b for b in blocks("faq.html") if "FAQPage" in json.dumps(b))
    assert [q["name"] for q in find_type(faq, "Question")] == [html.unescape(q) for q in re.findall(r"<summary>(.*?)</summary>", check.read("faq.html"))]

def test_llms():
    t = (ROOT / "llms.txt").read_text(encoding="utf-8")
    for price in ("$99", "$199", "$50", "$499"):
        assert price in t
    for url in re.findall(r"\((https://www\.topshelfsolutions\.io/[^)]*)\)", t):
        path = url.split(".io/")[1] or "index.html"
        assert path in check.page_paths() or path == "booking", url

def test_sitemap_is_exactly_the_site():
    locs = re.findall(r"<loc>([^<]+)</loc>", (ROOT / "sitemap.xml").read_text())
    want = {SITE + "/" if p == "index.html" else SITE + "/booking" if p == "booking.html" else f"{SITE}/{p}"
            for p in check.page_paths() if p != "thank-you.html"}
    assert set(locs) == want and len(locs) == len(want)
```

- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Implement**; run `python scripts/sitegen/build.py` then `python scripts/build_sitemap.py`.
- [ ] **Step 4: Run all tests, PASS.** **Step 5: Commit** `feat(site): JSON-LD, llms.txt and sitemap describe only the four products`.

### Task 16: Remove the old site, generated redirects, fence off old generators

**Files:**
- Create: `scripts/sitegen/old_urls.txt` (frozen, one root path per line), `scripts/sitegen/redirects.py`, `scripts/tests/test_redirects.py`
- Modify: `.htaccess`, `robots.txt`, `scripts/tests/test_pairs.py` (read `content-r.json`; banned list adds "Signature")
- Delete (git rm): every root `*.html`/`*.pdf` not in `build.PAGES` except `googled4807f62c9c00ace.html`; `preview/` (whole folder); `assets/site.js`, `assets/gap-quiz.js`, `assets/see-your-business.js` (no page loads them; `assets/site.css` and `assets/events.js` stay); `renders-src/site-content/content.json`; `scripts/concepts/` (a, b, c, d and the now-empty r); `scripts/tests/test_concepts.py`; the generators: `generate_colony.py`, `colony_specs_*.py`, `generate_pillars.py`, `pillar_specs_*.py`, `generate_corpus.py`, `corpus_specs.py`, `specs_*.py`, `dupe_audit.py`, `generate_vs.py`, `vs_specs_*.py`, `generate_answer_hubs.py`, `wire_*.py`, `inject_faq_schema.py`, `add_crm_by_industry_nav.py`, `adopt_shelf.py`, `build_site_update.py`, `focus_*.py`, `swap_popup.py`, `gap_rename.py`, `fix_sig_band.py`, `seo_audit.py`, `build_flywheel_options.py`, `build_solutions_options.py`, `build_review.py`, `flywheel_options.css`, `solutions_options.css`. Kept: `build_linewright.py`, `build_photo_library.py`, `build_contact_sheets.py`, `build_email_*.py`, `build_signature_preview.py`, `export_crm_webp.py`, `expire_samples.py`, `noindex_samples.py`, `sample_site_seo.py`, `shoot_websites.py`, `build_sitemap.py`.

**Interfaces:**
- `redirects.py`:
  - `OLD_URLS: list[str]` read from `old_urls.txt` (paths like `/for-hvac-companies.html`).
  - `PAIRS = ["home-services","car-lots","auto-repair","auto-detailing","salon-spa","fitness","real-estate","medical-dental","legal","restaurants","retail","vet"]`
  - `pair_of(slug: str) -> str | None`: first match in an ordered keyword table: `auto-detail`→auto-detailing; `auto-body|auto-repair|mobile-mechanic|tire|transmission`→auto-repair; `veterinar`→vet; `real-estate|realtor|mortgage|property-management`→real-estate; `attorney|lawyer|law-firm|-law|bankruptcy|criminal-defense|estate-planning|immigration|personal-injury`→legal; `dent|orthodont|chiropract|dermatolog|optomet|physical-therap|urgent-care`→medical-dental; `salon|barber|spa|massage|nail`→salon-spa; `gym|yoga|personal-trainer|fitness`→fitness; `restaurant|-bars`→restaurants; `retail`→retail; `appliance|electric|fence|floor|foundation|garage|general-contractor|handyman|home-inspect|clean|hvac|junk|landscap|locksmith|mover|moving|paint|pest|plumb|pool|pressure|roof|solar|tree|window`→home-services. No match → `None`.
  - `decide(path: str) -> tuple[str, str | None]`: `("keep", None)` for built pages, `/booking.html`, `/googled4807f62c9c00ace.html`; `("301", target)`; `("410", None)`. Order: keep; the `EXACT` dict; families; else 410.
    - `EXACT`: `industry-home-services`→`/industries/home-services-crm.html`; `industry-legal`→legal-crm; `industry-medical-dental`, `industry-dental`→medical-dental-crm; `industry-real-estate`, `industry-realtor`→real-estate-crm; `industry-restaurants`, `industry-bars`→restaurants-crm; `industry-retail`→retail-crm; `industry-auto`, `industry-salon-spa-fitness`, `industry-custom`, `crm-by-industry`→`/industries.html`; `solution-crm|automation|booking|payments|reviews|marketing|pos|memberships`→`/crm.html`; `solution-ai-phone`→`/phone.html`; `solution-websites-seo`→`/websites.html`; `answers`, `answers-*`→`/faq.html`; `why-us`→`/about.html` if built else `/`; `get-found-package`, `get-found-plus`, `custom-5-page-website`, `one-page-website`, `take-back-your-website`, `website-tune-up`, `one-time-services`→`/pricing.html`; `gap-finder-demo`, `gap-map-demo`, `leak-finder-demo`, `leak-map-demo`, `preview`, `home-centered-review`→`/`; `dealers`→`/industries/car-lots-crm.html`; `alternatives`, `switching-from-hibu-thryv`→`/compare.html`; `google-business-profile-fix`, `map-pack-push`, `review-reply-catch-up`, `get-found-listing-reviews`, `sample-report`, `sample-seo-report.pdf`, `business-photo-refresh`→410.
    - Families (regex on the slug, first match): `-vs-|-alternative$`→`/compare.html`; `^ai-receptionist-|answering-service|ai-receptionist-cost`→`/phone.html`; `^(crm-for|for|marketing-for|automation-for|online-booking-for|review-software-for|best-crm-for)-(.+)$`, `^is-a-crm-worth-it-.+`, `^what-crm-.+`, `^real-estate-crm-cost$`→`/industries/<pair_of>-crm.html`; `^websites-seo-for-(.+)$`, `-website-cost$`, `^how-much-.+-website-costs$`→`/industries/<pair_of>-website.html`. A family match with `pair_of() is None` raises `ValueError` (never a silent default).
  - Targets never carry a `#fragment` (mod_alias may escape it).
  - `render_block() -> str`: `# BEGIN site-redesign-2026-12` ... `# END site-redesign-2026-12`, one `Redirect 301 <old> <target>` or `Redirect gone <old>` per non-keep URL sorted by path, then `RedirectMatch gone ^/preview/`.
  - `write_htaccess(path: Path = ROOT / ".htaccess") -> None`: replaces the marker block, or appends it after the `RedirectMatch 404` lines.

- [ ] **Step 1: Freeze the old URL list** (root files only, live and historical, plus two never-on-main URLs that were shared or ruled):

```bash
{ git ls-tree --name-only origin/main; git ls-tree --name-only docs/site-redesign;
  git log origin/main --name-status --diff-filter=DR --format= | awk '{print $2}'; } \
  | grep -E '^[^/]+\.(html|pdf)$' | sort -u | sed 's|^|/|' > scripts/sitegen/old_urls.txt
printf '/dealers.html\n/industry-realtor.html\n' >> scripts/sitegen/old_urls.txt && sort -u -o scripts/sitegen/old_urls.txt scripts/sitegen/old_urls.txt
```

Expected: about 774 lines.

- [ ] **Step 2: Write the failing tests** in `test_redirects.py`

```python
from sitegen import redirects as r, build, check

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
    rules = parse_mod_alias(ROOT / ".htaccess")   # (kind, source, target): Redirect = prefix on whole path segments, RedirectMatch = regex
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
```

- [ ] **Step 3: Run, expect FAIL.**
- [ ] **Step 4: Implement `redirects.py`** with a `__main__` that calls `write_htaccess()`.
- [ ] **Step 5: Edit `.htaccess` by hand once:** delete the page redirects the block now owns (the `leak-finder-demo`/`leak-map-demo` page lines, `home-centered-review`, `industry-bars`/`-dental`/`-realtor`, `website-tune-up`, `business-photo-refresh`, and the whole `crm-website-focus` block). Keep: cache headers, `Redirect 301 /assets/leak-quiz.js /assets/gap-quiz.js`, the `-review.html` catch-all, the canonical-host and `/booking` rewrites, `Options -Indexes`, the `docs`, `.md` and `demo/_archive` 404s. Then `python scripts/sitegen/redirects.py`.
- [ ] **Step 6: Delete the old files** (the list above) with `git rm`, and drop the `preview` line from `robots.txt`.
- [ ] **Step 7: Run all tests, PASS.** Also `python scripts/sitegen/build.py` and confirm `git status` shows no changes.
- [ ] **Step 8: Commit** `feat(site): remove the old site; every old URL 301s to its closest page or returns 410`.

### Task 17: Full verification, ready for Taylor's go

**Files:** Create `scripts/sitegen/factgate.py`, `scripts/sitegen/shoot.py`, `scripts/sitegen/postdeploy.py`. Modify `scripts/tests/test_site.py` (`PENDING` empty).

**Interfaces:**
- `factgate.py`: for each of `check.page_paths()` plus `llms.txt`, runs `python -m platter.factcheck <abs artifact> C:\Users\taylo\Agentic-OS\vault\platter\facts\top-shelf-business-solutions.json` with `cwd=C:\Users\taylo\Ledger Pro\docs\taylor-os`; prints every violation; exits 1 if any run exits 1 and 2 if any run exits 2 (gate inconclusive, never a pass).
- `shoot.py`: serves the repo root with `http.server` on port 8765, Playwright Chromium; widths 1440x900 and 390x844; themes via `#theme=light` and `#theme=dark`; pages: every top-level page plus `industries/home-services-crm.html` and `industries/home-services-website.html`; full-page PNGs into `.shots/` (gitignored, never committed or filed). Reveal classes forced visible as `scripts/shoot_websites.py` does.
- `postdeploy.py`: run only after the merge (Task 18). For each `OLD_URLS` path: HEAD `https://www.topshelfsolutions.io<path>` without following redirects; `keep` must be 200, `410` must be 410, `301` must have `Location` ending in the target and that target must answer 200. Then every sitemap `<loc>` and every `llms.txt` link must answer 200, and `/preview/index.html` must be 410. Prints failures; exits 1 on any.

- [ ] **Step 1:** Set `PENDING = set()` in `test_site.py`; run `python -m pytest scripts/tests -q`. Expected: all PASS.
- [ ] **Step 2: Fact gate.** `python scripts/sitegen/factgate.py`. Expected: exit 0. Any violation goes back to the copy (or, for a true new fact, to Taylor for a facts-file entry); never edit the facts file to pass.
- [ ] **Step 3: Humanizer sweep** over every visible string in `content-r.json` and the JS reply strings, with R's copy as the voice sample; rebuild; rerun Steps 1 and 2.
- [ ] **Step 4: Screenshots and the look.** `python scripts/sitegen/shoot.py`, then open every PNG: Sample labels visible, nothing overlapping, the menu and both themes readable, prices right. At 390 px also open and close the menu, the spend quiz and the chat.
- [ ] **Step 5: Labelled test lead, locally.** With Playwright, open `contact.html?want=website,phone`, answer the spend quiz first on `index.html`, fill the form with name "TEST LEAD - site check, ignore", and intercept the POST with `page.route("**/api/website-lead", ...)` (fulfil `{"ok":true}`; nothing reaches production). Confirm the captured JSON has `interests == ["website","phone"]`, the `spend` numbers, `sms_consent`, `source == "website-form"`, and the browser lands on `thank-you.html`. The real lead into the CRM and Taylor's alert is Task 18.
- [ ] **Step 6: Commit** `chore(site): verification tools; all checks green`; push.
- [ ] **Step 7: Hand off for the go.** Report to the Manager (who runs the Judge against the spec): branch and last SHA, test count, fact gate 0, the screenshots looked at, and the deploy order: (1) Taylor approves and merges `feat/site-four-products-crm` in `top-shelf-crm` and it deploys; (2) Taylor merges `feat/site-four-products` into `main` here; (3) Task 18. Open items for Taylor: the LedgerPro feature list (facts file), the "ongoing SEO" FAQ line, About copy, the three reviews.

### Task 18: After Taylor merges (post-deploy checks)

Run only after Taylor's go and both merges.

- [ ] **Step 1:** Wait for Hostinger to finish deploying `main`: `curl -sI https://www.topshelfsolutions.io/phone.html` returns 200.
- [ ] **Step 2:** `python scripts/sitegen/postdeploy.py`. Expected: exit 0 (every removed URL is a 301 to a 200 page or a 410; sitemap and `llms.txt` links all 200).
- [ ] **Step 3: Live test lead.** In Chrome, submit the live Contact form as "TEST LEAD - site launch check, ignore" with Website and Phone ticked and a spend-quiz answer. Confirm in the CRM's house account the contact has `interest:website` and `interest:phone` tags and the spend on its form submission, Taylor's email and text alert name the interests, and no free-audit text went out.
- [ ] **Step 4:** Copy the deployed site files to `G:\My Drive\Taylor OS\Projects\Top Shelf\Website\` (skip silently if Drive isn't mounted).
- [ ] **Step 5:** Report the results to Taylor.
