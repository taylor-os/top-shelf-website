P = dict(
 trade="plumbing", acc="94 186 176", want="crm", nav="AI for plumbers",
 hub="Five uses worth your time, the free way to do each one, prompts to copy, and the jobs to keep a person on.",
 title="AI for Plumbers: Five Uses Worth Your Time | Top Shelf",
 desc="Where AI helps a plumbing shop, with the free way to do each job and prompts you can copy. Also the parts to keep a person on, like prices, gas and permits.",
 hero=dict(kind="app", biz="plumbing", tab="Inbox",
  h1="AI for plumbers: good with words, no good with pipes.",
  lede="It can write down a call while you're under a house, turn your rough notes into something a customer understands, and draft a checklist for a new hire. Five uses are below, with a free way to do each.",
  price="**$99 a month** for our CRM, and $99 more for the phone line that the AI call answering runs on. The prompts cost nothing."),
 body=[
  ("table", dict(h="Five uses, two ways to do each.", lede="The middle column is yours to do by hand, every time. The right one is what we set up for you, and it still happens on the day you're in a crawlspace.", us=1, bg="slate",
   cols=["The free way", "Ours, Top Shelf"],
   rows=[["1. Catch the call you can't take", "Record a better voicemail that asks for the address and the problem. No AI needed. [[/templates/business-voicemail-greeting|Scripts here]]", "**AI receptionist.** Takes the name, the problem and the number. Needs the phone line"],
         ["2. Explain work in plain English", "Paste your notes into the free version of ChatGPT and ask for four sentences a homeowner would follow", "**Text drafts.** AI writes a reply, you read it and send. Needs the phone line"],
         ["3. Rough out an estimate", "Say your notes out loud to your phone, then ask a chatbot to sort them into line items. You add every price", "**Estimates from photos.** An extra setup we turn on. It drafts, you fix and approve"],
         ["4. Train a new hire", "Describe how you do a water heater swap and ask for a checklist", "Paste it in as a checklist, and it's copied to each job. That part isn't AI, it's the $99 CRM"],
         ["5. Answer people on your website", "A form and a big phone number", "**Website chat.** Takes details and a day they'd like. Needs the phone line and a site we build"]],
   note="Top Shelf is our own product. Free plans have limits, and they change.")),
  ("scripts", dict(h="Copy these and change the details.", lede="Fill in your shop once. Then paste one into ChatGPT or whichever assistant you use.", bg="blue", scripts=dict(
    fill=[("name", "Your shop", "Copperline Plumbing"), ("town", "Your town", "Plano"), ("job", "The job", "replacing a 50 gallon gas water heater")],
    groups=[
     ("For customers", [
       ("Explain an estimate", "You write for {name}, a plumbing company in {town}. Turn my notes into four short sentences a homeowner can follow. The job is {job}. Say what we found, what we'll do and what happens if they wait. Don't add any price, warranty or time that isn't in my notes. My notes:"),
       ("Bad news, said kindly", "Write a short text from {name}. The customer's part is delayed and we have to move the visit. Apologize once, don't make excuses, and ask which day works. No exclamation points."),
       ("Answer an unhappy review", "Here is a review of {name}. Write a calm reply under 60 words. Don't argue, don't share anything about the job, and invite them to call the office. Review:")]),
     ("For your crew", [
       ("A job checklist", "I run {name}. Make a checklist for {job}, in the order a plumber does it, from parking the truck to cleaning up. Ask me five questions about how my shop does it before you write it. Mark anything that depends on local code so I can check it."),
       ("Ride-along questions", "Write ten questions I can ask an apprentice while we're {job}. Start easy. Give me the answer you'd expect for each one so I can correct it if it's wrong."),
       ("A help wanted ad", "Write a job ad for a service plumber at {name} in {town}. Plain words, no hype. Leave blanks for pay, hours and license, and don't invent benefits.")]),
     ("For slow weeks", [
       ("Wake up old customers", "Write three versions of a two-sentence text from {name} to people whose water heater is over ten years old. Friendly, no scare tactics, and end with a question they can answer in one word."),
       ("A post with a job photo", "Write a short post for {name} in {town} about {job} we finished this week. Two sentences on what was wrong, one on what we did. Don't name the customer or the street.")])]))),
  ("answer", dict(h="What should a plumber never hand to AI?", ps=[
    "Anything where being wrong floods a house or costs you a license. A chatbot writes a wrong answer in the same confident voice as a right one, and it has never held a wrench.",
    "**Code and permits.** Your city's inspector is the answer. Use AI to find the question, then look it up or call.",
    "**Gas.** No chatbot, no exceptions.",
    "**What's wrong in the wall.** It can list what might cause a sound. It can't feel the pipe. Check model numbers and error codes against the manufacturer's sheet.",
    "**The price.** It doesn't know your labor, your supply house or that crawlspace. Let it lay out the lines and type the numbers yourself.",
    "## Keep customers out of the free tools",
    "Leave off names, street addresses, gate codes and card numbers. “Homeowner, 1990s house, leak under the sink” gets you the same help."],
   box=dict(h="Keep a person on", li=["The final price", "Anything about gas", "Code, permits and inspections", "An angry customer", "Telling someone when you'll arrive", "The last read before it's sent"]))),
  ("story", dict(biz="plumbing", h="One shop, and which parts are AI.", lede="Copperline is made up. We've marked who did what, because software companies like to call everything AI.", steps=[
    ("AI wrote this message", "Teresa called at 10:52 PM about water under her sink. The AI took it down: valve shut, slowed to a drip, wants a call before 8. Maria, a person, wrote back at 7:32.", "Inbox"),
    ("A plumber set this price", "Brenda's 50 gallon heater is $2,180. The follow-up that went out Monday runs on a timer. It's useful, and it isn't AI.", "Estimates"),
    ("A person decides who goes", "Ruben has the gas line and Terrell has the drains, because that's who's good at each. Nothing here picks your plumber for you.", "Schedule"),
    ("AI can help you answer this", "Alan left five stars. Have a chatbot draft a thank-you, trim it, then post it on Google yourself.", "Reviews")])),
  ("steps", dict(h="What we'd do first in a small shop.", bg="brown", steps=[
    ("This week, for free", "Use one prompt above on a real estimate. If the customer asks fewer questions, keep doing it."),
    ("This month, count the calls", "Look at your missed calls after five and on weekends. Mark the strangers and put your usual ticket beside each one. That's the number the phone line has to beat."),
    ("Then pay for the one that hurts", "Missing calls? That's a [[/answering/answering-service-for-plumbers|phone line whose AI takes the message]]. Losing track of customers? Start with a [[/software/plumbing-crm|plumbing CRM]] and leave the AI off.")])),
  ("calc", dict(h="If you want ours, here's the bill.", lede="The phone line is checked because three of the five uses need it. Uncheck it for the CRM alone.", people=4, on=["phone"], bg="night")),
 ],
 faqh="What plumbers ask about AI",
 faq=[
  ("How can a plumber use AI?", "Mostly for words: catching calls, explaining estimates, drafting texts, writing checklists and answering website visitors. Start with the one you put off every night. It won't find a leak, and it won't solder."),
  ("Will plumbers get replaced by AI?", "Not the part with the wrench. Every house is different, half of it is behind drywall and somebody licensed has to answer for the work. The office side will change more, since that's typing and phone calls."),
  ("Can ChatGPT help with plumbing?", "It can help you study, write and remember. Treat what it says about a repair like advice from a stranger at the supply house: maybe right, so check it. Your customers are asking it too, which is a good reason to explain your estimate clearly."),
  ("What is the best app for plumbers?", "We'd put ours up first, naturally. Top Shelf keeps estimates, the schedule, customers and invoices together for $99 a month, up to 10 people, and it opens in the phone's browser. Housecall Pro, Jobber and ServiceTitan are the other names you'll hear. See what a shop needs on [[/software/plumber-software|plumber software]]."),
  ("Does the AI receptionist book the job?", "Ours doesn't. It takes a message, says someone will call back and alerts the people you choose. Some companies sell ones that schedule. Ask those what happens when the AI puts a repipe in a one-hour gap."),
  ("Do I have to tell customers it's an AI?", "Tell them. Ours says so in its first sentence. People mind a machine less than they mind finding out later."),
  ("Is AI worth paying for in a one-truck shop?", "In a one-truck shop you're the plumber and the receptionist, so every call comes in while your hands are wet. One leak call you'd have lost can cover the month. If you miss only a couple a week, start with the CRM and the free prompts, and add the phone line when it gets busy.")],
 more=["/answering/answering-service-for-plumbers", "/software/plumbing-crm", "/features/ai-chatbot-for-small-business", "/guides/ai-for-electricians", "/features/ai-crm-for-small-business", "/templates/business-voicemail-greeting"],
 close=dict(h="Which part of the day would you hand off?", p="Tell us that and how many plumbers you run. We'll call, then send a demo of a plumbing shop so you can see who, or what, does it instead of you."))
