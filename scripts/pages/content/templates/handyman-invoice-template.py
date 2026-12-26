P = dict(
    nav="Free handyman invoice template",
    hub="Eight little jobs on one bill, some by the hour, some flat, with a regular's discount.",
    title="Handyman Invoice Template: Hourly and Flat Rates, Free | Top Shelf",
    desc="Free handyman invoice template that takes hourly time, flat prices and materials on one page. A real-looking list is filled in. Type yours, print it, get paid.",
    want="crm", acc="190 208 118", trade="home",
    hero=dict(
        kind="sheet", h1="A handyman invoice template for a list of little jobs",
        lede="A two-hour visit, a bit of extra time, blinds and patches at a set price, and a few dollars of hardware. It all goes on one bill, and the bill adds itself up.",
        price="When the lists pile up: a CRM for $99 a month, the same for you alone or ten of you",
        sheet=dict(
            file="handyman-invoice-template", doc="Invoice", biz="Fix-It Frank", no="0256", tax="0",
            fields=[("Bill to", "Lorna Pike, (469) 555-0182"), ("Date of visit", "Friday, September 18"), ("Address", "915 Larch Street, Garland"), ("Time in and out", "9:00 AM to 12:15 PM, then flat jobs"), ("Last visit", "April, fence and gutters"), ("Payment due", "Today")],
            cols=("Jobs and materials", "Hours or how many", "Price each"),
            rows=[("Two-hour visit: closet door, stair rail, gate latch", "1", "160.00"), ("Extra time: pantry shelf, squeaky step, hours", "1.25", "80.00"), ("Hang blinds, flat price per window", "4", "25.00"), ("Drywall patch, sanded and primed, flat", "2", "55.00"), ("Weather strip for the front door", "1", "24.60"), ("Hinges, screws and latch", "1", "31.15"), ("Regular customer discount", "1", "-20.00")],
            notes=[("What got done", "Seven jobs on your list, plus the front door draft. Patches are primed and ready for your paint."), ("Didn't get to", "Attic ladder. The hinge has to be ordered, about $30."), ("Worth a look before winter", "Back fence, third post from the gate, is starting to lean.")],
            sign=["Customer signature and date", "Handyman signature and date"],
            foot="Thank you. If something I fixed isn't right, call me before you call anyone else.")),
    body=[
        ("table", dict(
            h="By the hour, by the piece, by the visit",
            lede="Small jobs don't all price the same way, and they don't have to. Pick one for each line.",
            cols=["Good for", "How the line reads", "The catch"],
            rows=[
                ["A minimum visit", "The pile of ten-minute fixes", "“Two-hour visit” 1 at $160.00", "List what you did in it, or they'll remember only the latch"],
                ["Hourly", "Mystery jobs and add-ons", "“Extra time, hours” 1.25 at $80.00", "Tell them when the clock starts running over"],
                ["Flat, per piece", "Blinds, patches, shelves, doors", "“Hang blinds” 4 at $25.00", "Brick, plaster or a 12-foot ceiling isn't the same piece"],
                ["Materials", "Anything you left behind in the house", "“Hinges, screws and latch” 1 at $31.15", "Keep the receipt with your copy"],
                ["Work that needs a license", "Wiring, plumbing, heating and air", "Not on your invoice. Send them someone who has one", "In Texas those trades are licensed by the state"],
            ],
            note="Handyman work isn't on the Texas licensing department's list of trades it regulates (read December 26, 2026). Your city may still want a registration, so call and ask. Other states set their own limits.",
            src=[("TDLR list of licensed trades", "https://www.tdlr.texas.gov/licenses.htm"), ("TDLR electrician questions", "https://www.tdlr.texas.gov/electricians/elecfaq.htm")])),
        ("answer", dict(
            h="How to write an invoice for handyman work",
            ps=[
                "Use the customer's own list. Copy it down in the order they gave it, put a price next to each job or group, add materials, and total it. Then write one line about what you didn't get to, so they know you didn't forget.",
                "## Lorna's bill, added up",
                "The visit is $160.00 and the extra hour and a quarter is $100.00. Four blinds are $100.00 and two patches are $110.00. Weather strip and hardware come to $55.75. Take off $20.00 for a regular and it's $505.75.",
                "## Do you charge sales tax?",
                "Sometimes, on some things, depending on the state. The box is at 0. If you only tax materials, work that out and type it as a line. Ask whoever does your taxes, once, and write the answer on your dashboard.",
            ],
            box=dict(h="Take these off your invoice", li=["“Misc. repairs”", "“Labor” with nothing after it", "What you paid for the hinges", "Apologies for how long it took", "Work you did free, unless you show it at $0"], no=True))),
        ("steps", dict(
            h="What do most handymen charge per hour?",
            lede="We don't have a number we'd stand behind, and your neighbor's rate has nothing to do with your bills. Here's how to find yours, with made-up figures.",
            steps=[
                ("Count the hours you can bill", "Not the hours you work. If 25 a week end up on invoices, and you take four weeks off, that's 1,200 a year."),
                ("Add up what you need", "Say $62,000 to live on and pay your taxes, and $22,000 for the truck, insurance, tools and phone. That's $84,000."),
                ("Divide, then round up", "$84,000 over 1,200 hours is $70. Charge $80 and a slow month doesn't scare you. Charge $45 because somebody online does, and you're paying to work."),
            ])),
        ("texts", dict(
            h="Lorna, five months later", who="Fix-It Frank",
            lede="Regulars are how a one-truck business stays busy. An invoice that says what you noticed gives you a reason to text that isn't “got any work?”",
            msgs=[("wh", "Tuesday, 6:10 PM"), ("us", "Hi Lorna, it's Frank. Back in September your third fence post was starting to lean. How's it holding up after that wind?"), ("me", "It's holding on out of spite. Also the attic ladder is still stuck"), ("us", "I'll price a hinge. Post is $140 set in concrete, ladder is about an hour. Anything else for the list?"), ("me", "Give me a day, my husband has opinions"), ("wh", "Wednesday, 7:45 AM"), ("me", "OK we're up to six things"), ("us", "That's a two-hour visit and then some. Friday at 9?"), ("me", "Yes!")],
            list=["You write these. The CRM keeps the old invoice, the photos and the thread together, so you know about the post.", "In a slow week, email everyone you've tagged as a regular."])),
        ("rows", dict(
            h="Doing the billing when you're the whole company",
            lede="Nobody's in the office. The office is a clipboard on the passenger seat.",
            rows=[
                ("Start the invoice when you arrive", "Copy their list onto the lines before you pick up a tool. Fill in prices as you finish. By the last job there's nothing left to write."),
                ("Get a yes to the extras", "“While you're here” is good money if you say the price first. Add the line in front of them."),
                ("Bill at the door", "Handyman bills are small and easy to forget, for both of you. Due today means today."),
                ("One number, one folder", "Count up from wherever you are. Save a photo of each paper bill the same night, and tax time gets shorter."),
            ])),
        ("story", dict(
            h="Seven stops, and nobody typing at night",
            lede="Tri-County is a made-up repair company with three techs. A one-truck setup has the same screens. We don't have a ready-made handyman version, so we fit it to your work with you, at the same $99.",
            biz="maintenance",
            steps=[
                ("Small jobs, back to back", "A door closer and some shelves that pulled loose. The ballast on that list is an electrician's job, so leave that kind off yours. Tomorrow already has a carpet seam at 8 and paint touch-up at 1.", "Work orders", "Today:5 + Tomorrow"),
                ("Bills the size of yours", "Door rehang $264, playground latch $148, cabinet hinges $226. The latch is overdue, so its one reminder has gone out.", "Invoices"),
                ("Old customers, new photos", "Who to ask for, which door to use before 7, and the photos from last time. You wrote it down once.", "Customers", "open"),
            ])),
    ],
    faqh="Handyman invoice questions",
    faq=[
        ("Where can I get a free invoice template?", "Scroll up. Type into the form and print, or download the blank PDF, Word or Excel file. Nobody asks for your email, and what you type isn't sent anywhere."),
        ("Can ChatGPT make an invoice for me?", "Talk your list into your phone and it'll turn it into tidy lines, which is a real help if nobody can read your handwriting. You put in the prices and check the total. It'll happily bill for a job you mentioned and didn't do."),
        ("Can I put hourly and flat rate on the same invoice?", "Yes, that's what this one is for. Use the middle box for hours on one line and for a count on the next. Say “hours” or “flat” in the description so nobody mixes them up."),
        ("Do I charge for the trip to the hardware store?", "If you went for their part, it's time on their job. Put it on the hourly line and say so. If you went because you forgot your drill bits, that one's yours."),
        ("Do I need a business name to send an invoice?", "Your own name is fine if that's how you work. Use the same one people write on checks. Your city or bank can tell you whether you need to register a different one."),
        ("Is it an invoice or a receipt?", "An invoice asks for money. Once they've paid, write “Paid,” the date and how, and it's a receipt too. Landlords will want that copy."),
        ("Do I need software if it's only me?", "Maybe not. If you send a handful of bills a week, this form or a cheap invoicing app will do. Joist's Pro plan is $17 a month at its regular price (read December 26, 2026). Come look at our [[/software/handyman-software|handyman software]] when you hire a helper or start losing track of who called."),
        ("How do I get more regulars?", "Leave every bill with one thing you noticed on it, and write down when to ask. Then make it easy to find you again. A [[/web-design/handyman-website-design|handyman website]] from us is $499 one time, and Fix-It Frank's is the sample."),
    ],
    more=["/software/handyman-software", "/web-design/handyman-website-design", "/templates/work-order-template", "/templates/job-estimate-template", "/features/crm-with-invoicing", "/alternatives/joist-alternative"],
    dig="More for one-truck businesses",
    close=dict(h="How many lists are you carrying around?", p="In your head, on receipts, in old texts. Send us a few. We'll set up your visit price, your flat jobs and your regulars for free, then call you with a demo."),
)
