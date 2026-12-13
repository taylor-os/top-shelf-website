"""Animated heroes for the main pages. The markup is the FINAL frame, so each one reads fine without JS
or with reduced motion; assets/site/heroes.js rewinds it and plays it from the timings below.

data-at     seconds at which the part appears (data-out: goes away again)
data-seq    [[seconds, text], ...] text that changes; the markup holds the last one
data-cls    [[seconds, class, until], ...] classes added along the way ("until" is optional: gone again after it)
data-tap    seconds at which a finger taps it
class "tmp" marks a part that is gone by the final frame, so it stays hidden when nothing plays"""
import html
import json

e = lambda s: html.escape(str(s), quote=True)
js = lambda v: e(json.dumps(v, ensure_ascii=False, separators=(",", ":")))
at = lambda t, out=None: f' data-at="{t}"' + (f' data-out="{out}"' if out else "")
seq = lambda *p: f'<span data-seq="{js(p)}">{e(p[-1][1])}</span>'


def stage(key, label, variants, *, ask="", note="", cls="", tag="Sample data", height, narrow):
    """`variants` is [(tab name, seconds, html)]. The first one plays; the rest play when their tab is picked.
    With `ask`, the tabs are kinds of business and heroes.js remembers the pick on the next page."""
    slug = lambda i: f' data-slug="{TRADES[i]}"' if ask else ""
    tabs = "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}"{slug(i)}>{e(n)}</button>' for i, (n, _, _) in enumerate(variants))
    tabs = f'<div class="hs-tabs" role="group" aria-label="{e(ask or "Team size")}">{f"<p>{e(ask)}</p>" if ask else ""}{tabs}</div>' if len(variants) > 1 else ""
    st = "".join(f'<div class="hs-st"{slug(i)} data-dur="{d}"{" hidden" if i else ""}>{h}</div>' for i, (_, d, h) in enumerate(variants))
    return (f'<div class="hero-stage hs hs-{key}{" " + cls if cls else ""}"{" data-biz" if ask else ""} style="--h:{height};--nh:{narrow}">{tabs}'
            f'<div class="hs-f"><div class="hs-box" role="img" aria-label="{e(label)}">{st}</div></div>'
            f'<div class="hs-ctl"><button type="button" class="hs-play" hidden>Pause</button><span class="hs-bar" aria-hidden="true"><i></i></span>{f"<span>{tag}</span>" if tag else ""}</div>'
            f'{f"<p class=hs-note>{note}</p>" if note else ""}</div>')


TRADES = ("home-services", "salon-spa", "auto-repair")  # the order of the tabs; the CRM windows take that trade's colors
ASK = "What kind of business do you run?"
phone = lambda x, lb="": f'<div class="hs-dev hs-ph"><p class="hs-lb">{lb}</p><div class="hs-phb">{x}</div></div>'
win = lambda title, sub, x, lb="", cls="", extra="": (f'<div class="hs-dev hs-win {cls}"{extra}>{f"<p class=hs-lb>{e(lb)}</p>" if lb else ""}'
                                             f'<div class="hs-winb"><p class="hs-bar1"><b>{e(title)}</b><span>{e(sub)}</span></p><div class="hs-in">{x}</div></div></div>')
head = lambda biz, sub: f'<div class="hs-th"><span class="hs-av">{e(biz[0])}</span><b>{e(biz)}</b><small>{sub}</small></div>'
them = lambda t, x: f'<p class="hs-m"{at(t)}>{x}</p>'
me = lambda t, x: f'<p class="hs-m me"{at(t)}>{e(x)}</p>'
dots = lambda t, out: f'<p class="hs-m hs-dots tmp"{at(t, out)}><i></i><i></i><i></i></p>'
link = lambda x, tap="": f'<u{f" data-tap={chr(34)}{tap}{chr(34)}" if tap else ""}>{e(x)}</u>'


