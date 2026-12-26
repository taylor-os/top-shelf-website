P = dict(
 trade="roofing", acc="224 128 92", want="crm", nav="How to get roofing leads",
 hub="Work the street you're on, then the storm, then the people who send roofs. Door scripts and honest costs.",
 title="How to Get Roofing Leads From the Street You're On | Top Shelf",
 desc="How to get roofing leads in order: neighbors of today's job, storm streets, realtors and managers, then paid. Door scripts to copy, what each costs and how to track it.",
 hero=dict(kind="app", biz="roofing", tab="Jobs",
  h1="How to get roofing leads from the roof you're on.",
  lede="A tear-off is loud, and everyone on the block looks up. So start with the houses around the Marlow job, then the streets the hail crossed, then the people who send roofers work every month. Paid leads come last.",
  price="**The CRM is $99 a month** for up to 10 people, and we set it up for roofing. Knocking on a neighbor's door costs nothing."),
 body=[
  ("steps", dict(h="Three free ones while the dumpster's there.", steps=[
    ("Knock where they can see you", "Both sides, the three across the street and the one behind. Add each address as a customer and tag it with the street name. “Maybe in the spring” is worth keeping, and nobody remembers it in spring without a list."),
    ("Take the photos a neighbor would want", "Bad decking, the new ice and water shield, the finished ridge. They stay on the job in the CRM, and the best two go on your Google profile that night."),
    ("Ask for the review after the nail sweep", "The yard's clean and they're relieved. Send your Google link from the finished job in one tap. The next door you knock on will look you up before calling back.")])),
  ("scripts", dict(h="What to say at the door, and in month three.", lede="Put your own names in. Say them out loud once before you're standing on a porch.", bg="brown", scripts=dict(
    fill=[("name", "Your company", "Highline Roofing"), ("you", "Your name", "Brent"), ("street", "The street", "Birch Hollow")],
    groups=[
     ("At the door", [
       ("Next to a job", "Hi, I'm {you} with {name}. We're doing the roof two doors down, so sorry about the noise. While the ladder's here I can take pictures of yours and show you what I see. If it's fine, I'll tell you it's fine."),
       ("After hail", "Hi, {you} with {name}. Hail came through {street} on Tuesday. I'm not here to sell you a roof today. I can photograph every slope and send you the pictures, and you decide if it's worth calling your insurance company."),
       ("Nobody home", "We're replacing a roof on {street} this week. If you'd like photos of yours while we're here, call and ask for {you}. {name}. No charge for looking.")]),
     ("People who send roofs", [
       ("A realtor", "Hi, it's {you} at {name}. When an inspection report comes back with a roof on it, send me the address. You'll get photos and a written price you can put in front of the other side, and I'll tell you if it can wait."),
       ("A property manager", "Hi, {you} from {name}. I'd like to photograph the roofs you look after and give you a list, worst first. Use it for next year's budget even if you never call me."),
       ("An insurance agent", "Hi, I'm {you} with {name}. When a customer isn't sure whether to file, I'm happy to take pictures so they can decide. I won't tell them what's covered. That's between them and you.")]),
     ("Weeks later", [
       ("Waiting on the adjuster", "Hi, it's {you} at {name}. Any date from the adjuster yet? I can be there with the inspection photos if that helps."),
       ("Big estimate, no answer", "Hi, {you} at {name}. A roof is a lot of money, so no rush. Is it the price, the color or the timing you're stuck on? I can help with all three."),
       ("They picked someone else", "Thanks for telling me. If anything looks off after the first big rain, call and I'll come look. {you}, {name}.")])]))),
  ("answer", dict(h="How much do roofers pay for leads?", ps=[
    "**Work it out per signed roof, because the price per name hides everything.** Take what you spent in a month, add the hours, and divide by the roofs you signed from it.",
    "An example with easy numbers: you spend $2,000 and get 20 names. Eight let you on the roof and one signs. That roof cost $2,000 to sell. If your profit on it was $3,500, you kept $1,500. If two had signed, you'd keep $5,000 from the same bill.",
    "We couldn't find a lead price we'd trust enough to print. It moves with your town, the season and the last storm. Get a written quote and run it through that sum.",
    "## Getting two instead of one",
    "Call sooner, show photos and keep asking. The [[/software/roofing-crm|roofing CRM]] sends one follow-up by itself three days after an estimate. Claims need a person checking in for months, which is why the third tab above exists."],
   box=dict(h="Ask a lead company", li=["How many other roofers get this name?", "Do they know they asked for a roofer?", "What do I get back for a wrong number?", "Can I pick zip codes and roof type?", "Can I stop next month?", "Who keeps the list if I leave?"]))),
  ("story", dict(biz="roofing", h="Don't lose Henry between the hail and the check.", lede="Highline Roofing is a sample. The hole it's plugging is one most roofers have.", steps=[
    ("Fourteen photos by 9:30", "Brent has Henry Voss at 8:00, Janet Pruett's leak at 10:00 and the Oakmont HOA clubhouse at 12:00. In a storm week that's how it goes: look, photograph, next driveway. Photos save to each job from his phone.", "Schedule"),
    ("Two roofs on one estimate", "32 squares at $17,840, or impact rated shingles at $21,300. Henry can open it, think it over at home and approve either one from the link. A follow-up went out on Monday.", "Estimates", "open"),
    ("The list to work on a rainy day", "Henry, Raul Mendez and the bookstore's flat roof add up to $41,690. Call these three before you spend a dollar on new names.", "Estimates", "Waiting on customers"),
    ("Then around the block again", "The Marlow deposit is in, $5,000 by card. That's one more street with neighbors on both sides who watched the whole thing.", "Invoices")])),
  ("table", dict(bg="night", h="What each kind of roofing lead costs.", lede="Free first. We don't sell leads, so we've no reason to talk you into them.",
   cols=["You pay", "It takes", "How our CRM helps"],
   rows=[["Neighbors of a job", "$0", "An hour on foot. Ask your city if you need a permit to knock", "Tag by street, and see who said later"],
         ["Old customers", "$0", "One friendly note after a storm", "Email everyone with a tag at once. Texts need the phone line"],
         ["Realtors and property managers", "$0 and some ladder time", "Answering the same day, since they have a closing date", "One customer can hold many addresses"],
         ["Google Business Profile", "$0 to claim and manage", "New photos and steady reviews", "One tap to ask for the review"],
         ["Your own website", "$499 once from us, plus hosting and your web address", "Photos of your roofs and a storm check form", "[[/web-design/roofing-web-design|The form]] lands as a request"],
         ["Ads and lead companies", "Whatever they quote you. Get it in writing", "Someone who calls back while they're still on the porch", "Mark where each customer came from, then read the report"]],
   note="Google's pages were read December 26, 2026. Top Shelf is our own company.",
   src=[("Google, adding or claiming a business", "https://support.google.com/business/answer/2911778?hl=en"), ("Google, showing up on Maps and Search", "https://support.google.com/business/answer/7039811?hl=en")])),
 ],
 faqh="More on finding roofs",
 faq=[
  ("How much does it cost to get roofing leads?", "From nothing to more than the job pays. Knocking, referrals and a Google Business Profile cost time. A website from us is $499 once, plus hosting. For anything you buy by the name, count the signed roofs and divide."),
  ("How can I purchase leads for roofing jobs?", "Companies sell them by the name, by the call or by the month. Start small, with one zip code, for one month. Mark that company as the source on each customer, and at the end you'll know how many became roofs."),
  ("How do I get leads for free?", "Start within sight of your current job. After that, call ten past customers and ask who they know with an old roof. Then claim your Google listing and add photos every week you work."),
  ("What should I do the day after a hailstorm?", "Get every call answered. Storm callers are mostly strangers, and one who hangs up on your voicemail is gone. With our phone line, $99 a month on top of the CRM, an [[/answering/answering-service-for-contractors|AI receptionist takes the message]] when you can't and you call back. Then group the inspections by street."),
  ("How long should I follow up on an insurance job?", "Until they have a roof or tell you no. That can be months. Tag them, check in every couple of weeks, and offer to meet the adjuster. Leave the coverage questions to the homeowner and the insurance company."),
  ("Should I offer to cover the deductible?", "No. In Texas it's against the law, and other states have similar rules. Compete on photos, a clear estimate and showing up when you said."),
  ("What if I'm just starting out?", "Do repairs. Pipe boots and lifted shingles get you on roofs, into photos and onto a list of people whose shingles are ten years old. Use our [[/templates/roofing-estimate-template|free roofing estimate]] so the price looks as good as the work.")],
 more=["/software/roofing-crm", "/web-design/roofing-web-design", "/templates/roofing-estimate-template", "/answering/answering-service-for-contractors", "/guides/how-to-get-plumbing-leads", "/guides/how-to-get-hvac-leads"],
 close=dict(h="How many estimates do you have out right now?", p="If you had to guess, that's the place to start. We'll call, load your list and send a demo with your open roofs on one screen."))
