P = dict(
    nav="Free contractor estimate template",
    hub="A $21,400 deck priced out, with an allowance, a payment schedule and a line for changes.",
    title="Free Contractor Estimate Template: Word, Excel, PDF | Top Shelf",
    desc="A contractor estimate template with a $21,400 deck priced line by line, plus allowances, exclusions, a deposit and payments. Edit it here or download it free.",
    want="crm", acc="134 200 170", trade="contractor",
    hero=dict(
        kind="sheet", h1="A contractor estimate template that says what's not included",
        lede="The sample is a 16 by 20 deck. Change the quantities and prices and it re-adds. The three boxes at the bottom are the ones that save arguments.",
        price="Send it for approval from your phone instead: $99 a month, up to 10 people",
        sheet=dict(
            file="contractor-estimate-template", doc="Estimate", biz="Ridgeway Builders", no="1187", tax="0",
            fields=[("Client", "Marcus Hale"), ("Date", "February 3"), ("Job site", "760 Stonecrop Trail, McKinney"), ("Price good until", "March 5"), ("Project", "Composite deck, 16 x 20, off the back door"), ("Time on site", "9 working days, after the permit")],
            cols=("Scope of work", "Quantity", "Price each"),
            rows=[("Tear out old deck and haul it off", "1", "1450.00"), ("Concrete footings, dug and poured", "9", "165.00"), ("Treated framing, 16 in. on center, sq ft", "320", "17.50"), ("Composite decking, hidden fasteners, sq ft", "320", "24.00"), ("Black aluminum railing, feet", "47", "65.00"), ("Stairs, 5 feet wide, 4 steps", "1", "1180.00"), ("Permit and drawings", "1", "350.00"), ("Allowance: deck lighting, client to choose", "1", "600.00")],
            notes=[("Not included", "Electrical beyond the deck lights, sprinkler repair, new sod, staining the fence."), ("Payments", "$6,420 deposit to order decking. $8,560 when the framing passes inspection. $6,420 after the final walkthrough."), ("Changes", "Priced in writing and signed before we do them. Rock or old concrete in a footing hole: $85 a hole.")],
            sign=["Client signature and date", "Contractor signature and date"],
            foot="The price covers the lines above. Allowances are a guess at things you haven't picked yet, and the final bill uses what you choose.")),
    body=[
        ("story", dict(
            h="Marcus's deck, sitting with two other bids",
            lede="Ridgeway is a builder we invented. Its deck estimate is the one at the top of this page.",
            biz="contractor",
            steps=[
                ("You can see who hasn't answered", "Marcus Hale, $21,400, sent Monday. Carla Whitfield's kitchen is priced two ways, and her follow-up has gone out. That happens once, three days after you send.", "Estimates", "Waiting on customers"),
                ("Who's on which site", "Luis is on the Delgado cabinets, day 2 of 4, then Avery's footings. Beth goes from shower tile to grout. A long job is one job with a visit for each day.", "Schedule"),
                ("Contract, deposit and photos together", "The Moreno bath: $17,200 contract, deposit paid, 12 site photos from this week. Anyone in the office can pick up when they call.", "Customers", "open"),
                ("Deposits and balances, side by side", "Quinn's $5,670 deposit is in. The Cole kitchen has $9,050 left, due today.", "Invoices"),
            ])),
        ("answer", dict(
            h="What should be included in a contractor's estimate?",
            ps=[
                "The scope in plain words, a quantity and price for each part of it, what you're leaving out, how you get paid and the day the price runs out. Add the job site address and a place to sign.",
                "## The deck, added up",
                "At 320 square feet, framing is $5,600.00 and decking is $7,680.00. Nine footings come to $1,485.00 and 47 feet of railing to $3,055.00. With the tear-out, stairs, permit and lighting allowance it's $21,400.00, or about $67 a square foot.",
                "## Markup and margin are different numbers",
                "Say a job costs you $16,000. Mark it up 25% and you charge $20,000. Your margin is 20%, since the $4,000 is a fifth of the price. Contractors who mix those up lose money on jobs that looked fine on paper.",
            ],
            box=dict(h="Read it once as the client", li=["Could a neighbor tell what's being built?", "Is there a number next to every allowance?", "Does it say who pulls the permit?", "Does it say who moves the grill?", "Is the start tied to the permit, not a promise?", "Would you sign it?"]))),
        ("steps", dict(
            h="Building a construction estimate in Excel",
            steps=[
                ("Four columns are enough", "Description, quantity, price each, amount. In the amount column, multiply: =B12*C12. Copy it down. Our Excel file has that done for twelve lines."),
                ("Keep your cost on a second tab", "Put what you pay for lumber, subs and labor there, then your markup. The client gets the first tab as a PDF, and your cost stays with you."),
                ("Save it by job, not by date", "“Hale deck v2” beats “estimate new final.” When he asks what changed, open v1 beside it."),
            ])),
        ("rows", dict(
            h="Five sentences and a photo that keep a job friendly",
            lede="Any construction estimate template can add. These are the words that matter in week three.",
            rows=[
                ("The allowance", "They haven't picked the lights, so write $600 and say what happens if they choose $900 ones. Tile, faucets and fixtures work the same way."),
                ("The exclusion", "“Sprinkler repair not included” reads a little cold in February. In April it's the kindest line on the page."),
                ("The deposit, and what it buys", "“To order decking” is easier to say yes to than a bare percent. Some states limit what you can take up front on home work, so check yours."),
                ("A payment they can see coming", "Tie the middle one to something they can stand on: framing passed, cabinets hung, drywall up. Calendar dates start fights when it rains."),
                ("The change order", "Price it, write it, get it signed, then pick up the saw. A yes across the yard is worth what it's written on."),
                ("Photos before you start", "The cracked driveway, the leaning fence, the dent that was already there. Keep them with the job, not in somebody's camera roll."),
            ])),
        ("texts", dict(
            h="A change, priced before the saw comes out", who="Ridgeway Builders",
            lede="Extra work goes out as an add-on estimate from the open job. Once it's approved, it joins that job.",
            msgs=[("wh", "Day five on the deck"), ("me", "Can you wrap the stair sides in the same composite? They look unfinished"), ("us", "We can. Luis measured it: $640, and it adds half a day. **View and approve**"), ("me", "Approved"), ("us", "Got it. That makes the job $22,040. We'll do it Thursday before the railing."), ("me", "Perfect. Looks great so far")],
            list=["The client types their name to approve, from the link or on your phone.", "Everything lands on one invoice, with payments counted against it."])),
        ("calc", dict(h="What the crew and the office pay together", lede="One price covers everybody who logs in. Here's [[/software/contractor-invoice-software|how deposits and part payments work]] on a job like Marcus's.", people=7, bg="slate")),
    ],
    faqh="Estimate questions from builders",
    faq=[
        ("How can I create a construction estimate in Excel?", "Download the file above and type in your lines. If you'd rather start from zero, make four columns, multiply quantity by price, and add the amounts at the bottom. Set the tax rate or leave it at zero."),
        ("What is a good spreadsheet for estimating construction costs?", "One you built from your own finished jobs. Take your last five, write what each really cost by trade, and price the next one from that. A bought spreadsheet full of somebody else's numbers will be wrong for your town and your subs."),
        ("Is ChatGPT good for construction estimating?", "It's good at turning your notes into a clean scope, and at asking what you forgot. It isn't good at prices. It doesn't know your lumber yard, your framer or what's under that floor, and it'll give you a number anyway."),
        ("Is an estimate the same as a quote or a bid?", "People use them loosely. An estimate usually means your best number, which can move. A quote or bid usually means a price you'll stand behind. If yours is firm, change the title in the Word file and say so in writing."),
        ("Do I add sales tax to a contractor estimate?", "It depends on your state, the kind of job and how the contract is written, so ask your tax person. The sample is at 0. Type a rate in the tax box and it applies to every line."),
        ("Should the client see labor and materials split out?", "Show the price of each piece of the job, and keep labor, material and markup to yourself unless they ask or the contract calls for it. Splitting them invites shopping your lumber."),
        ("Does this work for a whole house or a commercial bid?", "It's one page, made for decks, baths, kitchens and repairs. For those, our [[/software/remodeling-crm|remodeling CRM]] picks up where the form stops. We don't make takeoff software, which is what a job with drawings and thirty subs calls for."),
        ("Can clients pay in stages through your CRM?", "They can. The deposit has its own pay link. After that there's one invoice, and your office can take any part of it by card while the link pays whatever's left. What it won't do is send a separate bill for each stage."),
    ],
    more=["/software/contractor-software", "/software/contractor-crm", "/software/contractor-invoice-software", "/templates/roofing-estimate-template", "/software/remodeling-crm", "/web-design/contractor-web-design"],
    dig="From estimate to final payment",
    close=dict(h="Show us the last bid you lost track of", p="Send the PDF if you have it. We'll set the CRM up around how you price, deposit and all, and call you with a demo. Setup costs nothing."),
)