def crm():
    """One customer, start to finish: what lands on their phone, and the same job moving along in the CRM."""
    def one(biz, day, who, need, when, texts, steps):
        msgs = "".join((me if who_ == "me" else them)(t, x) for who_, t, x in texts)
        rows = "".join(f'<li data-cls="{js([[t, "on"]])}" class="on"><i></i><b>{e(a)}</b><span{at(t)}>{e(b)}</span></li>' for t, a, b in steps)
        return (phone(head(biz, "Text messages") + f'<div class="hs-msgs">{msgs}</div>', "What your customer gets")
                + win(biz, day, f'<div class="hs-job"><span class="hs-av">{e(who[0])}</span><p><b>{e(who)}</b>{e(need)}</p><em>{e(when)}</em></div><ol class="hs-steps">{rows}</ol>', "What you see"))
    home = one("Everline Home Services", "Thursday", "Gloria Banks", "Furnace, no heat", "8:00 AM, Kyle", [
        ("", 0, "You're booked for Thursday, 8:00 to 10:00. Reply C to confirm."), ("me", 1.3, "C"),
        ("", 2.6, "Kyle from Everline is on the way, about 20 minutes out."),
        ("", 4.2, "Your estimate is ready. " + link("View and approve", 5.2)), ("me", 6.2, "Approved, thank you!"),
        ("", 7.6, "All done. " + link("View and pay your invoice", 8.6)),
        ("", 9.8, "Paid, thank you! " + link("Leave us a Google review"))],
        [(0, "Booked", "Thursday, 8:00 AM"), (2.6, "On the way", "Kyle, one tap"), (5.8, "Estimate approved", "Online"), (9.2, "Paid", "By card"), (9.9, "Review request sent", "On its own")])
    salon = one("Lumen Wellness", "Friday", "Maya Torres", "Balayage and gloss", "10:00 AM, Ava", [
        ("", 0, "You're booked with Ava for Friday at 10:00."),
        ("", 1.5, "Reminder: you're with Ava tomorrow at 10:00. Reply C to confirm."), ("me", 3.4, "C"),
        ("", 4.2, "Thanks, Maya. See you tomorrow."),
        ("", 7.0, "You look great! " + link("View and pay", 8.2)),
        ("", 9.8, "Paid, thank you! " + link("Leave us a Google review"))],
        [(0, "Booked", "Friday, 10:00 AM"), (1.5, "Reminder sent", "On its own"), (3.8, "Confirmed", "By text"), (8.8, "Paid", "By card, with tip"), (9.9, "Review request sent", "On its own")])
    auto = one("Apex Auto Werks", "Thursday", "Will Harmon", "Audi, engine light", "8:00 AM, Dana", [
        ("", 0, "You're booked to drop off Thursday at 8:00. Reply C to confirm."), ("me", 1.3, "C"),
        ("", 3.0, "Your estimate is ready. " + link("View and approve", 4.0)), ("me", 5.0, "Approved, go ahead."),
        ("", 7.0, "Your car is ready. " + link("View and pay your invoice", 8.2)),
        ("", 9.6, "Paid, thank you! " + link("Leave us a Google review"))],
        [(0, "Booked", "Thursday, 8:00 AM"), (4.6, "Estimate approved", "Online"), (7.0, "Ready for pickup", "Text sent"), (8.8, "Paid", "By card"), (9.7, "Review request sent", "On its own")])
    return stage("crm", "Sample: on the left, the texts a customer gets on their phone. On the right, the same job in the CRM, from booked to paid to the review request.",
                 [("Home services", 11.5, home), ("Salon", 11.5, salon), ("Auto shop", 11.5, auto)], ask=ASK, height=500, narrow=654)


