P = dict(
 acc="143 208 127", want="crm", nav="Work order software",
 hub="From a request to a closed work order with photos and an invoice, for crews of 1 to 25.",
 title="Work Order Software for Small Crews, $99 a Month | Top Shelf",
 desc="Write the work order, send it to a tech's phone, collect photos and invoice it the same day. $99 a month for up to 10 people. Try the working sample.",
 hero=dict(kind="app", biz="maintenance", tab="Work orders",
  h1="Work order software your crew will open.",
  lede="A request comes in, it gets a number and a name, and it shows up on the tech's phone with the address and the notes. When it's closed, the invoice is ready.",
  price="**$99 a month** for up to 10 people, techs included."),
 body=[
  ("story", dict(biz="maintenance", h="The life of one work order.", lede="WO 1051 is a cooler door that won't seal. Follow it through.", steps=[
    ("A manager reports it", "The cafe calls at 6:12 AM. The request is in the Inbox with what's wrong and when they open.", "Inbox"),
    ("It gets a number and an owner", "Paul turns it into a work order, adds the gasket size and gives it to Ike.", "Work orders"),
    ("It lands in Ike's day", "The noon slot is open and he's close by. The schedule shows it to the office and to him.", "Schedule"),
    ("The site's history is there", "Side door before 7, ask for the front desk, last repair in the fall. Nobody has to call and ask.", "Customers"),
    ("Closed, invoiced, paid", "The invoice goes out by text from the finished work order. Reminders chase it if they forget.", "Invoices")])),
  ("answer", dict(h="What belongs on a work order?", ps=[
    "Enough that a tech who has never been to the site can do the job without calling you. Where it is, who to ask for, how to get in, what's wrong, what to bring and when it has to be done.",
    "Then the closing half, which paper usually loses: what was done, the parts used, a photo or two, and how long it took. That half is what you bill from, and what you show a customer who asks about it in March.",
    "## When a spreadsheet stops working",
    "It's usually the week two people are both sure the other one has it. If you're writing more than a few work orders a day, or more than one person hands them out, you want one list everybody sees."],
   box=dict(h="On a Top Shelf work order", li=["Number, status and who has it", "Site, contact and how to get in", "What's wrong, in the customer's words", "Notes and photos from the tech", "Estimate, if it needs approval first", "The invoice that came out of it"]))),
  ("rows", dict(h="Who runs their day on this.", bg="brown", lede="We set the screens up for your kind of work, at the same price.", rows=[
    ("Property maintenance", "Units, tenants and entry notes. There's a page on how the calls work for [[/answering/property-management-answering-service|property managers]]."), ("Facilities and handyman crews", "Ten small jobs at six sites, with a photo on each."),
    ("HVAC and refrigeration", "Units by site and a history on each one. See [[/software/hvac-software|HVAC software]]."), ("Electrical service", "Panels, permits and gate codes on the record. See [[/software/crm-for-electrician|CRM for electricians]]."),
    ("Plumbing service", "Before and after photos that go with the invoice. See [[/software/plumbing-crm|plumbing CRM]]."), ("Contractors with punch lists", "Small fixes tracked one by one so the last payment isn't held up. See [[/software/contractor-software|contractor software]].")])),
  ("texts", dict(who="Tri-County Facility Services", h="The customer hears from you without asking.", lede="Three texts, sent by the CRM, that save three phone calls.", msgs=[
    ("wh", "Tuesday, 6:14 AM"), ("us", "Hi, this is Tri-County. We have your request about the walk-in door and will text a time by 7."), ("us", "Ike will be there at noon with the gasket. Work order 1051."), ("me", "Great, tell him to use the back door"),
    ("wh", "11:41 AM"), ("us", "Ike is on the way, about 15 minutes out."), ("wh", "12:50 PM"), ("us", "Door is sealing again. Photos and invoice are here. **View and pay**"), ("me", "Paid. Thanks for getting here before lunch")])),
  ("calc", dict(h="Every tech included.", lede="You don't pay more for the tech who only needs to see today's list.", people=7, bg="blue")),
 ],
 faq=[
  ("How much does work order software cost?", "Top Shelf is $99 a month for 1 to 10 people and $199 for 11 to 25. Work orders, schedule, estimates, invoices and customer texts are all in that price."),
  ("Can techs close a work order from their phone?", "Yes. They open it on their phone, add notes and photos, and mark it done. The office sees it change."),
  ("Can customers send requests themselves?", "Yes. A form on your website or online booking puts the request in the CRM. If you don't have a site, we build them for [[/websites.html|$499]]."),
  ("Can I turn a work order into an invoice?", "Yes. The customer and the work are already there, so you add the price and text it."),
  ("Does it do recurring work orders?", "Reminders can go out on a schedule you set, such as a quarterly filter change. Tell us how your repeat work runs and we'll show you on the demo."),
  ("Is it built for a big facilities department?", "It's built for crews of 1 to 25. If you need asset depreciation, purchase orders with approvals or a parts warehouse, look at a full maintenance management system.")],
 more=["/software/contractor-software", "/software/home-service-crm", "/software/hvac-dispatch-software", "/features/business-management-software-for-small-business", "/software/contractor-invoice-software"],
 close=dict(h="Bring us last week's work orders.", p="Paper, texts, whatever you have. We'll show you what they'd look like in here, on a demo set up for your crew."))
