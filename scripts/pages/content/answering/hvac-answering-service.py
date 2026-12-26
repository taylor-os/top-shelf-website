P = dict(
 trade="hvac", acc="255 138 91", want="crm,phone", phone=True, nav="HVAC answering service",
 hub="Three sample calls: no heat at 10 PM, a tune-up and a replacement quote.",
 title="HVAC Answering Service: AI That Takes the No-Heat Call | Top Shelf",
 desc="An AI receptionist answers your HVAC calls, asks about the system and texts your team the message. $198 a month with the CRM. Read three sample calls.",
 hero=dict(kind="call", biz="Northpoint Air",
  h1="An HVAC answering service that asks the right questions.",
  lede="When your team can't pick up, an AI receptionist does. It says it's an AI, finds out what the system is doing, and sends the message to whoever's on call.",
  price="**$198 a month**: the $99 CRM plus a $99 phone line for the whole team.",
  takes=[
   dict(tab="No heat, 9:47 PM", when="9:47 PM", title="No heat upstairs, two kids at home", lines=[
     ("ai", "Thanks for calling Northpoint Air. I'm the AI receptionist. What's going on with your system?"), ("cl", "It's blowing cold air upstairs and it's 30 degrees out."),
     ("ai", "I'm sorry, that's a cold night. How long has it been doing that?"), ("cl", "Since about six."), ("ai", "Do you know the brand and roughly how old it is?"), ("cl", "It's a Trane heat pump. Nine years, maybe."),
     ("ai", "Got it. What's your name and the best number for the technician?"), ("cl", "Denise Rowland. This number's fine."), ("ai", "Thank you, Denise. I'm sending this to the team now, and you'll get a text from us.")],
    msg=[("Caller", "Denise Rowland, (469) 555-0163"), ("Problem", "Heat pump blowing cold air upstairs since 6 PM"), ("System", "Trane heat pump, about 9 years old"), ("At home", "Two kids"), ("Wants", "First opening")],
    next="Texted to the on-call tech at 9:49 PM. Denise got a text saying you have her message."),
   dict(tab="Tune-up", when="12:20 PM", title="Fall tune-up, two systems", lines=[
     ("ai", "Thanks for calling Northpoint Air. I'm the AI receptionist. How can I help?"), ("cl", "I need my yearly tune-up."), ("ai", "Happy to take that down. How many systems do you have?"), ("cl", "Two. One up, one down."),
     ("ai", "Is either one acting up, or is this just the yearly visit?"), ("cl", "Upstairs is louder than it used to be."), ("ai", "I'll add that. Which days are easiest for you?"), ("cl", "Mornings, Tuesday or Thursday."), ("ai", "Great. The office will text you a time.")],
    msg=[("Caller", "Sam Okafor, already a customer"), ("Wants", "Fall tune-up on two systems"), ("Note", "Upstairs unit louder than before"), ("Best times", "Tuesday or Thursday, mornings")],
    next="It's on Sam's record, next to last spring's visit. Dana picks a slot and texts him."),
   dict(tab="Replacement quote", when="5:15 PM", title="Wants a price on a new system", lines=[
     ("ai", "Thanks for calling Northpoint Air. I'm the AI receptionist. What can I do for you?"), ("cl", "How much for a new AC?"), ("ai", "It depends on the house, so our team gives those prices. Can I get a few details to speed it up?"), ("cl", "Sure."),
     ("ai", "About how many square feet, and how old is the unit now?"), ("cl", "2,100 and it's from 2008."), ("ai", "Is it still running?"), ("cl", "Barely."), ("ai", "Thanks. Who should we call, and when?"), ("cl", "Kevin Park, after five.")],
    msg=[("Caller", "Kevin Park, new"), ("Wants", "Quote on a replacement AC"), ("House", "2,100 sq ft, unit from 2008"), ("Status", "Still running, barely"), ("Call back", "After 5 PM")],
    next="It's in the CRM as a new lead, so it gets a follow-up even if tomorrow is busy.")]),
 body=[
  ("answer", dict(h="What should an answering service ask an HVAC caller?", ps=[
    "Enough for you to decide who goes and what to load on the truck. That means the symptom, how long it's been happening, the kind of system and its age, and whether anyone in the house can't wait, like a baby or someone elderly.",
    "You write the questions with us during setup, and you can change them whenever you like. In July you might ask if the outdoor unit is running. In January you might ask what the thermostat reads.",
    "## When a live person is the better pick",
    "The AI takes messages. It doesn't quote a repair, walk someone through a breaker, or book the visit on the call. If your callers need a person every time, a live answering service will suit you better, and you'll pay for each minute they talk."],
   box=dict(h="What the AI does on a call", li=["Tells the caller it's an AI", "Answers day, night and weekends, or only when you miss a call", "Asks your questions, in your order", "Texts or emails the summary to the right person", "Saves the call to the customer's record", "Sends the caller a text so they know you got it"]))),
  ("story", dict(biz="hvac", h="Then it's already in your CRM.", lede="An answering service usually emails you a note. Here the call turns into work without retyping it.", steps=[
    ("The message is in the Inbox", "Every call, text and voicemail for that customer is in one thread. Anyone in the office can pick it up.", "Inbox"),
    ("Drop it on the schedule", "See who's close and who has room, and put the visit there.", "Schedule"),
    ("The tech has the whole story", "The system, the last visit and what the caller said are on the record before the truck leaves.", "Customers"),
    ("Quotes don't go cold", "A replacement lead becomes an estimate, and the follow-up sends itself.", "Estimates")])),
  ("calc", dict(k="calls", calls=80, mins=3, people=6, h="What your calls would cost.", lede="Slide it to a normal month, then to the first week of July.")),
  ("rows", dict(h="Set your hours the way your season runs.", bg="brown", rows=[
    ("Only when you miss it", "Your phones ring first. If nobody picks up, the AI does."), ("Every call, after hours", "Set weekly hours and holidays for the number. After closing, the AI answers."),
    ("Never, if you'd rather", "Leave the AI off and send calls to voicemail. The line then includes 2,000 talk minutes for the same $99."), ("Different after-hours steps", "Name a window like Evenings and give it its own greeting and its own person to text.")])),
 ],
 faq=[
  ("How much does an HVAC answering service cost with Top Shelf?", "$198 a month for up to 10 people: $99 for the CRM and $99 for the phone line. The line includes 250 AI minutes, which is about 80 calls at three minutes each. After that it's 10¢ a minute."),
  ("Will callers know it's an AI?", "Yes. It says so in the first sentence."),
  ("Can it tell a no-heat call from a tune-up?", "It asks what's going on and writes down the answer, so you can see at a glance which one needs a truck tonight. You decide who gets texted for which kind of call."),
  ("Does it give prices or book the visit?", "No. It takes the message and tells the caller your team will be in touch. If your site has online booking, customers can pick a time there."),
  ("Can we keep our phone number?", "Yes. We move your number over, or you can start with a new one."),
  ("What if we get slammed during a heat wave?", "The AI can answer when your own phones are tied up. Past 250 AI minutes you pay 10¢ a minute, so 100 extra minutes is $10."),
  ("Can I buy the answering without the CRM?", "No, the phone line is part of the CRM. That's how the message ends up on the customer's record.")],
 more=["/software/crm-for-hvac", "/software/hvac-dispatch-software", "/business-phone/after-hours-answering-service", "/business-phone/answering-service-cost", "/business-phone/missed-call-text-back"],
 close=dict(h="Tell us what your callers ask for.", p="We set up the questions with you, load your customer list and send you a demo. No contract."))
