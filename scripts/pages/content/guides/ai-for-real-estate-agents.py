P = dict(
 trade="realestate", acc="214 162 190", want="crm", nav="AI for real estate agents",
 hub="Prompts for listings, first replies and follow-up, and the phrases that can get you in fair housing trouble.",
 title="AI for Real Estate Agents: Prompts Worth Using | Top Shelf",
 desc="AI for real estate agents without the hype: prompts to copy for listing copy, first replies and follow-up, plus the fair housing wording to catch before you post.",
 hero=dict(kind="scripts",
  h1="AI for real estate agents: three jobs, ready to paste.",
  lede="Listing copy, the first reply to a lead, and the follow-up you keep meaning to send. Put in your own house and paste a prompt into ChatGPT, Claude or Gemini. Free versions will do. Read the result before anyone else does.",
  price="**$99 a month** for our real estate CRM, for you and up to 9 others. The prompts are free.", note="No form to copy these. Texting clients from the CRM adds the phone line, $99 a month.",
  scripts=dict(
   fill=[("house", "The address", "9032 Mesquite Hollow"), ("facts", "Facts you've checked", "3 bedrooms, 2 baths, 2,212 square feet, one story, flex room by the entry"), ("price", "Price", "$535,000"), ("best", "What you'd point at first", "the covered patio and the light in the kitchen"), ("lead", "Who wrote in", "Grace"), ("ask", "What they asked", "is the flex room big enough for an office")],
   groups=[
    ("Listing copy", [
     ("Write the first draft", "Write a home listing under 120 words for {house}, priced at {price}. Use only these facts: {facts}. Start with {best}. Describe the property and never the buyer. Don't say who it's perfect for. Don't mention schools, churches, safety or the kind of people nearby. If a fact is missing, leave a blank for me."),
     ("Make it check itself", "Read the listing you just wrote like a fair housing trainer. Quote any words about race, color, religion, sex, disability, children or families, or where people come from, even as a compliment. Then list each fact that wasn't in what I gave you."),
     ("Shorter, for a post", "Cut that to 40 words for a social post. Keep the price and {best}. One plain sentence at the end about how to ask for a showing. No exclamation points.")]),
    ("First reply", [
     ("Answer the question asked", "{lead} wrote in about {house} and asked: {ask}? Write a three-sentence text from me. Answer from these facts if you can: {facts}. If the answer isn't there, say I'll measure it today. End by offering one time to see it."),
     ("When you don't know them yet", "Write a two-sentence reply to {lead}, who saw {house} online. Ask one thing only: when they'd like to move. Friendly, no sales talk, no emoji.")]),
    ("Follow-up", [
     ("After a showing", "{lead} toured {house} two days ago and I haven't heard back. Write a short text asking what they'd change about it. Don't push. I want to learn what to show them next."),
     ("Gone quiet for a month", "{lead} asked about {house} a month ago and went quiet. Write two sentences that ask whether they're still looking, and make it easy to say no."),
     ("News for a seller", "Turn my notes into an update for the owner of {house}: showings this week, what people said, and what I suggest next. Keep the bad news in. My notes are:")])])),
 body=[
  ("table", dict(h="The nice phrase that breaks the rule.", lede="Federal law bans housing ads that show a preference by race, color, religion, sex, disability, family status or national origin. AI learned to write from old listings, so it reaches for these.",
   cols=["Why it's a problem", "Say this about the house"],
   rows=[["“Perfect for young families”", "It picks a buyer by family status. The National Association of REALTORS® flagged this one by name", "Three bedrooms on one hall, fenced yard"],
         ["“Quiet, mature community”", "It can tell families with children they aren't wanted. NAR flagged this one too", "Last house on a cul-de-sac"],
         ["“Walk to St. Mark's”", "Naming a house of worship can read as a preference", "Half a mile to the trail and the library"],
         ["“Great bachelor pad”", "The Justice Department has argued in court that wording like it shows a preference", "One bedroom, a garage and very little yard to mow"],
         ["Choosing who sees the ad", "The rule covers where an ad runs and who's kept from seeing it, as well as the words", "Aim by place and price, and ask your broker before you let software pick people"]],
   note="Read December 26, 2026. This is general information, not legal advice. We found no official list of banned words, so ask your broker about anything you're unsure of.",
   src=[("Fair Housing Act, section 3604", "https://www.law.cornell.edu/uscode/text/42/3604"), ("Advertising rule, 24 CFR 100.75", "https://www.law.cornell.edu/cfr/text/24/100.75"), ("NAR on brokers and AI, October 23, 2026", "https://www.nar.realtor/news/real-estate-news/technology/faster-cheaper-riskier-what-brokers-should-know-before-putting-ai-to-work"), ("Justice Department brief", "https://www.justice.gov/sites/default/files/crt/legacy/2012/07/10/miamivalleybrief.pdf")])),
  ("answer", dict(h="What is the best AI to use for real estate agents?", ps=[
    "**For writing, whichever chat tool you already have open.** ChatGPT, Claude and Gemini can all do every prompt above, and each has a free version. Don't buy one with “real estate” in the name until you've used a plain one for a month.",
    "The paid versions run about $20 a month. ChatGPT Plus is $20 and Claude Pro is $20, or $17 a month if you pay for the year. We read both prices on December 26, 2026. More on those in [[/guides/best-ai-tools-for-small-business|our list for small businesses]].",
    "**For meetings and long calls,** a note taker saves typing. Tell everyone they're being recorded and get a yes first. Your broker will know the rule where you work.",
    "**For photos,** be careful. If AI adds furniture, say so. If it removes a power line, you've changed the house.",
    "NAR's advice comes down to this: a person looks over every listing, ad and email before it goes out. “The software wrote it” won't get you out of anything."],
   box=dict(h="Don't paste these in", no=True, li=["A client's income or loan papers", "Why the seller has to move", "The lowest price they'd take", "Anyone's phone number or email", "The lockbox code", "The contract, unless your broker says it's fine"]))),
  ("story", dict(biz="real-estate", h="A good reply is no use if you forgot to send it.", lede="Elena Marsh is an agent we made up. Her CRM isn't clever about words. It remembers who's waiting, which is where most agents lose people.", steps=[
    ("Fourteen names before coffee", "Diane has an offer due at 6 PM. The Sorensens have to decide on repairs. Grace wants a call about last night's question. It's a list, and it's in order.", "Today"),
    ("The dates AI shouldn't guess", "Option period, loan approval, closing. Put in a Texas resale contract and it works out the deadlines. You check them against the paper.", "Deals"),
    ("What to tell the AI about a buyer", "The Burkharts want one story, a study and a patio, up to $650,000. Copy that into the follow-up prompt and leave their name out. The message comes back about them and nobody else.", "Contacts", "open")])),
  ("rows", dict(h="Four things to keep doing yourself.", bg="slate", lede="AI will try all four, and it'll sound sure of itself.", rows=[
    ("Pricing a house", "It hasn't seen the kitchen, or the neighbor's boat. Use your comps and your own eyes."),
    ("Reading a contract to a client", "It can miss a line that matters. Your broker or an attorney explains contracts."),
    ("Talking about schools or crime", "Send people to the source and let them judge. Once it's in your words, it's your problem."),
    ("Bad news", "Low offer, failed inspection, loan fell through. They hired you for this call. Make it.")])),
  ("calc", dict(k="calls", calls=40, mins=3, people=2, bg="brown", h="AI that answers when you're at a showing.", lede="The writing tools don't pick up a phone. Ours does, on the $99 phone line. It says it's an AI and takes the name, the question and a good time to call back. It won't quote, advise or set a showing.")),
 ],
 faqh="Agents and AI",
 faq=[
  ("How can a real estate agent use AI?", "Start with writing you already do: the listing, the first text, the seller update. Then use it to pull a to-do list out of your messy notes. Skip anything that gives a client a number or a legal answer."),
  ("What would I use a CRM for if AI writes everything?", "To know who gets the message. ChatGPT can write a lovely note to a buyer, but it won't tell you she toured Saturday and hasn't heard from you. The CRM keeps the client, the showing, the contract dates and your next call in one place."),
  ("Can AI help me get more real estate leads?", "It can write the message. You still choose who gets it, so begin with people you've already helped before you pay for new names. A birthday or a home anniversary is reason enough to call. Give each of them a next-call date in the CRM and work through a few a day."),
  ("Do I have to tell clients I used AI?", "Ask your broker, because your brokerage may have a rule. Either way, the listing has your name on it and you answer for every word."),
  ("Does your CRM write listings for me?", "No. Use the prompts here. If you have the phone line, it can draft a text reply for you to fix and send. The [[/software/crm-for-real-estate-agent|real estate CRM]] is for keeping track of clients, showings and contract dates."),
  ("Will it follow up with leads by itself?", "It tells you who to call and when, and you make the contact. For agents, messages that send themselves are off when you start. If leads reach you by the hundred and you want emails that go out alone, compare us with [[/alternatives/follow-up-boss-pricing|Follow Up Boss]]."),
  ("Is it connected to the MLS?", "No. You put in your own listings. It'll match your buyers to those, and not to everything on the market.")],
 more=["/software/crm-for-real-estate-agent", "/software/real-estate-transaction-management-software", "/answering/real-estate-answering-service", "/guides/best-ai-tools-for-small-business", "/web-design/realtor-website-builder", "/features/ai-crm-for-small-business"],
 close=dict(h="Who's still waiting for a reply from you?", p="Scroll your texts and find the oldest one. We'll call you, then send a demo with your kind of clients in it, so you can see where that name would have been."))
