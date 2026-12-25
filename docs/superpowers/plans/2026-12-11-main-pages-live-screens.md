# Main pages: live screens and + panels on every page

**Goal:** every main page (CRM, Websites, Phone, LedgerPro, Industries, Pricing, Contact) gets the
homepage treatment: moving screen recordings and + pills that open side panels, placed where they
show off a CRM or Top Shelf feature.

**Owner request (Taylor, 2026-12-11, verbatim):** "Please create the other pages that I have stated I
want to be the main pages of the site and keep these animations and + pills in mind and make sure
they are placed in places that showcase the CRM or Top Shelf features in general. I want them on
every page. Go ahead and build them"

**Spec for each page's content:** `C:\Users\taylo\top-shelf-website-redesign\docs\superpowers\specs\2026-12-06-site-redesign-four-products-design.md`
section 6. The pages already exist with that content; this work adds screens, recordings and + panels.

**Worktree:** `C:\Users\taylo\top-shelf-website-home`, branch `feat/home-live-scenes`. Never merge to main.

## Global constraints (every task)

- Claims only from `C:\Users\taylo\Agentic-OS\vault\platter\facts\top-shelf-business-solutions.json`.
  Never edit the facts file, `scripts/sitegen/factgate.py` or any gate to get work through.
- Public copy: no em or en dashes; "find the gap", never "the leak" (literal trade leaks OK); no
  "Signature"; nothing about 911; plain words a busy owner reads in one pass (humanizer style).
- The AI never texts a customer and never hands off to a named person. AI answering and AI booking
  appear only as part of the phone line (Phone page, phone panels).
- Never show these (unconfirmed): price book, memberships, equipment history, map, payroll, call
  transcripts, financing, "coming soon". Call recordings are confirmed.
- LedgerPro features allowed: double-entry books, bank import and reconciliation, receipt capture
  with approval, invoices, mileage, 1099 center, tax center, accountant read-only login,
  multi-company, two-step login, audit log, backups, CRM feed. Never "fills itself from the CRM".
- No doc numbers on customer-facing samples. Every screen carries the sample strip and alt text
  starting "Sample screen:" / "Sample CRM".
- Do not show the same screen twice on one page (still or recording).
- Rebuild: `python -c "import sys;sys.path.insert(0,'scripts');from sitegen import build;build.main()"`
- Tests: `python -m pytest scripts/tests -q -p no:cacheprovider` (all must pass).
- Fact gate: `PYTHONIOENCODING=utf-8 python scripts/sitegen/factgate.py` must print `FACT GATE: clean`.
- Commit on the branch with a descriptive message ending
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Never `git add` `.superpowers/` or `.shots/`.
  Do not push (the controller pushes). No force, amend or stash.

## Existing pieces to reuse

- Recordings (`assets/video/crm/home-services/<stem>.mp4`, still `assets/img/crm/industries/home-services/<stem>.webp`):
  `fp-inbox-open-d` (call answered by the AI receptionist, booked, confirmed),
  `fp-schedule-d` (job lands on the board, on-my-way text, statuses),
  `fp-estimate-hub-live-m` (estimate text arrives, customer approves),
  `fp-get-paid-live-m` (card, tip, charge, payment accepted),
  `fp-review-request-m` (customer gets the review request text, replies).
- Stills only: `fp-today-d`, `fp-reviews-d`, `fp-team-access-d`, `fp-texts-m`, `fp-receipt-m`,
  `fp-estimates-m`, `fp-ledgerpro-bank-d`, plus each industry's screens in `CAPS[<slug>]["screens"]`.
- Recording pipeline: `renders-src/industry-crm/screens/home-services/beats/` (`live.js` scenes,
  `render_beats.py` stills, `render_live.py` videos; see the file headers).
- + pill and panel: `more_btn(pid, name)` and `side_panel(cx, pid, d, lead)` in `scripts/sitegen/build.py`;
  panel content lives in `renders-src/site-content/content-r.json` under `panels`.

---

### Task 1: shared helpers, plus the CRM page

**Files:** `scripts/sitegen/build.py`, `assets/site/motion.js`, `assets/site/menu.js`,
`renders-src/site-content/content-r.json`, `scripts/tests/test_pages.py`.

1. `live_shot(cx, stem, device, role, cls="")` in build.py: the still with the muted recording over
   it, same markup as `beat_video` (refactor `beat_video` to call it, no behavior change on home).
2. motion.js: any `.beat-vid` NOT inside `.stage` plays from the start when it scrolls into view,
   at every screen size (top 75%), and again on re-entry. Home stage behavior unchanged.
3. Side panels may show a recording: `side_panel` accepts `d["live"] = stem`; menu.js plays a
   panel's `.beat-vid` from the start when the panel opens and pauses it on close.
4. CRM page (`crm()`): its feature groups show the matching recordings (inbox for winning the
   work, schedule for running the day, get-paid for getting paid, review-request for reviews, the
   estimate one where estimates are). Every feature card / benefit item that names a feature gets a
   + pill opening a panel (render on top, 3-4 plain bullets, link). At least one recording and at
   least three + pills on the page.
5. Test in `test_pages.py`: for each main page, at least one `beat-vid` whose still and mp4 exist
   and share a stem, and every `data-sp="sp-x"` button has a `<dialog id="sp-x">` (and vice versa).
   It starts failing for the pages later tasks fill in; mark those pages expected-to-fail with
   `pytest.mark.xfail(strict=True)` per page so each later task flips its own page.

### Task 2: Phone page

Hero screen: `fp-inbox-open-d` recording (a call answered by the AI receptionist, booked, text
sent). "Everything the phone does" groups each get a + panel (render + bullets drawn only from the
spec's phone feature list and the facts file). Use `fp-texts-m` (shared text inbox) as a still
where texting is described. Remove its xfail.

### Task 3: LedgerPro page, with a new recording

New recording `fp-ledgerpro-bank-live-d` from `fp-ledgerpro-bank-d.html`: bank transactions come
in and get matched or categorized one by one, a running "to review" count goes down. Built like
the home scenes (page = last frame, `live.js` scene, add to `render_live.py` LIVE, render still and
video). Put it in the hero or "How LedgerPro and the CRM fit together". + panels on the feature
list items (allowed features only). Remove its xfail.

### Task 4: Websites page

A recording in "Pair it with the CRM" (`fp-inbox-open-d` is on Phone; use `fp-schedule-d` or
`fp-review-request-m`, whichever matches the copy). + panels on each "What the $499 site
includes" item and on "You own it". The website stays sellable on its own: nothing says the
CRM is required. Remove its xfail.

### Task 5: Industries page

Home services section: one recording (pick one not used elsewhere on this page). Each industry
section gets a + pill opening a panel with that industry's CRM screen and 3 bullets from its
existing captions in `captions.json` (no new claims). Remove its xfail.

### Task 6: Pricing and Contact pages

Pricing: + pills on the plan and each add-on (reuse `panels.products` entries) and one recording
beside "On every plan" showing a CRM feature the plan includes (`fp-get-paid-live-m`).
Contact: "What happens next" steps get + panels; one recording (`fp-estimate-hub-live-m` or
`fp-review-request-m`) showing what the customer's side looks like. Remove both xfails.

### Final

Whole-branch review, browser check at 1440x900 and 390 wide on every page (recordings play and line
up with their stills, + pills open their panels), Judge gate, push, update the preview artifact.
