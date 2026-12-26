P = dict(
    nav="Free auto repair estimate template",
    hub="A battery job on a 2021 Volvo, sorted into what's needed now and what can wait.",
    title="Auto Repair Estimate Template: Free PDF, Word, Excel | Top Shelf",
    desc="An auto repair estimate template you fill in here: the car, miles, parts, labor, what can wait and who said yes. Print it, or take the free blank file.",
    want="crm", acc="240 160 120", trade="auto",
    hero=dict(
        kind="sheet", h1="An auto repair estimate template drivers say yes to",
        lede="It puts today's repair on the lines and everything that can wait in a box below, with its own price. A 2021 Volvo with a weak battery is filled in. Type your car over it.",
        price="Track who hasn't answered: our CRM, set up for your shop, $99 a month",
        sheet=dict(
            file="auto-repair-estimate-template", doc="Repair estimate", biz="Apex Auto Werks", no="E-418", tax="0",
            fields=[("Customer", "Alicia Nash, (972) 555-0148"), ("Written, and good until", "Tuesday 10:05 AM, good for 30 days"), ("Vehicle", "2021 Volvo XC60, white, 58,940 miles"), ("VIN and plate", "VIN ends in 20836, plate on file"), ("Ready by", "Today, 4 PM, if you say yes by noon"), ("Approved by, how and when", "Waiting. Photos sent by text")],
            cols=("Parts and labor", "Qty or hours", "Price each"),
            rows=[("Diagnosis, battery and charging system", "0.5", "150.00"), ("AGM battery, group H7, new", "1", "269.00"), ("Labor, install and register battery", "0.6", "150.00"), ("Cabin air filter, charcoal, new", "1", "48.00"), ("Labor, cabin air filter", "0.2", "150.00"), ("Sales tax on parts, 8.25% of $317.00", "1", "26.15")],
            notes=[("What you told us", "Battery message on the dash. Engine stopped shutting off at red lights about two weeks ago."), ("What we found", "Battery tests at 410 cold cranking amps, rated 850. Alternator is charging fine. Cabin filter is packed with leaves. 7 photos."), ("Can wait, not in this price", "Rear brake pads at 4 mm. About $290 plus tax. Look again in 5,000 miles.")],
            sign=["Customer signature and date", "For the shop, signature and date"],
            foot="We won't do work that isn't listed here without asking you first. Want your old parts back?  yes / no")),
    body=[
        ("story", dict(
            h="Everybody who hasn't said yes yet",
            lede="Apex is a sample. Repair shops use our general CRM, and we add your car fields and steps for the same $99. It doesn't write repair orders, order parts or run digital inspection sheets, so keep your tool for those.",
            biz="auto-repair",
            steps=[
                ("The estimate is out, the car is still here", "Alicia's XC60 sits at the top of the list, marked as waiting on her OK. Shawna's Q3 and Gary's Mercedes are marked for a follow up. Your counter works down the list.", "Customers"),
                ("The no from last time, with its price", "Shawna turned down rear pads at $210. Nine people are on that list. Each one is a car you've already inspected.", "Tasks", "Declined work to revisit + Due today"),
                ("A deposit before you order the odd part", "Hannah put $200 down on her V60. Make an invoice for the deposit, copy its pay link and send it to her.", "Payments"),
            ])),
        ("rows", dict(
            h="Sort the inspection before you price it",
            lede="A digital inspection can find 14 things on a five-year-old car. Send all 14 with prices and the driver sees a $2,900 bill and goes home. Give each one a place.",
            rows=[
                ("Red: on the lines", "It's why they came in, or it isn't safe to drive on. Price it, with a photo of the part and something in the picture for scale."),
                ("Yellow: in the box below", "Worn, and good for a while. Give a rough price and a mileage, so it's a plan and not a pitch."),
                ("Green: one sentence", "“Tires, front brakes, belts and fluids are fine.” Good news is part of what they're paying you to look for."),
                ("Couldn't check: say so", "If the wheels didn't come off, write that. You don't want to be the shop that passed the brakes in May when they grind in June."),
            ])),
        ("texts", dict(
            h="She takes the battery and leaves the filter", who="Apex Auto Werks",
            lede="Approval by text works best when each repair has its own price. Then “just the first one” is an answer you can use.",
            msgs=[("wh", "Tuesday, 10:05 AM"), ("us", "Hi Alicia, it's Dana at Apex. Your alternator is fine. The battery is worn out, and that's why the stop-start quit. Photo of the test is coming."), ("us", "Battery, testing and labor is $434. Cabin filter is $78. All of it with tax on parts is $538.15. Which would you like?"), ("me", "Battery yes. I can do the filter myself lol"), ("us", "You can, it's behind the glove box. New total is $456.19 with tax, ready by 3."), ("me", "Perfect go ahead"), ("us", "Thanks. I wrote down your OK at 10:31. Rear pads have some life left, so we'll check them at your next oil change.")],
            list=["Someone at your counter types this from the shop's number. Up to 5 photos go in one text.", "On the form, delete the filter lines and change the tax line. The total follows."])),
        ("answer", dict(
            h="How do you write an estimate for car repair?",
            ps=[
                "Put the car first: year, make, model, VIN and miles. Write the complaint the way the driver said it, then what you found. Give each part and each labor time a line, add tax and a total, and say how long the price is good. Leave a spot for who approved it.",
                "## The Volvo, added up",
                "The battery and the filter are $317.00 in parts. Testing, installing and registering the battery, plus the filter, is 1.3 hours at $150.00, or $195.00. That's $512.00. Tax on the parts is $26.15, so the estimate is $538.15.",
                "The tax is typed in as a line because the box at the bottom would tax the labor too. If your state taxes all of it, delete that line and put your rate in the box. Your tax person knows which one you are.",
                "## When it costs more than you said",
                "Stop, take a photo and ask again. Write the new amount and the time of the second yes on the same sheet. Some states set rules for written estimates and for how far over one you can go, so look yours up before you print a stack.",
            ],
            box=dict(h="Read it from the driver's seat", li=["Do I know what's wrong in plain words?", "Can I say yes to part of it?", "Is the testing charge on here, or a surprise?", "Will I have the car back today?", "What happens if I wait?", "Who do I text back?"]))),
        ("table", dict(
            h="How they said yes, and what to write down",
            lede="The last box on the form is the one that settles arguments at pickup.",
            cols=["Write this", "Where it goes wrong"],
            rows=[
                ["By text", "“Alicia, text, 10:31 AM, $456.19”", "“Sounds good” when you asked about three repairs. Ask which ones"],
                ["On the phone", "Name, number you dialed, time and the amount you read out", "Her husband said yes and it's her car"],
                ["At the counter", "Signature and date, with the total filled in first", "Signing a blank form at drop-off"],
                ["No answer yet", "The time you tried, and how", "The car on your lift at 4 PM. Give a cutoff: “I need to know by noon to finish today”"],
            ])),
        ("steps", dict(
            h="Getting declined work back without nagging",
            bg="slate",
            steps=[
                ("Give it a date on the day they say no", "“Not now” about 4 mm pads means spring. Set a task for then, while you still remember why."),
                ("Quote the old price and the reason", "“Your rear pads were at 4 mm in November. It was about $290 then. Want us to measure them?” Send the same photo again."),
                ("Ask once and let it go", "If they fixed it somewhere else, write that on the record too. Vehicle history that only covers your own work leads to bad advice."),
            ])),
    ],
    faqh="Shop owners ask about estimates",
    faq=[
        ("Is this auto repair estimate template free?", "Yes, all three files, for as many cars as you like. Put your logo and shop registration number in the Word version. There's no sign-up."),
        ("Should I charge for the estimate?", "Looking and quoting a brake squeal, many shops do free. Finding an electrical fault takes time and equipment, so charge for the diagnosis, say the price before you start, and put it on the first line the way the sample does."),
        ("How long should a repair estimate be good for?", "Pick a number your parts prices can live with and print it. Thirty days is on the sample. For a yellow item, tell them the price is a guide and you'll confirm it when they book."),
        ("Is an estimate the same as a repair order?", "No. The estimate is a price and a question. Once the driver says yes, it turns into the repair order your tech works from. When the car's done, use the [[/templates/auto-repair-invoice-template|auto repair invoice template]] for the bill."),
        ("Do you have labor times or parts prices?", "No, you bring those from your labor guide and your parts house, and type them on the lines. What we add is the part after the price: who hasn't answered, what they turned down and when to ask again. It sits next to whatever shop program you use. For a price to hold ours against, Tekmetric's plans start at $199 a month on its own pricing page (read December 26, 2026)."),
        ("Can I use it for body work or an insurance claim?", "For a small dent or a bumper the customer is paying for, sure. Insurers usually want an estimate written in the system they use, so ask the adjuster before you fill this in."),
        ("Can the customer tap approve on their phone?", "They reply to your text in their own words, and the reply stays on their record. There's no approve button on a repair estimate. Texting takes the CRM and the phone line, $99 a month each. {?[[/business-phone/two-way-texting|See how shop texting works]].?}"),
        ("Does it work for a mobile mechanic?", "Yes. Swap the “ready by” wording for the time you'll be in the driveway, and add a line for the trip. We have a page on [[/software/mobile-mechanic-software|running a mobile mechanic business]] too."),
    ],
    more=["/templates/auto-repair-invoice-template", "/software/auto-repair-shop-management-software", "/answering/auto-repair-answering-service", "/business-phone/two-way-texting", "/web-design/auto-repair-website-design", "/features/crm-for-small-business"],
    dig="For the rest of the shop",
    close=dict(h="How many estimates went quiet this month?", p="Bring us five of them. We'll add your car fields and your follow-up steps to the CRM for free, then call and show you those five on one list."),
)
