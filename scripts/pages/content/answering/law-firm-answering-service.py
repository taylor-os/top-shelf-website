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
    "So keep it short. You write the greeting, and it can ask callers to save the details of their case for a lawyer. Some will tell the AI anyway, and it'll be in the summary.",
    "Read your state bar's guidance on outside receptionists and on AI before you turn this on. We can tell you how the calls are handled and who in your firm can see them. We can't tell you it satisfies your bar's rules."],
   box=dict(h="Your firm keeps these", no=True, li=["The conflict check", "Any legal advice, even \"don't sign that\"", "The fee, the retainer and the first consult price", "Saying yes or no to the case", "Deciding what the other side can be told"]))),
  ("steps", dict(h="The conflict check goes before the call back.", lede="We don't check conflicts. We get you the names early.", steps=[
    ("Read the names", "The caller's name comes through, and anyone else they mention. If the other party isn't in there, ask that first on the call back."),
    ("Run them your way", "Use the software you already trust. The call-back task stays open until somebody closes it."),
    ("Cleared? Set the consult", "Your office picks the time and puts it on the schedule. Your office can text them the day before to confirm.")])),
  ("texts", dict(who="Halcourt & Vale", h="Sunday morning, after the names cleared.", lede="Your office sends these from the thread the call landed in.", msgs=[
    ("wh", "Sunday, 8:10 AM"), ("us", "Lucia, this is Tessa at Halcourt & Vale. Marcus Vale can talk with you at 9:30 this morning. Would that work?"), ("me", "Yes please. Do I need anything?"),
    ("us", "Just his full name. Please don't text what happened. Save it for the call."), ("me", "Ok. Thank you for calling me back last night")],
    list=["You choose who on your team can hear calls.", "Call recording is off until you turn it on."])),
  ("story", dict(site="law", h="Most of them read your website before they dial.", bg="slate", lede="This is a sample site we built. A site is $499 one time, with or without the phone.", steps=[
    ("Say what you handle in the first line", "Lucia didn't know if the firm took criminal cases. Say it in the headline.", ".hero"),
    ("List your practice areas in plain words", "Say \"divorce and custody.\" People hiring their first lawyer don't search for \"family law solutions.\"", "#practice"),
    ("Let them write if they won't call", "Some can't talk with a spouse in the next room. The form on your site goes into the CRM as a request.", "main > section:nth-of-type(7)")])),
  ("rows", dict(h="Four calls that need more than a message.", lede="Here's how each one gets to a person at your firm.", rows=[
    ("Someone in tears", "Your on-call attorney can be the first to ring, with the AI behind her. If the AI gets it, she has the name in an alert. It won't stay on for ten minutes the way a good person can."),
    ("A full intake", "The AI has four questions: name, reason, number and a good time. You can't add your own, so county, court date and opposing counsel wait for your call back."),
    ("The first consult", "Your office books it once the names clear, so nobody lands on a lawyer's calendar before the conflict check."),
    ("A caller who speaks Spanish", "Give a bilingual staff member a key on the menu. The AI speaks English only.")])),
  ("calc", dict(k="calls", calls=50, mins=3, people=4, h="What a small firm would pay.", lede="Count the ones during hearings and after you lock up.")),
 ],
 faqh="Before you put an AI on a law firm's phone",
 faq=[
  ("What is the best answering service for law firms?", "If you want every message caught and put in front of a lawyer at a flat price, look at ours first. It gives you the names early and leaves the judgment to you. If you need callers screened and consults booked on the spot, that's a live service that only does legal work."),
  ("How much does it cost to use an answering service?", "Ours is $198 a month with the CRM, for up to 10 people, and includes about 80 three-minute calls. After that it's 10¢ a minute. Here's [[/business-phone/answering-service-cost|how other services bill]]."),
  ("Is an AI receptionist for law firms confidential?", "The summary goes on the caller's record in your CRM and to the people you put on the alert list. A phone company and an AI are still in the middle, so treat us like any outside vendor and send us your ethics counsel's questions."),
  ("What if callers keep asking about our consult fee?", "Put your policy in the greeting, in your own words, and on your [[/web-design/law-firm-web-design|website]]. The AI won't quote it for you."),
  ("Can it answer only while we're in court?", "Yes. Let your staff's phones ring first and the AI takes what they miss. You can also set it to take over after hours, on holidays, or whenever you mark the office closed."),
  ("Does it work alongside our practice management software?", "Yes. The CRM handles the people side: who called, texts, the schedule and invoices, set up for a law firm at the same $99. Keep trust accounting and case files in the software you have."),
  ("Can the AI put a caller through to me?", "Callers reach you by pressing [[/business-phone/business-phone-line|an extension you've set up]]. The AI won't transfer somebody because they asked.")],
 more=["/web-design/law-firm-web-design", "/business-phone/ai-receptionist-for-small-business", "/business-phone/answering-service-cost", "/business-phone/after-hours-answering-service", "/business-phone/ai-receptionist-cost", "/business-phone/ai-answering-service"],
 close=dict(h="Bring us your hard questions first.", p="Tell us what you practice and who takes calls on weekends. We'll walk you through where every call goes, then send you a demo."))
