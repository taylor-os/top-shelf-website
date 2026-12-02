# Overnight decisions for Taylor to check (2026-11-30 night)

Taylor said: "go ahead and get as much done as you can, answer any smaller questions without me and let me know what you decide so I can make sure its right in the morning." These are the calls made without you. Each one is easy to reverse.

## Decisions

1. **"A whole new website" = a new version of Concept B, not a new design.** You picked Concept B (Center stage, dark) earlier today, so the new site keeps that look and rebuilds the copy and page structure around the research and your answers. It lives beside Concept B (`preview/concepts-2026-11/r/`, generator `scripts/concepts/r/`, copy `renders-src/site-content/content-r.json`) so you can compare. Concept B itself is untouched.
2. **Hire-it-out comparison rebuilt around what owners actually buy**, not a full-time receptionist. Customer agents said the old $3,390 receptionist line hurt trust. New numbers (all vendor pages read 2026-11-30, totals are estimates): separate tools for 5 people about $274 (cheapest, still missing dispatch, on-my-way texts, customer portal) to $764 a month (typical: Jobber Grow + Jobber AI Receptionist + Quo + NiceJob + Tidio); live answering service about $395 to $1,635 a month, software not included; part-time DFW receptionist about $1,931 a month (BLS). Full math: `hire-it-out-comparison.md`.
3. **Top Shelf shown as "$99 plan + $50 phone line", total $149 in the comparison only.** The old table said "$99/mo, one bill" and left out the line, which agents caught. $149 is arithmetic from your confirmed prices.
4. **The old $4,520+ / $3,390 / $452 / $678 comparison is retired** in the research edition. It still appears on the live site and in Concept B.
5. **New Compare page (compare.html)** with the cited tables and caveats. Named tools appear only in the price tables with dates and links, no attack copy.
6. **Market stats on the new site are limited to the strongest ones:** CallRail 2025 (78% gave up after an unanswered call), BrightLocal 2026 (68% need 4+ stars, 74% want reviews from the last 3 months), and on medical/dental/vet pages only, reminders cutting missed appointments by about a quarter (BMJ Open 2016, medical studies).
7. **Things left off on purpose:** support details (your call), testimonials (the three live reviews need the Signature plan edit first), GPS/tracking (none in the CRM code), processing rates, free trial.
8. **"Follow-up reminders" stays** (you confirmed reminders and follow-ups are automatic and customizable).

## Needs your OK

- **Facts file update: approved by Taylor 2026-12-01 and done.** The cited comparison prices, BrightLocal 74%, the 150-calls example and the vendor source sites are now in the facts file. The fact gate passes all 29 pages with 0 violations.
- Whether 10DLC registration fees are inside the $50 line, and what "normal use" covers (still open from your answers).

## Build notes

**Where to look:** preview with renders and clickable pages: https://claude.ai/artifact/9zfhVtrXQpnxKAJEckNqCd (private). Pages: `preview/concepts-2026-11/r/` (29 pages). Renders: `G:\My Drive\Taylor OS\Projects\Top Shelf\renders\2026-12-01-research-edition\` (desktop 1440 + phone 390, dark, 7 pages). Commits on `feat/crm-website-focus` only.

**What's new versus Concept B:** hero speaks to the three fears ("One flat plan price. No contract. An app your whole team can use.") with a $499 website chip; Why owners switch (price creep, contracts, add-ons); What it costs to do this another way (summary + new Compare page); rewritten One number for every call (CallRail 78%, AI receptionist details, voicemail option, keep your number, we handle 10DLC); Built for the people who use it (employee view); CRM page: For your team, rewritten terms, Your data and security; "Get a website, $499" as the main button on the websites pages and in the home Websites section; "What owners in this business ask" on each industry CRM page; buyer-question FAQ.

**Fact gate:** 0 violations on all 29 pages (re-run 2026-12-01 after Taylor approved adding the cited market figures to the facts file). Before that, index (5), crm (1) and compare (39) flagged only those cited figures.

**Judge:** REVISE, then UNVERIFIABLE (no blocking problems). Round 1 caught: the $499 website offer was weaker than in Concept B, two story beats didn't render, and a few lines went past your answers (all fixed). Round 2 couldn't verify the humanizer pass (both builders report running it, no log) or the facts approval above.

**Please check (Judge's notes):**
1. Two existing sample screens (shared with Concept B) show tips inside the image ("Add a tip · 100% to the tech", "+ $15.00 tips"), and the beat 04 screen shows a tech taking payment in person (Cash App, Zelle, Venmo buttons) while the copy says the customer pays from a texted link. Swap those screens before anything goes live.
2. Beat 05 ("The job closes out", review request) reuses the Owner Today screen, so no review screen is shown.
3. Website FAQ lines carried over from Concept B that aren't in the facts file: "you don't need the plan to buy it", "Do you do ongoing SEO? No.", "Is there a monthly fee for the website? No." Please confirm, especially the SEO answer.
4. "Owners who drop their CRM usually name the bill, the contract or the add-ons" is a summary of the research ranking, not a survey number. Keep or soften.
5. "Nobody has to hand out a personal cell" was removed because the facts file doesn't say it outright. If calls from the app always show the business number, tell me and it can come back (it's a strong line for employees).

