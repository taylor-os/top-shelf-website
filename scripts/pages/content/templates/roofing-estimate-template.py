P = dict(
    nav="Free roofing estimate template",
    hub="Priced by the square, with a line for decking you can't see yet.",
    title="Roofing Estimate Template: Free PDF, Word, Excel | Top Shelf",
    desc="A roofing estimate you fill in on the page, priced by the square with tear-off, underlayment, flashing and decking. Print it, or download it free as PDF, Word or Excel.",
    want="crm", acc="242 163 58", trade="roofing",
    hero=dict(
        kind="sheet", h1="Free roofing estimate template, priced by the square",
        lede="A full replacement is filled in as the example. Type over it, and the squares, tax and total work themselves out.",
        price="Send estimates from your phone instead: $99 a month, up to 10 people",
        sheet=dict(
            file="roofing-estimate-template", doc="Roofing estimate", biz="Highline Roofing", no="2087", tax="0",
            fields=[("Homeowner", "Henry Voss"), ("Date", "January 13"), ("Property address", "2240 Sawgrass Lane, Frisco"), ("Good until", "February 12"), ("Roof", "32 squares, 7/12 pitch, one layer, two story"), ("Inspected by", "Brent Oakes, 14 photos")],
            cols=("Work and materials", "Squares or qty", "Price each"),
            rows=[("Tear off one layer and haul away", "32", "110.00"), ("Architectural shingles, installed", "32", "340.00"), ("Synthetic underlayment", "32", "38.00"), ("Drip edge, pipe boots and valley metal", "1", "1144.00"), ("Ridge vent, 48 feet", "48", "12.50"), ("Yard cleanup and magnet sweep", "1", "480.00")],
            notes=[("What we found on the roof", "Bruising on the north and west slopes, 14 photos attached. Two cracked pipe boots. Gutters dented, not included below."), ("If we find bad decking", "Replaced at $95 a sheet. We take a photo and call you before we cut anything out."), ("Payment and warranty", "Deposit to order materials, balance when you've walked the yard with us. Workmanship covered for the term written here: ________")],
            sign=["Homeowner signature and date", "Roofer signature and date"],
            foot="This is an estimate for the work listed. Hidden damage, permit fees and city requirements can change the price, and we'll put any change in writing first.")),
    body=[
        ("story", dict(
            h="Then chase it without a sticky note",
            lede="A roof is a big yes. People sit on it, ask a neighbor, wait on the insurance company. Here's the Voss estimate, and what happens after it's sent.",
            biz="roofing",
            steps=[
                ("Two options on one estimate", "Standard shingles or impact rated, side by side, so the talk is about which one and not whether.", "Estimates"),
                ("A nudge three days later", "If nobody has approved it, one follow-up goes out by itself, in words you can change.", "Automations"),
                ("Storm week, in one list", "Every inspection, callback and tear-off for the day, by crew.", "Schedule"),
                ("Photos stay with the house", "When the adjuster calls in March, the October photos are on that customer's record.", "Customers", "open"),
                ("The approved one becomes the bill", "Take the deposit by card, then send the balance when the yard is clean.", "Invoices"),
            ])),
        ("answer", dict(
            h="How to work out a roofing estimate",
            ps=[
                "Measure the roof in squares. One square is 100 square feet of roof, not floor. Add for waste, multiply each layer of the job by its price per square, then add the pieces you count one at a time: boots, vents, valley metal, skylights.",
                "## What a 2,000 square foot roof comes to",
                "2,000 square feet of **roof** is 20 squares. At the sample prices above, tear-off, shingles and underlayment run $488 a square, so $9,760 before waste, metal and vents. Those prices are ours for the example. Put in your own.",
                "Watch the trap in the question. A house with 2,000 square feet of **living space** has a bigger roof than that once you count the garage, the overhangs and the pitch.",
                "## The line that saves the argument",
                "Nobody can see the decking until the old roof is off. Write the price per sheet on the estimate, and write that you'll call first. Then a bad sheet is a phone call instead of an argument over the bill.",
            ],
            box=dict(h="Before you hand it over", li=["Squares, pitch, layers and stories", "Every layer of the job on its own line", "A price per sheet for bad decking", "What's not included, like gutters", "A date the price runs out", "Photos they can match to the notes"]))),
        ("rows", dict(
            h="Insurance jobs need two more things on paper",
            rows=[
                ("Keep your number and theirs apart", "Write your own scope and price. The carrier's estimate is a separate document, and the homeowner should be able to lay the two side by side."),
                ("Write down what isn't on theirs", "Drip edge, a second layer, code items. List what you'd need approved and let the homeowner send it to their adjuster."),
                ("Leave the deductible alone", "In Texas the homeowner has to pay it, and offering to cover or waive it can get a roofer in real trouble. Don't put a line on the estimate that hints at it."),
                ("Date everything", "The inspection, the photos, the estimate and each time you followed up. Claims run long and nobody remembers October."),
            ])),
        ("texts", dict(
            h="Send it before you're off their street", who="Highline Roofing",
            lede="With a [[/business-phone/business-phone-line|phone line]] on the CRM, the estimate goes out as a text with a link.",
            msgs=[("us", "Hi Henry, here's your roof estimate from Highline, with both shingle options. View your estimate"), ("me", "Thanks. What's different about the impact rated one?"), ("us", "It holds up better to hail, and some insurers give a discount for it. Worth a call to yours before you pick."), ("me", "Will do. Leaning that way"), ("wh", "Three days later, automatic"), ("us", "Hi Henry, checking in on your estimate from Highline Roofing. Any questions?")])),
        ("calc", dict(h="What it costs to stop using the template", lede="One price for the crew, the office and whoever sells. No fee per estimate.", people=6, on=["phone"], bg="slate")),
    ],
    faqh="Roofing estimate questions",
    faq=[
        ("Is the roofing estimate template free to use for my company?", "Yes. Put your name at the top and use it as often as you like. No email, no watermark."),
        ("Which file should I download?", "Excel if you want the adding done for you. Word if you want to change the wording or drop in your logo. The PDF is for printing a stack to fill in by hand on the tailgate."),
        ("Should I show the price per square?", "Many roofers show the lines and the total and keep the per-square price to themselves. If you'd rather do that, put 1 in the quantity box and the full amount in the price box. The math still works."),
        ("What is the 25% rule for roofing?", "It comes from Florida's building code: repair more than a quarter of a roof within a year and the rest may have to be brought up to code too, with exceptions for newer roofs. Other places write their own rules. In Texas it's the city, so call the building department before you quote a big repair."),
        ("Do I charge sales tax on a roof in Texas?", "It depends on how the contract is written and whether the work is on a home or a business, so ask your tax preparer. The sample has tax set to 0. Change the number and the total follows."),
        ("How long should a roofing estimate be good for?", "Long enough for the homeowner to think and short enough that your supplier's price still holds. The sample says 30 days. During a storm rush many roofers go shorter."),
        ("Can I build this estimate in the CRM?", "Yes. You can keep your lines and prices, offer more than one option, send it by email or text, and see which ones are still open. The [[/software/contractor-software|contractor side of the CRM]] shows the rest."),
    ],
    more=["/software/roofing-crm", "/web-design/roofing-web-design", "/software/contractor-software", "/templates/work-order-template", "/software/contractor-invoice-software", "/answering/answering-service-for-contractors"],
    dig="More for roofers",
    close=dict(h="Get the next roof estimate out from the driveway", p="Tell us how you price a square and what your estimate looks like now. We'll set it up in the CRM and call you with a demo. Setup is free."),
)
