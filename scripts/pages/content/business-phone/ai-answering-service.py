P = dict(
 acc="96 200 190", want="crm,phone", phone=True, nav="AI answering service",
 hub="Three awkward calls, and a side by side of AI, live operators and voicemail.",
 title="AI Answering Service: Read How It Handles Three Calls | Top Shelf",
 desc="Read an AI answering service handle a caller who wants a person, one who wants advice and one asking your hours. $198 a month with the CRM, 250 AI minutes included.",
 hero=dict(kind="call", biz="Brightpath Electric",
  h1="An AI answering service, tested on the awkward calls.",
  lede="Any AI can handle an easy call. Here's ours with a caller who asks for a human, one who wants free advice and one who only wants your hours. It says it's an AI in the first sentence, and its job is to take a good message.",
  price="**$198 a month**, CRM and phone line together, up to 10 people.",
  takes=[
   dict(tab="Wants a person", when="11:15 AM", title="Asked for a person", lines=[
     ("ai", "You're talking with Brightpath Electric's AI assistant. I can take your details so someone can call you back. How can I help?"), ("cl", "Can I just talk to a person?"), ("ai", "I can't transfer you, but I can get a message to the team right away. What do you need?"), ("cl", "You're really a robot, huh?"), ("ai", "Yes, I'm an AI. A person will call you back."),
     ("cl", "Fine. It's Marlene Ortega. My porch lights quit after the rain."), ("ai", "Thank you, Marlene. Is the number you're calling from the best one?"), ("cl", "Yes, and I'm around till three."), ("ai", "Around till three, got it. Thank you, Marlene. Someone will call you back.")],
    msg=[("Caller", "Marlene Ortega"), ("Needs", "Porch lights out since the rain"), ("Said", "Would rather talk to a person"), ("Call back", "Today, before 3 PM")],
    next="She wasn't charmed, but she stayed on. Neil sees she wants a person and calls her himself."),
   dict(tab="Wants advice", when="7:40 PM", title="Bigger breaker for the dryer?", lines=[
     ("ai", "You're talking with Brightpath Electric's AI assistant. I can take your details so someone can call you back. How can I help?"), ("cl", "My dryer keeps tripping the breaker. Can I just stick a bigger one in there?"), ("ai", "That's something the electrician will cover when they call. Can you tell me a little more about it?"), ("cl", "It started last week. It'll go ten minutes, then click."),
     ("ai", "Thanks. What's your first and last name?"), ("cl", "Desmond Hale."), ("ai", "And the best number, is it this one?"), ("cl", "This one's fine. After six any day."), ("ai", "Got it, Desmond. Someone will call you back.")],
    msg=[("Caller", "Desmond Hale, new"), ("Needs", "Dryer trips its breaker"), ("Said", "Started last week, runs about ten minutes first"), ("Call back", "After 6 PM, any day")],
    next="It didn't guess at an answer that could burn a house down. Diego has the symptoms before he dials."),
   dict(tab="Just your hours", when="12:05 PM", title="Open on Saturdays?", lines=[
     ("ai", "You're talking with Brightpath Electric's AI assistant. I can take your details so someone can call you back. How can I help?"), ("cl", "Quick one. Do you guys work Saturdays?"), ("ai", "Our hours are Monday to Friday, 7 to 5. Would you like someone to call you about a job?"), ("cl", "Maybe. I need a ceiling fan hung and I'm at work all week."), ("ai", "I can pass that along. What's your name?"),
     ("cl", "Yolanda Price."), ("ai", "Thanks, Yolanda. When should they call this number?"), ("cl", "Lunch is best, around noon."), ("ai", "Thank you. Someone will call you back.")],
    msg=[("Caller", "Yolanda Price, new"), ("Needs", "Ceiling fan hung"), ("Said", "Works weekdays, asked about Saturday"), ("Call back", "Around noon")],
    next="She got her answer in one line, and you got a job lead out of an hours question.")]),
 body=[
  ("table", dict(h="AI, live operators and voicemail.", lede="Cost, speed and tone, and the calls each one is good at.", us=0,
   cols=["AI answering", "Live operators", "Voicemail"],
   rows=[["What you pay", "$198 a month here, CRM included. 250 AI minutes, then 10¢", "Usually by the minute or the call, on top of a monthly fee. Ask for the total", "Comes with nearly any phone"],
         ["Several calls in one minute", "Each caller gets an answer", "Depends how many operators are on", "Everyone gets the beep"],
         ["Tone", "Even and polite. It won't laugh at a joke", "Warm, on a good day with a good operator", "Your own voice, recorded in March"],
         ["Off-script questions", "Says someone will cover it on the call back", "Can think, reassure and use judgment", "None"],
         ["What reaches you", "A written message on the customer's record", "An email or text, in the operator's words", "A recording. With our line, the words are typed out too"],
         ["Good for", "Service requests, reschedules, hours, overflow, nights", "Grief, conflict, high-stakes sales, long calls", "Callers who already know you"],
         ["Wrong for", "People who won't speak to a machine", "A tight budget with lots of short calls", "New customers with three other companies to try"]])),
  ("answer", dict(h="What's the best AI answering service?", ps=[
    "One that tells callers what it is, gets the facts right, and puts the message where your team already looks. The voice matters less than you'd think. What sinks these is the message that goes to an inbox nobody opens.",
    "So test the other end. Call it with a real problem, mumble a little, then see how long the message takes to reach the person who'd act on it, and whether they'd have enough to call back.",
    "## Why ours comes with a CRM",
    "So the message has a customer attached. You open it, see what you did for them last time, call back and put the job on the schedule without leaving the page. The two are sold together, for one price."],
   box=dict(h="What it leaves to your team", no=True, li=["Quote a price or a range", "Promise what time someone will come", "Put an appointment on your calendar", "Transfer because the caller asked", "Speak a language other than English"]))),
  ("story", dict(biz="electrical", h="Rick called about a buzzing panel.", lede="It's 6:38 PM and Brightpath is closed. See what's left behind when the call ends.", steps=[
    ("Read the message in ten seconds", "One breaker feels warm and he's switched it off. The house is from 1986. He wants someone tomorrow. Neil's reply is right under it.", "Inbox"),
    ("It's the first thing Simone sees", "Rick is at the top of what needs attention, above a text with a gate code.", "Today", "Needs attention + Next up"),
    ("Rick now has a record", "He's in the list with a Call back mark, so if he phones again, whoever picks up knows who he is.", "Customers")])),
  ("rows", dict(h="You decide how much it answers.", rows=[
    ("As backup", "Your phones ring first. The AI steps in when nobody gets there."),
    ("All of it", "It takes every call. Handy on job days, when you'd rather call people back from the truck."),
    ("Closing time to opening time", "Daytime is yours. The [[/business-phone/after-hours-answering-service|after-hours page]] shows how you set that up."),
    ("Nothing", "Turn it off. The line is still $99, and includes 2,000 talk minutes instead of 1,000.")])),
  ("steps", dict(h="Give it a week before you trust it.", steps=[
    ("Tell it about you", "Pick the voice and the greeting. Fill in your hours, the towns you cover, the work you do and any notes it should know."),
    ("Start with the calls you'd lose anyway", "Turn it on for nights, or for when nobody picks up. You can't do worse than ringing out."),
    ("Read every message on Friday", "If the messages are good, give it more. If your regulars hate it, turn it off. There's no contract.")])),
 ],
 faq=[
  ("How much does an AI answering service cost?", "With Top Shelf, $99 for the phone line plus $99 for the CRM it runs in. That includes 250 AI minutes, or about 80 calls of three minutes. We worked out bigger months on [[/business-phone/ai-receptionist-cost|AI receptionist cost]]."),
  ("Is there a free AI answering service?", "Ours isn't free, but looking is. Click through the [[/crm.html|sample CRM]] without filling anything in. When you're ready, we'll call you and send a demo of it answering as your business."),
  ("Who gets the message, and how fast?", "It's on the customer's record soon after the call ends, and the alert goes to whoever you've picked by app and email. Text alerts start once your line is approved for texting."),
  ("Is an AI phone answering system the same as a phone menu?", "They do different jobs. A menu makes callers press keys. This one lets them talk. You can use both, with a key for each person and the AI for everybody else."),
  ("What should I put in its notes?", "Your hours, your towns, the work you take and the work you don't. Leave prices out, since it won't quote them whatever you type. Questions about money come to you."),
  ("Is it good for a really small business?", "It helps most when the person doing the work is also the person answering. It also covers a front desk at lunch and after five. Here's [[/business-phone/answering-service-for-small-business|voicemail, AI and people compared]].")],
 more=["/business-phone/ai-receptionist-for-small-business", "/business-phone/ai-receptionist-cost", "/business-phone/after-hours-answering-service", "/business-phone/answering-service-for-small-business", "/answering/electrician-answering-service", "/answering/law-firm-answering-service"],
 close=dict(h="Bring your worst caller.", p="Tell us about the call you dread. We'll set up a demo with your business name and you can play that customer yourself."))