def websites(img, note, crm_price):
    """The website by itself first. Then the chat on that sample website answers a question and books the visitor into an open slot on the CRM schedule."""
    def one(key, biz, hello, q1, a1, q2, a2, slots, name, done, day, first, new):
        pills = "".join(f'<span{f" data-tap=9.8 data-cls={chr(34)}{js([[10.1, 'on']])}{chr(34)} class=on" if i == 0 else ""}>{e(s)}</span>' for i, s in enumerate(slots))
        chat = (f'<div class="hs-chat"{at(3.4)}><div class="hs-chh"><span class="hs-av">{e(biz[0])}</span><p><b>{e(biz)}</b>AI assistant</p></div><div class="hs-msgs">'
                + them(3.4, e(hello)) + me(5.0, q1) + dots(5.4, 6.1) + them(6.1, e(a1)) + me(7.6, q2) + dots(8.0, 8.6) + them(8.6, e(a2))
                + f'<p class="hs-slots"{at(8.8)}>{pills}</p>' + them(10.5, "Great. What's your name and number?") + me(11.7, name) + them(12.7, e(done)) + "</div></div>")
        day_row = lambda t, n, x: f'<li><b>{e(t)}</b><p><b>{e(n)}</b>{e(x)}</p></li>'
        sched = (day_row(*first) + f'<li class="open tmp"{at(0, 12.9)}><b>{e(new[0])}</b><p><b>Open</b>Nobody booked yet</p></li>'
                 + f'<li class="new"{at(12.9)}><b>{e(new[0])}</b><p><b>{e(new[1])}</b>{e(new[2])}</p><em>Booked by chat</em></li>')
        return (f'<div class="hs-dev hs-site"><p class="hs-lb">Your website</p><div class="hs-winb short" data-cls="{js([[3.2, "short"]])}"><p class="hs-dotsbar"><i></i><i></i><i></i></p><img src="{img(key + "-d.webp")}" alt="" width="1920" height="1200"></div></div>'
                + phone(f'<img class="hs-shot" src="{img(key + "-m.webp")}" alt="" width="780" height="1560"><span class="hs-bub" data-tap="2.7"></span>' + chat,
                        seq([0, "Your website, on a phone"], [3.4, f"AI chat: add the CRM, {crm_price} a month"]))
                + win("Your CRM schedule", day, f'<ol class="hs-day">{sched}</ol>', "", "hs-cal", at(3.4)))
    home = one("everline", "Everline Home Services", "Hi, I'm the AI assistant for Everline. Ask me anything, or I can book a visit.",
               "Do you fix water heaters?", "Yes. We repair and install them, tankless too.",
               "Mine quit. Can someone come today?", "Yes. Today has two openings:", ["10:00 AM", "2:00 PM"], "Renee Walsh, ••• ••• ••34",
               "You're booked for today at 10:00 AM. See you then, Renee.", "Today",
               ("8:00 AM", "Gloria Banks", "Furnace, no heat"), ("10:00 AM", "Renee Walsh", "Water heater"))
    lumen = one("lumen", "Lumen Wellness", "Hi, I'm the AI assistant for Lumen. Ask me anything, or I can book you in.",
                "Do you do balayage?", "Yes. Every color visit starts with a consultation, so your stylist knows what you want.",
                "Can I come in Saturday?", "Yes. Saturday has two openings:", ["10:00 AM", "1:30 PM"], "Nora Blake, ••• ••• ••71",
                "You're booked for Saturday at 10:00 AM. See you then, Nora.", "Saturday",
                ("9:00 AM", "Maya Torres", "Precision cut"), ("10:00 AM", "Nora Blake", "Balayage"))
    apex = one("apex", "Apex Auto Werks", "Hi, I'm the AI assistant for Apex. Ask me anything, or I can book your car in.",
               "Do you work on Audis?", "Yes. We service Audi, BMW, Mercedes-Benz, Porsche and more.",
               "Check engine light is on. Any time Thursday?", "Yes. Thursday has two drop-off times:", ["8:00 AM", "1:00 PM"], "Will Harmon, ••• ••• ••26",
               "You're booked for Thursday at 8:00 AM. See you then, Will.", "Thursday",
               ("7:30 AM", "Renee Walsh", "Brake service"), ("8:00 AM", "Will Harmon", "Check engine light"))
    return stage("web", "Sample: a visitor asks a question in the AI chat on a website, gets an answer, picks a time, and the appointment fills an open spot on the business's CRM schedule.",
                 [("Home services", 14.6, home), ("Salon", 14.6, lumen), ("Auto shop", 14.6, apex)], ask=ASK, note=note, height=522, narrow=620)


