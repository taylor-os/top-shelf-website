P = dict(
 trade="hvac", acc="238 176 92", want="crm", nav="How to get HVAC leads",
 hub="A year of HVAC leads by season, with the message to send in each one and what it costs.",
 title="How to Get HVAC Leads in Every Season, With Costs | Top Shelf",
 desc="How to get HVAC leads by season: tune-ups before the heat, no-cool calls you can handle, plans in fall, old systems all year. Messages to copy and what each one costs.",
 hero=dict(kind="app", biz="hvac", tab="Customers",
  h1="How to get HVAC leads before the first hot day.",
  lede="In July the phone rings without your help. The weeks that hurt are in March and October, and the leads for those are already in your customer list: every furnace, every condenser, every install year. Joan's is from 2017.",
  price="Writing to people you know costs about nothing. **The CRM that holds the list is $99 a month** for up to 10 people."),
 body=[
  ("table", dict(h="An HVAC year, and where the work hides in it.", lede="Each part of the year has its own kind of lead. Chasing the wrong kind is how you end up paying for ads during a heat wave.",
   cols=["What the phone does", "Go after", "What it costs"],
   rows=[["Late winter to spring", "It goes quiet", "AC tune-ups, starting with the oldest systems on your list", "$0 to email them from the CRM"],
         ["First hot week to August", "No cool, all day", "Nothing new. Answer, sort and keep the names you can't get to", "$99 a month for the phone line, on top of the CRM"],
         ["September and October", "Quiet again", "Heat tune-ups, service plans, and every replacement quote left from summer", "$0, same list"],
         ["First freeze to January", "No heat", "Daycares, offices and landlords who can't wait. They're next year's contracts", "Your time on the call back"],
         ["Any slow Tuesday", "Nothing", "Photos and reviews on Google, and a website that names your towns", "Google is $0. [[/web-design/hvac-web-design|Our websites]] are $499 once, plus hosting"]],
   note="Google's pages were read December 26, 2026. Top Shelf is ours.",
   src=[("Google, add or claim your business", "https://support.google.com/business/answer/2911778?hl=en"), ("Google, manage your profile", "https://support.google.com/business/answer/7039811?hl=en")])),
  ("story", dict(biz="hvac", h="Your techs have been collecting leads all year.", lede="They read the data plate on every unit they touch. At Northpoint Air, our sample company, that goes somewhere useful.", steps=[
    ("The age is on the record", "Joan Ellery has a Carrier gas furnace from 2017 and takes a 16x25x4 filter. We add those fields at setup, and model number if you want it. Find everyone past ten years and tag them.", "Customers", "open"),
    ("Every tune-up is a look at the next system", "Tess is at Sam Okafor's at 8:00 for two of them, then Hal Jennings at 12:00. Give her two extra minutes at each to write down what's getting old.", "Schedule"),
    ("The quotes you already drove out for", "Four are open, $23,840 in all. Kevin Park has three choices for a replacement AC and hasn't picked. Phone him before you phone a lead company.", "Estimates", "Waiting on customers"),
    ("Proof from a cold house", "Ben says Andre found a bad reversing valve, showed him the part and had them warm by lunch. That's better than any ad copy, and asking for it takes one tap.", "Reviews")])),
  ("rows", dict(h="When it's 101 and everybody calls at once.", lede="A no-cool spike hands you more leads than you can run. These six habits decide how many you still have in September.", rows=[
    ("Ask the same four things", "Who's in the house, is the unit running at all, how old is it, and has the filter been changed. Now you can put the list in order."),
    ("Plan customers go first", "Say so when you sell the plan. The heat wave then does your selling, because the neighbor on day three will ask how to get on it."),
    ("Offer a window you'll keep", "“Thursday, 1:00 to 3:00” holds better than “as soon as we can.” The day-before reminder goes out by itself."),
    ("Tell them Andre's coming", "With the phone line, he taps On my way and they get a text. People stop calling the office to check, and your line opens up for the next no-cool."),
    ("Let something else pick up", "Heat wave callers are often new, and a new caller who gives up leaves you no name. While Dana's on one call, the AI receptionist can take another and write down the symptom. See [[/answering/hvac-answering-service|those calls written out]]."),
    ("Keep the ones you turned away", "Some will find another company. Save them anyway, with a tag. In October they're people who know your name and own an air conditioner that just failed them.")])),
  ("scripts", dict(h="Send the right one for the weather.", bg="night", lede="Change the blanks once. With the CRM you can email one to everybody who has a certain tag, up to 1,000 at a time. Sending by text takes the phone line, $99 a month more.", scripts=dict(
    fill=[("name", "Your company", "Northpoint Air"), ("price", "Your tune-up price", "$129"), ("tech", "A tech they'll know", "Andre")],
    groups=[
     ("Before it's hot", [
       ("To regulars", "Hi, it's {name}. We're booking AC tune-ups before the first hot week. It's {price}, and {tech} can show you what's wearing out. Which works better for you, mornings or afternoons?"),
       ("To systems past ten years", "Hi, {name} here. Your AC is past its tenth birthday. It may have years left. We'd like to check it in April, while there's time to plan, instead of in July when there isn't. Want us to come by?")]),
     ("Heat wave", [
       ("To someone waiting", "Hi, it's {name}. You're on our list and we haven't forgotten you. While you wait: switch the system off if there's ice on the line, check the filter, and close the blinds. We'll let you know when {tech} is headed over."),
       ("When you can't get there", "We're full through Friday and I don't want to leave you hot. If you find someone sooner, take it. If you'd like, I'll put you down for a fall check so this doesn't happen again. {name}")]),
     ("Fall", [
       ("Tune-up plus a plan", "Hi, {name} here. Heat tune-ups are {price}. Or go on the plan: two visits a year, and you're at the front of the line when it's 101 again. Want me to send the details?"),
       ("The quote from summer", "Hi, it's {name}. In August we priced a new system for you and patched the old one. How's it holding up? If you'd still like to replace it, this is a calmer time to do it.")]),
     ("First freeze", [
       ("To landlords and offices", "Hi, {name} here. First freeze is on the way. If you'd like {tech} to run the heat in each unit now, reply with the addresses and we'll set a day."),
       ("To everyone else", "Hi, it's {name}. Try your heat this week, before you need it. If the air stays cold or the unit won't start, call us and we'll get you in ahead of the freeze.")])]))),
  ("answer", dict(h="How much do HVAC leads cost, and which are worth it?", ps=[
    "**Judge a lead by the work it brings over a few years.** A tune-up barely pays for the truck. The same house may need a new system in three summers, and it's far more likely to buy from the company that's been in the attic twice.",
    "So split your sum in two. For repair leads, divide the month's bill by jobs won, and compare that with what one repair leaves you. For replacement leads, count signed installs. A source that sends cheap repairs and never an install is a different thing from one that sends two installs a year.",
    "We haven't printed a going rate for bought leads because we don't have one we'd trust. Ask for a quote in writing, by zip code and by season. Expect it to change in June.",
    "## The lead you don't buy twice",
    "A service plan. You sell it once, it bills monthly, quarterly or yearly, and it puts you in the house. In our CRM you switch plans on yourself. The bill or the saved card runs on schedule, and your office books the visits."],
   box=dict(h="Mark these on every new customer", li=["How they found you", "System type, brand and model", "Install year", "Filter size", "Own or rent", "Whether they said yes to a plan"]))),
  ("calc", dict(h="Set it to your July crew.", bg="brown", lede="The summer helper counts as a person if he logs in. Up to ten of you, the CRM stays at $99.", people=7, on=["phone"])),
 ],
 faqh="HVAC owners ask",
 faq=[
  ("What is the $5,000 rule in HVAC?", "Multiply the system's age by the repair price. Over $5,000, think about replacing it. A 12-year-old unit with a $500 repair comes to $6,000, so you'd price both. It's a rough guide for the talk at the kitchen table, and it only works if you know the age."),
  ("How much do HVAC companies pay for leads?", "Whatever they agreed to, and it varies by city and month. The number to know is yours: total spent on one source, divided by jobs won from it. Our CRM records how each customer found you and has a report for it."),
  ("How do you make $100,000 in HVAC?", "In sales, $100,000 over 48 working weeks is about $2,083 a week. At a $350 ticket that's six jobs a week. Keeping $100,000 for yourself takes far more, once you've paid for trucks, parts and people. Installs and plans get you there faster than more small repairs."),
  ("How do I get HVAC leads with no money?", "Email your past customers, call back old quotes and claim your Google listing. New with no list? Ask the plumbers and electricians you know who they send people to for air, and send them work too."),
  ("When should I send tune-up messages?", "A month before the weather turns, so roughly March for cooling and September for heat where we are in North Texas. Send to a hundred, fill those spots, then send the next hundred."),
  ("Can people book a tune-up on my website?", "They send a request with the day they'd like, and your office sets the time. It lands in the CRM as a request with their name on it. More on that in [[/software/crm-for-hvac|CRM for HVAC]]."),
  ("Should I run ads in a heat wave?", "Only if you have an empty truck. If you're booked through Friday, you'd be paying for calls you'll turn away. Move that money to March.")],
 more=["/software/crm-for-hvac", "/answering/hvac-answering-service", "/web-design/hvac-web-design", "/software/hvac-software", "/guides/how-to-get-plumbing-leads", "/guides/how-to-get-more-google-reviews"],
 close=dict(h="What does your March look like?", p="Tell us how many customers you have and what you know about their systems. We load the list for free, add the fields, and send you a demo."))
