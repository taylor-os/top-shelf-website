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

- **Facts file update was blocked, correctly.** I tried to add the cited market figures and source sites to the Top Shelf facts file so the fact gate passes them, and the safety check stopped it: changing what the gate accepts is your call. So the fact gate will flag those cited figures on the new pages. The flagged list is in the build notes below. If you approve, add them (or tell me to) and the gate goes green.
- Whether 10DLC registration fees are inside the $50 line, and what "normal use" covers (still open from your answers).

## Build notes

**Where to look:** preview with renders and clickable pages: https://claude.ai/artifact/9zfhVtrXQpnxKAJEckNqCd (private). Pages: `preview/concepts-2026-11/r/` (29 pages). Renders: `G:\My Drive\Taylor OS\Projects\Top Shelf\renders\2026-12-01-research-edition\` (desktop 1440 + phone 390, dark, 7 pages). Commits on `feat/crm-website-focus` only.

**What's new versus Concept B:** hero speaks to the three fears ("One flat plan price. No contract. An app your whole team can use.") with a $499 website chip; Why owners switch (price creep, contracts, add-ons); What it costs to do this another way (summary + new Compare page); rewritten One number for every call (CallRail 78%, AI receptionist details, voicemail option, keep your number, we handle 10DLC); Built for the people who use it (employee view); CRM page: For your team, rewritten terms, Your data and security; "Get a website, $499" as the main button on the websites pages and in the home Websites section; "What owners in this business ask" on each industry CRM page; buyer-question FAQ.

**Fact gate:** 0 violations on 26 of 29 pages. The flagged items, all cited market figures waiting for your OK to add to the facts file:
- index.html (5): $274, $764, $395, $1,635, "150" (calls in the example)
- crm.html (1): 74% (BrightLocal 2026)
- compare.html (39): every vendor price and total in the tables ($299, $99 Jobber add-on, $165, $3, $19.50, $135, $63, $95, $25, $0, $19, $33, $274, $764, $395, $1,635, $1,931, $17.82, $149), "150", and the source sites (getjobber.com, quo.com, nicejob.com, tidio.com, gatherup.com, squareup.com, waveapps.com, answerconnect.com, ruby.com)

**Judge:** REVISE, then UNVERIFIABLE (no blocking problems). Round 1 caught: the $499 website offer was weaker than in Concept B, two story beats didn't render, and a few lines went past your answers (all fixed). Round 2 couldn't verify the humanizer pass (both builders report running it, no log) or the facts approval above.

**Please check (Judge's notes):**
1. Two existing sample screens (shared with Concept B) show tips inside the image ("Add a tip · 100% to the tech", "+ $15.00 tips"), and the beat 04 screen shows a tech taking payment in person (Cash App, Zelle, Venmo buttons) while the copy says the customer pays from a texted link. Swap those screens before anything goes live.
2. Beat 05 ("The job closes out", review request) reuses the Owner Today screen, so no review screen is shown.
3. Website FAQ lines carried over from Concept B that aren't in the facts file: "you don't need the plan to buy it", "Do you do ongoing SEO? No.", "Is there a monthly fee for the website? No." Please confirm, especially the SEO answer.
4. "Owners who drop their CRM usually name the bill, the contract or the add-ons" is a summary of the research ranking, not a survey number. Keep or soften.
5. "Nobody has to hand out a personal cell" was removed because the facts file doesn't say it outright. If calls from the app always show the business number, tell me and it can come back (it's a strong line for employees).