def phone_line(price_note):
    """Two calls, one after the other: the AI receptionist answers the first and books it, then a missed call is texted back and booked."""
    def one(biz, who, short, need, reply, yes, done, day, first, new, tag, ai):
        call = lambda t, out, state: f'<div class="hs-call tmp"{at(t, out)}><span class="hs-av">{e(biz[0])}</span><b>{e(biz)}</b>{state}<i></i></div>'
        thread = (call(0, 4.6, f'<small data-cls="{js([[1.2, "ai"], [3.2, "ok"]])}">{seq([0, "Calling"], [1.2, "AI receptionist answered"], [3.2, f"Booked for {ai[1]}"])}</small><span class="hs-wave" data-cls="{js([[1.2, "go", 3.2]])}">{"<s></s>" * 7}</span>')
                  + call(4.6, 7.0, f'<small data-cls="{js([[5.8, "no"]])}">{seq([4.6, "Calling"], [5.8, "Missed call"])}</small>')
                  + head(biz, "Text messages") + '<div class="hs-msgs">'
                  + them(7.2, "Sorry we missed your call. What can we help with?") + me(8.7, need) + them(10.6, e(reply)) + me(12.0, yes) + them(13.0, e(done)) + "</div>")
        day_row = lambda t, n, x: f'<li><b>{e(t)}</b><p><b>{e(n)}</b>{e(x)}</p></li>'
        inbox = (f'<div class="hs-row"{at(.3)} data-cls="{js([[.3, "live", 4.6]])}"><span class="hs-av">{e(ai[0][0])}</span><p><b>{e(ai[0])}</b>{seq([0, "Calling now"], [1.2, "Answered by the AI receptionist"])}</p><em data-cls="{js([[3.2, "g"]])}" class="g">{seq([0, "Incoming call"], [1.2, "AI is on the call"], [3.2, "Booked by AI"])}</em></div>'
                 f'<div class="hs-row"{at(5.9)} data-cls="{js([[5.9, "live", 13.4]])}"><span class="hs-av">{seq([0, "?"], [9.0, who[0]])}</span><p><b>{seq([0, "New caller"], [9.0, who])}</b>{seq([0, "Missed call, just now"], [9.0, short], [12.2, yes])}</p>'
                 f'<em data-cls="{js([[9.8, "g"]])}" class="g">{seq([0, "Missed call"], [7.3, "Texted back"], [9.8, "Tia is replying"], [13.2, "Booked"])}</em></div>'
                 f'<h5>{e(day)}</h5><ol class="hs-day">{day_row(*first)}'
                 f'<li class="open tmp"{at(0, 13.3)}><b>{e(new[0])}</b><p><b>Open</b>Nobody booked yet</p></li>'
                 f'<li class="new"{at(13.3)}><b>{e(new[0])}</b><p><b>{e(who)}</b>{e(new[1])}</p><em>{e(tag)}</em></li>'
                 f'<li class="open tmp"{at(0, 3.4)}><b>{e(ai[1])}</b><p><b>Open</b>Nobody booked yet</p></li>'
                 f'<li class="new ai"{at(3.4)}><b>{e(ai[1])}</b><p><b>{e(ai[0])}</b>{e(ai[2])}</p><em>Booked by AI</em></li></ol>')
        return phone(thread, seq([0, "The phone line: AI answers"], [4.6, "With the CRM: missed-call text back"])) + win("Inbox", "Shared by the team", inbox, "What your team sees")
    home = one("Everline Home Services", "Renee Walsh", "My water heater is leaking", "My water heater is leaking. This is Renee Walsh.",
               "Hi Renee, this is Tia at Everline. Marcus can be there today at 2:00. Does that work?", "Yes, thank you!", "You're booked for today at 2:00.",
               "Today's schedule", ("9:00 AM", "Rachel Stein", "Weak airflow, Kyle"), ("2:00 PM", "Water heater leaking, Marcus"), "New job", ("Andre Mitchell", "4:00 PM", "AC tune-up, Kyle"))
    salon = one("Lumen Wellness", "Nora Blake", "Anything for a cut Saturday?", "Hi, it's Nora Blake. Do you have anything for a cut Saturday?",
                "Hi Nora, this is Tia at Lumen. Ava has 2:00 on Saturday. Want it?", "Yes please!", "You're booked with Ava, Saturday at 2:00.",
                "Saturday's book", ("9:00 AM", "Elise Grant", "Gloss, Ava"), ("2:00 PM", "Cut, Ava"), "New booking", ("Priya Raman", "3:30 PM", "Blowout, Jade"))
    auto = one("Apex Auto Werks", "Omar Reyes", "My brakes are grinding", "My brakes are grinding. This is Omar Reyes.",
               "Hi Omar, this is Tia at Apex. Can you drop it off today at 2:00?", "Yes, thank you!", "You're set for today at 2:00.",
               "Today's drop-offs", ("8:00 AM", "Will Harmon", "Check engine light, Dana"), ("2:00 PM", "Brakes grinding, Wade"), "New job", ("Gwen Ivey", "3:30 PM", "Oil service, Dana"))
    return stage("phone", "Sample: the AI receptionist answers a call and books it. Then a call is missed, the caller gets a text back right away, the team replies from the shared inbox, and that job fills an open spot at 2:00.",
                 [("Home services", 14.8, home), ("Salon", 14.8, salon), ("Auto shop", 14.8, auto)], ask=ASK,
                 note=price_note, height=520, narrow=700)


