"""Colony page specs (plan §5 "Problem/symptom" template + §6 link sculpting).

STATUS: TOPIC LIST LOCKED (55 pages, real DataForSEO PAA-grounded — see
vault/brain/_handoff/top-shelf.md for the exact seed keywords pulled 2026-09-18).
CONTENT NOT YET WRITTEN. TOPICS below is the source of truth for what to write;
SPECS (consumed by generate_colony.py) stays [] until each topic gets real content.

Each topic must become a spec dict shaped like scripts/generate_corpus.py's SPECS
entries, but lighter (see generate_colony.py): slug, trade_slug, trade_plural,
hub_name, hub_slug, breadcrumb_leaf, title, og_title, meta_desc (50-165 chars),
eyebrow, h1_html, h1_text (plain, for schema), answer_block (40-60 word direct
AEO answer), sections (2 x {h2_html, body_html}, real trade-specific depth,
>=400 words total body), bridge {h2_html, body_html, money_href, money_cta},
hub_cta, faqs (2 x (q,a)), cta_h2_html, cta_sub.

Content rules (same as the money-page batches): no invented stats/prices, no
$ figures beyond what's in vault/platter/facts/top-shelf-business-solutions.json,
no fabricated named-competitor pricing (a real product name like "Roofr" may be
mentioned neutrally, never with a made-up price), dash-free, genuinely distinct
per page (dupe_audit <35% shingle overlap incl. vs the money pages).
"""

HUBS = {
    "home-services": ("industry-home-services.html", "Home Services"),
    "real-estate": ("industry-real-estate.html", "Real Estate"),
}

