# Top Shelf site redesign: four products (design)

Date: 2026-12-06 · Owner: Taylor · Branch: `docs/site-redesign` (worktree `C:\Users\taylo\top-shelf-website-redesign`, cut from `origin/feat/crm-website-focus` ba9db5d8)
Status: **approved by Taylor 2026-12-07** ("rest is ok"), with his three changes applied: no Signature name, the Phone page lists the full phone feature set, and pricing is the CRM plus the add-ons you pick. Nothing goes to `main` (which is the live site) without his go.
Builds on: `2026-11-21-crm-website-focus-design.md` (the offer and the removed services), `2026-11-26-industry-pairs-and-site-concepts-design.md` (the 12 industry pairs), and the research edition, Concept R (`docs/crm-buyer-research/site-plan-research-edition.md`, `overnight-decisions.md`).

## 1. Intent

Taylor (2026-12-06): "We are scratching the current website and redesigning it and repurposing it to just the CRM, website building, the phone which only works with the crm, and ledger pro." The pages he asked for: a main page, a CRM page, a Website page, a Ledger Pro page, an Industries page, a Phone page, a Contact us page, "and any other pages you think would be good." Then: "we can start designing it with what we have already done."

So the new topshelfsolutions.io sells four things and nothing else:

1. **Top Shelf CRM**, built for the owner's industry. There is no "Signature plan" any more: it's just the CRM, plus the add-ons the owner picks.
2. **Websites**, built by Top Shelf.
3. **Top Shelf Phone**, the business phone line that only works inside the CRM.
4. **LedgerPro**, bookkeeping added to the CRM.

"What we have already done" is the research edition (Concept R) on `feat/crm-website-focus`. It has the look Taylor picked (dark black and gold, Center stage story, Linear-style hero with the CRM screens in the first screen, Light/Dark switch), copy built from the CRM buyer research, and 12 industry pairs: one sample business each, with a website and FieldPro-style CRM screens. It is 29 pages, built by `scripts/concepts/r/build.py` from `renders-src/site-content/content-r.json`, and lives at `preview/concepts-2026-11/r/` (noindex). The redesign grows that into the whole site.

Why now: the live site still runs the old offer (audits, SEO jobs, marketing, about 690 pages). The CRM, the phone and the prices have moved on.

## 2. Taylor's decisions (verbatim where quoted)

| Topic | Decision |
|---|---|
| Old pages (about 690 long-tail SEO pages) | "scrap them, we are going to rebuild them to be SEO specific for the new direction of the site." The rebuild is a separate project after this one (section 9). |
| Phone page (2026-12-07, replaces Option A) | "phone page will list all the features we can do and are going to have available for the phone. Not only what we have today." |
| Plan name and bundles (2026-12-07) | "the signature is gone" · "no signature plan its just the CRM and what bundle do you want with it aka phone, ledger pro." |
| Websites | Can be bought on their own, without the CRM ("yes"). |
| LedgerPro | A CRM add-on only, never sold alone ("yes"). |
| AI receptionist hand-off | "Ai should not hand off to a human unless they are selecting a number for a specific extension. I don't want it to be I want to talk to Toby and it transfers to toby." No page may say the AI transfers to a person on request. |
| Free audit and one-time SEO jobs (Get Found, Google Business Profile fix, etc.) | "those come off, we can revamp it to be more tailored to the new site." They leave the site now. A new free offer that fits the four products comes later (section 9). |
| Main button | "Try the CRM" opens a request form, not a login (2026-11-21, still standing). |
| AI answering vs AI booking (2026-12-07) | "If they have a website they can still get AI booking from the website just not through the phone if they dont have our phone plan. So the AI booking can stay and the AI answering should be on the phone plan only." |
| Free audit inside the CRM, and the pop-up (2026-12-07) | "get rid of that we are going to change the pop up quiz to be asking them how much they spend on their CRM, website, phone and accounting." |
| LedgerPro feed (2026-12-07) | "they dont send it there today but I am in the process of building it so it is available for every customer with our CRM" |
| Website ownership (2026-12-07) | "customer owns it and pays for the upkeep server ect... We will set everything up for them." |
| Lawyer (2026-12-07) | "No lawyer set up we can just make sure we disclose that when we deliver the website." |
| What a line is (2026-12-07) | "We can have a 10 person team with 1 line and several extensions, that will be included in the $99 but if they want completely new line it will be another 99" |
| Look | Keep Concept R's look ("start designing it with what we have already done"). |

## 3. What is sold (from the facts file `vault/platter/facts/top-shelf-business-solutions.json`)

