P = dict(
    nav="Free HVAC service checklist",
    hub="Cooling, heating and every-visit checks on one page, with room for the readings.",
    title="HVAC Service Checklist: Free PDF, Word and Excel | Top Shelf",
    desc="A one-page HVAC service checklist for tune-ups: every visit, cooling, heating and before you leave. Tick it here, print a stack, or take the Word or Excel file free.",
    want="crm", acc="126 211 160", trade="hvac",
    hero=dict(
        kind="sheet", h1="The HVAC service checklist, spring and fall on one page",
        lede="Joan Ellery's spring tune-up is written in as the example. Tick the lines, type your own readings over hers, or clear it and print a stack for the vans.",
        price="Put this list on every job in your CRM: $99 a month, up to 10 people",
        sheet=dict(
            file="hvac-service-checklist", doc="HVAC service checklist", biz="Northpoint Air", no="0414",
            fields=[("Customer", "Joan Ellery"), ("Date", "April 14"), ("Address", "902 Juniper Bend, Allen"), ("Technician", "Andre Simms"), ("Equipment and year", "Carrier gas furnace and 3 ton AC, 2017"), ("Filter size", "16x25x4, changed today")],
            checks=[
                ("Every visit", ["Asked what they've noticed since last time", "Filter checked, changed or cleaned", "Thermostat reads right and switches modes", "Drain line cleared, float switch tested", "Wiring tight, no burnt or rubbed spots", "Return and supply air measured"]),
                ("Cooling visit", ["Condenser coil rinsed, space clear around it", "Capacitor tested against its label", "Contactor points checked for pitting", "Compressor and fan amps against nameplate", "Superheat or subcooling against the chart", "Indoor coil looked at, photo taken"]),
                ("Heating visit", ["Igniter tested, flame sensor cleaned", "Burners light evenly, flame steady and blue", "Heat exchanger inspected, photo taken", "Gas pressure against the rating plate", "Flue clear and connected the whole way", "Carbon monoxide tested, flue and room"]),
                ("Before you leave", ["Panels on, disconnect in, system running", "Model, serial and year written down", "Photo of anything worn", "Readings explained to the customer", "Next visit agreed"]),
            ],
            notes=[("Readings", "Return 75°, supply 57°, 18° apart. Capacitor 45/5 reads 43.8 and 4.9. Compressor 11.2 amps, plate says 14.1. Subcooling 10°, chart calls for 10°."), ("What we found", "Drain line was slow, now clear. Contactor points are pitted but still pulling in."), ("Do next", "Replace the contactor before the real heat. Price left with Joan. Furnace side due in the fall.")],
            sign=["Customer signature and date", "Technician signature and date"],
            foot="This is what we checked today and how it read. It isn't a warranty, and a part can fail between visits.")),
    body=[
        ("table", dict(
            h="A tick says you looked. A number says what you saw.",
            lede="Six readings are worth the extra minute. Next year's tech gets to compare instead of guess.",
            cols=["Where to take it", "What it tells you"],
            rows=[
                ["Return and supply air", "In the duct, close to the unit", "On a cooling call the gap usually lands in the high teens or low twenties. Small gap, think charge or compressor. Big gap, think airflow"],
                ["Capacitor", "Off the circuit, discharged, on a meter", "The label prints the rating and how far it may drift. If it's near the edge in April, it won't like August"],
                ["Compressor and fan amps", "Clamp on the wire, unit running", "Compare with the nameplate, then with last year. The climb matters more than the number"],
                ["Superheat or subcooling", "Gauges and a pipe clamp", "Subcooling for an expansion valve, superheat for a fixed orifice. Use the maker's chart, not a feel"],
                ["Gas pressure", "At the valve, burners lit", "Off the rating plate can mean sooty burners or a heat exchanger that runs too hot"],
                ["Carbon monoxide", "In the flue, then in the room", "If it shows up in the room, the furnace stays off until you know why"],
            ])),
        ("answer", dict(
            h="What does a typical HVAC service include?",
            ps=[
                "A filter, a cleaning, a set of electrical tests and a check that the system heats or cools the way its maker says it should. A spring visit spends its time on the outdoor unit, the drain and the refrigerant charge. A fall visit spends it on the burners, the flue and the heat exchanger.",
                "So don't tick all 23 boxes on one trip. Do the first block and the last block every time, and whichever season block you came for.",
                "## Selling it as a service plan",
                "A plan is a promise of two visits, and customers forget what they got. Leave a copy of the sheet each time. When renewal comes around, there are two dated pages with their unit's own numbers on them.",
            ],
            box=dict(h="What the homeowner can do between visits", li=["Change the filter, same size, arrow with the airflow", "Keep plants and boxes away from the condenser", "Leave the vents open in empty rooms", "Look at the drain pan now and then", "Write down when it started making that noise"]))),
        ("rows", dict(
            h="Keep a short version for the rush",
            lede="First hot week, first cold night: the phone fills up and nobody has time for a full tune-up. Cut the list. Don't throw it away.",
            rows=[
                ("No cool", "Thermostat, filter, breaker, capacitor, contactor, then gauges. Write “coil not rinsed, busy day” so the next visit starts there."),
                ("No heat", "Fault code off the board, igniter, flame sensor, pressure switch and flue. Test for carbon monoxide before you go, even at the end of a long night."),
                ("Tune-ups belong in the slow weeks", "Book them for early spring and early fall. A maintenance visit in July is taking the spot of a house with no air."),
                ("Moved a tune-up? Say so", "Plan customers are patient when you call them first. They cancel when you just don't show."),
            ])),
        ("story", dict(
            h="Joan's furnace quits, and Andre knows the unit",
            lede="It's months after that spring visit and she has no heat. This is our sample HVAC company on the same morning.",
            biz="hvac",
            steps=[
                ("Her equipment is on her record", "Carrier gas furnace, 2017. Filter 16x25x4. Last visit, the April tune-up. Tell us which equipment fields you want and we add them at setup.", "Customers", "open"),
                ("No-heat calls beside tune-ups", "Andre has Joan at 7:30 and Curtis Webb's cold air at 9:30. Tess has Sam Okafor's two systems. If the day falls apart, drag a tune-up somewhere else.", "Schedule"),
                ("The list rides along with the job", "Write your checklist once in the settings and a copy goes on each job. Joan's already reads “On the way.”", "Jobs", "Today:4 + Tomorrow"),
            ])),
        ("texts", dict(
            h="Fill October from a tag", who="Northpoint Air",
            lede="Tag people “fall tune-up” while you're standing in their garage in spring. When the slow weeks come, write to that tag and take the answers as they land.",
            msgs=[("wh", "First Monday in October"), ("us", "Hi Lisa, Northpoint Air here. Want the furnace looked at before it gets cold? Tell us a day that's good for you."), ("me", "Thursday morning?"), ("us", "Thursday at 9 with Andre. He'll bring your filter."), ("wh", "Thursday, 8:35 AM"), ("us", "Andre is on the way and will be there soon."), ("wh", "10:20 AM"), ("us", "Burners are clean and everything read normal. Your invoice is here: **View and pay**"), ("me", "Paid. See you in spring")],
            list=["One send reaches up to 1,000 people, or just the ones with that tag.", "You can sell a monthly, quarterly or yearly plan and have it billed on schedule. Your office still books each visit."])),
        ("calc", dict(h="Price it against a box of carbonless pads", lede="The checklist here stays free either way. This is for when you want the readings, the [[/software/hvac-dispatch-software|dispatch board]] and the bill in one place.", people=4, bg="slate")),
    ],
    faqh="Tune-up questions, from both sides of the door",
    faq=[
        ("What is the $5000 rule in HVAC?", "Multiply the repair price by the age of the unit. Over 5,000, start talking about replacing it. A $600 repair on a 10-year-old system comes to 6,000. It's a conversation starter, not a verdict: a well-kept unit with one bad part can still be worth fixing."),
        ("What is the 20 rule in HVAC?", "People mean one of two things. Techs mean the air coming out should be somewhere around 20 degrees cooler than the air going in. Homeowners are often told not to expect the house to sit more than about 20 degrees below the temperature outside. The first is a test. The second is a rule of thumb, and the system's size and the house decide the rest."),
        ("What are the most common HVAC maintenance mistakes?", "For homeowners: the wrong filter size, a filter so dense it chokes the airflow, and shrubs against the condenser. For techs: blasting the coil with a pressure washer, topping off refrigerant without looking for the leak, and ticking boxes with no readings beside them."),
        ("How often should an HVAC system be serviced?", "Twice a year suits most homes with separate heating and cooling, once before each season. A heat pump works all year, so don't let it skip one. Restaurants, shops with a lot of dust and houses with several dogs need filters looked at more often."),
        ("Can I use this checklist on a rooftop unit?", "Yes, one sheet per unit. Add belts, bearings, the economizer and the roof drain in the Word file, and write the unit's tag where the equipment goes so page two doesn't get filed with the wrong box."),
        ("Which file has space for a reading on every line?", "Word and Excel. Both put a “Reading or note” column beside each check. The PDF is the tidy one to print, with one notes box at the bottom."),
        ("Where does the bill go?", "On its own page. The [[/templates/hvac-invoice-template|HVAC invoice template]] has lines for parts, labor and tax, and it's free too."),
        ("Can the finished checklist stay with the customer?", "In the CRM it does. The checklist, photos and notes stay on the job, and the job stays with the customer. See [[/software/crm-for-hvac|how the HVAC side is set up]]."),
    ],
    more=["/templates/hvac-invoice-template", "/software/crm-for-hvac", "/software/hvac-dispatch-software", "/software/hvac-estimating-software", "/templates/work-order-template", "/guides/how-to-get-hvac-leads"],
    dig="After the tune-up",
    close=dict(h="Send us the list your techs use now", p="Scribbles and all. We'll load it into your CRM so a copy lands on each job, add your equipment fields, then call you with a demo. There's no charge for setup."),
)
