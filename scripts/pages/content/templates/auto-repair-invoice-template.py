P = dict(
    nav="Free auto repair invoice template",
    hub="VIN, miles, parts, labor and the work they said no to, all on one page.",
    title="Auto Repair Invoice Template, Free: VIN, Miles, Parts | Top Shelf",
    desc="Fill in this auto repair invoice template here: VIN, miles in and out, parts, labor, who approved it and what they declined. Print it or take the free file.",
    want="crm", acc="120 172 214", trade="auto",
    hero=dict(
        kind="sheet", h1="An auto repair invoice template that remembers the car",
        lede="A brake job on a 2018 BMW is filled in, down to who approved it and what she turned down. Type yours over it. The lines total themselves.",
        price="When you want the follow-up too: our CRM, set up for your shop, $99 a month",
        sheet=dict(
            file="auto-repair-invoice-template", doc="Repair invoice", biz="Apex Auto Werks", no="7052", tax="0",
            fields=[("Customer", "Brenda Ormsby, (972) 555-0119"), ("Date", "Tuesday, November 10"), ("Vehicle", "2018 BMW 330i, gray"), ("VIN and plate", "VIN ends in 44718, plate on file"), ("Miles in and out", "61,280 in, 61,284 out"), ("Approved by", "Brenda, by text, 10:22 AM, $615 plus tax")],
            cols=("Parts and labor", "Qty or hours", "Price each"),
            rows=[("Front brake pads with wear sensor, new", "1", "84.00"), ("Front brake rotors, new", "2", "78.00"), ("Labor, front pads and rotors", "1.2", "150.00"), ("Rear brake pads, new", "1", "60.00"), ("Labor, rear pads", "0.9", "150.00"), ("Sales tax on parts, 8.25% of $300.00", "1", "24.75")],
            notes=[("What the customer told us", "Grinding from the front when she stops. Worse first thing in the morning."), ("What we found and did", "Front pads at 2 mm, rotors grooved. Rear pads at 3 mm. Replaced both sets and the front rotors, then drove it 4 miles. Quiet. 5 photos."), ("Recommended, declined today", "Brake fluid flush, $83. Fluid is dark. Ask again at the next oil change.")],
            sign=["Customer signature and date", "For the shop, signature and date"],
            foot="Warranty: ______ months or ______ miles, whichever comes first. Shop registration no.: ______________")),
    body=[
        ("answer", dict(
            h="What goes on an auto repair invoice?",
            ps=[
                "The car as well as the customer: year, make, model, VIN, plate, and the miles when it came in and when it left. Then the complaint in their words, each part, each labor line, the tax, the total, and who said yes to it.",
                "## Brenda's bill, added up",
                "Front pads and two rotors are $240.00, plus $180.00 of labor. Rear pads are $60.00, plus $135.00 of labor. That's the $615.00 she approved. Tax on $300.00 of parts is $24.75, so she pays $639.75.",
                "Tax is on its own line because the box at the bottom would tax the labor as well. If your whole bill is taxed, remove the line and use the box. The rules depend on your state and the kind of job: ask your tax person.",
                "## The legal lines are different in every state",
                "Some states tell shops what a repair invoice has to say: written estimates, whether parts are new, used or rebuilt, giving old parts back, storage fees. Check yours before you print a stack, and add the wording in the Word file.",
            ],
            box=dict(h="Boxes a plain invoice leaves out", li=["Miles in, miles out", "The complaint, in the driver's words", "New, used or rebuilt, for each part", "Who approved it, how and when", "What they said no to, with the price", "Months and miles on the warranty"]))),
        ("table", dict(
            h="Turn what the tech saw into what the invoice says",
            lede="If you inspect with photos, on a tablet or on a clipboard, the invoice is where it pays off. Here's Brenda's car, bumper to bumper.",
            cols=["What the inspection showed", "What goes on the invoice"],
            rows=[
                ["Front brakes", "Pads at 2 mm, grooved rotor. Photo with the gauge in it", "Its own part and labor lines. She saw the photo, so nobody argues"],
                ["Rear brakes", "Pads at 3 mm", "Done on the same visit, priced apart from the front"],
                ["Brake fluid", "Dark on the test strip", "Listed as declined, $83, with when to ask again"],
                ["Tires", "5/32 all around", "A note only: “fine today, measure at the next rotation”"],
                ["Wipers and lights", "Good", "Nothing. A page of green checks hides the one that's red"],
            ])),
        ("texts", dict(
            h="A yes you can scroll back to", who="Apex Auto Werks",
            lede="Approval by phone is one person's word against another's. By text, it has a time on it. Copy that time onto the invoice.",
            msgs=[("wh", "Tuesday, 10:05 AM"), ("us", "Hi Brenda, Dana at Apex. The grinding is your front pads, down to 2 mm, and they've grooved the rotors. Sending photos now."), ("us", "Fronts with rotors are $420. Rear pads are close too, $195. The brake fluid is dark, a flush is $83. Tax on parts is extra. What should we do?"), ("me", "Do the brakes, skip the flush"), ("us", "Will do. That's $615 plus tax, ready by 5. I'll note the flush as declined so we remember."), ("wh", "4:50 PM"), ("us", "It's done and quiet. Your total is $639.75. Here's the link to pay, or stop at the counter.")],
            list=["A person at your counter types these. Your number, your words, up to 5 photos at a time.", "A teammate can open the same thread when Dana's at lunch."])),
        ("story", dict(
            h="Same car, once the paper's filed",
            lede="Apex is a sample. Repair shops get our general CRM, and we set it up with your car fields and your steps at the same $99.",
            biz="auto-repair",
            steps=[
                ("The car stays with the driver", "Brenda's record has the 330i, 61,280 miles, what she approved and the flush she didn't. Next visit, your writer opens this instead of a filing cabinet.", "Customers", "Brenda Ormsby + Estimate"),
                ("Declined work gets a date", "Gary Lowell's front struts are an $860 job he put off last month. Someone set a task, so today somebody asks him.", "Tasks", "Due today + Declined work to revisit"),
                ("Who still owes", "Priya Royce's Q5 is ready with $89.94 to pay. Make the invoice, copy its pay link, and send it.", "Payments"),
            ])),
        ("rows", dict(
            h="Vehicle history is a habit, not a program",
            lede="Start with paper if that's what you've got. File by plate, not by last name, because people sell cars and get married.",
            rows=[
                ("Write the miles every time", "Two visits with miles on them tell you how hard the car is driven, and when it'll be back for oil."),
                ("Name the part you put in", "Brand and number. When a pad squeals eight months later you'll know what it was without pulling a wheel."),
                ("Keep the no with the yes", "A declined flush with a price next to it is a reason to call. “Recommended some stuff” isn't."),
                ("Look back before you quote", "If you did the battery last spring, don't sell another one. Look up the warranty. They'll tell people about that."),
            ])),
        ("pick", dict(
            h="Template, CRM or shop software?",
            pick=[
                dict(h="This template", price="Free", p="Right when you're writing a few invoices a day and you know every car by its noise. Print it, sign it, file it."),
                dict(h="Our CRM", price="$99 a month, up to 10 people", us=True, p="Right when promises get lost: callbacks, declined work, people who never paid. Texting adds the phone line at $99. It doesn't write repair orders, order parts or run digital inspection forms."),
                dict(h="Repair shop software", price="Priced by each company", p="Right when you want labor guides, parts ordering and inspection reports built into the repair order. Buy that first if estimates are what's slowing you down. We list two prices on [[/web-design/auto-repair-website-design|this page]]."),
            ])),
    ],
    faqh="Repair invoice questions",
    faq=[
        ("Is a repair order the same as an invoice?", "No. The repair order opens the job: the complaint, the estimate and the customer's okay. The invoice closes it with what you did and what's owed. Small shops often run one sheet for both, and this one has the boxes for it."),
        ("Do I need the full VIN on the invoice?", "Write all 17 characters if you can. It settles which 330i it was, and dealers and warranty companies ask for it. The sample shows only the ending because it's a made-up car."),
        ("Should I bill flat rate or actual hours?", "Either one works on this form. Put the hours in the middle column and your rate in the last one, or use 1 and a flat price. Whichever you pick, make sure it matches what your sign and your estimate say."),
        ("Where do shop supplies go?", "On their own line, with a price, and mentioned before the customer says yes. A percent that shows up at the bottom of the bill is the fastest way to lose the goodwill you earned on the brakes. Some states have rules on this too."),
        ("How do I write up parts the customer brought in?", "List the part with a price of 0 and add “customer supplied, no parts warranty.” Your labor goes on its own line as usual."),
        ("How should I follow up on declined work?", "Once, by name, with the price you gave. “You held off on the brake fluid in November, want us to do it with your oil change?” is enough. In our CRM you set a task with the date and your counter gets the nudge."),
        ("Can my customers approve repairs by text?", "They can answer your text, and that reply stays on their record. You need the CRM and the [[/business-phone/two-way-texting|phone line for two-way texting]], $99 a month each. There's no approve button on a repair estimate for a shop, just their words and the time."),
        ("Do you make websites for repair shops?", "Yes, $499 one time. The [[/web-design/auto-repair-website-design|auto repair website page]] shows a sample you can scroll."),
    ],
    more=["/answering/auto-repair-answering-service", "/web-design/auto-repair-website-design", "/business-phone/two-way-texting", "/features/crm-for-service-business", "/templates/work-order-template", "/guides/auto-repair-shop-website-cost"],
    dig="More for repair shops",
    close=dict(h="How much declined work is in that drawer?", p="Pull ten old invoices and add up what people put off. Then tell us how your shop runs. We'll add the car fields, show your counter how to set the follow-ups, and call you with a demo."),
)
