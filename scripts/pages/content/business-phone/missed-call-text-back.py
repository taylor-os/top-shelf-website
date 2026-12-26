P = dict(
 acc="245 170 90", want="crm,phone", phone=True, nav="Missed call text back",
 hub="Five texts to copy, what the reply looks like, and how to switch it on.",
 title="Missed Call Text Back: 5 Texts to Copy and How It Works | Top Shelf",
 desc="Copy five missed call texts for new customers, regulars, after hours and more. Then see one sent from your business number, with the reply on the customer's record.",
 hero=dict(kind="app", biz="electrical", tab="Inbox",
  h1="Missed call text back, from your own number.",
  lede="You're up a ladder and the phone rings out. If the caller's a customer, or someone new who leaves a voicemail, a text from your business goes right to them. Their reply waits here, in one thread. Need the words first? Five are below, free to copy.",
  price="**$198 a month**: the $99 CRM and the $99 phone line the texts go out from."),
 body=[
  ("rows", dict(h="Five texts to copy.", lede="Put your name where it says so. Each one asks a single thing, because people answer one question.", rows=[
    ("When you don't know who called", "\"Sorry we missed your call. It's [Business]. What can we help with? You can reply right here.\""),
    ("When you're out on jobs all day", "\"Hi, it's [Name] at [Business]. I'm on a job and can't pick up. Text me what's going on and your address, and I'll call when I'm done.\""),
    ("When the office is closed", "\"You've reached [Business] after closing. Tell us what's wrong and we'll call when we open at 7.\""),
    ("When it's a regular", "\"Hey [First name], sorry I missed you. Is this about [the job], or something new?\""),
    ("When you've already quoted them", "\"Hi [First name], it's [Business]. Saw your call. Any questions on the estimate? I can go over it by text or call you tonight.\""),
    ("What to leave out of all five", "Prices, links and a paragraph about your awards. A stranger won't tap a link from a number they called once.")])),
  ("texts", dict(who="Brightpath Electric", h="One missed call, four minutes later.", lede="Lisa called while Neil was on the other line, and left a short voicemail. She was still holding her phone when the text showed up.", flip=True, msgs=[
    ("wh", "Missed call with a voicemail, 2:14 PM"), ("us", "Sorry we missed your call. It's Brightpath Electric. Reply here or call back at (469) 555-0136."), ("me", "Hi, I bought a hot tub and it needs to be wired up"),
    ("wh", "2:18 PM, Neil"), ("us", "Hi, this is Neil. Congrats! Is it already on the pad? And who am I talking to?"), ("me", "Lisa Moreno. It comes Thursday"), ("us", "Diego can look at the panel tomorrow at 8 and price it. Does that work?"), ("me", "Perfect, thank you")],
    list=["The first message is automatic. Everything after it is a person.", "Neil didn't call her back and play phone tag. She was at work and couldn't talk anyway."])),
  ("answer", dict(h="What is missed call text back?", ps=[
    "It's an automatic text to somebody who called and didn't reach you. It comes from the same number they dialed, so it makes sense to them, and they can answer it.",
    "It works because of timing. The caller is still looking at their phone. Ten minutes later they've already explained the problem to someone else.",
    "## Text back or AI receptionist?",
    "Different moments. The [[/business-phone/ai-answering-service|AI answers the call]], so there's nothing missed and the caller doesn't get this text. The text back is for calls that nothing answered. If your callers don't like talking to software, leave the AI off and use the text."],
   box=dict(h="How ours behaves", li=["Off until you switch it on", "Uses your wording and your business number", "One a day at most to the same number", "Needs your line approved for business texting", "Those same calls become a task to call back"]))),
  ("story", dict(biz="electrical", h="Then the reply has somewhere to go.", bg="slate", lede="A text back is only worth something if the answer turns into a job. Here's where ours ends up.", steps=[
    ("The switch", "Missed-call text back is on this list, with your number and your hours. Your wording is yours to change.", "Settings"),
    ("The thread", "Calls and texts from one person stay together. Whoever's free can answer.", "Inbox"),
    ("The job", "Look under Tomorrow. Lisa Moreno, hot tub hookup, 8:00 AM. That started as a call nobody picked up.", "Jobs", "Tomorrow + Waiting on payment"),
    ("The price", "Send the estimate by text as well. Customers approve it from the link.", "Estimates")])),
  ("steps", dict(h="Turn it on in this order.", steps=[
    ("Get approved to text", "Phone carriers want a business registered before it sends texts. We file that for you. Until it's approved, nothing goes out."),
    ("Pick your words", "The automatic text can't tell a regular from a stranger. Use the first one above, and keep the others for when you reply by hand."),
    ("Miss a call on purpose", "Ring your business from your own cell, let it go and leave a voicemail. Read the text the way a customer would. You only get one a day, so make it count.")])),
  ("calc", dict(h="What you'd pay for it.", lede="The text back is part of the phone line, which goes with the CRM. 2,000 texts a month are included.", people=2, on=["phone"])),
 ],
 faq=[
  ("What do I text back after a missed call?", "Say sorry, say who you are and ask one easy question. \"Sorry we missed your call. It's [Business]. What can we help with?\" is enough."),
  ("How fast does the text go out?", "Right after the missed call, or after the voicemail if they leave one. Late at night, quiet hours apply, so don't count on it texting somebody at midnight. For those calls, look at [[/business-phone/after-hours-answering-service|after hours answering]]."),
  ("Does every missed caller get one?", "People already in your customer list do. A new number has to leave a voicemail of a few seconds first. If a stranger hangs up without a word, the call shows in your list but no text goes out. To catch those callers, have the AI answer."),
  ("Will it text the same person over and over?", "No. If someone calls four times in an afternoon, they get one text that day. You still get the task to call them."),
  ("Who on my team sees the reply?", "Everyone you've given texting to. It's one thread per customer, so whoever's free answers, and the others can see it's been done."),
  ("Does the text come from my real business number?", "Yes, the one they just dialed. We can move the number you have now, so the text matches your truck and your Google listing."),
  ("Is there missed call text back software without a CRM?", "Yes, some companies sell only the text, and that costs less. With ours, the reply sits on the customer's record, and you book the visit and send the invoice from the same place. That's where a missed call starts paying you back."),
  ("Can I get it without using the AI?", "Yes. Leave the AI off, turn the text on, and your line includes 2,000 talk minutes instead of 1,000. The [[/phone.html|phone page]] has the whole list.")],
 more=["/business-phone/ai-receptionist-for-small-business", "/business-phone/business-phone-line", "/business-phone/answering-service-for-small-business", "/answering/answering-service-for-contractors", "/software/crm-for-electrician", "/alternatives/gohighlevel-alternative"],
 close=dict(h="Call us and we'll text you back.", p="Or fill out the form. Tell us what you'd want your text to say, and we'll put it in the demo we send you."))
