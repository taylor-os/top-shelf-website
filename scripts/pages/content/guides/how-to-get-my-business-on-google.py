P = dict(
 acc="142 188 240", want="website", nav="How to get your business on Google",
 hub="The free listing in six steps, how Google checks you're real, and what gets a listing taken down.",
 title="How to Get My Business on Google, Step by Step | Top Shelf",
 desc="How to get your business on Google for free: what to type, how Google checks it's really you, what gets a listing suspended, and words you can copy for your profile.",
 hero=dict(kind="scripts",
  h1="How to get my business on Google, free, in six steps.",
  lede="Go to business.google.com/add, sign in and type your business name. That's the door. Before you walk through it, fill in the boxes here. You'll have your description and your first replies ready to paste.",
  price="**$499 one time** for a website your listing can point to, and you own it. The listing itself is free.", note="No form to copy these. When you want the website, fill out the short one and we'll call you to talk it through.",
  scripts=dict(
   fill=[("name", "Your business", "Fix-It Frank"), ("work", "What you do", "doors, drywall, shelves and small repairs"), ("town", "Your main town", "Garland"), ("near", "Towns nearby", "Mesquite and Rowlett"), ("days", "When you work", "Monday to Friday, 8 to 5"), ("you", "Your first name", "Frank")],
   groups=[
    ("Your description", [
     ("Plain", "{name} does {work} in {town}, and we drive to {near} too. We work {days}. Call and {you} will ask what's wrong, tell you if it's a job for us, and give you a day."),
     ("If you're brand new", "{name} is a new business in {town}. {you} is the one who shows up. The work: {work}. You'll get a price before anything starts. We're out {days}, in {town}, {near}."),
     ("If people come to you", "Come see us in {town}, {days}. {name} handles {work}. No appointment? Call first and we'll tell you how busy it is.")]),
    ("Your first review", [
     ("To an old customer", "Hi, it's {you} from {name}. I finally put us on Google and there isn't one review yet. Would you write a line or two about the work I did for you? Say it how it was. Here's the link:"),
     ("Your reply", "Thank you. You're the first one on here, and I won't forget it. {you}, {name}")]),
    ("If someone else has it", [
     ("To an old web person", "Hi, this is {you}, the owner of {name}. Our Google Business Profile is under your account. Please approve the ownership request I sent through Google, and tell me when it's done. Thanks for setting it up."),
     ("To an old partner", "Hi, it's {you}. The Google listing for {name} is still in your login. I've sent a request to take it over. Could you approve it this week? It only moves the listing, nothing else of yours.")])])),
 body=[
  ("rows", dict(h="Six steps, in the order Google asks.", lede="Set aside half an hour. Have your phone, your exact business name and the address where you're really based.", rows=[
    ("1. Look yourself up first", "Search your name on Google Maps. If a listing is already sitting there, open it and choose the option to claim it. Making a second one causes trouble later."),
    ("2. Not there? Add it", "Go to business.google.com/add. Use a Google account the business owns. Don't use your nephew's."),
    ("3. Type the name on your truck", "Exactly that, with nothing added. “Fix-It Frank” is right. “Fix-It Frank, Best Handyman in Garland” breaks Google's name rules."),
    ("4. Choose what you are", "Pick from Google's own list of categories and take the closest true one. You can't make one up."),
    ("5. Say where you work", "If customers don't come to you, hide the street address and list towns or zip codes instead. You can have up to 20. Google wants them within about two hours' drive."),
    ("6. Prove it's you", "Google offers you one or more ways to verify. Do it that day, and don't change your name, address or category while you wait.")])),
  ("table", dict(h="How Google checks that you're real.", lede="You don't get to choose from the whole list. Google decides which of these to offer you.",
   cols=["What happens", "Don't trip on this"],
   rows=[["Video you record", "On your phone, at least 30 seconds, one take with no cuts. If you go to customers, show a street sign, your tools, and proof you run the place, like opening your lettered van with the key", "Keep bank numbers, tax numbers, ID and other people's faces out of it"],
         ["Phone or text", "A code comes to the business number", "Be next to that phone when you ask for it"],
         ["Email", "Google emails the address shown on your screen, and you follow the steps in it", "Make sure somebody still reads that inbox"],
         ["Live video call", "You show a person the same things as they talk to you", "It only runs during your posted hours, and you have to be at your business"],
         ["Postcard", "A code comes in the mail, usually within 14 days. It stops working after 30", "Don't ask for a second card. That kills the first code"]],
   note="Google says a review takes up to 5 business days, and sometimes longer. All of this was read on Google's help pages on December 26, 2026.",
   src=[("Ways to verify", "https://support.google.com/business/answer/7107242?hl=en"), ("Verify with a video", "https://support.google.com/business/answer/14271705?hl=en"), ("Add or claim your profile", "https://support.google.com/business/answer/2911778?hl=en"), ("Service areas and hidden addresses", "https://support.google.com/business/answer/9157481?hl=en"), ("Name and address rules", "https://support.google.com/business/answer/3038177?hl=en"), ("Why listings get suspended", "https://support.google.com/business/answer/13762416?hl=en"), ("Appeal a suspension", "https://support.google.com/business/answer/4569145?hl=en")])),
  ("answer", dict(h="What gets a Google listing suspended?", ps=[
    "**Google lists a few reasons outright:** a P.O. box used as the address, a pattern of broken rules on the account, or a linked Google account that's already restricted. If Google decides you aren't at the address you gave, the listing gets turned off too.",
    "A string of extra words in the name breaks the rules as well. So do a tagline, a phone number, a web address, your hours, or a town you've stuck on the end.",
    "The virtual office is the one that surprises people. It's allowed only if your own staff are there during the hours you post. If you work out of your garage, say so honestly by hiding the address.",
    "## If yours goes down",
    "Fix whatever is wrong first. Then use Google's appeals tool, because you get one appeal. Send your registration, a business license, a tax certificate or a utility bill, with the same name and address as the listing. If they say no, you can ask for one more look with new proof. Don't start a new listing for the same business."],
   box=dict(h="Leave these out of your listing", no=True, li=["A P.O. box", "“Best,” “cheap” or a slogan in the name", "A friend's address in a bigger town", "A second listing for the same shop", "Reviews you paid for, even with a discount", "Hours you don't keep"]))),
  ("steps", dict(h="The first month matters more than the first day.", bg="slate", steps=[
    ("Add photos from real jobs", "The van, a door before and after, you holding the drill. Put up a couple each week. A listing with nobody in it looks closed."),
    ("Ask your last ten customers", "On a computer, open your profile, then Read reviews, then Get more reviews. Copy that link and send it. Ask all ten, including the grumpy one. Google doesn't let you ask only the happy people."),
    ("Answer what comes in", "Same day if you can. The listing gets you the call, and then it's up to you. Write down who found you on Google, so in a few months you know what it's worth.")])),
  ("story", dict(site="handyman", h="Then give the listing somewhere to send people.", lede="Google shows your name, stars and hours. Your own site can say the rest, and we build yours for $499, once. This one is a sample for a handyman we made up.", steps=[
    ("What you do, spelled out", "“Doors that stick” says more than “door services.” Use the words customers use. Someone reading your listing taps through to see if you do their thing.", "[data-sec=services]"),
    ("The jobs too small for a category", "Google has a set list of categories, and squeaky floors isn't one. On your own page you can name every odd thing people call about.", "[data-sec=area]"),
    ("A short form for after hours", "Name, phone and a list of what's broken. It comes straight to you. Add our CRM later and each one lands in a list that shows how long that person's been waiting.", "[data-sec=form]")])),
 ],
 faqh="Before you sign in",
 faq=[
  ("Is it free to put your business on Google?", "Yes. Adding it, claiming it, verifying it and running it all cost nothing. If someone calls and says you owe money to stay listed, hang up. Google's ads cost money, and they're a separate thing you can skip."),
  ("Do I have to have an LLC to put my business on Google?", "The Google pages we read don't ask for one. They ask that you meet customers in person during the hours you post, and that you can show the business is real. A license or a utility bill in the business name can help if you're ever asked. Whether you should form an LLC is a question for an attorney or your accountant."),
  ("How long does it take to get my business on Google?", "Filling in the boxes takes about half an hour. Then Google checks you, which it says takes up to 5 business days and sometimes longer. If it mails you a postcard, allow two weeks for that. The wait is a good time to get your website going, so the listing has somewhere to point on its first day."),
  ("What's the difference between a regular Google account and a business Google account?", "The account is only the login: email and password. The Business Profile is the public listing, and it lives inside a login. A regular free account can hold one. Use an address that belongs to the business so it doesn't leave when an employee does."),
  ("I only sell online. Can I be listed?", "No. Google wants businesses that see customers in person, at a shop or at the customer's place. Online-only shops and companies that just sell leads don't qualify. You can still show up in regular search with a website."),
  ("How do I get to the top?", "Nobody can promise you that, and we won't. Fill in every field, keep your hours right, add photos and keep asking for reviews. Our [[/guides/how-to-get-more-google-reviews|review scripts]] help with the last one."),
  ("Do I need a website too?", "Google will list you without one. But stars don't tell anybody whether you hang doors or which towns you'll drive to, and that's what they check before they call. Ours is [[/web-design/local-business-website|$499 one time]], and you own it. Hosting and the web address you pay for directly.")],
 more=["/guides/how-to-get-more-google-reviews", "/templates/google-review-link-generator", "/web-design/local-business-website", "/guides/how-much-does-a-website-cost", "/features/automated-review-requests", "/features/crm-for-small-business"],
 close=dict(h="Listed? Give people somewhere to land.", p="Tell us what you do and which towns you'll drive to. We'll call, talk through what goes on the site, and build it for $499. Then paste its address into your listing."))
