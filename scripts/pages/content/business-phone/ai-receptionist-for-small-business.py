P = dict(
 acc="120 180 235", want="crm,phone", phone=True, nav="AI receptionist for small business",
 hub="Read whole calls, see the message each one writes, and follow it to the schedule.",
 title="AI Receptionist for Small Business: Read a Whole Call | Top Shelf",
 desc="An AI receptionist that says it's an AI, takes the message and puts it on the customer's record. $198 a month with a CRM for up to 10 people. See three calls.",
 hero=dict(kind="call", biz="Everline Home Services",
  h1="An AI receptionist whose calls you can read before you buy.",
  lede="Here's what it says, start to finish. It picks up when you can't, gets the caller's name, number and what they need, and hands your team a message they can act on.",
  price="**$198 a month**: the $99 CRM plus a $99 phone line for the whole team.",
  takes=[
   dict(tab="New customer", when="2:10 PM", title="Water heater leaking", lines=[
     ("ai", "You're talking with Everline Home Services' AI assistant. What can I pass along to the team?"), ("cl", "My water heater's leaking in the garage. I already turned the valve off."), ("ai", "That was quick work with the valve. Who am I speaking with?"), ("cl", "Renee Walsh."),
     ("ai", "Thanks, Renee. Should they use the number you called from?"), ("cl", "Yes. It's an old one, ten or eleven years."), ("ai", "The age goes in the message too. When will you be free to talk?"), ("cl", "Any time today, please."), ("ai", "Thank you. Someone will call you back.")],
    msg=[("Caller", "Renee Walsh, new"), ("Needs", "Water heater leaking in the garage"), ("Said", "Valve is off. Heater is 10 or 11 years old"), ("Call back", "Any time today, this number")], next="The people you picked get an alert while Renee is still looking for the mop."),
   dict(tab="Someone you know", when="8:35 AM", title="Gloria is running late", lines=[
     ("ai", "You're talking with Everline Home Services' AI assistant. What can I pass along to the team?"), ("cl", "It's Gloria Banks. I've got you at nine and I'm stuck in traffic. I'll be home by nine thirty."), ("ai", "Nine thirty it is, Gloria. They'll see it before they pull up. Can they reach you on this phone?"), ("cl", "It is."), ("ai", "If they have a question, is there a time you can't pick up?"), ("cl", "No, I'm just sitting here."), ("ai", "Drive safe, Gloria. Your message is on its way.")],
    msg=[("Caller", "Gloria Banks, customer"), ("Needs", "Running late for her 9:00 visit"), ("Said", "Home by 9:30"), ("Call back", "Now is fine")], next="It's on Gloria's record, and the office can move the visit before the truck leaves."),
   dict(tab="Asking about price", when="6:20 PM", title="What does a visit cost?", lines=[
     ("ai", "You're talking with Everline Home Services' AI assistant. What can I pass along to the team?"), ("cl", "What do you charge to come out?"), ("ai", "Someone will go over that with you on the call back. What do you need done?"), ("cl", "One bedroom's always hot. It's been like that since we moved in."), ("ai", "A hot bedroom, since day one. Whose name should I put on that?"), ("cl", "Theo Lang."), ("ai", "Hi, Theo. What part of the day suits you for a call?"), ("cl", "Tomorrow before noon."), ("ai", "Thank you, Theo. Someone will call you back.")],
    msg=[("Caller", "Theo Lang, new"), ("Needs", "Price for a visit, one bedroom always hot"), ("Said", "Since they moved in"), ("Call back", "Tomorrow before noon")], next="A name, a number and a reason to call, instead of a hang-up at 6:20.")]),
 body=[
  ("answer", dict(h="Is an AI receptionist worth it?", ps=[
    "If you miss calls because you're working, yes. A lot of people won't leave a voicemail. They call the next company, and you never find out. One saved job can cover the month.",
    "You don't have to hand it every call. Most days it can sit behind your own phone and take only the ones you can't reach. The same line has [[/business-phone/missed-call-text-back|missed call text back]] for the days you leave the AI off. It texts your customers, and new callers who leave a voicemail.",
    "## What it can't do",
    "It won't quote prices, talk a caller down for ten minutes, or transfer the call because they asked for you. It takes the message. A caller who knows your extension can press it and reach you."],
   box=dict(h="What it does every time", li=["Says it's an AI, first sentence", "Gets the name, the need, the number and a good time", "Alerts the people you choose, by app, email and text", "Puts the summary on the customer's record", "Makes a call-back task", "Answers at 2 AM the way it does at 2 PM"]))),
  ("table", dict(h="AI, a person at the desk, or voicemail.", lede="The AI also works behind a person, for lunch, sick days and the second line.", us=0, bg="slate",
   cols=["AI receptionist", "Someone at your desk", "Voicemail"],
   rows=[["Cost", "One flat price with the CRM, 250 AI minutes included", "Wages, plus payroll taxes and time off", "Free, or included"],
         ["When it answers", "Any hour, or only when you miss a call", "Their shift", "Always, but many callers hang up"],
         ["Hard conversations", "Takes a message", "Handles them", "No"],
         ["Greets walk-ins", "No", "Yes", "No"],
         ["Writes it down", "Every call, on the customer's record", "If they remember", "You listen and type"]])),
  ("story", dict(biz="hvac", h="Where the message goes.", lede="Straight into the app your team already has open. This sample belongs to an HVAC company.", steps=[
    ("It shows up in the Inbox", "Calls, texts and voicemails are in one thread for each customer.", "Inbox"), ("You put it on the schedule", "Pick the person and the time. The customer gets a reminder the day before.", "Schedule"), ("The history builds itself", "Next time that customer calls, whoever answers knows what happened last time.", "Customers", "open")])),
  ("calc", dict(k="calls", calls=80, mins=3, people=4, h="What it would cost you.", lede="Set how many calls you get and how long they run.")),
 ],
 faq=[
  ("How much does an AI receptionist cost for a small business?", "With us, $198 a month for up to 10 people. That's the CRM and a phone line with 250 AI minutes, about 80 calls at three minutes. Extra AI time is 10¢ a minute."),
  ("Will people hang up on an AI?", "Some may, and some people hang up on voicemail too. You can see every call, so check after a week. If your callers would rather not, have it answer only after hours."),
  ("Can it book appointments?", "On the phone it takes the message and your team confirms the time. It never promises the caller a time."),
  ("What is the best AI receptionist for a small business?", "The one that puts the call where you'll act on it. Ours comes with the CRM, so nobody copies notes between apps, and the caller's name leads straight to the job, the estimate and the bill. [[/compare.html|Here's how our price sits]] next to Quo, Nextiva and RingCentral."),
  ("Can I change what it says?", "You choose the greeting and the voice, and you tell it about your hours, your area and what you do. The questions stay simple: name, need, number and a good time to call."),
  ("Do I have to change my number?", "No. We move your number over, or start you with a new one, and we handle the texting registration."),
  ("What if I don't want AI on my phone?", "Leave it off. The line then includes 2,000 talk minutes and 2,000 texts for the same $99.")],
 more=["/business-phone/ai-receptionist-cost", "/business-phone/ai-answering-service", "/business-phone/missed-call-text-back", "/business-phone/after-hours-answering-service", "/answering/hvac-answering-service", "/answering/law-firm-answering-service"],
 close=dict(h="Hear it answer as your business.", p="Tell us what you do and when you're open. We set up the greeting, load your customer list and send you a demo."))
