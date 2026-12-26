P = dict(
 acc="196 166 226", want="crm", nav="CRM examples",
 hub="Eight sample businesses on real CRM screens, and the one number or list each owner opens first.",
 title="CRM Examples: 8 Small Businesses, 8 Working Screens | Top Shelf",
 desc="Eight CRM examples you can click: HVAC, salon, roofing, car lot, plumbing, real estate, remodeling and law. See the one number each owner checks, and why.",
 hero=dict(kind="app", biz="hvac", tab="Today",
  h1="Eight CRM examples you can click through.",
  lede="A CRM is easier to see than to explain. This one belongs to a made-up heating and air company. Seven more follow, each a different kind of small business, each opened to the one thing its owner looks at first.",
  price="All eight run on ours, Top Shelf. **$99 a month** for up to 10 people."),
 body=[
  ("table", dict(h="Pick the one closest to you.", lede="Same software underneath. What changes is the words, the menu and the number that matters.",
   cols=["The owner's first look", "In the sample today"],
   rows=[["[[/guides/crm-examples#hvac|1. Heating and air]]", "The first open hour", "2:00 PM, with Andre"],
         ["[[/guides/crm-examples#salon|2. Hair salon and spa]]", "Clients due back", "3"],
         ["[[/guides/crm-examples#roofing|3. Roofing]]", "Estimates still out", "$41,690"],
         ["[[/guides/crm-examples#cars|4. Used-car lot]]", "Average gross per car", "$3,760"],
         ["[[/guides/crm-examples#plumbing|5. Plumbing]]", "Who's waiting on an answer", "2 people and a quote"],
         ["[[/guides/crm-examples#realestate|6. Real estate agent]]", "The next deadline", "Tomorrow, 5:00 PM"],
         ["[[/guides/crm-examples#remodeling|7. Remodeler]]", "Billed and not paid", "$22,600"],
         ["[[/guides/crm-examples#law|8. Law firm]]", "Retainers sent, not signed", "$10,900"]],
   note="Every company, person and amount is made up. The screens are samples you can use.")),
  ("answer", dict(h="What is a CRM? Give me an example.", ps=[
    "**A CRM is one shared list of your customers, with everything that's happened and what happens next beside each name.** The letters stand for customer relationship management.",
    "Here's one in four lines. Joan calls about her furnace. Her record says it's a 2017 Carrier, last serviced in April. You put Andre on it for 7:30. When he's done, the invoice and the photos go on the same record, so next year whoever answers the phone knows all of it.",
    "A phone's contact list has the name and stops there. A spreadsheet can hold the rest, until two people edit it on the same day.",
    "## How to find your one number",
    "Think of what you ask first when you walk in. If it's “who's free,” your CRM should open on the schedule. If it's “did they sign,” it should open on what's still out."],
   box=dict(h="What all eight have in common", li=["One record per customer", "A next step with a person's name on it", "A list of what's unfinished", "Money tied to the customer who owes it", "The same screen for everyone allowed to see it"]))),
  ("story", dict(id="hvac", biz="hvac", h="1. Heating and air: the first open hour.", lede="Northpoint Air, three techs. In a cold snap, Marisol's whole day comes down to where the next no-heat call can go.", steps=[
    ("What she checks: the board", "Eight visits. Cole is on installs. Andre's last call ends at 2:00, and that's the opening. If the next caller has kids and no heat, she knows the answer while they're still talking.", "Schedule"),
    ("What the tech checks: the system", "Joan Ellery, Carrier gas furnace, 2017, filter 16x25x4. Andre reads it in the driveway. More in [[/software/crm-for-hvac|CRM for HVAC]].", "Customers", "open")])),
  ("story", dict(id="salon", biz="salon-spa", bg="brown", h="2. Salon and spa: who's due back.", lede="Lumen Wellness has 50 appointments today. Harper already knows about those. She looks for the people who aren't on the book.", steps=[
    ("What she checks: due back", "Three clients. Rachel's root touch-up was eight weeks ago and Jordan's cut was five. A text asking them in uses the phone line, $99 a month more.", "Today", "Waiting on you + Due back"),
    ("Then the holes in the day", "Jade is open at 1:30 and Camila at 2:00. A client can take an open time online without calling. More in [[/software/spa-software|spa software]].", "Calendar")])),
  ("story", dict(id="roofing", biz="roofing", bg="slate", h="3. Roofing: money still up in the air.", lede="A roof is a big check and people take their time writing it. Wade at Highline Roofing starts with what's out.", steps=[
    ("What he checks: open estimates", "Three, worth $41,690. Henry Voss got the automatic follow-up on Monday, so today Wade picks up the phone.", "Estimates", "Waiting on customers"),
    ("Then the roof itself", "Raul Mendez is picking his shingle color today. His record says 27 squares, one story, about 2013. The dog's inside and the gate's on the right. We add fields like these when we set up a [[/software/roofing-crm|roofing CRM]].", "Customers", "open")])),
  ("story", dict(id="cars", biz="car-lots", bg="night", h="4. Car lot: what each sale really made.", lede="Counting cars sold feels good. Curtis at Bramlett Motor Co. looks at the number beside it.", steps=[
    ("What he checks: average gross", "38 sold this month for $142,880, which is $3,760 a car. If the count goes up and that slides, somebody's giving too much for trades.", "Sales"),
    ("Then the leads nobody took", "Trey wants the Accord. Tasha wants a truck under $15,000. Both say “Nobody yet.” {?More on the [[/software/crm-for-car-dealership|dealer CRM]].?}", "Pipeline")])),
  ("story", dict(id="plumbing", biz="plumbing", h="5. Plumbing: who's still waiting on us.", lede="Water gives people no patience. Gus at Copperline Plumbing wants this list empty by nine.", steps=[
    ("What he checks: needs attention", "Teresa has water under her sink. Priya wants to know if 8:00 is still on. Under them, Brenda's water heater quote for $2,180 needs a nudge.", "Today", "Needs attention + Follow up"),
    ("Then the whole conversation", "Teresa's call, what she'd already tried and Maria's answer are in one thread. Whoever's nearest can pick it up. More in [[/software/plumbing-crm|plumbing CRM]].", "Inbox")])),
  ("story", dict(id="realestate", biz="real-estate", bg="brown", h="6. Real estate: the next date that can sink a deal.", lede="Elena Marsh has seven homes under contract. Each one has a string of dates, and missing one can cost her client real money.", steps=[
    ("What she checks: the deadline", "On Prairie Clover, the option period ends tomorrow at 5:00 PM. Survey, loan approval and closing are lined up below it with a name on each.", "Deals"),
    ("Then who to call", "Diane's offer gets an answer by 6 PM. Grace came in from the website last night. More on [[/web-design/real-estate-website-design|the website those leads come from]].", "Today", "Call today")])),
  ("story", dict(id="remodeling", biz="contractor", bg="slate", h="7. Remodeling: billed, and not paid yet.", lede="Nate at Ridgeway Builders has lumber to buy on Friday. He wants to know whose money he's using.", steps=[
    ("What he checks: unpaid", "$22,600 on three invoices. The Hale patio is $12,400 of it, and its reminder has gone out. The Cole kitchen balance is due today, so that's a phone call.", "Invoices"),
    ("Then what gets billed next", "Cabinets, day 2 of 4, at the Delgado kitchen. The countertop template is tomorrow at 8:00. More in [[/software/remodeling-crm|remodeling CRM]].", "Jobs", "Today + Tomorrow")])),
  ("story", dict(id="law", biz="legal", bg="night", h="8. Law firm: consults that haven't signed.", lede="Halcourt & Vale shows a CRM outside the trades. There's no ready-made legal version of ours. We set up the stages and fields for you at the same $99.", steps=[
    ("What Eleanor checks: retainer sent", "Three people had the consult and got the fee. Brenda $3,500, Tomas $5,000, Owen $2,400. That's $10,900 waiting on three decisions.", "Matters"),
    ("Then today's follow-ups", "Each one is a task with a name on it, like calling Tomas about his divorce. The CRM holds who they are and where they stand. Case files stay in the firm's own system.", "Follow-ups")])),
  ("calc", dict(h="Now price the ninth example, yours.", bg="blue", lede="Slide it to the number of people who'd log in. Texts and calls in the samples need the phone line, so tick that if you want them.", people=4)),
 ],
 faqh="CRM basics, answered",
 faq=[
  ("What are the four types of CRM?", "Textbooks list operational, analytical, collaborative and strategic. In plain words: run the work, study the numbers, share the customer between teams, and plan around your best customers. A small business wants the first one, with a few numbers on top. All eight samples here are that kind."),
  ("What are the top 10 CRM systems?", "There's no official ten. Ours is Top Shelf, the one in all eight samples, made for small companies that see customers in person. The names you'll meet next to it are Housecall Pro, Jobber and ServiceTitan for home services, Salesforce, HubSpot and Pipedrive for sales teams, Follow Up Boss for real estate, and HoneyBook and Dubsado for creative studios."),
  ("What is the most common CRM used?", "Salesforce is the name most people know. We don't have a count we'd trust for companies under 25 people, where plenty still run on a notebook or a spreadsheet. Go by what businesses like yours use."),
  ("What are some CRM software examples for small business?", "The eight above, for a business with appointments, jobs and invoices. Each is the same $99 CRM with its own menu. For comparison, Pipedrive is a board of deals, and HubSpot has a free plan for two people that suits someone selling from email. We go through the choice on [[/features/crm-for-small-business|CRM for small business]]."),
  ("Is Excel a CRM?", "It can act like one for a single person with a short list. It won't remind you to call Brenda about her water heater, and it can't hold a text thread or take a card payment."),
  ("Can I click through these without signing up?", "Yes. Use the menu in any sample on this page. There's no form and no trial to cancel. If you'd like to see it with your own business name on it, we call you first, then send a demo."),
  ("What if my business isn't one of the eight?", "Tell us the first question you ask every morning. We set up the menu, stages and fields around it, at no extra charge. That's covered in [[/features/custom-crm|custom CRM]]."),
  ("How much does a CRM like these cost?", "Ours is $99 a month for 1 to 10 people and $199 for 11 to 25, with free setup and no contract. Others often charge by the person, so multiply before you compare.")],
 more=["/features/crm-for-small-business", "/features/custom-crm", "/software/home-service-crm", "/software/crm-for-car-dealership", "/features/all-in-one-crm", "/alternatives/hubspot-alternatives"],
 close=dict(h="What's the first thing you check in the morning?", p="That's all we need to start. We call you, build your screen around the answer, and send you a demo to click."))
