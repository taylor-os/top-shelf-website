# What it costs to do this another way (rebuilt comparison)

Rebuilt 2026-11-30 at Taylor's request to replace the old "$4,520+/mo" table ($3,390 receptionist + $452 reputation service + $678 CRM and VA). Three customer-agent reviews (auto shop owner, HVAC owner, restaurant GM, 2026-11-27) said the old table hurt trust: nobody in their business costs $3,390 a month, and "$99/mo, one bill" left out the $50 phone line. This version compares against what a small owner would actually buy, shows the phone line, shows the math, and names every source with the date read.

Sources: `research_notes/Hire it out comparison/tool_stack.md` and `people_options.md`. All vendor prices read 2026-11-30 from the vendor's own pricing page unless marked. All totals are ESTIMATES (arithmetic shown). Card processing is excluded from every row, including Top Shelf's.

## The business we priced

A 5-person local service business, about 150 calls a month (2 to 3 minutes each), that wants: calls answered, missed-call text back, online booking, scheduling, estimates, invoices by text, card payments, review requests with replies, automatic follow-up and reminder texts, and a chatbot on its website.

## Top Shelf (facts file)

**$99 a month plan (1 to 10 users) + $50 a month for one phone line = $149 a month.** Month to month, no setup fee, free setup and customer-list import, 30 days notice to leave, free data export. Phone usage above normal is billed.

## Option 1: buy the pieces separately

**Typical stack: about $764 a month** (299 + 99 + 165 + 3 + 135 + 63)

| Piece | Tool and plan | Monthly | Source |
|---|---|---|---|
| Scheduling, estimates, invoices, booking, follow-ups | Jobber Grow, 5 users | $299 | getjobber.com/pricing |
| AI receptionist | Jobber Receptionist add-on | $99 | getjobber.com/pricing |
| Business phone and texting | Quo Business, 5 users at $33 | $165 | quo.com/pricing |
| Text registration (10DLC) | Quo pass-through, up to $3/mo (+ $19.50 one time) | $3 | quo.com/pricing |
| Review requests + AI replies | NiceJob Pro | $135 | get.nicejob.com/pricing |
| Website chatbot | Tidio Growth | $63 | tidio.com/pricing |

**Cheapest stack: about $274 a month** (95 + 3 + 25 + 99 + 0 + 19 + 33), and it still has no dispatch board, on-my-way texts, customer portal or estimate follow-ups.

| Piece | Tool and plan | Monthly | Source |
|---|---|---|---|
| Phone, texting, missed-call auto-reply | Quo Starter, 5 users at $19 | $95 | quo.com/pricing |
| Text registration | Quo pass-through | $3 | quo.com/pricing |
| AI receptionist | Quo Sona, 40 calls tier | $25 | quo.com/sona |
| Review requests | GatherUp (annual-billed rate) | $99 | gatherup.com/pricing |
| Online booking | Square Appointments Free | $0 | squareup.com appointments pricing |
| Estimates and invoices | Wave Pro | $19 | waveapps.com pricing |
| Website chatbot | Tidio Starter | $33 | tidio.com/pricing |

Note on the cheapest stack: Quo Sona's $25 tier covers 40 AI-answered calls, fewer than the 150 calls in our example, so real cost runs higher. Seven logins, seven bills.

## Option 2: pay people to answer

| Option | Monthly | What it covers | Source |
|---|---|---|---|
| Live answering service, cheapest found | about $395 (AnswerConnect Growth, 300 min) to $1,635 (Ruby, 450 min) | Answers and takes messages 24/7. Booking and follow-up are extra or need setup. | answerconnect.com, ruby.com |
| Part-time receptionist, 20 hrs a week, DFW | about $1,931 with employer costs ($17.82/hr median x 86.67 hrs / 0.80) | Answers during the 20 hours they work. | BLS OEWS May 2025 (SOC 43-4171, Dallas-Fort Worth-Arlington); BLS ECEC June 2026 |

Neither option includes the software (scheduling, invoices, reviews, texting), which you'd still buy on top.

## Honest caveats (keep next to the table)

1. Features differ. Jobber and Housecall Pro go deeper in some field-service areas; the table compares the jobs the business wants done, not every feature.
2. Card processing is a separate cost for every option, Top Shelf included (Helcim, rates on request).
3. Vendor prices change. Show "prices read November 30, 2026" and link each source.
4. Phone usage above normal is billed on Top Shelf's $50 line; AI and answering services also bill overage by call or minute.

## How the site should use it

- Home "What it costs to do this another way": a three-row summary (Pieces bought separately: about $274 to $764 a month. Answering service: about $395 to $1,635 a month, software not included. Top Shelf: $99 plan + $50 phone line.) with "See the math" linking to compare.html.
- compare.html: both stack tables, the people table, the caveats and sources.
- Retire the $4,520+ figure everywhere.