## 2026-12-01 follow-up: sample screens swapped (Taylor: "Yes, swap them")

- Research edition now uses new copies of Everline's screens; Concept B keeps the originals.
  - `1-today-r-d`: "+ $15.00 tips" became "1 invoice paid by card".
  - `3-pay-link-m` (beat 04): "Get paid" sheet with Text pay link / Card here and a preview of the pay-link text. No Cash App, Zelle, Venmo or tip picker.
  - `7-review-request-m` (beat 05): Gloria's text thread: invoice, paid by card, then the review request sent on its own.
- Fact gate 0 on the changed pages. Judge: PASS (1st).
- Still showing tips in other industries' screens (Judge note): auto detailing owner home and work order ("The customer can add a tip on the pay link"), salon owner today and checkout (tips, tip split). Needs Taylor: is taking tips a real CRM feature? If yes, add it to the facts file; if no, swap those screens too.
- Small carry-over from Concept B: the home-services Today screen lists Gloria Banks as unassigned while the board and texts have her with Kyle.

## 2026-12-01 follow-up 2: real FieldPro screens for home services (Taylor: "use field pro for a lot of these renders")

- Supersedes follow-up 1: the hand-built pay-link, Today and review-request screens are removed. Home services in the research edition now uses 9 real captures (`fp-*`) from a LOCAL FieldPro sandbox: a fresh SQLite database in a temp folder at 127.0.0.1:8120, no production access, nothing sent (no phone or mail credentials, queue never run).
- One sample company, Everline Home Services (owner Ray, office Gabriela, tech Kyle), and one sample customer, Gloria Banks, created through the app. Her job was walked through the real flow: on my way, start, invoice, card payment with a 15% tip, inspection, finish.
- To keep real brands out: the GDR logo is swapped for Everline's in the capture browser only, the "Ask FieldPro" button is hidden in captures, the app name is set to "Top Shelf CRM", sandbox text templates say Everline, and Payroll, Cash, Mail and Inventory are hidden from the sidebar (not in the facts file). FieldPro's code is unchanged.
- Payment sheet: FieldPro has no setting to turn methods off, so Cash App, Zelle and Venmo are hidden in that one capture. It shows Cash, Check, Card, Other and the real tip picker.
- Beat 04 copy is now "Take the card at the door, or text the invoice and let them pay from the link. The customer can add a tip before paying."
- Judge: REVISE x3 (crm.html screen lookup broke; then captions that claimed more than the screens show). The last fix, the inbox caption no longer saying the AI answered because the screen doesn't mark it, went in after the third round and was not re-judged. Fact gate 0 on every page.
- FieldPro bugs found along the way (not fixed): (1) a tech opening "Send invoice" sees "403 No access" in the invoice preview; (2) the customer page Comms tab throws a lazy-loading error in local dev (comms/row.blade.php:90).
- Next: other industries, based on these screens and FieldPro's 16 themes.

## 2026-12-01 follow-up 3: other industries restyled to the FieldPro look (Taylor: "Restyle kit to match that industry theme")

- New `renders-src/industry-crm/kit/fp.css` (loaded after kit.css and themes.css) and `kit/render_fp.py`. Same screens and copy, restyled the way FieldPro looks today:
  - headers sit on the page instead of a colored band
  - glass cards, pill buttons
  - uppercase section labels with count chips
  - outgoing texts in the accent gradient
  - each industry keeps its own theme colors
- Output: `screens-fp/<industry>/*.jpg` and `assets/img/crm/industries/<industry>/fp-*.webp`, 66 screens across 11 industries. The research edition uses them; Concept B and the original renders are unchanged.
- Customer-facing pages (booking, pay page, estimate, client page) were left in each business's own brand, as FieldPro does, so they look the same as before.
- A visual QA pass of all 66 found light-theme defects; all fixed: incoming-call strips, toggles, search boxes, header chips.
- Fact gate 0 on all 29 pages. Judge: PASS (1st).
- Optional polish the Judge noted: real-estate desktop has no right phone rail; the vet surgery blocks are loud; the restaurant floor plan has no page title.

## 2026-12-01 follow-up 4: polish (Taylor: "Polish")

