P = dict(
 acc="246 204 92", want="crm", nav="How to get more Google reviews",
 hub="Three ways to ask, three ways to reply, when to do it, and what Google won't let you do.",
 title="How to Get More Google Reviews: 3 Scripts to Copy | Top Shelf",
 desc="Copy three scripts that ask for a Google review in person, by text and by email. Plus the right moment to ask, what Google bans, and how to stop forgetting.",
 hero=dict(kind="scripts",
  h1="How to get more Google reviews: ask today, like this.",
  lede="Most happy customers would leave one and never think of it. Put your name in, copy a script and send it to the last person you did good work for. Then come back and read when to ask and what Google won't allow.",
  price="**Rather have it sent for you?** Review requests are part of our $99 a month CRM.", note="No form to copy the scripts. Texting customers from the CRM takes the phone line, $99 a month more.",
  scripts=dict(
   fill=[("name", "Your business", "Copperline Plumbing"), ("person", "Your first name", "Kelsey"), ("first", "Customer's first name", "Alan"), ("work", "What you did", "the kitchen faucet"), ("link", "Your Google review link", "your review link")],
   groups=[
    ("Ask", [
     ("In person, before you leave", "{first}, I'm glad {work} worked out. If you've got a minute tonight, would you put a few words on Google about how it went? I'll send you the link so you don't have to hunt for us. Good or bad, I read them."),
     ("By text, the same day", "Hi {first}, it's {person} from {name}. Thanks for having me out for {work} today. Would you tell people on Google how it went? It takes about a minute: {link}"),
     ("By email, for people who don't text", "Hi {first}, thank you for calling {name}. If you have a moment, please share what it was like to work with us on {work}. Other people in town read these before they pick up the phone. Here's the link: {link}. Thanks, {person}")]),
    ("Reply", [
     ("To a good one", "Thank you, {first}. I'll pass this on to everyone who worked on {work}. Call us if anything about it changes. {person}, {name}"),
     ("To a bad one", "{first}, I'm sorry this went wrong. I want to hear what happened and fix what I can. I'm calling you today. {person}, {name}"),
     ("To stars with no words", "Thanks for the rating, {first}. If you ever want to add what we did for you, it helps the next person decide. {person}, {name}")])])),
 body=[
  ("rows", dict(h="When to ask, and when to wait.", lede="The same words work at one moment and flop at another.", rows=[
    ("The minute it works", "Hot water's back, the door goes up, the haircut's in the mirror. Mention the review out loud before you pack up, and people expect the link."),
    ("When the bill is paid", "Money is settled and nobody's arguing about it. This is the easiest moment to hand to software, because the payment can set it off."),
    ("Not with bad news", "If you just told them the unit is finished, or you're coming back Thursday with a part, wait until the job is done."),
    ("One more time, a few days later", "People mean to and forget. A single friendly nudge is fine. After that, leave them be.")])),
  ("table", dict(h="What Google allows and what it doesn't.", lede="Two rules cover nearly every bad idea you'll hear. Don't pay for reviews, and don't ask only the people you know are happy.",
   cols=["OK?", "Why"],
   rows=[["Asking every customer for an honest review", "**Yes**", "You're asking for their opinion, whatever it is"],
         ["Texting or emailing your review link", "**Yes**", "It saves them searching for you"],
         ["Ten dollars off for a review", "**No**", "A discount is payment. So is a gift card, a free add-on or a prize drawing"],
         ["Buying a pack of reviews", "**No**", "They're fake, and you paid for them"],
         ["A survey that sends only happy people to Google", "**No**", "That's picking who gets asked. Send everyone the same link"],
         ["Paying someone to take a bad one down", "**No**", "Money can't be tied to removing a review either"]],
   note="This is our plain-words summary. Google's own page is the one that counts, and it can change, so read it.",
   src=[("Google's policy on reviews and other contributions", "https://support.google.com/contributionpolicy/answer/7400114")])),
  ("answer", dict(h="How can I increase my Google reviews fast?", ps=[
    "**Ask everyone you finished with in the last two weeks, one at a time, by name.** They still remember you. Send ten messages today, ten tomorrow, and mention the job in each one.",
    "Then make it part of closing a job, the same as sending the bill. A burst gets you a good week. The habit gets you a profile where the newest review is always recent, and that's what a nervous customer looks for.",
    "## What if a bad one shows up?",
    "It will. Reply the same day, short and calm, and then pick up the phone. You're writing for the next person who reads it. If a review breaks Google's rules you can report it, but one that's only unhappy will probably stay."],
   box=dict(h="Ten minutes, right now", li=["On a computer, open your Google profile, then Read reviews, then Get more reviews", "Copy the link and save it in your phone's notes", "Text it to yourself and check that it opens", "List the last ten people you did work for", "Send the first three before lunch"]))),
  ("story", dict(biz="plumbing", h="Stop relying on your memory.", lede="Asking is easy. Asking on a day with eight jobs is what falls apart. Copperline, a made-up plumbing company, lets the paid bill do it.", steps=[
    ("The job is on the board", "Rosa Limon's shower valve is Kelsey's 9:30. When it's done, there's a button on the job to send your review link.", "Jobs"),
    ("The bill gets paid", "Alan Whitfield paid $318.75 for a kitchen faucet, from a text.", "Invoices"),
    ("The request goes", "Flip this switch and customers get asked when the bill is paid, the easy ones and the grumpy ones. Nobody's asked twice in 90 days.", "Automations")])),
  ("calc", dict(h="What it costs to have it handled.", lede="Review requests go by email at this price. Add the phone line and they go by text.", people=3)),
 ],
 faqh="Google review questions, answered straight",
 faq=[
  ("How do I get 1,000 reviews on Google?", "Slowly. At four a week it takes nearly five years. At ten a week it's about two. Big counts belong to places with a lot of customers. Aim to pass the shops that show up next to you, and keep a fresh one on top."),
  ("Is it legal to buy Google reviews?", "No. In the US a Federal Trade Commission rule bans buying or selling fake reviews, and a court can fine you if you knew. Google can take them down, too. It's a bad trade for something you can get by asking."),
  ("Can I ask past customers for a review?", "Yes, and the recent ones are the best to ask, because they still remember the job. By hand, work back through the last two weeks. In our CRM for home service companies you can ask everyone from the last 30 days, up to 50 people at a time."),
  ("Can I ask customers to give five stars?", "Ask for an honest review and leave the number to them. “Would you tell people how it went” gets better words than “please give us five stars,” and it doesn't sound desperate."),
  ("Does the CRM answer reviews for me?", "No. You reply on Google yourself, and the three replies up top will get you started. The CRM's part is making sure everyone gets asked."),
  ("Do I need Podium or Birdeye for this?", "Not for one location that mostly wants to ask. Our CRM does the asking for $99 a month and runs your customers, schedule and invoices, too. With many locations, look at theirs next to ours. We price both: [[/alternatives/podium-pricing|Podium]] and [[/alternatives/birdeye-pricing|Birdeye]]."),
  ("Does it work for a salon?", "Yes. In our [[/software/spa-software|salon and spa setup]], the request goes after a paid visit to any client you can text or email. You add your Google link once.")],
 more=["/alternatives/birdeye-alternative", "/features/crm-for-service-business", "/alternatives/podium-alternative", "/features/crm-with-invoicing", "/guides/how-to-get-plumbing-leads", "/software/home-service-crm"],
 close=dict(h="Who did you do good work for this week?", p="Send them a script first. If you'd like the next hundred to go out without you, we'll show you how it's set up on your own jobs."))
