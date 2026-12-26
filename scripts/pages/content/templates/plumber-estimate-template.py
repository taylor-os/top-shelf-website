P = dict(
    nav="Free plumber estimate template",
    hub="A shower valve priced with the service call credited, and how to price tonight apart from tomorrow.",
    title="Free Plumber Estimate Template With a Service Call Credit | Top Shelf",
    desc="Free plumber estimate template with a shower valve filled in: service call credited, valve, trim, wall access and labor. Type over it, print it or download it.",
    want="crm", acc="122 196 226", trade="plumbing",
    hero=dict(
        kind="sheet", h1="A plumber estimate template that credits the call-out fee",
        lede="The sample is a dripping shower with a worn valve behind the tile. She paid to have it looked at, so the fee comes back off when she says yes. Change the lines to your job.",
        price="Send it for a yes before you're in the van: $99 a month, up to 10 people",
        sheet=dict(
            file="plumber-estimate-template", doc="Plumbing estimate", biz="Copperline Plumbing", no="918", tax="0",
            fields=[("Customer", "Rosa Limon, (469) 555-0174"), ("Date, and good until", "June 2, good until July 2"), ("Job address", "3140 Tanglewood Drive, Plano"), ("Shut-off", "Works, front flower bed"), ("Asked about", "Shower drips all night, handle is stiff"), ("Plumber and license no.", "Ruben Ortiz, number goes here")],
            cols=("Work and parts", "Qty or hours", "Price each"),
            rows=[("Service call, paid today", "1", "89.00"), ("Service call credited to this job", "1", "-89.00"), ("Pressure-balance shower valve", "1", "148.00"), ("Trim and handle, brushed nickel", "1", "96.00"), ("Copper, stops and fittings", "1", "16.00"), ("Open closet wall, then cover plate", "1", "85.00"), ("Labor, swap the valve and test", "2", "120.00")],
            notes=[("What we found", "The valve is original and the seat is worn, so a new cartridge won't hold. We can reach it from the closet and leave the tile alone. 4 photos."), ("Not included", "Drywall patch and paint in the closet. New shower head. Pipe repair past the valve."), ("While we were there", "Water heater is a 40 gallon electric from 2015. No rust, no leak.")],
            sign=["Customer signature and date", "Plumber signature and date"],
            foot="The price covers the lines above. License number and state notice, where required: ______________")),
    body=[
        ("story", dict(
            h="Rosa said yes. Here's what happened next.",
            lede="Copperline isn't a real shop. Its week is there to click through.",
            biz="plumbing",
            steps=[
                ("$585, approved", "Rosa opened the link, typed her name and agreed. Darnell's water softener went the same way. The lines carry over to the job.", "Estimates", "Recently approved"),
                ("It's on Kelsey's morning", "Shower valve swap in Plano, 9:30 to 11:30, after a toilet that runs all night in Frisco. The address and the notes are on her phone.", "Schedule"),
                ("The heater goes on the record", "Pat Sullivan's is a 40 gallon gas from 2014, with the shut-off on the left side of the garage. We add those fields. In a slow month, look up who has an old one.", "Customers", "open"),
            ])),
        ("rows", dict(
            h="Price tonight apart from tomorrow",
            lede="Leaks and clogs show up after hours, and people agree to anything with water on the floor. Then they read it at breakfast. Write two estimates.",
            rows=[
                ("Tonight: make it stop", "The after-hours fee, and whatever gets the water off or the drain moving. Keep it to two lines. Read them the total before you open the toolbox."),
                ("Tomorrow: fix it right", "The new valve, the camera down the line, the section of pipe. Daytime price, daytime parts house, and a customer who has slept."),
                ("Say the fee on the phone", "What it costs to come out, whether nights are more, and whether it comes off the repair. Then use the same words on the first line."),
                ("If they say no, leave it anyway", "They paid for you to look, so give them the page. When the bucket under the sink gets old, it's your number on the estimate."),
            ])),
        ("answer", dict(
            h="How to write up a plumbing estimate",
            ps=[
                "Write what the customer noticed, what you found and what you'll do, each in a sentence. Then the lines: the service call, each part by name, getting to the pipe, and the labor. Finish with what's not included and how long the price is good.",
                "## Rosa's shower, added up",
                "The valve, trim and fittings are $260.00. Opening the closet wall is $85.00 and two hours of labor are $240.00. The $89.00 service call goes on and comes back off. She'd pay $585.00 more.",
                "## How to estimate plumbing costs",
                "Work out your own cost first. Say the parts cost you $170, the cover plate $10, and two hours of a plumber and a van costs you $120. That's $300. At $585, there's $285 left for the office, the insurance, the callback and your profit. If what's left looks thin, it's usually the hours that are wrong. Add the trip for parts and the time to clean up.",
                "The sample leaves tax off. Set your rate in the box, or put tax on parts as its own line. Your state decides which.",
            ],
            box=dict(h="Look before you give a number", li=["Does the main shut-off close?", "What's on the other side of that wall?", "Copper, PEX or galvanized?", "Is there a cleanout, and can you get to it?", "How old is the water heater?", "Who's patching the hole?"]))),
        ("table", dict(
            h="Page one, if you're licensed in Texas",
            lede="The state plumbing board has rules for proposals, estimates, invoices, contracts and receipts alike. Here's where each piece fits.",
            cols=["What has to be there", "Where to put it"],
            rows=[
                ["The plumber", "Full name and license number", "In the Word file, under your business name"],
                ["The board", "That you're regulated by the Texas State Board of Plumbing Examiners, with its mailing address, phone and website", "Right below that"],
                ["The size", "At least 12-point type, on the first page", "Select those lines in Word and set them to 12. The boxes and small print on our form are smaller, so don't count on them for this"],
            ],
            note="Rule 367.10(b), in the board's rules dated March 2026, read December 26, 2026. The PDF and the page above have no space for the board's details, so use the Word file here. Copy the address from the board's own site. In another state, check with your licensing board.",
            src=[("Texas State Board of Plumbing Examiners rules (PDF)", "https://tsbpe.texas.gov/wp-content/uploads/documents/TSBPE_AdministrativeRules_March2026.pdf")])),
        ("texts", dict(
            h="Sunday night, and it can wait until eight", who="Copperline Plumbing",
            lede="Giving both prices costs you a night call now and then. It also gets you the kind of customer who tells the neighbors.",
            msgs=[("wh", "Sunday, 8:50 PM"), ("me", "Upstairs toilet overflowed. I turned the valve behind it and it stopped. Can someone come?"), ("us", "Yes. Coming out tonight is $149. In the morning it's $89. Either one comes off the repair if you go ahead."), ("us", "Do you have another bathroom, and is the floor dry now?"), ("me", "Yes to both"), ("us", "Then save the $60. Leave that valve shut and Kelsey can be there at 8. Would you snap a photo of the ceiling underneath for me?"), ("me", "Sending. Morning is great, thank you")],
            list=["A person is typing here. At night, the phone line's AI receptionist can take the message, and it never quotes a price.", "The ceiling photo stays in the thread, so it's your “before” picture if insurance asks."])),
        ("steps", dict(
            h="Three photos that sell the estimate", bg="brown",
            steps=[
                ("Before: the part that failed", "The stained seat, the root in the drain, the green crust on the fitting. Point at it. A finger in the picture beats a paragraph."),
                ("Before: how you'll get to it", "The closet wall, the crawl space door, the slab. This is where the hours come from, and customers never see it."),
                ("After: the same spot, same angle", "Dry and shut. Put it next to the first one and send both. When you want a photo for your website, you've already got the pair."),
            ])),
        ("calc", dict(h="The estimate pad, against one monthly price", lede="The phone line is ticked, because after-hours calls are half of this page. Untick it to see the CRM alone.", people=3, on=["phone"])),
    ],
    faqh="Estimate questions from plumbers",
    faq=[
        ("Can you give me an example of an estimate?", "The one at the top of this page is a full example: a shower valve at $585, with parts, labor, wall access, a credit and exclusions. Press “Start with a blank one” when you've seen enough."),
        ("What software is best for estimating plumbing projects?", "For repairs and replacements, use ours: your own price list, a signature from their phone and a follow-up after three days. It doesn't count pipe and fittings off a set of plans, so new construction bids need a takeoff program. We go through the choices on [[/software/plumbing-estimating-software|plumbing estimating software]]."),
        ("Should a plumbing estimate be free?", "For a water heater swap or a remodel, plenty of shops quote free. For “something's leaking,” finding it is the job, so charge the service call. Crediting it back when they go ahead is a fair middle, and it's what the sample shows."),
        ("What if I find something worse once the wall is open?", "Stop and shoot a photo. Then send a second estimate for the extra, and wait for the yes. In the CRM that's an add-on from the open job, and it lands on the same bill."),
        ("How do I price a drain I can't see?", "Quote the clearing as one price up to a certain distance or a certain time. Then list the camera as its own line. “If it isn't clear in an hour, we'll stop and show you what's in there” is a sentence people trust."),
        ("Should I put the water heater on an estimate for something else?", "Yes, in the notes, with its size and year. You're standing near it anyway. It isn't a pitch, since there's no price next to it."),
        ("What do I use when the work is done?", "Our [[/templates/plumber-invoice-template|plumber invoice template]]. It's filled in with a Saturday night drain call, so you can see the after-hours fee billed the way you quoted it."),
        ("Will it follow up if they don't answer?", "Paper won't. The CRM sends one follow-up three days after the estimate. After that it's a phone call, and the open ones sit on a list with their amounts."),
    ],
    more=["/software/plumbing-estimating-software", "/templates/plumber-invoice-template", "/software/plumber-software", "/software/plumbing-crm", "/answering/answering-service-for-plumbers", "/guides/ai-for-plumbers"],
    dig="Next stops for a plumbing shop",
    close=dict(h="What's your number for a shower valve?", p="Give us that one and your service call. We'll put both on a price list, set up the rest for free, and call you with a demo that has your estimate in it."),
)
