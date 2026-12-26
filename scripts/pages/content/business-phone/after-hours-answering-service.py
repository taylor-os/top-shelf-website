P = dict(
 acc="150 158 245", want="crm,phone", phone=True, nav="After hours answering service",
 hub="What a caller hears at 9 at night, who gets the alert, and how you set your hours and holidays.",
 title="After Hours Answering Service: a 9 PM Call, Start to End | Top Shelf",
 desc="An AI answers after you close, says it's an AI, takes the message and alerts the people you pick. $198 a month with the CRM. Read a 9 PM call, a Sunday and a holiday.",
 hero=dict(kind="call", biz="Copperline Plumbing",
  h1="An after hours answering service for the 9 PM call.",
  lede="You close at five. Someone calls at 9:04. An AI answers, says it's an AI, writes down what's wrong and sends it to the person on call tonight. Want the worst calls to ring that person first? Give those a key.",
  price="**$198 a month**: $99 for the CRM, $99 for the phone line. Nights and weekends aren't extra.",
  takes=[
   dict(tab="Tuesday, 9:04 PM", when="9:04 PM", title="Drip through the kitchen ceiling", lines=[
     ("ai", "You're talking with Copperline Plumbing's AI assistant. I can take your details so someone can call you back. How can I help?"), ("cl", "Oh. Okay. There's water dripping through my kitchen ceiling, right under the kids' shower."),
     ("ai", "Thanks for telling me. What's your first and last name?"), ("cl", "Nadine Cho. It only does it when the shower's running, so we've stopped using it."),
     ("ai", "Good to know, Nadine. Should they call the number you're on now?"), ("cl", "Yes, this one."), ("ai", "And what time suits you?"), ("cl", "Any time before ten tonight, or after seven tomorrow."), ("ai", "I have that. Someone will call you back. Thank you, Nadine.")],
    msg=[("Caller", "Nadine Cho, new"), ("Needs", "Water through the kitchen ceiling, under a shower"), ("Said", "Only when the shower runs. They've stopped using it"), ("Call back", "Before 10 tonight, or after 7 AM")],
    next="Gus reads the alert on his couch. Nothing is running, so he decides it's a morning call and nobody drives out tonight."),
   dict(tab="Sunday, 8:30 AM", when="8:30 AM", title="No hot water, house full of guests", lines=[
     ("ai", "You're talking with Copperline Plumbing's AI assistant. I can take your details so someone can call you back. How can I help?"), ("cl", "Hi, are you all open today?"), ("ai", "The office is open Monday to Friday, 7 to 5. I can take a message now. What's going on?"), ("cl", "We've got no hot water and my in-laws are here till Wednesday."),
     ("ai", "I'll pass that on. Who am I speaking with?"), ("cl", "Vince Tran. You put that heater in, I think two years back."), ("ai", "Thanks, Vince. Is this number the best one?"), ("cl", "It is. Call whenever, we're home all day."), ("ai", "Got it. Someone will call you back.")],
    msg=[("Caller", "Vince Tran, already a customer"), ("Needs", "No hot water"), ("Said", "You installed the heater about two years ago. Guests until Wednesday"), ("Call back", "Any time today")],
    next="He's a customer with a heater you put in. Gus calls him at 8:41 and has him check one thing before anyone rolls a truck."),
   dict(tab="A holiday", when="2:15 PM", title="Hose faucet snapped off", lines=[
     ("ai", "You're talking with Copperline Plumbing's AI assistant. I can take your details so someone can call you back. How can I help?"), ("cl", "I just mowed over my outside faucet. It's a geyser. Well, it was, I got the main shut off."), ("ai", "I'm glad you got it off. What's your name?"), ("cl", "Curt Boyd, on Dove Creek."),
     ("ai", "Thanks, Curt. Can they reach you on this number?"), ("cl", "Yeah. We've got no water in the house now, so sooner is better."), ("ai", "I'll put that in the message. Is right now a good time to call?"), ("cl", "Please."), ("ai", "Thank you. Someone will call you back.")],
    msg=[("Caller", "Curt Boyd, Dove Creek"), ("Needs", "Outside faucet broken off"), ("Said", "Main is off, so no water in the house"), ("Call back", "Right now")],
    next="The date was marked as a holiday, so the call took the closed path. Gus and Ruben both got the alert, and Ruben was closer.")]),
 body=[
  ("rows", dict(h="Tell it when you're closed.", lede="Your hours decide what a caller gets.", rows=[
    ("Each day has its own hours", "Open at 7 on weekdays, 8 to noon on Saturday, closed Sunday. If the office shuts for lunch, give the day two stretches."),
    ("Holidays in one click", "Add the US holidays all at once, then add your own dates, like the Friday you take everybody fishing."),
    ("Evenings can act differently from midnight", "Name a window, such as Evenings, and give it its own steps. Ring the on-call cell first until nine, then let the AI take over."),
    ("Close early for a storm", "Switch to closed until the time you choose. It opens back up without you."),
    ("A key for the on-call person", "Give them an extension. A regular who knows to press 2 gets a phone ringing in somebody's pocket."),
    ("Or voicemail, if you'd rather", "Leave the AI off and callers leave a voicemail. You get it with the words written out.")])),
  ("story", dict(biz="plumbing", h="What 10:52 last night looks like at 7 AM.", lede="Teresa called Copperline long after closing. This is the same sample, the next morning.", steps=[
    ("She's on the first screen", "Under Needs attention: Teresa Adkins, water under the kitchen sink.", "Today", "Needs attention + Next up"),
    ("The whole message is there", "She shut the valve and it slowed to a drip. The house is in Plano. She wants a call before 8. Maria texts her at 7:32 with a plumber and a time.", "Inbox"),
    ("She's in your customer list", "She had never called before last night. Now she's a record marked Call back.", "Customers")])),
  ("answer", dict(h="What is an after hours answering service?", ps=[
    "It answers your business phone when you're closed, finds out what the caller wants, and gets the message to you. Some are staffed by people in a call center. Others, like ours, are AI.",
    "What matters at night is the sorting. Most calls after dark can wait. A few can't, and those are the ones people won't leave on a voicemail. A written message tells you which is which.",
    "## AI or a live service after dark?",
    "Ours costs the same at midnight as at noon, and it puts the message on the customer's record with a task to call back. If your callers are often upset or elderly and nobody on your team can take a night call, a live service is the better buy. Both are side by side on [[/business-phone/ai-answering-service|AI answering service]]."],
   box=dict(h="Who gets told, and how", li=["You choose the people who get the alert", "It comes through the app and by email", "It comes by text too, once your line is approved for texting", "A call-back task waits until somebody does it", "The caller hears that someone will call back, with no time promised"]))),
  ("texts", dict(who="Copperline Plumbing", flip=True, h="Nadine, the next day.", lede="The AI's job ended with the message. From here on she hears from people.", msgs=[
    ("wh", "Wednesday, 7:10 AM"), ("us", "Morning Nadine, Gus at Copperline. Sounds like the shower drain. Ruben can come at 1:00 and open it up from below. OK to cut a small square of ceiling?"), ("me", "Yes, it's stained anyway. 1 is good"),
    ("wh", "12:48 PM"), ("us", "Hi, Ruben from Copperline Plumbing is on the way and will be there soon."), ("wh", "3:20 PM"), ("us", "All fixed. Your invoice is here. **View and pay**"), ("me", "Paid! Kids are thrilled, sort of")])),
  ("calc", dict(k="calls", calls=40, mins=3, people=5, bg="slate", h="Price it on your night calls only.", lede="If your team answers all day, count only what comes in after closing, on weekends and on holidays.")),
 ],
 faq=[
  ("How much do after hours answering services cost?", "Ours is $198 a month for up to 10 people, CRM included, with 250 AI minutes and then 10¢ a minute. Services with live operators usually bill by the minute or the call, so ask for the total on a month like yours. There's a [[/business-phone/answering-service-cost|page of worked bills]] you can hold their quote against."),
  ("How do I get a person to answer the phone at night?", "Have the after-hours path ring somebody's cell first, or give the on-call person an extension callers can press. Once the AI has the call it finishes the message and won't transfer, so put the key in front of it."),
  ("Is it 24/7?", "It can be. Set it to answer every call, only the ones you don't pick up, or only the hours you're closed."),
  ("Will it wake me up for every call?", "You pick who gets alerts. Put one or two people on alerts and let everyone else read the messages in the morning. They need an office login, because a technician login doesn't show new callers."),
  ("Can it tell the caller when we open?", "Yes. It knows the hours, the services and the area you've entered. It won't promise a time for the visit."),
  ("Does the caller get a text afterward?", "After an AI call they hear from your team, not a robot text. If nobody and nothing answered, [[/business-phone/missed-call-text-back|a text back]] can go out, and you decide whether to turn that on."),
 ],
 more=["/business-phone/ai-answering-service", "/business-phone/answering-service-cost", "/answering/answering-service-for-plumbers", "/answering/hvac-answering-service", "/answering/property-management-answering-service", "/business-phone/missed-call-text-back"],
 close=dict(h="What happens to a call tonight?", p="Phone your own number after closing and listen. If you don't like it, tell us your hours and who's on call, and we'll send a demo that answers the way you want."))