# (slug, trade_slug, trade_plural, hub_key, h1_question, money_page_slug)
TOPICS = [
    # --- Realtors / real estate agents (9) — hub: industry-real-estate.html ---
    ("best-crm-for-real-estate-agents", "real-estate-agents", "real estate agents", "real-estate",
     "What Is the Best CRM for Real Estate Agents?", "crm-for-real-estate-agents.html"),
    ("is-there-a-free-crm-good-enough-for-a-growing-real-estate-business", "real-estate-agents", "real estate agents", "real-estate",
     "Is a Free CRM Good Enough for a Growing Real Estate Business?", "crm-for-real-estate-agents.html"),
    ("how-do-realtors-get-more-listings", "real-estate-agents", "real estate agents", "real-estate",
     "How Do Realtors Get More Listings?", "marketing-for-real-estate-agents.html"),
    ("how-to-follow-up-with-real-estate-leads-without-losing-them", "real-estate-agents", "real estate agents", "real-estate",
     "How to Follow Up With Real Estate Leads Without Losing Them", "automation-for-real-estate-agents.html"),
    ("how-much-does-a-real-estate-agent-website-cost", "real-estate-agents", "real estate agents", "real-estate",
     "How Much Does a Real Estate Agent Website Cost?", "websites-seo-for-real-estate-agents.html"),
    ("best-scheduling-software-for-showings", "real-estate-agents", "real estate agents", "real-estate",
     "What's the Best Scheduling Software for Showings?", "online-booking-for-real-estate-agents.html"),
    ("how-do-real-estate-agents-get-more-google-reviews", "real-estate-agents", "real estate agents", "real-estate",
     "How Do Real Estate Agents Get More Google Reviews?", "review-software-for-real-estate-agents.html"),
    ("how-to-never-miss-a-buyer-call-again", "real-estate-agents", "real estate agents", "real-estate",
     "How to Never Miss a Buyer Call Again", "ai-receptionist-for-real-estate-agents.html"),
    ("how-much-does-an-answering-service-cost-for-a-real-estate-agent", "real-estate-agents", "real estate agents", "real-estate",
     "How Much Does an Answering Service Cost for a Real Estate Agent?", "ai-receptionist-for-real-estate-agents.html"),

    # --- Plumbers (9) — hub: industry-home-services.html ---
    ("how-much-should-a-plumbing-company-spend-on-marketing", "plumbers", "plumbers", "home-services",
     "How Much Should a Plumbing Company Spend on Marketing?", "marketing-for-plumbers.html"),
    ("where-can-plumbers-get-leads-without-buying-bad-lists", "plumbers", "plumbers", "home-services",
     "Where Can Plumbers Get Leads Without Buying Bad Lists?", "marketing-for-plumbers.html"),
    ("whats-the-best-crm-for-plumbers", "plumbers", "plumbers", "home-services",
     "What's the Best CRM for Plumbers?", "crm-for-plumbers.html"),
    ("is-there-a-free-crm-good-enough-for-a-plumbing-company", "plumbers", "plumbers", "home-services",
     "Is There a Free CRM Good Enough for a Plumbing Company?", "crm-for-plumbers.html"),
    ("what-does-an-ai-answering-service-for-plumbers-cost", "plumbers", "plumbers", "home-services",
     "What Does an AI Answering Service for Plumbers Cost?", "ai-receptionist-for-plumbers.html"),
    ("how-much-should-a-plumbing-website-cost", "plumbers", "plumbers", "home-services",
     "How Much Should a Plumbing Website Cost?", "websites-seo-for-plumbers.html"),
    ("how-do-plumbers-get-more-google-reviews", "plumbers", "plumbers", "home-services",
     "How Do Plumbers Get More Google Reviews?", "review-software-for-plumbers.html"),
    ("what-does-automation-actually-save-a-plumbing-dispatcher", "plumbers", "plumbers", "home-services",
     "What Does Automation Actually Save a Plumbing Dispatcher?", "automation-for-plumbers.html"),
    ("whats-the-cheapest-way-for-a-plumber-to-accept-card-payments", "plumbers", "plumbers", "home-services",
     "What's the Cheapest Way for a Plumber to Accept Card Payments?", "payments-for-plumbers.html"),

    # --- HVAC companies (9) — hub: industry-home-services.html ---
    ("what-software-do-hvac-companies-actually-use", "hvac-companies", "HVAC companies", "home-services",
     "What Software Do HVAC Companies Actually Use?", "crm-for-hvac-companies.html"),
    ("is-there-a-free-crm-good-enough-for-an-hvac-company", "hvac-companies", "HVAC companies", "home-services",
     "Is There a Free CRM Good Enough for an HVAC Company?", "crm-for-hvac-companies.html"),
    ("how-much-does-an-ai-answering-service-cost-for-hvac-companies", "hvac-companies", "HVAC companies", "home-services",
     "How Much Does an AI Answering Service Cost for HVAC Companies?", "ai-receptionist-for-hvac-companies.html"),
    ("how-do-hvac-companies-get-more-leads-without-overpaying", "hvac-companies", "HVAC companies", "home-services",
     "How Do HVAC Companies Get More Leads Without Overpaying?", "marketing-for-hvac-companies.html"),
    ("how-much-should-an-hvac-company-website-cost", "hvac-companies", "HVAC companies", "home-services",
     "How Much Should an HVAC Company Website Cost?", "websites-seo-for-hvac-companies.html"),
    ("how-do-hvac-companies-get-more-5-star-reviews", "hvac-companies", "HVAC companies", "home-services",
     "How Do HVAC Companies Get More 5-Star Reviews?", "review-software-for-hvac-companies.html"),
    ("what-automation-actually-saves-an-hvac-dispatcher-time", "hvac-companies", "HVAC companies", "home-services",
     "What Automation Actually Saves an HVAC Dispatcher Time?", "automation-for-hvac-companies.html"),
    ("hvac-crm-vs-field-service-management-software-whats-the-difference", "hvac-companies", "HVAC companies", "home-services",
     "HVAC CRM vs. Field Service Management Software: What's the Difference?", "automation-for-hvac-companies.html"),
    ("how-should-a-small-hvac-company-accept-payments-in-the-field", "hvac-companies", "HVAC companies", "home-services",
     "How Should a Small HVAC Company Accept Payments in the Field?", "payments-for-hvac-companies.html"),

    # --- Electricians (9) — hub: industry-home-services.html ---
    ("whats-the-best-software-for-electricians", "electricians", "electricians", "home-services",
     "What's the Best Software for Electricians?", "crm-for-electricians.html"),
    ("is-there-a-free-crm-good-enough-for-an-electrical-contractor", "electricians", "electricians", "home-services",
     "Is There a Free CRM Good Enough for an Electrical Contractor?", "crm-for-electricians.html"),
    ("how-much-does-an-ai-answering-service-cost-for-electricians", "electricians", "electricians", "home-services",
     "How Much Does an AI Answering Service Cost for Electricians?", "ai-receptionist-for-electricians.html"),
    ("how-do-electricians-generate-more-leads-without-buying-bad-ones", "electricians", "electricians", "home-services",
     "How Do Electricians Generate More Leads Without Buying Bad Ones?", "marketing-for-electricians.html"),
    ("how-much-should-an-electricians-website-cost", "electricians", "electricians", "home-services",
     "How Much Should an Electrician's Website Cost?", "websites-seo-for-electricians.html"),
    ("how-do-electricians-get-more-google-reviews", "electricians", "electricians", "home-services",
     "How Do Electricians Get More Google Reviews?", "review-software-for-electricians.html"),
    ("what-does-automation-actually-do-for-a-small-electrical-contractor", "electricians", "electricians", "home-services",
     "What Does Automation Actually Do for a Small Electrical Contractor?", "automation-for-electricians.html"),
    ("whats-the-difference-between-a-crm-and-scheduling-software-for-electricians", "electricians", "electricians", "home-services",
     "What's the Difference Between a CRM and Scheduling Software for Electricians?", "automation-for-electricians.html"),
    ("how-should-an-electrician-accept-payments-on-site", "electricians", "electricians", "home-services",
     "How Should an Electrician Accept Payments On-Site?", "payments-for-electricians.html"),

    # --- Roofers (10) — hub: industry-home-services.html ---
    ("what-is-a-crm-in-roofing", "roofers", "roofers", "home-services",
     "What Is a CRM in Roofing?", "crm-for-roofers.html"),
    ("is-there-a-free-crm-good-enough-for-a-roofing-company", "roofers", "roofers", "home-services",
     "Is There a Free CRM Good Enough for a Roofing Company?", "crm-for-roofers.html"),
    ("is-roofr-worth-it-what-a-roofing-crm-should-actually-do", "roofers", "roofers", "home-services",
     "Is Roofr Worth It? What a Roofing CRM Should Actually Do", "automation-for-roofers.html"),
    ("how-much-do-roofers-pay-per-lead-and-is-it-worth-it", "roofers", "roofers", "home-services",
     "How Much Do Roofers Pay Per Lead, and Is It Worth It?", "marketing-for-roofers.html"),
    ("how-can-a-roofing-company-get-free-or-nearly-free-leads", "roofers", "roofers", "home-services",
     "How Can a Roofing Company Get Free (or Nearly Free) Leads?", "marketing-for-roofers.html"),
    ("how-much-should-a-roofing-company-website-cost", "roofers", "roofers", "home-services",
     "How Much Should a Roofing Company Website Cost?", "websites-seo-for-roofers.html"),
    ("how-do-roofing-companies-get-more-5-star-reviews", "roofers", "roofers", "home-services",
     "How Do Roofing Companies Get More 5-Star Reviews?", "review-software-for-roofers.html"),
    ("what-does-automation-look-like-for-a-roofing-company-during-storm-season", "roofers", "roofers", "home-services",
     "What Does Automation Look Like for a Roofing Company During Storm Season?", "automation-for-roofers.html"),
    ("how-should-a-roofing-company-accept-payments-for-large-jobs", "roofers", "roofers", "home-services",
     "How Should a Roofing Company Accept Payments for Large Jobs?", "payments-for-roofers.html"),
    ("how-much-does-an-ai-answering-service-cost-for-roofers", "roofers", "roofers", "home-services",
     "How Much Does an AI Answering Service Cost for Roofers?", "ai-receptionist-for-roofers.html"),

    # --- Garage door companies (9) — hub: industry-home-services.html ---
    ("whats-the-best-crm-for-a-garage-door-company", "garage-door-companies", "garage door companies", "home-services",
     "What's the Best CRM for a Garage Door Company?", "crm-for-garage-door-companies.html"),
    ("is-there-a-free-crm-good-enough-for-a-small-garage-door-company", "garage-door-companies", "garage door companies", "home-services",
     "Is There a Free CRM Good Enough for a Small Garage Door Company?", "crm-for-garage-door-companies.html"),
    ("how-much-does-an-ai-answering-service-cost-for-a-garage-door-company", "garage-door-companies", "garage door companies", "home-services",
     "How Much Does an AI Answering Service Cost for a Garage Door Company?", "ai-receptionist-for-garage-door-companies.html"),
    ("how-can-a-garage-door-company-get-more-leads-without-buying-junk-leads", "garage-door-companies", "garage door companies", "home-services",
     "How Can a Garage Door Company Get More Leads Without Buying Junk Leads?", "marketing-for-garage-door-companies.html"),
    ("how-much-should-a-garage-door-companys-website-cost", "garage-door-companies", "garage door companies", "home-services",
     "How Much Should a Garage Door Company's Website Cost?", "websites-seo-for-garage-door-companies.html"),
    ("how-do-garage-door-companies-get-more-google-reviews", "garage-door-companies", "garage door companies", "home-services",
     "How Do Garage Door Companies Get More Google Reviews?", "review-software-for-garage-door-companies.html"),
    ("what-does-automation-look-like-for-a-garage-door-company", "garage-door-companies", "garage door companies", "home-services",
     "What Does Automation Look Like for a Garage Door Company?", "automation-for-garage-door-companies.html"),
    ("how-should-a-garage-door-company-accept-payments-in-the-field", "garage-door-companies", "garage door companies", "home-services",
     "How Should a Garage Door Company Accept Payments in the Field?", "payments-for-garage-door-companies.html"),
    ("whats-the-best-scheduling-software-for-a-garage-door-company", "garage-door-companies", "garage door companies", "home-services",
     "What's the Best Scheduling Software for a Garage Door Company?", "automation-for-garage-door-companies.html"),
]

assert len(TOPICS) == 55, f"expected 55 locked topics, got {len(TOPICS)}"

# Filled in per topic once content is written (consumed by generate_colony.py).
SPECS = []
