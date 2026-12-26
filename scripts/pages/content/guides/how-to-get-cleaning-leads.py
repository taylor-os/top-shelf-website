P = dict(
 trade="home", acc="150 214 206", want="crm", nav="How to get cleaning leads",
 hub="Messages to send tonight, what each kind of lead costs, and how to turn one clean into every other week.",
 title="How to Get Cleaning Leads, Starting Tonight | Top Shelf",
 desc="How to get cleaning leads in order: people you know, the house next door, offices and rentals, then paid. Messages to copy, real costs, and how to keep every client.",
 hero=dict(kind="scripts",
  h1="How to get cleaning leads: send one of these tonight.",
  lede="Your next client probably knows your last one. Before you spend a dollar on ads, message ten people who've already seen your work or already trust you. Put your names in and copy one. The first set goes from your own phone. Offices and rentals get an email or a visit.",
  price="**Free to copy.** When there's more work than you can hold in your head, our CRM is $99 a month.", note="No form to copy these. We set the CRM up for cleaning before you start. Texting clients from it adds the phone line, $99 a month.",
  scripts=dict(
   fill=[("name", "Your business", "Bright Corner Cleaning"), ("you", "Your first name", "Yvette"), ("first", "Their first name", "Rhoda"), ("town", "Your town", "Richardson"), ("day", "A day with room", "Thursday")],
   groups=[
    ("People you know", [
     ("A client you have now", "Hi {first}, it's {you}. I have room for one more house near you on {day}s. Do you know anybody who's been saying they need help? I'd rather clean for a friend of yours than a stranger."),
     ("Somebody you cleaned for once", "Hi {first}, it's {you} from {name}. It's been a while since we did your place. Want us back before the holidays, or before company comes? I've got {day} open."),
     ("A friend with a big mouth", "Hey {first}, I'm taking on a few more houses in {town}. If anyone asks who cleans, would you give them my number? You don't have to sell me. Just say I show up.")]),
    ("Offices and rentals", [
     ("A property manager, by email or in person", "Hi, I'm {you} with {name}. We do move-out cleans in {town}. I can send photos of every room when we finish, so you know it's ready to show without driving over. Can I price your next empty unit?"),
     ("A real estate agent, by email or in person", "Hi {first}, it's {you} at {name}. When you've got a listing that needs to smell better by Saturday, call me. I'll tell you right away if we can make it."),
     ("A small office, in person", "Hi, I'm {you}. I run {name}, here in {town}. Who takes care of cleaning your office? I'd like to walk through after you close one day and leave a price. Ten minutes.")]),
    ("After the first clean", [
     ("Ask for the regular spot", "Hi {first}, I hope it still smells good in there. We'd be glad to come every other week. I can hold {day} for you, same two people each time. Should I?"),
     ("Ask for the review", "{first}, would you put a few words on Google about today? What you liked, what you didn't. New people want to know who they're letting in the house.")])])),
 body=[
  ("table", dict(h="Work down this list in order.", lede="It starts with free. Don't pay for a lead until you've done the first four.",
   cols=["What it costs", "Do this", "Count on it for"],
   rows=[["1. People who know you", "$0", "Ten messages, like the ones above", "Your first few houses"],
         ["2. The houses beside today's", "$0, or a few cards", "Leave a card with both neighbors: “We're next door every other Tuesday.”", "Short drives, which are worth money"],
         ["3. Google Business Profile", "$0", "[[/guides/how-to-get-my-business-on-google|Claim it]], hide your home address, list your towns, ask for reviews", "People searching right now"],
         ["4. Offices, rentals and agents", "$0 and some walking", "Two visits a week, in person, before lunch", "Steady evening work and move-outs"],
         ["5. A website", "$499 once from us, plus hosting and your web address", "Show the two people who'll be in their house, and ask for bedrooms, baths and pets", "Turning a “maybe” into a request"],
         ["6. Google's Local Services Ads", "You pay per lead, not per click. The price changes by place and job", "Set a small weekly budget and answer every call", "Speed, if you can afford some duds"],
         ["7. Companies that sell leads", "Get their price in writing", "Ask how many other cleaners get the same name", "A slow month, maybe"]],
   note="Google doesn't publish a price for a cleaning lead, so neither do we. Its pages, read December 26, 2026, say house cleaning ads are moving into Google Ads and are still charged by the lead.",
   src=[("Google Business Profile", "https://support.google.com/business/answer/2911778?hl=en"), ("Local Services lead charges", "https://support.google.com/localservices/answer/7195435?hl=en"), ("Local Services moving to Google Ads", "https://support.google.com/google-ads/answer/17213585?hl=en")])),
  ("answer", dict(h="How much should I charge for 5 hours of cleaning?", ps=[
    "**Start from what you need to earn, then add what the day costs you.** Here's an example with made-up numbers. Put yours in.",
    "You want $30 an hour for yourself. Five hours of cleaning plus an hour of driving is six hours, or $180. Supplies are $10 and gas is $15. That's $205 before any profit or tax. Charge $205 and you made a wage. Charge $240 and the business made $35.",
    "Bringing a helper? Five hours in the house is ten hours of work. That's why we'd price the house and not the clock. You get faster by the third visit, and by the hour you'd be paid less for it.",
    "## What a lead cost you",
    "Take everything you spent on ads last month and divide it by the clients who came back a second time. Say you spent $300, ten people called, four had one clean and two of those stayed. Each regular cost you $150. Two visits may cover that. A one-time clean may not."],
   box=dict(h="Ask before you give a price", li=["Bedrooms and bathrooms", "Pets, and how many", "When it was last cleaned well", "Who's home while you're there", "How you get in", "Oven, fridge, inside windows?", "Every week, every other, or once"]))),
  ("texts", dict(who="Bright Corner Cleaning", h="From one clean to every other week.", lede="Josie called at dinner time. She wanted the house done before her parents came. The regular spot got offered the morning after, while the floors still looked good.", bg="night", msgs=[
    ("wh", "Monday, 8:14 AM"), ("us", "Hi Josie, it's Pam at Bright Corner. Nela and Joyce have Thursday at 1 open for a first clean. It takes them about 3 hours. Want it?"), ("me", "Yes please! Two dogs, both friendly"),
    ("wh", "Friday, 9:05 AM"), ("us", "Morning Josie. How does it look? If you'd like to keep it that way, we can do every other Thursday for $165 plus tax. It'd be Nela and Joyce again."), ("me", "Same two people every time?"), ("us", "Every time we can. If one's out sick I'll tell you before the day."), ("me", "Then yes")],
    list=["Hold a real day for them. “Call us when you need us” gets you one clean.", "People care who's in the house. Offer the same team before you offer a discount."])),
  ("story", dict(biz="cleaning", h="Keep the clients you've got, and you need fewer leads.", lede="Bright Corner Cleaning is a sample. Three teams of two, 44 cleans this week. These are the parts that make somebody stay for years.", steps=[
    ("The same team at the same house", "Nela and Joyce have Harriet, Tamsin and Gerald today. You can see at a glance who's where, and drag a visit when somebody calls in sick.", "Schedule"),
    ("How to get in, and what to skip", "Door code 4471. Alarm by the coat rack. Keep the study shut because of the cat. Don't touch the office desk. It's on Colette's page, so a new person knows it too.", "Customers", "open"),
    ("Every kind of price in one list", "An office at $1,358.54 a month, a move-out at $454.65, a first clean at $373.46. The office already got its follow-up.", "Estimates")])),
  ("rows", dict(h="Set these up before the tenth regular.", lede="At nine houses you can remember it all. At fifteen you'll send somebody to the wrong door.", rows=[
    ("One checklist, copied onto every clean", "Write your regular list once and each new clean starts with it. For a first clean or a move-out, add the extra lines on that job. Same for a home's odd rule, like the study door."),
    ("A plan that bills by the month", "You can turn on plans that bill monthly, quarterly or yearly. The visits don't put themselves on the calendar, though. Somebody still books each one."),
    ("Both people on the job", "Assign two or three names to a visit, and each of them sees the address, the door code and the checklist."),
    ("Where each client came from", "Mark it the day they call. In six months you'll know if it was the neighbor cards or the ads.")])),
 ],
 faqh="From people building a client list",
 faq=[
  ("How do I find clients for cleaning?", "Ask the ones you've got, then the houses on either side of them. After that it's Google, small offices and property managers. If you're brand new, clean for two people you know at a fair price and ask each for a review."),
  ("How do I get cleaning clients quickly?", "Tonight: ten messages. Tomorrow: two offices, in person. This week: get your Google listing verified, which can take a few days by itself. Ads are faster still if you can answer every call."),
  ("How do I get leads for free?", "Steps one to four on this page cost time and maybe a few printed cards. The neighbor cards do the most for you, because a second house on the same street saves a drive."),
  ("Should I buy cleaning leads?", "Buy a few and count. Ask what you get back for a wrong number, and whether three other cleaners got the same name. If two regulars don't come out of the first month, stop."),
  ("Can I text everybody who ever called me?", "Not with a sale. The phone industry's own rules want written permission before promotional texts, and federal rules keep sales texts between 8 a.m. and 9 p.m. where the person lives. Send the first set of notes on this page to people you know, one at a time. Use the office and rental ones by email or in person. Before you text a whole list, ask an attorney."),
  ("What if I can't answer while I'm cleaning?", "Call back at lunch, the same day. If that isn't working, our [[/answering/home-services-answering-service|AI receptionist]] can take the message, on a phone line that's $99 more a month. It won't give a price or set a day."),
  ("Do you have software made for cleaners?", "We take our home service CRM and set it up for cleaning before you start: your checklist, your door codes, your people. See [[/software/cleaning-business-software|cleaning business software]].")],
 more=["/software/cleaning-business-software", "/templates/cleaning-estimate-template", "/guides/how-to-get-more-google-reviews", "/web-design/local-business-website", "/software/janitorial-software", "/features/automated-review-requests"],
 close=dict(h="How many of your clients came once?", p="Bring us that list. We'll load it for free, call you, and send a demo set up for cleaning so you can start with the people who already let you in."))