def ledgerpro():
    """Paid in the CRM, in the books a moment later, with card fees on their own line and the bank deposit matched."""
    def one(biz, jobs):
        T = [0.8, 1.8, 2.8]  # each payment leaves the CRM here and lands in the books .6 later
        left = "".join(f'<div class="hs-row"><span class="hs-av">{e(n[0])}</span><p><b>{e(n)}</b>{e(x)}</p><em class="g">{seq([0, "Paid by card"], [t, "Sent to your books"])}</em></div>' for t, (n, x) in zip(T, jobs))
        fly = "".join(f'<span class="hs-fly tmp"{at(t, round(t + .7, 1))} style="--y:{i}">{e(n)}</span>' for i, (t, (n, x)) in enumerate(zip(T, jobs)))
        book = "".join(f'<div class="hs-row keep"{at(round(t + .6, 1))}><p><b>{e(n)}</b>{e(x)}</p><em class="g">Card payment</em></div>' for t, (n, x) in zip(T, jobs))
        right = (f'<p class="hs-total">In your books<b>{seq([0, "0 of 3"], *[[round(t + .6, 1), f"{i + 1} of 3"] for i, t in enumerate(T)])}</b></p><div class="hs-paid">{book}</div>'
                 f'<div class="hs-row keep hs-dim"{at(4.2)}><p><b>Card fees</b>On their own line</p><em class="g">Recorded</em></div>'
                 f'<div class="hs-row hs-bank keep hs-dim on"{at(4.9)} data-cls="{js([[5.9, "on"]])}"><i></i><p><b>{seq([0, "Bank deposit"], [5.9, "Bank deposit matched"])}</b>{seq([0, "Checking against your bank"], [5.9, "The same amount your bank shows"])}</p></div>')
        return (win(f"{biz} CRM", "Paid today", left, "Your CRM", "hs-a") + '<span class="hs-arrow" aria-hidden="true"></span>' + fly + win("LedgerPro", "Today", right, "Your books", "hs-b"))
    return stage("books", "Sample: three card payments in the CRM go into LedgerPro, the card fees are recorded on their own line, and the bank deposit is matched.",
                 [("Home services", 7.4, one("Everline", [("Renee Walsh", "Water heater"), ("Andre Mitchell", "AC tune-up"), ("Gloria Banks", "Furnace repair")])),
                  ("Salon", 7.4, one("Lumen", [("Maya Torres", "Balayage and gloss"), ("Nora Blake", "Precision cut"), ("Elise Grant", "Facial")])),
                  ("Auto shop", 7.4, one("Apex Auto Werks", [("Renee Walsh", "Front brakes"), ("Omar Reyes", "Battery"), ("Will Harmon", "Oil service")]))],
                 ask=ASK, height=520, narrow=690)


