P = dict(
 trade="hvac", acc="255 138 91", want="crm,phone", phone=True, nav="HVAC answering service",
 hub="Three sample calls: no heat at 10 PM, a tune-up and a replacement quote.",
 title="HVAC Answering Service: AI That Takes the No-Heat Call | Top Shelf",
 desc="An AI receptionist answers the HVAC calls you can't, takes the details and alerts your team. $198 a month with the CRM. Read three sample calls start to finish.",
 hero=dict(kind="call", biz="Northpoint Air",
  h1="An HVAC answering service that picks up at 9:47 PM.",
  lede="When your team can't get to the phone, an AI receptionist does. It tells the caller it's an AI, finds out what's wrong, and alerts whoever you've put on call.",
  price="**$198 a month**: the $99 CRM plus a $99 phone line for the whole team.",
  takes=[
   dict(tab="No heat, 9:47 PM", when="9:47 PM", title="No heat upstairs, two kids at home", lines=[
     ("ai", "You're talking with Northpoint Air's AI assistant. Tell me what's going on and I'll get it to the team."), ("cl", "My heat pump's blowing cold air upstairs and it's thirty out. Been that way since six, and I've got two kids here."),
     ("ai", "I'm sorry, that's a cold night. Can I get your first and last name?"), ("cl", "Denise Rowland. It's a Trane, maybe nine years old, if that helps."),
     ("ai", "It does, I'll pass that on. Is this the best number to call you back?"), ("cl", "Yes."), ("ai", "And when is a good time?"), ("cl", "Tonight, or first thing in the morning."), ("ai", "Thank you, Denise. Someone will call you back.")],
    msg=[("Caller", "Denise Rowland, (469) 555-0163"), ("Needs", "Heat pump blowing cold air upstairs since 6 PM"), ("Said", "Trane, about 9 years old. Two kids at home"), ("Call back", "Tonight or first thing")],
    next="The person you've put on alerts gets a text at 9:49 PM, and a call-back task is waiting for the office."),
   dict(tab="Tune-up", when="12:20 PM", title="Fall tune-up, two systems", lines=[
     ("ai", "You're talking with Northpoint Air's AI assistant. Tell me what's going on and I'll get it to the team."), ("cl", "It's time for my yearly tune-up. I've got two units, and the upstairs one's gotten loud."), ("ai", "Got it, two systems, and the upstairs one is loud. What's your name?"), ("cl", "Sam Okafor. You were out here in the spring."),
     ("ai", "Thanks, Sam. Is this the best number for you?"), ("cl", "Yep."), ("ai", "What's a good time to call back?"), ("cl", "Mornings. Tuesday or Thursday's best for the visit too."), ("ai", "I'll pass that along. Someone will call you back.")],
    msg=[("Caller", "Sam Okafor, already a customer"), ("Needs", "Fall tune-up on two systems"), ("Said", "Upstairs unit has gotten loud"), ("Call back", "Mornings. Tuesday or Thursday for the visit")],
    next="It's on Sam's record, under last spring's visit. Dana picks a slot and calls him."),
   dict(tab="Replacement quote", when="5:15 PM", title="Wants a price on a new system", lines=[
     ("ai", "You're talking with Northpoint Air's AI assistant. Tell me what's going on and I'll get it to the team."), ("cl", "How much for a new AC?"), ("ai", "Someone will go over that with you on the call back. Can you tell me a little more?"), ("cl", "About 2,100 square feet. The unit's from 2008 and it's barely running."),
     ("ai", "Thanks. What's your first and last name?"), ("cl", "Kevin Park."), ("ai", "And a good time to reach you, at this number?"), ("cl", "This number, after five."), ("ai", "Thank you, Kevin. Someone will call you back.")],
    msg=[("Caller", "Kevin Park, new"), ("Needs", "Price on a replacement AC"), ("Said", "2,100 sq ft, unit from 2008, barely running"), ("Call back", "After 5 PM")],
    next="Kevin is now a customer record with a request on it, so tomorrow's rush doesn't bury him.")]),
 body=[
  ("answer", dict(h="What should an answering service get from an HVAC caller?", ps=[
    "Enough for you to decide who goes and how soon. Name, a number that works, what the system is doing, and when they can talk. Most people with no heat will tell you the rest without being asked, like how long it's been and who's in the house.",
    "The AI asks one short question at a time and writes down what they say. You give it the basics about your company, like the area you cover, the hours you keep and what you work on, so it can answer those too.",
    "## When a live person is the better pick",
    "The AI takes messages. It won't quote a repair, talk someone through a breaker or put the visit on the calendar. If your callers need a person every time, a live answering service will suit you better, and [[/business-phone/answering-service-cost|they usually bill by the minute]]."],
   box=dict(h="What the AI does on a call", li=["Says it's an AI in the first sentence", "Answers around the clock, or only when you miss a call", "Gets the name, the problem, the number and a good time", "Alerts the people you choose, by app, email and text", "Saves the summary on the customer's record", "Makes a call-back task so nobody forgets"]))),
  ("story", dict(biz="hvac", h="In the morning, the message is waiting where you book the job.", lede="Denise called at 9:47 PM. Follow what happens to her message.", steps=[
    ("Denise is at the top of the Inbox", "Marisol, the owner, saw the alert and called her back that night. The call and every text are in one thread, so Dana knows that in the morning.", "Inbox"),
    ("Dana drops her on the schedule", "Every visit shows who has it. Andre is free at 2:15, so she gets the slot.", "Schedule"),
    ("Andre reads up before he drives", "The address and past visits are on the record. What the caller said is in the thread.", "Customers", "open"),
    ("Kevin's quote gets a follow-up", "His replacement AC went out with three options. If he hasn't answered in three days, a follow-up goes out.", "Estimates")])),
  ("calc", dict(k="calls", calls=80, mins=3, people=6, h="What your calls would cost.", lede="Slide it to a normal month, then to the first hot week of June.")),
  ("rows", dict(h="Set it for July, then set it back.", bg="brown", rows=[
    ("Only when you miss it", "Your phones ring first. If nobody picks up, the AI does."), ("After hours", "Set your weekly hours and holidays. After closing, calls take the path you choose."),
    ("Straight to a person", "Give a tech an extension. A caller who presses it rings that phone."), ("No AI at all", "Send calls to voicemail, with a written copy. The line then includes 2,000 talk minutes for the same $99.")])),
 ],
 faq=[
  ("What if someone calls at night with no heat?", "The AI takes the message, and the people you've put on alerts get it by app, email and text. If you'd rather have those calls ring somebody, put a short menu in front, like \"press 1 if you have no heat.\" That key can ring your on-call person's phone."),
  ("How much does an HVAC answering service cost with Top Shelf?", "$198 a month for up to 10 people: $99 for the CRM and $99 for the phone line. The line includes 250 AI minutes, which is about 80 calls at three minutes each. After that it's 10¢ a minute."),
  ("Will callers know it's an AI?", "Yes. It says so in the first sentence."),
  ("Can it tell a no-heat call from a tune-up?", "It writes down what the caller needs, and the alert carries a short summary, so you can see which one can't wait until morning."),
  ("Does it give prices or book the visit?", "No. It takes the message and tells the caller someone will call back. You book it from the [[/software/hvac-dispatch-software|schedule]] once you've talked."),
  ("Can we keep our phone number?", "Yes. We move your number over, or you can start with a new one."),
  ("What if we get slammed during a heat wave?", "The AI answers the calls your team can't get to. Past 250 AI minutes you pay 10¢ a minute, so 100 extra minutes is $10."),
  ("Can I buy the answering without the CRM?", "No, the phone line is part of the [[/software/crm-for-hvac|CRM]]. That's how the message ends up on the customer's record.")],
 more=["/software/crm-for-hvac", "/software/hvac-dispatch-software", "/business-phone/after-hours-answering-service", "/business-phone/answering-service-cost", "/business-phone/missed-call-text-back", "/web-design/hvac-web-design"],
 close=dict(h="Put it on your number before the next cold snap.", p="Tell us your hours and who's on call. We set up the line, load your customer list and send you a demo. No contract."))
