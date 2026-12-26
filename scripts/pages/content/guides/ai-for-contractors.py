P = dict(
 trade="contractor", acc="230 154 126", want="crm", nav="AI for contractors",
 hub="Estimates, change orders and calls: what to hand to AI, and the mistakes to catch before the client does.",
 title="AI for Contractors: Estimates, Extras and Calls | Top Shelf",
 desc="AI for contractors in plain words: prompts that turn a walkthrough into a draft estimate, a change order written on site, calls answered, and mistakes to catch.",
 hero=dict(kind="app", biz="contractor", tab="Estimates",
  h1="AI for contractors: let it type, don't let it price.",
  lede="You walked a kitchen, you've got a page of scribbles, and it's 8 PM. AI can turn that page into a clean draft in a minute. It can also forget the dumpster and make up the cost of a cabinet. Here's how to get the first without the second.",
  price="**$99 a month** for the CRM where the finished estimate gets sent and signed, up to 10 people. The prompts are free."),
 body=[
  ("scripts", dict(h="Three things to paste, for work you already have.", lede="Swap in your own job. They work in ChatGPT, Claude or Gemini, and the free versions are fine.", scripts=dict(
    fill=[("job", "The job", "a kitchen, about 180 square feet"), ("notes", "Your scribbles", "move one wall, new cabinets and tops, two circuits, sink stays put"), ("extra", "The surprise", "two rotted studs and wet sheathing behind the garage header"), ("cost", "Your price for it", "$605"), ("time", "What it does to the schedule", "one extra day")],
    groups=[
     ("Estimate", [
       ("Notes into scope", "I'm a general contractor. Turn these notes on {job} into a scope of work, grouped by trade, in the order we'd do it: {notes}. Don't put in any prices. After each line, list what I haven't told you that would change the cost."),
       ("What did I leave out?", "Here's my scope for {job}. Act like a careful estimator and ask me about anything missing: permits, dumpster, floor protection, patching after other trades, haul-off, final clean. Only ask questions. Don't add lines."),
       ("What's not included", "Write a short “not included” list for {job} based on these notes: {notes}. Plain words a homeowner will understand. Mark anything you're guessing at.")]),
     ("Change order", [
       ("Write it while you're looking at it", "We opened the wall and found {extra}. Write a change order the client can read in 30 seconds: what we found, what we'll do, the price of {cost}, and {time}. Don't blame anybody. Don't say it's urgent."),
       ("Say it out loud first", "Give me three sentences to say to the client before I send a change order for {extra}. Calm. Start with what we found, then the price of {cost}, then ask if they'd like to see it.")]),
     ("Daily update", [
       ("End of day to the client", "Turn my notes into a five-line update for a homeowner: done today, who's here tomorrow, one thing I need them to decide. No cheerful filler. My notes are:"),
       ("A message to a sub", "Write a text to my electrician about {job}. He needs to know: {notes}. Ask for a day and a price, and ask what he needs from me first.")])]))),
  ("rows", dict(h="Read an AI estimate like it's from a new hire.", lede="It'll look finished. That's the danger. These are the six places to put your finger on the page.", rows=[
    ("The math", "Add it yourself. On Carla's kitchen, the sample above, $4,200, $24,800, $9,100 and $10,500 come to $48,600. If the draft's total is off by even a dollar, check every line."),
    ("Prices from nowhere", "If you didn't type a number and there's one on the page, delete it. It has never called your supplier."),
    ("Quantities with no waste", "It'll order 180 square feet of tile for 180 square feet of floor. You know what breaks and what gets cut."),
    ("The boring lines", "Dumpster, permit, floor paper, patching where the plumber went through. These get left out first, and they're the ones you eat."),
    ("Promises you didn't make", "Look for “lifetime,” “fully guaranteed” and a finish date. Drafts love those. You'd be held to them."),
    ("Anything holding up the house", "It can't see if a wall carries weight. Beams, footings and code questions go to your engineer and the city, never a chat box.")])),
  ("texts", dict(who="Ridgeway Builders", h="A change order, approved before the saw comes back out.", bg="night", lede="Omar opened up the Barnes garage and the header wasn't the only thing that was wet. The wording started with the change order prompt above. The price was already worked out by a person.", msgs=[
    ("wh", "12:50 PM"), ("us", "Hi Mr. Barnes, Joy at Ridgeway. Omar has the header open and found two rotted studs and wet sheathing next to it. Photos coming."), ("me", "Ugh. How bad"),
    ("us", "It's a day's work. New studs and sheathing before the header goes back: $180 in material and five hours at $85, so $605. Here it is to look over. **View and approve**"),
    ("wh", "1:20 PM"), ("me", "Approved. Glad you caught it"), ("us", "Thank you. It pushes the finish back one day, to Friday.")],
    list=["Send an add-on estimate from the open job. Once they approve it, it goes on that job.", "Our CRM can draft the text. A person reads it and presses send. Texting takes the phone line.", "Photos first, price second. Nobody argues with a picture of rot."])),
  ("calls", dict(h="A call it can take while you're on a ladder.", lede="This AI answers our phone line, which is $99 a month on top of the CRM. It listens and writes things down. Renee pushes for a number, and it doesn't give one.", bg="blue", biz="Ridgeway Builders", takes=[
   dict(tab="Sunroom", when="2:35 PM", title="Sunroom on the back of a house", lines=[
     ("ai", "Ridgeway Builders, this is the AI assistant. What are you planning?"),
     ("cl", "A sunroom off the back. Maybe twelve by sixteen. Ballpark, what's that run?"),
     ("ai", "I can't give prices, but I'll make sure the person who can has the details. Who am I speaking with?"),
     ("cl", "Renee Sandlin, in Allen. There's a slab there already, if that helps."),
     ("ai", "It does, I'll add it. Anything else they should know before calling?"),
     ("cl", "The HOA has to sign off, and they meet once a month."),
     ("ai", "Got it. When's a good time to reach you on this number?"), ("cl", "After four, any day."), ("ai", "After four. You'll get a call back from the team, Renee.")],
    msg=[("Caller", "Renee Sandlin, new, Allen"), ("Needs", "Sunroom, about 12 by 16, off the back"), ("Said", "Slab is there. HOA approval needed, they meet monthly. Asked for a ballpark"), ("Call back", "After 4, any day")],
    next="Nate calls at 4:15. The first thing he asks is the date of the next HOA meeting, because that decides everything else.")])),
  ("answer", dict(h="How are contractors using AI?", ps=[
    "**Mostly to write.** Scopes, change orders, emails to a client who's upset, job ads, a checklist for a new lead carpenter. The good uses have one thing in common: you already know the answer and just don't want to type it.",
    "Where it goes wrong is asking it for something you don't know. It'll give you a price per square foot with total confidence, and it's a guess.",
    "## What is the 70/30 rule in AI?",
    "People use it a few ways. The usual one is to let AI do about 70% of a chore and keep the last 30% for a person. On an estimate, that last part is your prices, your quantities and what's behind the wall, so we wouldn't go lower than 30.",
    "## Estimates from photos",
    "We can turn on AI that drafts an estimate from photos. It's an extra setup. The same six checks apply, because a photo doesn't show what's under the tile."],
   box=dict(h="Worth trying this week", li=["Clean up one scope you've already priced", "Compare it line by line with your version", "Write your next change order from the truck", "Turn your closeout habits into a checklist", "Skip it for anything a permit office will read"]))),
  ("calc", dict(k="calls", calls=50, mins=3, people=6, bg="brown", h="Price the phone part.", lede="The writing tools cost from nothing to about $20 a month. Answering calls takes our phone line, and that's the bill on the right.")),
 ],
 faqh="AI on the job, plainly",
 faq=[
  ("Is there a ChatGPT for construction?", "Regular ChatGPT handles scopes, letters and change orders, and the prompts above are written for it. What it can't do is send the estimate, get it signed and tell you it's been sitting for a week. That's our [[/software/contractor-estimating-software|contractor estimating software]]. If somebody sells you a “construction” chatbot, ask what it knows that you didn't type in."),
  ("How much does AI for contractors cost?", "Writing tools run from nothing to about $20 a month. Our CRM is $99 for up to 10 people. Here's an example with numbers we made up: one more $20,000 job closes because the estimate went out the same night, and you keep 20% after your costs. That's $4,000. Nobody can promise you that job, but it shows how few you'd need."),
  ("Can AI do a takeoff from plans?", "There are tools sold for it. Ours doesn't. If you try one, run it on a job you've already built and compare it with what you really bought."),
  ("Will clients care that AI wrote it?", "They care if it's wrong or sounds like a brochure. Read it out loud. If you'd never say it on their porch, change it."),
  ("What does the AI in your CRM do?", "It answers calls and takes a message, and it drafts texts for you to send. Both need the phone line. It can draft estimates from photos if we turn that on. The price and the schedule stay with you. {?The full list is on [[/features/ai-crm-for-small-business|this page]].?}"),
  ("Is it safe to paste in a client's contract?", "Take out names, addresses and payment details first. If you want to know what a clause means, ask your attorney. AI will explain it nicely and may be wrong."),
  ("Which one should I start with?", "Start with the estimate you owe somebody tonight. Draft the scope in a chat tool, check it against the six places above, then send it from our CRM so it can be signed on a phone. For the writing half, our [[/guides/best-ai-tools-for-small-business|list of AI tools and prices]] shows what each one costs.")],
 more=["/software/contractor-estimating-software", "/software/contractor-crm", "/answering/answering-service-for-contractors", "/templates/contractor-estimate-template", "/guides/ai-for-home-services", "/software/remodeling-estimating-software"],
 close=dict(h="Send us an estimate you did at 11 PM.", p="We'll call, look at where the time goes, and send a demo with a job like it already priced, sent and signed."))