def pricing(small, big, phone_price, ledger_price, usage, total):
    """People join one at a time and the price holds through the tenth. The second tab carries on past it."""
    def one(people, start, price, step, line):
        seats = "".join(f'<li{at(step * (i - start + 1)) if i >= start else ""} class="keep"><span class="hs-av">{c}</span></li>' for i, c in enumerate("RKTMAJSDLCWP"[:people]))
        n = [[0, f"a month for {start} {'person' if start == 1 else 'people'}"]] + [[step * (i - start + 1), f"a month for {i + 1} people"] for i in range(start, people)]
        end = step * (people - start) + .6
        adds = "".join(f'<li{at(round(end + i * .7, 2))} class="keep hs-dim"><b>{e(a)}</b><span>{e(b)}</span>{f"<small>{e(u)}</small>" if u else ""}</li>'
                       for i, (a, u, b) in enumerate([("Add a phone line", usage, f"+{phone_price} a month"), ("Add LedgerPro books", "", f"+{ledger_price} a month")]))
        return (f'<ol class="hs-seats">{seats}</ol><p class="hs-price"><b>{price}</b>{seq(*n)}</p><p class="hs-more"><b>Top Shelf CRM. Free setup. No contract.</b>{line}</p><ul class="hs-adds">{adds}</ul>', round(end + 1.6, 1))
    a, da = one(10, 1, f"<span>{small}</span>", .4, f"11 to 25 people is {big}.")
    b, db = one(12, 10, seq([0, small], [1.4, big]), 1.4, f"1 to 10 people is {small}.")
    return stage("team", f"Sample: the CRM is {small} a month for a team of 1 to 10 people and {big} a month for 11 to 25. A phone line adds {phone_price} a month and LedgerPro adds {ledger_price} a month.",
                 [("1 to 10 people", da, a), ("11 to 25 people", db, b)], cls="hs-duo", tag="", note=f'<a href="#bundle-sec" data-total>{e(total)}</a>', height=496, narrow=496)


def contact(note):
    """The customer list comes over from a spreadsheet, row by row, with the notes."""
    R = [("Maria Okafor", "Text first"), ("Derrick Owens", "Weekends only"), ("Alan Whitfield", "Call the office")]
    T = [0.9 + i * 1.2 for i in range(3)]
    xl = "".join(f'<li data-cls="{js([[t, "gone"]])}" class="gone"><span>{e(a)}</span><span>{e(b)}</span></li>' for t, (a, b) in zip(T, R))
    rows = "".join(f'<div class="hs-row keep"{at(t)}><p><b>{e(a)}</b>{e(b)}</p></div>' for t, (a, b) in zip(T, R))
    moved = seq([0, "0 moved"], *[[t, f"{i + 1} moved"] for i, t in enumerate(T)])
    return stage("list", "Sample: a customer spreadsheet is moved into the CRM row by row, with each customer's name and notes.",
                 [("List", 4.9, f'<p class="hs-lb hs-lx">Your spreadsheet</p><div class="hs-xl"><h5>customers.xlsx</h5><ol><li class="hd"><span>Name</span><span>Notes</span></li>{xl}</ol></div>'
                   + win("Customers", "", rows, "Your CRM", "hs-cust").replace("<span></span></p>", f"{moved}</p>"))],
                 cls="hs-duo", note=e(note), height=224, narrow=224)