- Phone rail: real-estate desktop screens now have the right phone rail. The same gap was on car lots, fitness, retail, salon and two restaurant screens, so they got it too. It is added at render time by `kit/render_fp.py` (last column of the app), so the source screens and Concept B are unchanged. The car-lot deal page's bottom bar, the salon checkout call toast and the salon visit panel were adjusted to sit clear of it. Retail Today's duplicate header phone button is hidden.
- Vet: the solid violet surgery-suite blocks (Today timeline and Schedule) are now a soft violet tint with dark text.
- Restaurant floor plan: has a "Floor plan" title, on the same row as the counts so the floor plan still fits.
- Judge: REVISE (3 re-rendered screens had new overlap or clipping), then PASS. Fact gate 0 on all 29 pages. The retail duplicate-button fix went in after the PASS (checked by eye, not re-judged).
- Judge's other notes, not changed: retail Today's last card runs slightly under the sample strip (already true before), and car-lot collections shows "Loans" twice (already true before).

## 2026-12-01 follow-up 5: the two nits, and CRM screens at the top (Taylor: "Fix the two small ones too" + "CRM renders towards the top of the page", like Linear)

- Retail Today: dropped one answered call from "Last night" (now "5 more, all answered", still 8 in total), so the last card sits clear of the sample strip.
- Car-lot Collections: "Loans" shows once; its one-line description moved up under the header title.
- Home, CRM and all 12 industry CRM pages now use a Linear-style hero on desktop: headline on the left, the pitch and buttons on the right, and the laptop + phone sample screens right below, inside the first screen (about 285 to 400px of the shot shows at 1440x900). On phones the layout stacks as before.
  - CRM page hero: Owner Today + the homeowner receipt. Any section below that would have shown the same screen picks a different one, so nothing repeats.
  - Industry CRM pages: the first desktop and first phone screen moved into the hero; the gallery below shows the rest.
- Judge: REVISE (a phone-width label ran under the phone; the CRM page showed the schedule screen twice), then PASS. Fact gate 0 on all 29 pages.
- Judge's notes, not changed: at 1280x720 Home shows less of the shot (about 136px) than the CRM pages; on a phone the shot still starts just below the first screen.

## 2026-12-01 follow-up 6: "$50 per phone line" with Telnyx's rates, and busy dashboards

Taylor: "say its $50 per phone line so there is no confusion ... use telnyx's information ... if their usage based on the information from Telnyx goes over $50 they will pay the difference." Also: "make the business look busy."

- Every phone price line now says $50 a month **per phone line**, and that calls and texts are billed at Telnyx's published rates, with any usage over $50 in a month paid as the difference. "Covers normal use" is gone everywhere.
- Compare page has a new section, "The phone line: $50 a month per line", with a Telnyx rate table (read 2026-12-01, linked): number $1 a month (+$0.10 for texting), outgoing calls from $0.007 a minute, incoming from $0.0052, texts $0.004 per part plus a carrier fee of up to $0.0045, picture texts $0.015 plus up to $0.01. Two worked examples: 500 outgoing minutes + 2,000 texts is about $22, so you pay $50; a $65 month costs $65.
- New FAQ: "What does a phone line cost, exactly?"
- Calls I made for you (easy to change):
  - Telnyx is named on the site as "the phone carrier we use". Say if you'd rather not name it.
  - **AI receptionist minutes are left off the rate list.** The site still says the AI receptionist is in the plan. Telnyx bills voice AI at about $0.05 to $0.06 a minute. Tell me whether AI minutes count toward a line's $50.
  - **10DLC fees are left off too.** Telnyx's own pages disagree with each other: brand registration $4 or $4.50 one time, campaign vetting $15, and a campaign fee of about $1.50 to $10 a month by use case. Do those count toward the $50, or are they included?
- Facts file: added the Telnyx rates, the worked-example numbers, telnyx.com, and your quote. The fact gate passes all 29 pages.
- Home services dashboards were recaptured from the local FieldPro sandbox. It is still a temp SQLite database with no phone or mail credentials, and nothing was sent. The day now shows 3 techs, 13 jobs, $13,700 booked, $11,440 collected, 4 texts waiting on a reply, and a full inbox of calls. To show a mid-afternoon view, the capture server's clock was pinned to 2:40 PM. FieldPro's code is unchanged.
- Home services also got 6 open estimates ($43,290 open) and review requests for all 7 finished jobs. Today, Schedule, Inbox, Estimates, Reviews and the texts screen were all recaptured from that same busy day.
- The other 11 industries were filled out the same way: more calls, customers and revenue on each dashboard, and the busy numbers carried to the schedule, board, front-desk and intake screens so the screens of each business agree. The car-lot Collections screen now matches its Home screen (23 of 312 loans past due).
- Judge: REVISE (sibling screens contradicted the dashboards; the text carrier fee wasn't truly capped at $0.0045), then REVISE (2 old one-customer home-services captures; received texts carry different carrier fees, so texts are now split into sent and received rows), then the third round below.
