P = dict(
    nav="Free work order template",
    hub="Fill it in here, print it, or take the blank PDF, Word or Excel file.",
    title="Free Work Order Template: PDF, Word and Excel | Top Shelf",
    desc="A work order you can fill in on this page and print, or download blank as a PDF, Word or Excel file. No form, no email. Adds up parts and labor for you.",
    want="crm", acc="143 208 127",
    hero=dict(
        kind="sheet", h1="Work order template. Fill it in right here.",
        lede="Type over the sample below and print it, or take the blank file. It's free, and we don't ask for your email.",
        price="When paper stops keeping up: $99 a month for up to 10 people",
        sheet=dict(
            file="work-order-template", doc="Work order", biz="Tri-County Facility Services", no="1042",
            fields=[("Customer", "Hillcrest Cafe"), ("Date of visit", "Tuesday, January 13"), ("Address", "88 Mill Street, Plano"), ("Arrive between", "12:00 and 1:00 PM"), ("Contact on site", "Manager, (469) 555-0102"), ("Who's going", "Ike Danvers")],
            cols=("Work and parts", "Qty", "Price"),
            rows=[("Service call, walk-in cooler door", "1", "95.00"), ("Door gasket, 36 x 78", "1", "142.00"), ("Labor, hours", "1.5", "85.00")],
            notes=[("What the customer told us", "Walk-in door isn't sealing. Cooler was reading 44 degrees at 6 AM. Kitchen opens at 7."), ("What was done", "Replaced the gasket and reset the top hinge. Door seals on all four sides. Cooler back to 38 degrees before leaving."), ("Still to do", "Bottom hinge is worn. Quote sent for a new pair.")],
            sign=["Customer signature and date", "Technician signature and date"],
            foot="I approve the work described above and agree to pay the total shown.")),
    body=[
        ("story", dict(
            h="The same job when it isn't on paper",
            lede="This sample company runs the cooler door job, and six others, off one screen. Pick a step.",
            biz="maintenance",
            steps=[
                ("The call turns into a work order", "The address, the contact and what they said are typed once. After that, nobody rewrites them on a clipboard.", "Work orders"),
                ("The tech sees it on a phone", "Each person gets their own list for the day, in order, with the address and the notes.", "Schedule"),
                ("Photos go on the job", "The torn gasket before, the new one after. They stay with that customer for next time.", "Customers", "open"),
                ("The bill goes out from the job", "The parts and labor you already entered become the invoice. The customer can pay it by card.", "Invoices"),
            ])),
        ("rows", dict(
            h="What goes in each box, and why it's there",
            lede="A work order has two readers: the person doing the job, and whoever has to bill it a week later.",
            rows=[
                ("What the customer told you", "Write their words. “Door isn't sealing” is worth more to a tech than “door issue,” and it settles the argument later about what you were called for."),
                ("Who to ask for on site", "The person who called often isn't the person standing there. Put a name and a cell number for whoever opens the door."),
                ("What was done", "Say the part, the place and the reading after. “Replaced gasket, cooler at 38” holds up. “Fixed cooler” doesn't."),
                ("Still to do", "A lot of forms leave this line off, and it's where your next job is sitting."),
                ("Parts and labor on their own lines", "Customers question one lump number. They rarely question a $142 gasket and an hour and a half of labor."),
                ("The signature", "Get it before you load the truck. A signed total means nobody has to remember what was agreed to in the parking lot."),
            ])),
        ("answer", dict(
            h="What is a work order?",
            ps=[
                "A work order is a one-page instruction to do a job. It says who the customer is, where the work is, what needs doing, who's going, what it will cost and who signed off on it.",
                "It starts in the office when someone calls. It goes out with the tech. It comes back with parts, time and a signature on it, and then it becomes the invoice.",
                "## Work order, estimate or invoice?",
                "An **estimate** is the price before anyone says yes. A **work order** is the go-ahead and the record of the visit. An **invoice** asks for the money. Plenty of small shops use one sheet for the last two, which is why this one has prices and a total on it. If you need the first kind, we have a [[/templates/roofing-estimate-template|roofing estimate template]] with the same adding built in.",
            ],
            box=dict(h="On this template", li=["Customer, address and site contact", "Date and arrival window", "Parts and labor that total themselves", "What they said, what you did, what's left", "Lines for two signatures", "An approval sentence you can reword"]))),
        ("steps", dict(
            h="How to use the free one",
            bg="slate",
            steps=[
                ("Put your name on it", "Type your business name at the top left. Change the tax rate if yours isn't 8.25%, or set it to 0 for work you don't tax."),
                ("Fill it in or print it empty", "Click “Start with a blank one” for a clean sheet with seven lines, then print a stack for the truck."),
                ("Keep the file", "The Excel file does the adding for you. The Word file is there if you want to change the wording or add your logo."),
            ])),
        ("calc", dict(
            h="If you'd rather stop retyping them",
            lede="The [[/features/work-order-software|work order software]] is part of our CRM, with the schedule, estimates and invoices. It's one price for the whole crew.",
            people=4)),
    ],
    faqh="Work order questions",
    faq=[
        ("Is this work order template really free?", "Yes. Print it, change it, use it for your business. There's no sign-up and no watermark."),
        ("Can I get it in Excel or Word?", "Both, plus a PDF. The links are above the form. The Excel version multiplies the quantity by the price on each line and adds the total."),
        ("Does it work for landscaping, HVAC or maintenance?", "Yes. The boxes are plain on purpose. Change “Door gasket” to mulch or a capacitor and the rest still fits. For an install that runs several days, use one sheet a day so each day's hours get signed."),
        ("Do I need a work order number?", "It helps the first time two jobs at the same address get mixed up. Start at 1001 and add one each time. If you print a stack, write the numbers on before they go in the truck."),
        ("Should the customer sign before or after the work?", "Before, if the price is set. For time and materials, have them sign the description first and the total when you finish. Ask a lawyer how your approval line should read, since that depends on your state and your trade."),
        ("How do I write a simple work order?", "Five lines will do it: who the customer is, where the job is, what they told you is wrong, what you're going to do, and what it costs. Then a signature. Everything else on the form is there to save a phone call later."),
        ("Who sees what I type here?", "Only you. The form adds itself up inside your browser. It isn't sent to us and it isn't saved, so print it or download it before you close the page."),
        ("When is paper not enough?", "Usually when someone has to drive back to the office to find out what happened on a job, or when an invoice waits because the sheet is still in the truck. That's when it's worth a look at [[/features/dispatch-software|dispatching]] and [[/software/contractor-invoice-software|invoicing]] in one place."),
    ],
    more=["/features/work-order-software", "/templates/roofing-estimate-template", "/features/job-management-software", "/software/contractor-invoice-software", "/features/dispatch-software", "/software/home-service-crm"],
    dig="Where the work order goes next",
    close=dict(h="Done rewriting the same address three times?", p="Tell us how a job moves through your shop now. We'll set it up that way in the CRM, load your customers, and call you with a demo. Setup is free."),
)
