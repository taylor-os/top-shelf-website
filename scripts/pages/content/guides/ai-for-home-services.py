P = dict(
 trade="home", acc="140 196 168", want="crm", nav="AI for home services",
 hub="What the owner, the office and the technician can each hand to AI, and what to leave alone for now.",
 title="AI for Home Services: Who on Your Team Uses What | Top Shelf",
 desc="A plain guide to AI for home service companies, split by job: owner, office and technician. Prompts to copy, who sells AI phone answering, and what to skip for now.",
 hero=dict(kind="pick", biz="home-services", tab="Today",
  h1="AI for home services, sorted by who'd use it.",
  lede="Three people in your company have three different piles of typing. Find yours below, with prompts to copy. The calls and texts nobody gets to are the pile we built something for.",
  price="**$99 a month** for the CRM, up to 10 people. AI call answering and text drafts run on the phone line, **$99 more**.",
  pick=[
   dict(h="The owner", price="Writing and arithmetic", p="A help wanted ad, a letter about new prices, two truck quotes laid side by side. The prompts for all three are right below."),
   dict(us=True, h="The office", price="Calls and texts", p="The call nobody could grab gets answered and written down. A reply gets a first draft. This is the part we sell."),
   dict(h="The technician", price="Notes and checklists", p="Say what you found out loud, then have it cleaned up so the homeowner can follow it. Free, on the phone already in your pocket.")]),
 body=[
  ("scripts", dict(h="Nine prompts, three for each seat.", lede="Type in your company once, open your tab and copy. Leave customers' names, addresses and gate codes out of any chatbot.", scripts=dict(
    fill=[("name", "Your company", "Everline Home Services"), ("trade", "Your trade", "heating and plumbing"), ("town", "Your town", "McKinney")],
    groups=[
     ("Owner", [
       ("Tell people prices are going up", "Write a short letter from {name} to regular customers. Our service call goes up next month. Say it once, give one honest reason, thank them for sticking with us. No groveling, no exclamation points. Leave a blank for the new price."),
       ("Compare two quotes", "I run a {trade} company. Below are two quotes for the same thing. Put them in a table: what's included, what's extra, what it costs over three years, and what neither one says. Don't pick for me. Quotes:"),
       ("Find the hole in my week", "Here are last week's jobs for {name}, with start time, length and amount, no customer names. Show me the hours nobody billed and which kind of job earned the most per hour. Show the math. Jobs:")]),
     ("Office", [
       ("Move a visit without a fight", "Write a text from {name}. We have to move tomorrow's visit because a job ran long. Offer two times I'll fill in. Under 40 words, and sound like a person in {town}."),
       ("Answer a price shopper", "Someone asked {name} what a {trade} repair costs and we haven't seen it yet. Write a friendly reply that explains what the visit fee covers and asks two questions about the problem. Don't guess at a price."),
       ("Turn a rant into a task", "Here's a long message from an unhappy customer, with the names taken out. List what they say happened, what they want, and what I need to find out before I call. Message:")]),
     ("Technician", [
       ("Clean up what I just said", "I'm a {trade} technician. Turn these spoken notes into two parts: what I found, and what I did. Plain words. Keep my part numbers exactly as I said them and mark anything you couldn't make out. Notes:"),
       ("Explain it at the door", "Give me three ways to explain this repair to a homeowner in under 30 seconds. One of them should use something from around the house as a comparison. The repair:"),
       ("Build my van list", "I do {trade} calls around {town}. Ask me ten questions about the jobs I ran this month, then write a restock list from my answers. Don't add parts I didn't mention.")])]))),
  ("story", dict(biz="home-services", h="Nine jobs at Everline, and who touches what.", lede="Everline is made up. It runs heating, air and plumbing with three technicians, so there's plenty here for AI to get wrong.", steps=[
    ("The office, first thing", "Derrick Owens says his water heater is leaking. Priya Raman wants to know if 9:30 is still good. AI can draft an answer to each, and a person reads both before they go. The drafts need the phone line.", "Today", "Needs attention + Follow up"),
    ("The office again, without any AI", "Derrick needs a plumber and Marcus is the only one. He has jobs at 7:00, 9:30 and 12:00. Somebody has to decide who gets bumped, and that takes knowing the customers.", "Schedule"),
    ("Tia, in a driveway", "She has Andre Mitchell's heat pump at 7:30 and Rachel Stein's airflow at 10:00. In between she talks her notes into the phone and pastes the clean version on the job.", "Jobs"),
    ("Ray, who owns it", "There's $1,284.50 unpaid on three invoices. The overdue reminder is a plain rule that runs once, in set words. If Ray sends another by hand, AI could help him word that one.", "Invoices")])),
  ("table", dict(h="Six companies that sell AI phone answering, and us.", lede="It's what most people mean by AI for home service companies. The big difference is whether it books the job or writes down the message.",
   cols=["What its own pages say", "Price on those pages"],
   rows=[["Jobber Receptionist", "Answers calls and texts, and can book jobs within rules", "Paid add-on, no price given"],
         ["Housecall Pro CSR AI", "Answers calls and chats. Texts are marked Alpha, which means early testing", "No price given"],
         ["ServiceTitan AI Virtual Agent", "Answers and books straight to the dispatch board", "No price given"],
         ["FieldPulse Operator AI", "Answers after hours and books jobs", "Add-on, no price given"],
         ["Service Fusion", "AI call answering that covers nights, weekends and holidays", "No price given"],
         ["Joist AI Receptionist", "A separate add-on", "From $49 a month"],
         ["**Top Shelf**", "Takes the name, the problem, the number and a good time to call. **It doesn't book or quote**", "**$99 a month**, 250 AI minutes included. Needs the $99 CRM"]],
   note="Read December 26, 2026. Top Shelf is our own product. Ours stops at the message so that a person who knows your schedule picks the time. If nearly every call is the same one-hour visit, one that books by itself may suit you better.",
   src=[("Jobber", "https://www.getjobber.com/llms.txt"), ("Housecall Pro CSR AI", "https://www.housecallpro.com/features/ai-team/csr-ai/"), ("ServiceTitan Virtual Agent", "https://www.servicetitan.com/features/pro/virtual-agent"), ("FieldPulse Operator AI", "https://www.fieldpulse.com/features/operator-ai"), ("FieldPulse pricing", "https://www.fieldpulse.com/pricing"), ("Service Fusion", "https://www.servicefusion.com/ai-call-answering-service"), ("Joist pricing", "https://www.joist.com/pricing/")])),
  ("answer", dict(h="What should a home service company use AI for?", ps=[
    "**Use it for words that a person will read before a customer does.** Messages, notes, ads, checklists and first drafts all fit. If the draft is bad you throw it out, and all it cost you was a minute.",
    "Be slow with anything that acts by itself. A wrong price or a promise for Thursday belongs to you the moment a customer hears it.",
    "## Where to start if you only try one thing",
    "Look at your missed calls from the last seven days and mark which ones were strangers. New callers who hang up leave you nothing but a number, so an AI receptionist that picks up helps most there. If they were nearly all regulars, [[/business-phone/missed-call-text-back|an automatic text to customers you know]] may be enough, and that isn't AI. If you caught every call, start with whatever you type after supper."],
   box=dict(h="Skip these for now", no=True, li=["AI that quotes a price nobody checked", "A diagnosis from one photo", "Review replies that post by themselves", "Robot calls to your old customers", "Fifty website articles about nothing", "Automatic dispatch, until your job lengths are honest"]))),
  ("steps", dict(h="Give it four weeks and one notebook.", steps=[
    ("Week one, change nothing", "Write down each call you missed and each thing you typed twice. Do it for the office and for one technician."),
    ("Weeks two and three, use what's free", "Hand every person one prompt from above. If they've stopped using it by the second Friday, it wasn't a real problem."),
    ("Week four, pay for one thing", "Still missing calls? That's a [[/answering/home-services-answering-service|phone line whose AI takes the message]]. Notes still lost in people's phones? That calls for a [[/software/home-service-crm|home service CRM]], with or without AI.")])),
  ("calc", dict(h="What the office part costs.", lede="Untick the phone line and you have the CRM with no AI in it. Plenty of companies should start there.", people=5, on=["phone"])),
 ],
 faqh="AI questions from owners",
 faq=[
  ("What is the best AI for a home service business?", "The one that takes the chore you're losing money on. For most companies that's the call nobody caught, and our AI receptionist answers it and saves the message on the customer's record. For letters and job ads, any of the big chatbots will do, and most have a free version."),
  ("What is the 70/30 rule in AI?", "It's a loose rule people repeat: let AI do about 70% of the work and keep 30% for a person. Don't take the numbers seriously. In the trades, the part a person keeps is the price, the promise and anything that touches safety."),
  ("Can AI answer my phones after hours?", "Yes. On our phone line it picks up when your people can't, nights and weekends included. 250 AI minutes come with it each month, and it's 10 cents a minute after that. If one saved call is worth $400 to you, count last month's misses and do the sum."),
  ("Can AI schedule my technicians?", "Ours leaves that to a person. Your office sees every technician's day on one board and drags a visit when something runs long. The day-before reminder goes out by itself, on a plain rule that does the same thing every time."),
  ("What happens after the AI takes a call?", "The caller has been told it's an AI and that someone will call back. The summary goes on the customer's record and the people you picked get an alert. One of them calls and books the visit."),
  ("Can AI write estimates for my crew?", "We can turn on AI that drafts an estimate from photos. It's an extra setup. A person still checks every line and sets the price before the customer sees it."),
  ("Do I need my technicians to learn it?", "No. The schedule, photos and invoices work the same with every AI feature off. If one technician likes dictating notes, let that one show the others."),
  ("Is there a guide for my trade?", "We wrote longer ones for [[/guides/ai-for-electricians|electricians]] and [[/guides/ai-for-plumbers|plumbers]], with prompts for panels and pipes. {?For heating and air, start with [[/answering/hvac-answering-service|how the phone handles a no-heat call]].?}")],
 more=["/guides/ai-for-plumbers", "/guides/ai-for-electricians", "/answering/home-services-answering-service", "/software/home-service-crm", "/features/ai-crm-for-small-business", "/business-phone/ai-receptionist-cost"],
 close=dict(h="Which of the three seats is behind?", p="Tell us whether it's you, the office or the trucks. We'll call, then send a demo that opens on that person's day."))
