P = dict(
 acc="170 215 130", want="crm,phone", phone=True, nav="Call forwarding for business",
 hub="The free codes your phone company already gives you, and a ring order for when one cell isn't enough.",
 title="Call Forwarding for Business: Free Codes and Ring Order | Top Shelf",
 desc="Forward business calls free with a code from your phone company. If one cell isn't enough, ring your crew in order and get a message when nobody can pick up.",
 hero=dict(kind="call", biz="Cedar & Sod",
  h1="Call forwarding for business that has a plan B.",
  lede="Sending calls to one cell is usually free. Your phone company has a code for it, and the codes are right below. What it can't do is try the next person when you're running a mower. This lawn company rings two trucks in order, and here's what happens when neither one can answer.",
  price="**$198 a month** for the ring order, the message and the CRM it lands in.",
  takes=[
   dict(tab="Both trucks busy", when="10:20 AM", title="Wants mulch before Saturday", sub="Rang Marco, then Shawna, then this", lines=[
     ("ai", "You're talking with Cedar & Sod's AI assistant. I can take your details so someone can call you back. How can I help?"), ("cl", "I need mulch put down before Saturday. We're having people over."), ("ai", "Okay. What's your first and last name?"), ("cl", "Colleen Bright."),
     ("ai", "Thanks, Colleen. Can you tell me a little more?"), ("cl", "Front beds and around two trees. I'm in Lucas."), ("ai", "Is this the best number to call?"), ("cl", "It is."), ("ai", "When's a good time?"), ("cl", "Any time before two."), ("ai", "Thank you. Someone will call you back.")],
    msg=[("Caller", "Colleen Bright, new"), ("Needs", "Mulch before Saturday"), ("Said", "Front beds and two trees, in Lucas"), ("Call back", "Today before 2 PM")], next="Ty's already in Lucas today with six yards of it for another customer. Ben calls Colleen and gets her on his list."),
   dict(tab="A regular", when="1:15 PM", title="Locked gate on Thursday", sub="Rang both crews, then this", lines=[
     ("ai", "You're talking with Cedar & Sod's AI assistant. I can take your details so someone can call you back. How can I help?"), ("cl", "It's Phil Danner. You mow me Thursdays. I got a new lock on the back gate."), ("ai", "Thanks, Phil. Can you tell me a little more?"), ("cl", "The code's my house number backwards. Marco will know."), ("ai", "I'll add that. Is this the best number for you?"), ("cl", "Yep. You don't need to call unless there's a question."), ("ai", "I'll put that in the message. Someone will call you back.")],
    msg=[("Caller", "Phil Danner, customer"), ("Needs", "New lock on the back gate"), ("Said", "Code is his house number backwards"), ("Call back", "Only if there's a question")], next="Ben puts it with Phil's address. On Thursday the crew opens the gate instead of skipping the back."),
   dict(tab="After closing", when="7:30 PM", title="Sprinkler running down the street", sub="Closed hours, so no cell rang", lines=[
     ("ai", "You're talking with Cedar & Sod's AI assistant. I can take your details so someone can call you back. How can I help?"), ("cl", "One of the sprinklers you put in is stuck on. Water's going down the street."), ("ai", "I'm sorry about that. Can I get your name?"), ("cl", "Ana Whitlow. I found the shut-off, so it's stopped now."), ("ai", "Good. Is this number the best one?"), ("cl", "Yes."), ("ai", "And a good time to call?"), ("cl", "First thing. I can't water till it's fixed."), ("ai", "Thanks, Ana. Someone will call you back.")],
    msg=[("Caller", "Ana Whitlow, customer"), ("Needs", "Sprinkler stuck on"), ("Said", "She shut the water off herself"), ("Call back", "First thing in the morning")], next="Ruth sees the alert at dinner. The water's off, so it goes on tomorrow's list and she finishes eating.")]),
 body=[
  ("table", dict(h="The free way: codes from your phone company.", lede="Dial these on the phone you want to forward, like a phone number. Your company picks which set it uses, so check its help page.",
   cols=["Many home, office and some cell lines", "Many other cell plans"],
   rows=[["Send every call to another number", "*72, then the number", "**21*1, the number, then #"],
         ["Send only the ones you don't answer", "*71, then the number, on some of them", "**61*1, the number, then #"],
         ["Turn it off", "*73", "##21# or ##61#"],
         ["See where missed calls go when your phone's off", "Ask the company", "*#62#"]],
   src=[("Verizon", "https://www.verizon.com/support/call-forwarding-faqs/"), ("T-Mobile", "https://www.t-mobile.com/support/plans-features/self-service-short-codes")], note="Usually no extra charge for the code, but the forwarded call can use minutes. Call your own number from another phone right after. A wrong digit sends your customers to a stranger.")),
  ("answer", dict(h="When is the free code enough?", ps=[
    "When one person answers and one phone is all you need to reach. Going on vacation, moving offices, landline in an empty shop: dial the code and you're done. Don't pay us for that.",
    "It stops being enough when you hire. A code sends the call to one place. If that person's on a roof or already talking, the caller gets a voicemail with that person's first name on it, and nobody else at the company knows the phone rang.",
    "## The test",
    "Look at last week's calls to your business number. If somebody returned every one the same day, keep the code. If you're finding out about calls on Monday that came in Thursday, you need a second and third place for them to go."],
   box=dict(h="What a code won't do", no=True, li=["Try a second person", "Follow your hours or holidays", "Show who's calling and what job they're on", "Tell the office a call was missed", "Keep the crew's cell numbers private when they call back"]))),
  ("rows", dict(h="A ring order for two trucks.", lede="This is Cedar & Sod's on a weekday. You'd swap in your own names.", rows=[
    ("First, the office computer", "Ben sees who it is and what's booked for them. Most calls end here, and nobody on a mower gets bothered."),
    ("Second, Marco in truck 1", "If Ben's on the other line or out, it rings Marco's cell. He gets the business call without the customer getting his number."),
    ("Third, Shawna in truck 2", "Same thing. If she's paused herself for the afternoon, the call skips her and doesn't waste a turn."),
    ("Then a message, never a dead end", "The AI takes it, or voicemail does. The message turns into a task to call back, so it can't sit on one person's phone."),
    ("Taking turns instead", "When both crews are equals, have calls alternate. Otherwise the first name on the list hates you by Friday."),
    ("Known callers jump the line", "Give the HOA its own person. When the board president calls, it rings Ruth.")])),
  ("story", dict(biz="landscaping", h="Nobody asks “did anyone call them back?”", lede="Forwarded calls normally vanish into whoever's cell they landed on. Click through where these go.", steps=[
    ("What's waiting", "A call from last night and a text from this morning are at the top of the day.", "Today", "Needs attention + Next up"),
    ("One place for all three phones", "Karen Sholes called at 6:44 PM about weekly mowing. Ben answered her by text, and Marco and Shawna can both see that he did.", "Inbox"),
    ("Hours live here", "Monday to Friday, 7 to 5. After that the cells stay quiet.", "Settings")])),
  ("calc", dict(h="Three phones or eight, it's one line.", lede="There's no charge for each cell that rings. The line's 1,000 talk minutes are shared by everyone.", people=4, on=["phone"])),
 ],
 faq=[
  ("What is the difference between *71 and *72?", "On phone companies that use both, *72 sends every call and your phone doesn't ring. *71 lets your phone ring first and forwards only the calls you miss. Dial *73 to stop either one."),
  ("What is *#62*?", "On many cell plans, *#62# shows the number your calls go to when your phone is off or has no signal. It's normally your voicemail. If you see a number you don't know, call your phone company."),
  ("What does *77 do on your phone?", "On a lot of home and office lines it blocks callers who hide their number, and *87 turns that off. Think twice before using it at work, because some good customers hide theirs."),
  ("Does *67 still work when calling a business?", "On most phones, yes. It hides your number from normal caller ID for that one call. It doesn't hide it from your phone company, and toll-free numbers can often still see it."),
  ("Can I forward my current number to yours without moving it?", "Yes. Dial your company's code and send calls to the new line. You'd pay both bills, but it's a good way to try us before you [[/business-phone/business-phone-number|move the number]]."),
  ("Can calls go to someone outside the company?", "Yes. A step can forward to any US number, like a partner who covers your Sundays."),
  ("Can callers choose who they reach?", "Yes, with a short menu in front of the ring order. We wrote three you can copy on [[/business-phone/auto-attendant|auto attendant]]."),
  ("Do I have to use the AI at the end?", "No. End with voicemail and your 1,000 talk minutes become 2,000 for the same $99. You can also turn on [[/business-phone/missed-call-text-back|a text back for missed calls]].")],
 more=["/business-phone/auto-attendant", "/business-phone/business-phone-line", "/business-phone/missed-call-text-back", "/answering/landscaping-answering-service", "/business-phone/business-phone-app", "/answering/electrician-answering-service"],
 close=dict(h="Who should it ring first?", p="Send us the names in order and who covers for whom. If the free code will do, we'll say so and tell you which one to ask your phone company for."))