| Product | Price and terms |
|---|---|
| Top Shelf CRM | $99/mo for 1 to 10 users; $199/mo for 11 to 25; 26+ call for pricing. Month to month, 30 days' notice, no setup fee, free setup and import of the customer list, free data export. Multi-location is call for pricing. Built for the owner's industry; a custom layout or a custom CRM for their industry is still $99/mo. |
| Phone line | $99/mo per line. One line serves the whole team: one number with several extensions is included. Each completely new line (another number) is another $99/mo. Includes AI call answering (AI answering is sold only with the phone plan), AI phone booking, recordings, and Telnyx usage up to $99 a month; usage over $99 is billed as overage, and the customer sees their Telnyx usage on a page in the CRM. No setup fee; Top Shelf absorbs 10DLC registration. Port the current number or get a new one. Only sold with the CRM. |
| Website | $499 one time. Mobile-friendly custom design built by Top Shelf, built so Google can read it (on-page basics, no ongoing SEO service), a contact/booking form that feeds the CRM, a logo if needed. Sold with or without the CRM. The customer owns it and pays its upkeep (server and the like) directly; Top Shelf sets everything up for them. No monthly fee to Top Shelf. |
| AI booking | Comes from the website (the AI chat on the customer's site books into the CRM), with or without the phone plan. Booking by phone needs the phone plan. |
| LedgerPro | $50/mo add-on to the CRM. No QuickBooks sync. Not tax advice. The CRM feed is being built for every Top Shelf CRM customer; today it runs for the Dealer Suite only. |

## 4. Goals, non-goals, anti-goals

**Goals**
1. The live site sells only the four products, at the prices above, and every main button leads to a form that reaches Taylor.
2. The site is the Concept R design, grown to the full page set in section 6.
3. Every old URL either 301-redirects to its closest new page or returns 410 Gone. None keeps serving old prices or a 404.
4. Every claim about Top Shelf passes the fact gate; every market number carries its source and year on the page.
5. The site meets the 10DLC needs: a privacy policy and terms with the SMS consent language, and SMS consent on every form that collects a phone number.

**Non-goals**
- Rebuilding the long-tail SEO pages (the next project, section 9).
- Building or changing anything in the CRM, the phone system or LedgerPro.
- The 299 prospect demos under `demo/` and the sample sites under `websites/` (untouched; they keep their own noindex pages).
- A new visual direction. Concept R's look stays.
- Testimonials. The three real reviews still need the plan-name edit first (Taylor, 2026-11-30).

**Anti-goals (a failure even if it "works")**
- Any old product, price or service on a live page, in JSON-LD, `llms.txt` or the sitemap: audits, SEO jobs, Get Found, marketing, ads, social, POS, the old plans, "blend", the $50 phone line.
- The word "Signature" (as a plan name) anywhere on the site, in JSON-LD or `llms.txt`.
- AI phone answering offered outside the phone plan.
- Any line saying the AI receptionist passes a caller to a person on request.
- LedgerPro offered on its own, or the phone offered without the CRM.
- A real business or person in sample screens or sample sites, or a sample without its "Sample" label.
- Hundreds of unrelated URLs redirected to the homepage (Google reads those as soft 404s).

## 5. Approaches considered

1. **Grow Concept R into the site (chosen).** Extend `scripts/concepts/r/build.py` and `content-r.json` with the new pages, build to the site root instead of `preview/`, delete the old pages and add the redirects. It reuses what Taylor approved: the look, the research-backed copy, the 12 industry pairs and their screens, the Compare page, and the fact-gated copy. The work is new pages plus cleanup.
2. **Start a new design from scratch.** Rejected: Taylor said to start from what's already done, and R already passed the fact gate and two Judge rounds.
3. **Edit the live `main` site in place.** Rejected: it carries about 690 pages of the old offer, the old look, and generators that would put old prices back on the next run.

## 6. Site map and page layouts

### Site-wide
- **Nav:** CRM · Websites · Phone · LedgerPro · Industries · Pricing · Contact. On the right: Log in (to `crm.topshelfsolutions.io`) and the **Try the CRM** button. Phone menu: the same items in R's mobile panel.
- **Footer:** (469) 833-3033, contact@topshelfsolutions.io, DFW, the four products, Industries, Compare, About, FAQ, Privacy, Terms.
- Keep R's dark black and gold, Light/Dark switch and Center stage story.
- **The pop-up becomes a spend quiz** (Taylor, 2026-12-07): it asks what the visitor spends each month on a CRM, a website, a phone system and accounting, then shows that next to Top Shelf's prices for the same four, and ends at Try the CRM. It uses only their own numbers and our prices; no market stats or savings claims beyond that arithmetic. It replaces the old "Find your gap" quiz and R's "See your business" pop-up. "See your business" (pick your industry, see its website and CRM side by side) moves into the Industries page as an in-page picker (my call).
- The Concierge chat widget stays. Its AI answers come from the CRM (`AiReceptionist::notes()`/`chatInstructions()`), which still pitch the free audit and SEO; those are rewritten for the four products (prerequisite below). The fallback script in `assets/site.js` is rewritten here.
- The secondary call to action next to Try the CRM is "Call or text (469) 833-3033".

### Home (`index.html`)
Starts from R's home. Changes in **bold**.
1. Hero: the three-fears headline and proof chips (flat plan price, no contract, free setup, we move your customer list), with the CRM screens in the first screen.
2. **The four products:** four cards (CRM $99/mo, Website $499, Phone $99/mo per line, LedgerPro $50/mo), each linking to its page. The Phone and LedgerPro cards say "add to your CRM".
3. What the CRM handles for you (R's Center stage story, five beats of one job).
4. **How it fits together:** one flow. The website brings in the lead, the phone and texts land in the CRM, the job gets booked and paid, and LedgerPro books the money.
5. Industries strip (the 12 pairs, plus "Everyone else: built for your business at the same $99").
6. Why owners switch (R).
7. What it costs to do this another way (R's cited comparison, $99 plan + $99 line = $198, linking to Compare).
8. Built for the people who use it (R's employee section).
9. Free setup, we import your customers, port your number.
10. Pricing summary (the four boxes) and the buyer-question FAQ (R, trimmed), then the closing CTA.

### CRM (`crm.html`)
R's CRM page as built: Linear-style hero, the feature groups (win the work, run the day, get paid, reviews, automations), done from a phone (App Store app or web app), For your team, Your data and security, how it works (demo, setup, go live), the terms in plain words, built for your trade (custom layout or custom CRM at $99), pricing, FAQ, CTA. **Changes:** "Signature" is gone (it's the CRM); the Phone and LedgerPro add-ons appear as the bundle choices, and nothing says the AI hands off to a person on request.

### Websites (`websites.html`)
R's Websites page: $499 one time, what's included, **you own it: you pay the upkeep (server and the like) directly and we set everything up for you**, the gallery of the 12 sample sites (always samples, never real prospects), how it gets built, the form feeding the CRM. **Changes:** a clear "Just want a website?" path (bought on its own, its own Get a website form) and a "Pair it with the CRM" section. The website FAQ lines the Judge flagged on 2026-11-30: "you don't need the plan to buy it" (confirmed: standalone yes) and "Is there a monthly fee for the website?" (answer now: no fee to Top Shelf; you pay the upkeep, such as the server, directly) can ship. "Do you do ongoing SEO? No." still needs Taylor's OK. The AI chat that books into the CRM is offered with the website.

### Phone (`phone.html`), new
- Hero: one business number for the whole team, inside the CRM, $99/mo per line. One line covers a team (several extensions included); another number is another $99.
- **The full feature set** (Taylor, 2026-12-07): the page lists everything the phone does and will do, from the approved phone design (`top-shelf-crm` branch `docs/phone-system-design`, `docs/superpowers/specs/2026-12-06-phone-system-design.md`, sections 5 and 6a). That includes: per-person phone access; numbers (port or new); ring groups (all at once, in order, take turns); call flows with phone menus and extensions; checking the caller (known client, their assigned person, tag, pipeline stage); hours and holidays; voicemail with transcription; blocked numbers; calling from the app or ringing your cell; hold and transfer (cold and warm); the shared text inbox with assign and done; the usage page; the AI receptionist (answers, asks the business's questions, books, sends summaries; only extensions picked on the keypad reach a person); AI booking; and desk phones. The builder writes it from the design doc and the facts file, never past it.
- What the $99 covers: usage up to $99, overage billed, the usage page, no setup fee, keep your number or get a new one, texting registration handled for you.
- Telnyx's published rates (R's Compare table, with the date read) and the worked example.
- "Only with the Top Shelf CRM" stated plainly.
- 911: the copy says nothing about 911 until phase 4 ships and counsel has signed off. Until then, the FAQ says the line is not for emergency calls.
- FAQ, CTA.

### LedgerPro (`ledgerpro.html`), new
- Hero: bookkeeping that connects to your Top Shelf CRM, $50/mo, added to the CRM.
- The CRM feed is being built for every customer (Taylor, 2026-12-07). Until it ships for an industry, the page says it's rolling out and names no industry it doesn't yet cover; "fills itself from the CRM" waits until the feed is live for all (my call).
- What it does. **The feature list must be added to the facts file and approved by Taylor first** (section 10, question 2). The candidates, from the LedgerPro project notes: double-entry books, bank import and reconciliation, receipt capture with approval, invoices, mileage, a 1099 center, a tax center, an accountant read-only login, multi-company, two-step login, an audit log, backups, and the CRM feed.
- What it isn't: no QuickBooks sync; not tax advice.
- How it connects: CRM payments and invoices flow into the books.
- CTA: Try the CRM (LedgerPro is added during setup).

### Industries (`industries.html` + 24 pair pages)
R's hub and the 12 pairs: home services, car lots, auto repair, auto detailing, salon and spa, fitness, real estate, medical and dental, legal, restaurants, retail, vet. Each pair has a CRM page and a website page (`industries/<industry>-crm.html`, `-website.html`), with "What owners in this business ask". A 13th card, "Your business", links to the custom-CRM section. The car-lots CRM page takes in the dealer walkthrough from the unmerged `feat/dealers-walkthrough` branch (`dealers.html`), and `/dealers.html` redirects there.

### Pricing (`pricing.html`), new as its own page
**The CRM plus the bundle you pick** (Taylor, 2026-12-07): the CRM price by team size, then add-ons to tick: Phone ($99/mo per line, extensions included) and LedgerPro ($50/mo). The page shows the running monthly total. The $499 website sits beside it as its own purchase, with or without the CRM. Then the $198 example (CRM + one phone line); no setup fee, no contract, no export fee; the phone overage explainer with a link to the Phone page; multi-location and 26+ users call for pricing; the pricing FAQ.

### Compare (`compare.html`)
R's page as built (cited comparison, Telnyx rate table, switching block).

### Contact / Try the CRM (`contact.html`)
One form: name, business, phone, email, industry, number of users, **what you're interested in** (CRM, Website, Phone, LedgerPro checkboxes), message, SMS consent. It posts to the CRM's existing `/api/website-lead`. The builder confirms the endpoint accepts the new interest field and adds it in `top-shelf-crm` if not (that change goes on its own branch and is merged only with Taylor's go). Beside the form: phone, email, the booking calendar link, and what happens next (Taylor calls, then sends a demo). Get a website and Try the CRM buttons open this form with the matching box ticked. `thank-you.html` stays.

### Supporting pages
- **Switching to Top Shelf (`switching.html`):** we import your customers, port your number, 30 days' notice, no contract. Fold this into Compare if it comes out thin (builder's call).
- **About (`about.html`):** needs Taylor's own words. Ship without it if he hasn't written them; the footer link appears with the page.
- **FAQ (`faq.html`):** every product's FAQ in one place.
- **Privacy (`privacy.html`) and Terms (`terms.html`):** privacy is rewritten for the four products, terms are new. Both carry the SMS/10DLC language. No lawyer is lined up (Taylor, 2026-12-07): the builder drafts both from the current `privacy.html`, and the site ships with those drafts. Taylor's "disclose that when we deliver the website" means the website terms (customer owns it, pays upkeep) are also stated in writing at delivery.

## 7. URLs, redirects and removals

- The new pages build to the site root. `preview/concepts-2026-11/` stops being the source of truth (it may stay noindex as an archive, builder's call).
- Every page on `origin/main` not in section 6 and not under `demo/`, `websites/`, `assets/` is deleted from the repo (the host never deletes on deploy, so the rules below carry the weight):
  - **Close match exists → 301.** Examples: `crm-for-<x>`, `for-<x>`, `industry-<x>` → that industry's new CRM page; `<x>-website-cost`, `websites-seo-for-<x>` → that industry's website page; `ai-receptionist-for-*`, `*-answering-service*` → `phone.html`; `*-alternative`, `*-vs-*` → `compare.html`; `solution-crm` → `crm.html`; `solution-websites-seo` → `websites.html`; `answers-*` → `faq.html`; `why-us` → `about.html` (or `index.html` if no About); the old pricing and package pages → `pricing.html`.
  - Industries without a pair (plumbers, dentists, lawyers and so on) map to their closest pair (home services, medical and dental, legal). The builder writes the slug-to-pair table and checks every target exists.
  - **No close match → 410 Gone** (`RedirectMatch gone` or `Redirect gone` in `.htaccess`). This covers the general articles (`how-do-*`, `why-*`, cost explainers) that the SEO rebuild will replace. This is my call (section 11).
- The sitemap lists only the new pages. `llms.txt` and JSON-LD describe only the four products.
- The old generators that would put removed pages back (colony, pillar, corpus, vs, one-time, `wire_*.py`) are deleted or fenced off so nothing rebuilds them.

## 8. Rules for copy and screens

- Claims about Top Shelf come only from the facts file. Market numbers only from R's approved list, with source and year on the page.
- No em dashes. Humanizer pass on all visible copy (CLAUDE.md §0.5), using R's existing copy as the voice sample.
- "Find the gap", never "the leak". No document numbers on customer-facing samples.
- Every sample screen and sample site is labelled Sample, with fictional businesses only.
- **Facts file updates needed before copy (each needs Taylor's OK):**
  - Fix the AI receptionist line ("can hand off to a human") to Taylor's 2026-12-06 rule.
  - Add the website-standalone and LedgerPro-add-on-only decisions.
  - Add the LedgerPro feature list.
  - Add the phone feature list from the approved phone design.
  - Record that the Signature name is retired.
- The phone and the AI receptionist are described the same way everywhere: the full feature set from the phone design, AI answering only with the phone plan, AI booking also from the website.

## 8a. Prerequisites in `top-shelf-crm` (each on its own branch, merged only with Taylor's go, before the site goes live)

1. Remove the house workflow "New Website Lead → Free Audit" (`LifecycleWorkflows::freeAuditFlow`), so a Contact form lead no longer texts an audit offer or queues an audit PDF. Taylor: "get rid of that". The lead alert's "Gap Finder (free audit)" label goes too.
2. Rewrite `AiReceptionist::notes()` and `chatInstructions()` for the four products (no free audit, no SEO, no Google Business Profile work). The builder checks whether the phone receptionist shares this text and keeps Top Shelf's own phone answers right.
3. `/api/website-lead` accepts the product-interest field and the spend-quiz answers.

## 9. Out of scope, next projects

1. **SEO page rebuild** for the new direction (Taylor's decision). It gets its own brainstorm, and it uses the keyword banks already pulled (`docs/seo-aeo-plan.md`, the 2026-09-10 keyword artifacts).
2. **A new free offer** that fits the four products, to replace the audit ("we can revamp it to be more tailored to the new site").
3. **Outreach tools** still quote the removed jobs: `topshelf-seo-audit` (`offer.py`) and the CRM's in-app audit (`app/Services/Audit/OneTimeOffer.php`). Repoint them after launch.
4. **The three real reviews**, edited, come back as testimonials.

## 10. Questions for Taylor

Raised by the builder check (2026-12-06) and answered by Taylor on 2026-12-07 (his words in section 2):

1. AI answering vs AI booking: AI booking stays on the site (from the website's AI chat); AI phone answering is listed only with the phone plan.
2. Old offer in the CRM: removed (section 8a). The pop-up becomes the spend quiz.
3. LedgerPro feed: Dealer Suite only today, being built for every CRM customer. The LedgerPro page says so honestly (section 6).
4. Websites: the customer owns the site and pays its upkeep; Top Shelf sets it all up.
5. Lawyer: none. The site ships with drafted Privacy and Terms.
6. A line: one number with several extensions for the team is one $99 line; each new number is another $99.

Still open, small: whether "Do you do ongoing SEO? No." ships on the Websites FAQ.

## 11. My calls (for Taylor to check)

- Build on Concept R's generator and copy rather than starting over.
- Old articles with no close match return 410 Gone instead of redirecting to an unrelated page.
- Pricing gets its own page; Compare stays; Switching may fold into Compare.
- Unpaired industries redirect to their closest pair.
- Nothing about 911 on the site until phase 4 ships and counsel signs off; the FAQ says the line isn't for emergency calls.
- The Contact form gains product checkboxes and stays on the existing website-lead endpoint.
- About ships only with Taylor's words.
- R has no mobile menu panel; the builder adds one. The "See your business" pop-up and the Concierge widget are ported from the live site's `assets/`.
- `booking.html` (the calendar on `/api/booking`) stays, repointed from "free audit call" to a demo call.
- `dealers.html` (no prices) folds into the car-lots CRM page.

## 12. Verification (before asking for the go, and after deploy)

- Link check: zero internal links to missing pages.
- Old-offer sweep outside `demo/`, `websites/`: none of the removed prices, plan names or services, and no "$50" phone line.
- Fact gate: 0 violations on every page. Then the Judge against this doc.
- Desktop (1440) and phone (390) screenshots, light and dark, of every top-level page and one industry pair.
- A clearly labelled test lead from the Contact form reaches the CRM and Taylor's alert, with the interest boxes.
- After deploy: every removed URL returns a 301 to a page that returns 200, or a 410. The sitemap and `llms.txt` match the live pages.
