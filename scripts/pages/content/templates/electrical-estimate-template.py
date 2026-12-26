P = dict(
    nav="Free electrical estimate template",
    hub="A storefront sign circuit priced line by line: cable by the foot, permit, labor and what's left out.",
    title="Electrical Estimate Template, Filled In: Excel, Word, PDF | Top Shelf",
    desc="Free electrical estimate template with a new circuit priced out: breaker, cable by the foot, disconnect, permit and labor. Change it here, print or download it.",
    want="crm", acc="244 204 104", trade="electrical",
    hero=dict(
        kind="sheet", h1="An electrical estimate template with the wire counted",
        lede="A bookstore wants power for a lit sign. The cable, the disconnect, the timer, the permit and three hours of labor each have a line. Put your job in and it adds itself up.",
        price="Get it signed from the customer's phone: $99 a month, up to 10 people",
        sheet=dict(
            file="electrical-estimate-template", doc="Electrical estimate", biz="Brightpath Electric", no="1364", tax="0",
            fields=[("Estimate for", "Second Street Books"), ("Date, and good until", "April 6, good until April 20"), ("Job address", "Downtown McKinney, storefront"), ("Panel", "Back room, 125 amp, 6 open spaces"), ("Permit and inspection", "We pull it and meet the inspector"), ("Electrician and license no.", "Diego Marsh, number goes here")],
            cols=("Materials and labor", "Qty, feet or hours", "Price each"),
            rows=[("20 amp breaker, matched to the panel", "1", "24.00"), ("12/2 MC cable, panel to sign, feet", "85", "2.40"), ("Weatherproof disconnect at the sign", "1", "66.00"), ("Astronomic timer, on at dusk", "1", "96.00"), ("City permit", "1", "110.00"), ("Labor, run, connect and test, hours", "3", "120.00")],
            notes=[("What we'll do", "New 20 amp circuit from the back room, above the drop ceiling, to the front wall. Timer next to the panel. Power is off about 20 minutes."), ("Not included", "The sign and hanging it. Painting. Fixing older wiring if the inspector flags it."), ("If something changes", "If the cable can't go above the ceiling, we stop, show you why and price the other way first.")],
            sign=["Customer signature and date", "Electrician signature and date"],
            foot="The price covers the lines above. License number and state notice, where required: ______________")),
    body=[
        ("table", dict(
            h="Service call, new circuit or panel?",
            lede="The form is the same. What you count, and what you need to warn them about, isn't.",
            cols=["Service call", "New circuit", "Panel upgrade"],
            rows=[
                ["Price it by", "A trip charge plus time, with a limit you'll call at", "Feet, boxes and hours", "The whole changeover, with the parts listed under it"],
                ["Count this", "Whatever was on the truck", "The run, both ends, every box in between", "Breakers, the meter side, grounding, the circuits you'll move over"],
                ["Permit", "Often none for a like-for-like repair. Ask the city", "Often yes", "Nearly always yes, and the utility may need a date"],
                ["Power off", "One circuit", "Minutes, at the tie-in", "Half a day or more. Say so in writing"],
                ["Leave out, in words", "The next fault you might find", "Patching and paint", "Old wiring past the panel"],
            ],
            note="In Texas, an electrical contractor's proposals carry the business name, address, phone and license number, by the state's own guide (read December 26, 2026). In the Word file, type them once at the top and save it.",
            src=[("TDLR compliance guide for electrical contractors", "https://www.tdlr.texas.gov/electricians/compliance-guide.htm")])),
        ("steps", dict(
            h="Count the job in one walk",
            steps=[
                ("Pace the path the cable takes", "Not the straight line. The bookstore's sign is 48 feet from the panel. Up the wall, across the ceiling and down the front, it's 71."),
                ("Add for corners and the last foot", "Twenty percent on 71 feet is a little over 85, so 85 feet goes on the line. At $2.40 a foot, forgetting the ups and downs would have cost $88.80."),
                ("Touch both ends", "Open the panel and photograph the breakers. Then look at where it lands: brick or stucco, ladder or lift. The two ends are where the hours go."),
            ])),
        ("answer", dict(
            h="How to write an electrical quote",
            ps=[
                "Say what will work when you're done, in one sentence the customer would use. List the materials with quantities, give the permit and the labor their own lines, and add it up. Then write what's not included, how long the power is off and the day the price runs out.",
                "## The sign circuit, added up",
                "The breaker is $24.00, the cable $204.00, the disconnect $66.00 and the timer $96.00. That's $390.00 in materials. The permit is $110.00 and three hours at $120.00 is $360.00. The total is $860.00.",
                "## The half hour everyone forgets",
                "Somebody has to be there when the inspector comes, and inspectors come when they come. Thirty minutes of waiting is $60.00 at this rate. Put it in your labor hours, or add a line called “Meet the inspector.” Don't find out about it afterward.",
            ],
            box=dict(h="Six ways an electrical price goes wrong", li=["Cable measured as the crow flies", "Copper priced from last month's receipt", "A breaker the panel doesn't take", "No spaces left, noticed on the day", "A permit nobody put on the page", "“Install outlets” with no number in front of it"]))),
        ("rows", dict(
            h="Answer the permit questions before they're asked",
            lede="Most customers have never had an inspector in the building. Two lines in the notes save you the phone call.",
            rows=[
                ("Who files it", "“We pull the permit.” If they want to skip it to save $110, this is the moment to say you don't work that way."),
                ("What the fee is", "Its own line reads as the city's charge. Folded into labor, it looks like you're expensive. Fees differ by town, so check before you type one in."),
                ("Who has to be home", "Give them the choice: they let the inspector in, or you meet him. Put whichever they pick on the estimate."),
                ("What if it doesn't pass", "Your work, you fix it. Something that was there before you is a new price. Write both halves down."),
            ])),
        ("story", dict(
            h="The bookstore hasn't said yes yet",
            lede="Brightpath is a shop we made up. The sign circuit is on its list, next to two bigger ones.",
            biz="electrical",
            steps=[
                ("$860, still out", "Second Street Books is waiting under Marta's $3,940 panel and Kevin's $11,800 generator. If three days go by with no answer, one follow-up goes out with the link.", "Estimates", "Waiting on customers"),
                ("Hannah's there at noon anyway", "She's hanging track lighting in the same store. Now somebody can ask about the sign in person, because the schedule and the estimates are in one place.", "Schedule"),
                ("The panel and the permit stay on file", "For Leah Turner it's 100 amps, 1994, and a permit filed in Frisco. We add those fields for you. The next estimate at that house starts with what's already on the wall.", "Customers", "open"),
            ])),
        ("calc", dict(h="Estimates for the whole shop, one price", lede="Keep breakers, cable and labor on a price list and pick from it on site. [[/software/electrical-estimating-software|Electrical estimating in the CRM]] shows a panel priced three ways.", people=3)),
    ],
    faqh="What electricians ask about estimates",
    faq=[
        ("Is there a free Excel template for electrical estimates?", "Yes, this one. The Excel file multiplies feet by price on twelve lines, adds the tax rate you set and totals it. If you run out of lines, insert a row in the middle and copy the formula down."),
        ("What are some good apps for electrical estimating?", "For bids off drawings, look at takeoff programs, which count devices and carry labor units. We don't make one. For quotes you write standing in a garage, look for an app with your own price list and a signature. Ours does that, and Joist is a cheaper one at $17 a month for its Pro plan (read December 26, 2026)."),
        ("How much does electrical cost for a 2000 sq ft house?", "There isn't one honest number. It turns on the town, the size of the service, how many circuits, and whether the walls are open. Price your last two houses again from the receipts and the time you really spent, divide each by its square feet, and you'll have a figure for your own area that beats any chart."),
        ("Should I show materials and labor separately?", "On a small job, yes, since $360 of labor beside $390 of parts looks fair. On a panel, one price with the parts named under it causes fewer debates about what a breaker costs at the hardware store. What you paid stays off the page either way."),
        ("How long should I hold the price?", "Two weeks is on the sample because copper moves. For a long run of heavy wire, go shorter, or write that the wire is priced on the day they approve."),
        ("Can I offer two choices on this form?", "Fill it in twice and call them A and B. Keep everything but the difference identical, so they can see what the extra buys. In the CRM one estimate can hold up to three options."),
        ("Does the template check my load or wire size?", "No. It does sums. Do your load calculation and check the code your city follows first, then price what you came up with."),
        ("What do I send when the job's done?", "The [[/templates/electrical-invoice-template|electrical invoice template]] has room for the permit result and the breaker list. In our CRM the approved estimate becomes the job, and the bill is made from that."),
    ],
    more=["/software/electrical-estimating-software", "/templates/electrical-invoice-template", "/software/crm-for-electrician", "/software/electrical-scheduling-software", "/features/quoting-software", "/web-design/electrician-web-design"],
    dig="More for electricians",
    close=dict(h="What did you quote from memory this week?", p="Tell us the job and what you forgot to count. We'll go over your usual breakers, cable and labor rate, set the CRM up for free, and call you with a demo."),
)
