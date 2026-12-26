P = dict(
 trade="hvac", acc="255 138 91", want="crm,phone", phone=True, nav="HVAC answering service",
 hub="Three sample calls: no heat at 10 PM, a tune-up and a replacement quote.",
 title="HVAC Answering Service: AI That Takes the No-Heat Call | Top Shelf",
 desc="An AI receptionist answers the HVAC calls you can't, takes the details and alerts your team. $198 a month with the CRM. Read three sample calls start to finish.",
 hero=dict(kind="call", biz="Northpoint Air",
  h1="An HVAC answering service that picks up at 9:47 PM.",
  lede="When your team can't get to the phone, an AI receptionist does. It tells the caller it's an AI, finds out what's wrong, and alerts the people you pick.",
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
    "## When you want a person on the no-heat calls",
    "Put your own on-call tech first and let the AI catch what he can't. The homeowner gets somebody who knows furnaces. If nobody on your crew can take a night call, a live answering service can, and [[/business-phone/answering-service-cost|they usually bill by the minute]]."],
   box=dict(h="What the AI does on a call", li=["Owns up to being an AI right away", "Covers nights, lunch, or the third line ringing in July", "Asks who's calling, what the system is doing and when to call", "Alerts the people you pick", "Files the message under that home's address", "Leaves the office a call to make at 7 AM"]))),
  ("story", dict(biz="hvac", h="In the morning, the message is waiting where you book the job.", lede="Denise called at 9:47 PM. Follow what happens to her message.", steps=[
    ("Denise is at the top of the Inbox", "Marisol, the owner, saw the alert and called her back that night. The call and every text are in one thread, so Dana knows that in the morning.", "Inbox"),
    ("Dana drops her on the schedule", "Every visit shows who has it. Andre is free at 2:15, so she gets the slot.", "Schedule"),
    ("Andre reads up before he drives", "The address and past visits are on the record. What the caller said is in the thread.", "Customers", "open"),
    ("Kevin's quote gets a follow-up", "His replacement AC went out with three options. If he hasn't answered in three days, a follow-up goes out.", "Estimates")])),
  ("rows", dict(h="What to tell it about your shop.", bg="slate", lede="You write a few lines of background. These are the ones HVAC callers ask about.", rows=[
    ("Brands and fuels", "Which makes you service, and whether you touch boilers, mini-splits or propane."), ("How far you drive", "The towns you cover, so a caller two counties over hears it on the phone and not from your tech."),
    ("Filters and thermostats", "Whether you'll drop off a filter or put in a thermostat the homeowner bought."), ("Your slow answer", "How soon somebody usually calls back in a heat wave. People wait better when they know.")])),
  ("calc", dict(k="calls", calls=80, mins=3, people=6, h="What your calls would cost.", lede="Slide it to a normal month, then to the first hot week of June.")),
  ("rows", dict(h="Set it for July, then set it back.", bg="brown", rows=[
    ("Only when you miss it", "Your phones ring first. If nobody picks up, the AI does."), ("After hours", "Set your weekly hours and holidays. After closing, calls take the path you choose."),
    ("Straight to a person", "Give a tech an extension. A caller who presses it rings that phone."), ("No AI at all", "Send calls to voicemail, with a written copy. The line then includes 2,000 talk minutes for the same $99.")])),
 ],
 faq=[
  ("What if someone calls at night with no heat?", "The AI takes the message, and the people you've put on alerts get it by app, email and text. They need office logins, since a technician login doesn't show new callers. If you'd rather have those calls ring somebody, put a short menu in front, like \"press 1 if you have no heat.\" That key can ring your on-call person's phone."),
  ("How much does an HVAC answering service cost with Top Shelf?", "Six techs and office staff at Northpoint would pay $198: half for the CRM, half for the line. Figure three minutes for a no-heat call and the 250 AI minutes in the price cover about 80 of them. A minute past that is a dime."),
  ("Will callers know it's an AI?", "Yes. Denise heard \"AI assistant\" before she said a word about her heat pump. Nobody should find that out halfway through."),
  ("Can it tell a no-heat call from a tune-up?", "It writes down what the caller needs, and the alert carries a short summary, so you can see which one can't wait until morning."),
  ("Does it give prices or book the visit?", "Those stay with you. It takes the message and tells the caller someone will call back. You book it from the [[/software/hvac-dispatch-software|schedule]] once you've talked."),
  ("Can we keep our phone number?", "Yes, the one on your trucks and your yard signs can move over to us. Opening a second branch? Start that one on a fresh number."),
  ("What if we get slammed during a heat wave?", "It can talk to one homeowner while your office talks to another. A bad week in July might run 100 minutes over, and that adds $10 to the bill."),
  ("Can I buy the answering without the CRM?", "They come as a pair. Denise's message has to land next to her Trane and her address, and that record lives in the [[/software/crm-for-hvac|HVAC CRM]].")],
 more=["/software/crm-for-hvac", "/software/hvac-dispatch-software", "/business-phone/after-hours-answering-service", "/business-phone/answering-service-cost", "/business-phone/missed-call-text-back", "/web-design/hvac-web-design"],
 close=dict(h="Put it on your number before the next cold snap.", p="Tell us who has the on-call week and what counts as can't wait. We'll build the line around that and send you a demo."))
