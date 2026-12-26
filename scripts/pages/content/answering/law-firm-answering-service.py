P = dict(
 trade="law", acc="214 186 128", want="crm,phone", phone=True, nav="Law firm answering service",
 hub="A new inquiry, a client and the other side all call. See what the AI says and what it leaves to you.",
 title="Law Firm Answering Service: What AI Should and Shouldn't Do | Top Shelf",
 desc="An AI takes the message and leaves the conflict check, the advice and the fee to your firm. $198 a month with a CRM. Read three calls and decide if it suits you.",
 hero=dict(kind="call", biz="Halcourt & Vale",
  h1="A law firm answering service that knows when to stop.",
  lede="While you're in court, an AI receptionist tells the caller it's an AI, then takes a name, a number and the reason they called. It gives no advice and quotes no fee. Whether you can take the case is still your call.",
  price="**$198 a month** for a firm of up to 10: $99 for the CRM, $99 for the phone line.",
  takes=[
   dict(tab="New inquiry", when="Saturday, 11:14 PM", title="Brother arrested in Denton County", lines=[
     ("ai", "You're talking with Halcourt & Vale's AI assistant. I can take your details so someone can call you back. How can I help?"),
     ("cl", "My brother got arrested tonight. I don't know if you do criminal, I just found you online."),
     ("ai", "I'm sorry, that's a hard night. I can take a message for the firm. What's your first and last name?"), ("cl", "Lucia Barrett. He's Daniel Barrett. He's in Denton County."),
     ("ai", "Thank you, Lucia. Is this the best number to call you back?"), ("cl", "Yes. I'm up. I'll be up all night."),
     ("ai", "I'll write that down. Someone will call you back.")],
    msg=[("Caller", "Lucia Barrett, new"), ("Needs", "Brother, Daniel Barrett, arrested tonight"), ("Said", "Denton County. Found the firm online"), ("Call back", "Any time tonight")],
    next="The attorney on call has both names in the alert, and can run them for conflicts before dialing."),
   dict(tab="The other side", when="10:20 AM", title="Husband of a current client", lines=[
     ("ai", "You're talking with Halcourt & Vale's AI assistant. I can take your details so someone can call you back. How can I help?"),
     ("cl", "Yeah, you people represent my wife. I got served at work this morning and I want to talk to her lawyer."),
     ("ai", "I can take a message. What's your first and last name?"), ("cl", "Scott Pembrook. Is she asking for the house or not?"),
     ("ai", "I can't speak to that. Is this the best number for you?"), ("cl", "It is. I haven't got a lawyer yet."), ("ai", "And a good time to call?"), ("cl", "After three."), ("ai", "Thank you. Someone will call you back.")],
    msg=[("Caller", "Scott Pembrook"), ("Needs", "Wants to speak to his wife's attorney"), ("Said", "Served this morning. Says he has no lawyer yet"), ("Call back", "After 3 PM")],
    next="It told him nothing about your client. A lawyer decides who calls him back, and what they're allowed to say."),
   dict(tab="Current client", when="4:50 PM", title="Asked if she should sign something", lines=[
     ("ai", "You're talking with Halcourt & Vale's AI assistant. I can take your details so someone can call you back. How can I help?"),
     ("cl", "It's Celia Ward. The title company emailed me a paper and they want it back tonight. Can I just sign it?"),
     ("ai", "I can't give advice on that, Celia, but I'll get this to the office. Is this the best number?"), ("cl", "Yes. They said by six."),
     ("ai", "By six. When can someone reach you?"), ("cl", "Right now. I'm holding my phone."), ("ai", "I'll pass that on now. Someone will call you back.")],
    msg=[("Caller", "Celia Ward, client"), ("Needs", "Asked whether to sign a title company document"), ("Said", "They want it by 6 PM tonight"), ("Call back", "Now")],
    next="The deadline is in the alert, and her probate paralegal gets it at 4:52.")]),
 body=[
  ("answer", dict(h="Can a law firm let an AI answer the phone?", ps=[
    "For taking a message, many firms will be comfortable with it. For intake, go slower. A caller who tells their story to your phone line may think they've told a lawyer, and you owe some duties to people who never become clients.",
    "So keep it short. You write the greeting, and you can use it to ask callers to leave out the details of their case until they speak to a lawyer. Some will tell the AI anyway, and it'll be in the summary.",
    "Read your state bar's guidance on outside receptionists and on AI before you turn this on. We can tell you how the calls are handled and who in your firm can see them. We can't tell you it satisfies your bar's rules."],
   box=dict(h="Your firm keeps these", no=True, li=["The conflict check", "Any legal advice, even \"don't sign that\"", "The fee, the retainer and the first consult price", "Booking the consult", "Saying yes or no to the case", "Deciding what the other side can be told"]))),
  ("steps", dict(h="The conflict check goes before the call back.", lede="We don't check conflicts. What we do is get the names in front of you early.", steps=[
    ("Read the names", "The caller's name comes through, and anyone else they mention. If the other party isn't in there, ask that first on the call back."),
    ("Run them your way", "Use the list or the software you already trust. The call-back task stays open until somebody closes it."),
    ("Cleared? Set the consult", "Your office picks the time and puts it on the schedule. They get a text the day before asking them to reply if they need to change it.")])),
  ("texts", dict(who="Halcourt & Vale", h="Sunday morning, after the names cleared.", lede="Your office sends these from the thread the call landed in.", msgs=[
    ("wh", "Sunday, 8:10 AM"), ("us", "Lucia, this is Tessa at Halcourt & Vale. Marcus Vale can talk with you at 9:30 this morning. Would that work?"), ("me", "Yes please. Do I need anything?"),
    ("us", "Just his full name. Please don't text what happened. Save it for the call."), ("me", "Ok. Thank you for calling me back last night")],
    list=["Partners can hear every call while everyone else is kept to their own clients.", "Call recording is off until you turn it on."])),
  ("story", dict(site="law", h="Most of them read your website before they dial.", bg="slate", lede="This is a sample site we built. A site is $499 one time, with or without the phone.", steps=[
    ("Say what you handle in the first line", "Lucia didn't know if the firm took criminal cases. Put it in the headline.", ".hero"),
    ("List your practice areas in plain words", "Say \"divorce and custody.\" People hiring their first lawyer don't search for \"family law solutions.\"", "#practice"),
    ("Let them write if they won't call", "Some can't talk with a spouse in the next room. The form on your site goes into the CRM as a request.", "main > section:nth-of-type(7)")])),
  ("rows", dict(h="Where a live legal receptionist beats us.", lede="Pick one of those if you need any of this.", rows=[
    ("Crying callers", "A good person on the phone can stay with someone for ten minutes. Ours takes the message and lets them go."),
    ("Real intake", "County, court date, opposing counsel, how they heard about you. The AI has four questions, and you can't add your own."),
    ("Booking the first consult", "Some services will put it on your calendar while the caller's still there. With us, your office does it afterward."),
    ("Callers who need Spanish", "Ours speaks English only.")])),
  ("calc", dict(k="calls", calls=50, mins=3, people=4, h="What a small firm would pay.", lede="Count the ones during hearings and after you lock up.")),
 ],
 faqh="Before you put an AI on a law firm's phone",
 faq=[
  ("What is the best answering service for law firms?", "For callers screened and consults booked, a live service that only does legal work. For messages caught and put in front of a lawyer at a flat price, look at ours. Some state bars list receptionist companies for their members."),
  ("How much does it cost to use an answering service?", "Ours is $198 a month with the CRM, for up to 10 people, and includes about 80 three-minute calls. After that it's 10¢ a minute. Here's [[/business-phone/answering-service-cost|how other services bill]]."),
  ("Is an AI receptionist for law firms confidential?", "The summary goes on the caller's record in your CRM and to the people you put on the alert list. You choose who can hear calls and recordings. A phone company and an AI are still in the middle, so treat us like any outside vendor and send us your ethics counsel's questions."),
  ("How much do attorneys charge for a phone call?", "It varies by firm and by the kind of case. If people ask you this all day, put your consult policy on your [[/web-design/law-firm-web-design|website]]. The AI won't quote it."),
  ("Can I call a lawyer to ask questions for free?", "Many firms will do a short first call at no charge to see if they can help. When a caller asks yours, the AI writes down the question and leaves the answer to you."),
  ("Is this practice management software?", "No, so keep yours. We set the CRM up for a law firm at the same $99, for clients, schedule, texts, invoices and calls. It doesn't do trust accounting."),
  ("Can the AI put a caller through to me?", "Only if they press an extension you've set up. It won't transfer somebody because they asked, or because they're upset.")],
 more=["/web-design/law-firm-web-design", "/business-phone/ai-receptionist-for-small-business", "/business-phone/answering-service-cost", "/business-phone/after-hours-answering-service", "/business-phone/ai-receptionist-cost", "/business-phone/ai-answering-service"],
 close=dict(h="Bring us your hard questions first.", p="Tell us what you practice and who takes calls on weekends. We'll walk you through where every call goes, then send you a demo."))
