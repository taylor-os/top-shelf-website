P = dict(
 acc="240 175 120", want="crm,phone", phone=True, nav="Auto attendant",
 hub="A plumbing shop's phone menu, key by key, and three menus you can copy or hear read out loud.",
 title="Auto Attendant: 3 Phone Menus to Copy and Hear | Top Shelf",
 desc="Copy an auto attendant menu for two trucks, a small office or a front counter. See who each key rings, what happens after closing, and what it costs: $198 with a CRM.",
 hero=dict(kind="pick", biz="plumbing", tab="Inbox",
  h1="An auto attendant that sends callers to the right person.",
  lede="An auto attendant is the recorded voice that says “press 1.” Here's one for a plumbing shop with three plumbers and one person in the office, and who picks up when a caller presses a key or doesn't.",
  price="**$198 a month**: the $99 phone line the menu runs on, and the $99 CRM it's part of.",
  pick=[dict(us=True, h="Press 1 for a repair", price="Rings Ruben, then Kelsey, then Terrell", p="Leaks, clogs, no hot water. It tries one cell at a time, so three plumbers don't all drop their tools for the same call."),
        dict(h="Press 2 about a bill", price="Rings Maria at her computer", p="She has the invoice open before she's done saying hello. The plumbers never hear about it."),
        dict(h="Press nothing", price="Rings the office", p="Some people won't touch a keypad, and some are driving. They still reach somebody, and if nobody's free they leave a message.")]),
 body=[
  ("scripts", dict(h="Three phone menus to copy.", lede="Type your name once and every script changes. Press “Hear it” and count the seconds.",
   scripts=dict(fill=[("name", "Your business", "Copperline Plumbing"), ("hours", "Your hours", "7 to 5, Monday through Friday"), ("bills", "Who handles bills", "Maria")],
    groups=[
     ("Two or three trucks", [
       ("Open, two keys", "Thanks for calling {name}. If you need something fixed, press 1. For anything else, press 2, or stay on the line."),
       ("Closed", "You've reached {name}. We're closed, and our hours are {hours}. Tell us your name, your number and what's wrong, and we'll call you when we open.")]),
     ("An office and a crew", [
       ("Open, three keys", "Hi, this is {name}. For a repair, press 1. For a price on new work, press 2. To talk to {bills} about a bill, press 3. Or hold on and we'll pick up."),
       ("The second menu, behind key 2", "For a water heater, press 1. For a remodel or a repipe, press 2. For a business or a rental property, press 3.")]),
     ("A front counter", [
       ("Open, three keys", "Good to hear from you. This is {name}. To book or change a visit, press 1. To ask about an order, press 2. For our hours and address, press 3."),
       ("What key 3 says", "We're open {hours}. Parking is behind the building. To go back to the front desk, press 1.")])]))),
  ("table", dict(h="The plumbing shop's menu, drawn out as a phone tree.", lede="Read it left to right. Every row has to end with a person or a message, or you've built a trap.", bg="brown",
   cols=["Who it rings", "If they don't pick up", "After 5 PM"],
   rows=[["1, a repair", "Ruben, Kelsey, Terrell, in that order", "The AI takes a message", "Straight to the AI"],
         ["2, a bill", "Maria", "Her voicemail, with the words typed out", "Straight to the AI"],
         ["3, new work", "A second short menu", "Gus, the owner, gets the call", "Straight to the AI"],
         ["3, then 1, a water heater", "Kelsey", "Gus", "Straight to the AI"],
         ["No key at all", "Everyone in the office group at once", "The AI takes a message", "Straight to the AI"]],
   note="Ours goes two levels deep and stops, with up to nine keys on a menu. Don't want AI? Put a voicemail box in those spots. [[/business-phone/call-forwarding-for-business|Ring order for a two-truck shop]] covers the first column in detail.")),
  ("answer", dict(h="What does an auto attendant do?", ps=[
    "It answers the phone, says who you are, and lets the caller choose where to go by pressing a key. Nobody on your side does anything until their own phone rings. The old name for it is a phone tree.",
    "## Is an auto attendant the same as an IVR?",
    "Close cousins. An auto attendant only routes the call: press 1, ring Ruben. An IVR can also do things on its own, like read you a bank balance after you type an account number. A shop with eight people needs the first one.",
    "## And a call queue?",
    "A queue comes after the menu. It's the line people wait in when every agent is busy. If your callers are holding long enough to need one, you're short a person, and a menu won't fix that.",
    "## How long should the greeting be?",
    "About 35 words, which is around 15 seconds out loud. Put the reason most people call on key 1. Say the choice first and the number second (“for a repair, press 1”), because people listen for their problem and then for the key."],
   box=dict(h="Cut these from your menu", no=True, li=["“Listen carefully, our options have changed”", "Your web address", "A key that rings the same person as another key", "More than four choices on the first menu", "“Press 9 to hear these options again”", "Last winter's holiday hours"]))),
  ("story", dict(biz="plumbing", h="After the key is pressed.", lede="The menu is ten seconds of the call. This is where the rest of it goes.", steps=[
    ("Your hours pick the greeting", "Copperline is open Monday to Friday, 7 to 5. Inside those hours callers get the daytime menu. Outside them they get the closed one. Holidays go in ahead of time.", "Settings"),
    ("The call lands with the person", "Calls and texts sit in one thread for each customer, whichever key they pressed.", "Inbox"),
    ("Whoever answers can see the job", "The caller's address, the last visit and what they paid are a tap away, so “who did I talk to before?” has an answer.", "Customers", "open"),
    ("You say who hears what", "Gus and Maria can listen to every call here. The plumbers can't. That's a switch for each person.", "Team")])),
  ("calls", dict(h="One caller who waited through the menu at 8 PM.", lede="The closed path skips the keys. This shop let the AI pick up, and this is all of it.", biz="Copperline Plumbing", takes=[
    dict(tab="Closed", when="8:05 PM", title="Garbage disposal hums, won't spin", lines=[
      ("ai", "You're talking with Copperline Plumbing's AI assistant. I can take your details so someone can call you back. How can I help?"), ("cl", "Hi, my disposal just hums. I think there's a bottle cap in it."),
      ("ai", "Okay. Can I get your first and last name?"), ("cl", "Wes Garland."), ("ai", "Thanks, Wes. Is this the best number for you?"), ("cl", "Yeah, my cell."), ("ai", "When is a good time to call back?"), ("cl", "Before nine. I leave for work after that."), ("ai", "Got it. Someone will call you back.")],
     msg=[("Caller", "Wes Garland, new"), ("Needs", "Disposal hums and won't spin"), ("Said", "Thinks a bottle cap is in it"), ("Call back", "Before 9 AM, his cell")], next="Maria finds it in the morning with a task to call him, and catches him before he leaves for work.")])),
  ("steps", dict(h="Build yours from your own call log.", bg="slate", steps=[
    ("Sort your last 30 calls", "Make a pile for each reason. Most shops end up with two or three piles worth a key. The leftovers go to “stay on the line.”"),
    ("Give each pile a name", "One person or one group for each key, and a second place to go when they're busy. We build it with you at setup."),
    ("Have it call you first", "Work on a draft, then have it ring your phone and play the menu before customers hear it. If the new one's worse, undo it.")])),
 ],
 faq=[
  ("How much does an auto attendant cost?", "Ours comes with the $99 phone line, which needs the $99 CRM, so $198 a month for a team of up to 10. We build the first menu with you, free. RingCentral lists menus on every plan it sells, and Quo has them above its Starter plan, but both charge for each person on the phone. We read both sites on December 26, 2026."),
  ("How do I set up an auto attendant?", "Write the greeting, decide who each key rings, then decide what happens when they don't answer. With ours you do that on one page, and we do the first one for you. Other phone companies have a similar screen, usually under call routing."),
  ("Can I record the greeting myself?", "Yes. Record your own voice, or type the words and a computer voice reads them. Your own voice is worth the two minutes."),
  ("Can a key ring more than one person?", "Yes. A key can ring a group: everyone at once, one after another, or taking turns."),
  ("Do I need a phone tree if it's just me?", "Two keys are plenty: one that rings your cell for work that can't wait, and one that takes a message for the rest. Pair it with a good [[/templates/business-voicemail-greeting|voicemail greeting]]. The day you hire somebody, add a key for them. It doesn't cost more."),
  ("Can regular customers skip the menu?", "Yes. The line can look at who's calling and ring the person that customer belongs to. New callers get the menu."),
  ("Can the AI replace the menu?", "It can answer in its place and take a message, but it won't send a call to someone because the caller asked. Callers reach a person by pressing a key. There's more on [[/business-phone/ai-receptionist-for-small-business|what the AI does on a call]].")],
 more=["/business-phone/small-business-phone-system", "/business-phone/call-forwarding-for-business", "/templates/business-voicemail-greeting", "/business-phone/business-phone-number", "/business-phone/after-hours-answering-service", "/alternatives/quo-vs-ringcentral"],
 close=dict(h="Read us your menu over the phone.", p="We'll tell you which key to cut. Then we'll build it on a demo with your name in the greeting, so you can call it."))
