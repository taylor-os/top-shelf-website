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
follow = lambda text, hrefs: f'<a href="{hrefs[0]}" data-hrefs="{js(dict(zip(TRADES, hrefs)))}">{e(text)}</a>'  # a link that goes to the picked trade's page
link = lambda x, tap="": f'<u{f" data-tap={chr(34)}{tap}{chr(34)}" if tap else ""}>{e(x)}</u>'


def crm():
    """One customer, start to finish: what lands on their phone, and the same job moving along in the CRM."""
    def one(biz, day, who, need, when, texts, steps, est=None):
        sheet = ""
        if est:  # the estimate opens on the customer's phone, and they tap Approve
            t, tap, out, lines = est
            sheet = (f'<div class="hs-sheet tmp"{at(t, out)}><b>Your estimate</b><ul>' + "".join(f"<li>{e(x)}</li>" for x in lines)
                     + f'</ul><span class="hs-ok" data-tap="{tap}">{seq([0, "Approve"], [round(tap + .4, 1), "Approved"])}</span></div>')
        msgs = "".join((me if who_ == "me" else them)(t, x) for who_, t, x in texts)
        rows = "".join(f'<li data-cls="{js([[t, "on"]])}" class="on"><i></i><b>{e(a)}</b><span{at(t)}>{e(b)}</span></li>' for t, a, b in steps)
        return (phone(head(biz, "Text messages") + f'<div class="hs-msgs">{msgs}</div>' + sheet, "What your customer gets")
                + win(biz, day, f'<div class="hs-job"><span class="hs-av">{e(who[0])}</span><p><b>{e(who)}</b>{e(need)}</p><em>{e(when)}</em></div><ol class="hs-steps">{rows}</ol>', "What you see"))
    home = one("Everline Home Services", "Thursday", "Gloria Banks", "Furnace, no heat", "8:00 AM, Kyle", [
        ("", 0, "You're booked for Thursday, 8:00 to 10:00. Reply C to confirm."), ("me", 1.3, "C"),
        ("", 2.6, "Kyle from Everline is on the way, about 20 minutes out."),
        ("", 4.2, "Your estimate is ready. " + link("View and approve", 5.0)), ("me", 7.4, "Approved, thank you!"),
        ("", 8.5, "All done. " + link("View and pay your invoice", 9.4)),
        ("", 10.6, "Paid, thank you! " + link("Leave us a Google review"))],
        [(0, "Booked", "Thursday, 8:00 AM"), (2.6, "On the way", "Kyle, one tap"), (6.9, "Estimate approved", "Online"), (10.0, "Paid", "By card"), (10.7, "Review request sent", "On its own")],
        (5.4, 6.5, 7.3, ["New furnace igniter", "Clean and test"]))
    salon = one("Lumen Wellness", "Friday", "Maya Torres", "Balayage and gloss", "10:00 AM, Ava", [
        ("", 0, "You're booked with Ava for Friday at 10:00."),
        ("", 1.5, "Reminder: you're with Ava tomorrow at 10:00. Reply C to confirm."), ("me", 3.4, "C"),
        ("", 4.2, "Thanks, Maya. See you tomorrow."),
        ("", 7.0, "You look great! " + link("View and pay", 8.2)),
        ("", 9.8, "Paid, thank you! " + link("Leave us a Google review"))],
        [(0, "Booked", "Friday, 10:00 AM"), (1.5, "Reminder sent", "On its own"), (3.8, "Confirmed", "By text"), (8.8, "Paid", "By card, with tip"), (9.9, "Review request sent", "On its own")])
    auto = one("Apex Auto Werks", "Thursday", "Will Harmon", "Audi, engine light", "8:00 AM, Dana", [
        ("", 0, "You're booked to drop off Thursday at 8:00. Reply C to confirm."), ("me", 1.3, "C"),
        ("", 3.0, "Your estimate is ready. " + link("View and approve", 3.8)), ("me", 6.2, "Approved, go ahead."),
        ("", 7.6, "Your car is ready. " + link("View and pay your invoice", 8.7)),
        ("", 10.2, "Paid, thank you! " + link("Leave us a Google review"))],
        [(0, "Booked", "Thursday, 8:00 AM"), (5.7, "Estimate approved", "Online"), (7.6, "Ready for pickup", "Text sent"), (9.4, "Paid", "By card"), (10.3, "Review request sent", "On its own")],
        (4.2, 5.3, 6.1, ["New ignition coil", "Front brake pads"]))
    return stage("crm", "Sample: on the left, the texts a customer gets on their phone. On the right, the same job in the CRM, from booked to paid to the review request.",
                 [("Home services", 12.2, home), ("Salon", 11.5, salon), ("Auto shop", 11.8, auto)], ask=ASK, height=484, narrow=600,
                 note=follow("See more CRM screens for this business", [f"industries/{t}-crm.html" for t in TRADES]))


def websites(img, note):
    """The website by itself first. Then the chat on that sample website answers a question and books the visitor into an open slot on the CRM schedule."""
    def one(key, biz, hello, q1, a1, q2, a2, slots, name, done, day, first, new):
        lazy = ' loading="lazy"' if key != "everline" else ""
        pills = "".join(f'<span{f" data-tap=11.2 data-cls={chr(34)}{js([[11.5, 'on']])}{chr(34)} class=on" if i == 0 else ""}>{e(s)}</span>' for i, s in enumerate(slots))
        chat = (f'<div class="hs-chat"{at(4.8)}><div class="hs-chh"><span class="hs-av">{e(biz[0])}</span><p><b>{e(biz)}</b>AI assistant</p></div><div class="hs-msgs">'
                + them(4.8, e(hello)) + me(6.4, q1) + dots(6.8, 7.5) + them(7.5, e(a1)) + me(9.0, q2) + dots(9.4, 10.0) + them(10.0, e(a2))
                + f'<p class="hs-slots"{at(10.2)}>{pills}</p>' + them(11.9, "Great. What's your name and number?") + me(13.1, name) + them(14.1, e(done)) + "</div></div>")
        day_row = lambda t, n, x: f'<li><b>{e(t)}</b><p><b>{e(n)}</b>{e(x)}</p></li>'
        sched = (day_row(*first) + f'<li class="open tmp"{at(0, 14.3)}><b>{e(new[0])}</b><p><b>Open</b>Nobody booked yet</p></li>'
                 + f'<li class="new"{at(14.3)}><b>{e(new[0])}</b><p><b>{e(new[1])}</b>{e(new[2])}</p><em>Booked by chat</em></li>')
        return (f'<div class="hs-dev hs-site"><p class="hs-lb">Your website</p><div class="hs-winb short" data-cls="{js([[4.6, "short"]])}"><p class="hs-dotsbar"><i></i><i></i><i></i></p><img src="{img(key + "-d.webp")}" alt="" width="1632" height="2520" data-cls="{js([[.9, "scr", 3.0]])}"{lazy}></div></div>'
                + phone(f'<img class="hs-shot" src="{img(key + "-m.webp")}" alt="" width="663" height="3230" data-cls="{js([[.9, "scr", 3.0]])}"{lazy}><span class="hs-fade"></span><span class="hs-bub" data-tap="4.1"></span>' + chat,
                        seq([0, "Your website, on a phone"], [4.8, "AI chat: comes with the CRM"]))
                + win("Your CRM schedule", day, f'<ol class="hs-day">{sched}</ol>', "", "hs-cal", at(4.8)))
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
                 [("Home services", 16, home), ("Salon", 16, lumen), ("Auto shop", 16, apex)], ask=ASK, height=560, narrow=588,
                 note=note + " " + follow("Open this sample site", [f"websites/{d}/index.html" for d in ("everline-home-services", "lumen-wellness", "apex-auto-werks")]))


def phone_line(price_note):
    """Two calls, one after the other: the AI receptionist answers the first and books it, then a missed call is texted back and booked."""
    def one(biz, who, short, need, reply, yes, done, day, first, new, tag, ai):
        call = lambda t, over, out, state: f'<div class="hs-call tmp"{at(t, out)}><span class="hs-av">{e(biz[0])}</span><b>{e(biz)}</b>{state}<i class="keep"{at(0, over)}></i></div>'
        heard = "".join(f'<span class="keep"{at(t)}>{e(x)}</span>' for t, x in zip((1.9, 2.5, 3.1), (ai[2].split(",")[0], day.split("'")[0], ai[1])))
        thread = (call(0, 3.8, 5.4, f'<small data-cls="{js([[1.2, "ai"], [3.8, "ok"]])}">{seq([0, "Calling"], [1.2, "AI receptionist answered"], [3.8, f"Booked for {ai[1]}"])}</small><span class="hs-wave" data-cls="{js([[1.2, "go", 3.8]])}">{"<s></s>" * 7}</span><p class="hs-heard">{heard}</p>')
                  + call(5.4, 6.6, 7.8, f'<small data-cls="{js([[6.6, "no"]])}">{seq([5.4, "Calling"], [6.6, "Missed call"])}</small>')
                  + head(biz, "Text messages") + '<div class="hs-msgs">'
                  + them(8.0, "Sorry we missed your call. What can we help with?") + me(9.5, need) + them(11.4, e(reply)) + me(12.8, yes) + them(13.8, e(done)) + "</div>")
        day_row = lambda t, n, x: f'<li><b>{e(t)}</b><p><b>{e(n)}</b>{e(x)}</p></li>'
        inbox = (f'<div class="hs-row"{at(.3)} data-cls="{js([[.3, "live", 5.4], [5.4, "past", 14.2]])}"><span class="hs-av">{e(ai[0][0])}</span><p><b>{e(ai[0])}</b>{seq([0, "Calling now"], [1.2, "Answered by the AI"])}</p><em data-cls="{js([[3.8, "g"]])}" class="g">{seq([0, "Incoming call"], [1.2, "AI is on the call"], [3.8, "Booked by AI"])}</em></div>'
                 f'<div class="hs-row"{at(6.7)} data-cls="{js([[6.7, "live", 14.2]])}"><span class="hs-av">{seq([0, "?"], [9.8, who[0]])}</span><p><b>{seq([0, "New caller"], [9.8, who])}</b>{seq([0, "Missed call, just now"], [9.8, short], [13.0, yes])}</p>'
                 f'<em data-cls="{js([[10.6, "g"]])}" class="g">{seq([0, "Missed call"], [8.1, "Texted back"], [10.6, "Tia is replying"], [14.0, "Booked"])}</em></div>'
                 f'<h5>{e(day)}</h5><ol class="hs-day">{day_row(*first)}'
                 f'<li class="open tmp"{at(0, 14.1)}><b>{e(new[0])}</b><p><b>Open</b>Nobody booked yet</p></li>'
                 f'<li class="new"{at(14.1)}><b>{e(new[0])}</b><p><b>{e(who)}</b>{e(new[1])}</p><em>{e(tag)}</em></li>'
                 f'<li class="open tmp"{at(0, 4.0)}><b>{e(ai[1])}</b><p><b>Open</b>Nobody booked yet</p></li>'
                 f'<li class="new ai"{at(4.0)}><b>{e(ai[1])}</b><p><b>{e(ai[0])}</b>{e(ai[2])}</p><em>Booked by AI</em></li></ol>')
        return phone(thread, seq([0, "The phone line: your AI answers"], [5.4, "Not using the AI? The CRM texts back"])) + win("Inbox", "Shared by the team", inbox, "What your team sees")
    home = one("Everline Home Services", "Renee Walsh", "My water heater is leaking", "My water heater is leaking. This is Renee Walsh.",
               "Hi Renee, this is Tia at Everline. Marcus can be there today at 2:00. Does that work?", "Yes, thank you!", "You're booked for today at 2:00.",
               "Today's schedule", ("9:00 AM", "Rachel Stein", "Weak airflow, Kyle"), ("2:00 PM", "Water heater, Marcus"), "New job", ("Andre Mitchell", "4:00 PM", "Tune-up, Kyle"))
    salon = one("Lumen Wellness", "Nora Blake", "A cut on Saturday?", "Hi, it's Nora Blake. Do you have anything for a cut Saturday?",
                "Hi Nora, this is Tia at Lumen. Ava has 2:00 on Saturday. Want it?", "Yes please!", "You're booked with Ava, Saturday at 2:00.",
                "Saturday's book", ("9:00 AM", "Elise Grant", "Gloss, Ava"), ("2:00 PM", "Cut, Ava"), "New booking", ("Priya Raman", "3:30 PM", "Blowout, Jade"))
    auto = one("Apex Auto Werks", "Omar Reyes", "My brakes are grinding", "My brakes are grinding. This is Omar Reyes.",
               "Hi Omar, this is Tia at Apex. Can you drop it off today at 2:00?", "Yes, thank you!", "You're set for today at 2:00.",
               "Today's drop-offs", ("8:00 AM", "Will Harmon", "Engine light, Dana"), ("2:00 PM", "Brakes grinding, Wade"), "New job", ("Gwen Ivey", "3:30 PM", "Oil service, Dana"))
    return stage("phone", "Sample: the AI receptionist answers a call and books it. Then a call is missed, the caller gets a text back right away, the team replies from the shared inbox, and that job fills an open spot at 2:00.",
                 [("Home services", 15.4, home), ("Salon", 15.4, salon), ("Auto shop", 15.4, auto)], ask=ASK,
                 note=price_note, height=520, narrow=640)


def ledgerpro(note):
    """Paid in the CRM, in the books a moment later, with card fees on their own line. The bank deposit lands, and is matched, the next day."""
    def one(biz, jobs, extra):
        T = [0.8, 1.8, 2.8]  # each payment leaves the CRM here and lands in the books .6 later
        left = "".join(f'<div class="hs-row"><span class="hs-av">{e(n[0])}</span><p><b>{e(n)}</b>{e(x)}</p><em class="g">{seq([0, "Paid by card"], [t, "Sent to your books"])}</em></div>' for t, (n, x) in zip(T, jobs)) + '<p class="hs-foot2">Nobody types a payment in twice.</p>'
        fly = "".join(f'<span class="hs-fly tmp"{at(t, round(t + .7, 1))} style="--y:{i}">{e(n)}</span>' for i, (t, (n, x)) in enumerate(zip(T, jobs)))
        book = "".join(f'<div class="hs-row keep"{at(round(t + .6, 1))}><p><b>{e(n)}</b>{e(x)}</p><em class="g">Card payment</em></div>' for t, (n, x) in zip(T, jobs))
        right = (f'<p class="hs-total">In your books<b>{seq([0, "0 of 3"], *[[round(t + .6, 1), f"{i + 1} of 3"] for i, t in enumerate(T)])}</b></p><div class="hs-paid">{book}</div>'
                 f'<div class="hs-row keep hs-dim"{at(4.2)}><p><b>Card fees</b>On their own line</p><em class="g">Recorded</em></div>'
                 f'<div class="hs-row keep hs-dim"{at(4.7)}><p><b>{e(extra[0])}</b>{e(extra[1])}</p><em class="g">Recorded</em></div>'
                 f'<div class="hs-row hs-bank keep hs-dim on"{at(5.9)} data-cls="{js([[6.9, "on"]])}"><i></i><p><b>{seq([0, "Bank deposit"], [6.9, "Bank deposit matched"])}</b>{seq([0, "Lands the next day"], [5.9, "Checking against your bank"], [6.9, "After card fees, same as your bank"])}</p></div>')
        return (win(f"{biz} CRM", "Paid Monday", left, "Your CRM", "hs-a") + '<span class="hs-arrow" aria-hidden="true"></span>' + fly + win("LedgerPro", "", right, "Your books", "hs-b").replace("<span></span></p>", f'<span class="hs-date">{seq([0, "Monday"], [5.5, "Tuesday"])}</span></p>'))
    return stage("books", "Sample: three card payments in the CRM go into LedgerPro on Monday and the card fees are recorded on their own line. On Tuesday the bank deposit is matched.",
                 [("Home services", 8.6, one("Everline", [("Renee Walsh", "Water heater"), ("Andre Mitchell", "Heat pump tune-up"), ("Gloria Banks", "Furnace repair")], ("Supply house receipt", "With your expenses"))),
                  ("Salon", 8.6, one("Lumen", [("Maya Torres", "Balayage and gloss"), ("Nora Blake", "Precision cut"), ("Elise Grant", "Root touch-up")], ("Tips", "On their own line"))),
                  ("Auto shop", 8.6, one("Apex Auto Werks", [("Renee Walsh", "Front brakes"), ("Omar Reyes", "Battery"), ("Will Harmon", "Oil service")], ("Parts store receipt", "With your expenses")))],
                 ask=ASK, note=note, height=520, narrow=666)


def pricing(small, big, phone_price, ledger_price, site_price, usage, covers, total):
    """People join one at a time and the price holds through the tenth. The second tab carries on past it."""
    def one(people, start, price, step):
        seats = "".join(f'<li{at(step * (i - start + 1)) if i >= start else ""} class="keep"><span class="hs-av">{c}</span></li>' for i, c in enumerate("RKTMAJSDLCWP"[:people]))
        n = [[0, f"a month for {start} {'person' if start == 1 else 'people'}"]] + [[step * (i - start + 1), f"a month for {i + 1} people"] for i in range(start, people)]
        end = step * (people - start) + .6
        adds = "".join(f'<li data-cls="{js([[round(end + i * .6, 2), "lit"]])}" class="lit"><b>{e(a)}</b><span>{e(b)}</span>{f"<small>{e(u)}</small>" if u else ""}</li>'
                       for i, (a, u, b) in enumerate([("Add a phone line", usage, f"+{phone_price} a month"), ("Add LedgerPro books", "", f"+{ledger_price} a month"), ("Add a website", "", f"{site_price} one time")]))
        return (f'<ol class="hs-seats">{seats}</ol><p class="hs-price"><b>{price}</b>{seq(*n)}</p><p class="hs-more"><b>Top Shelf CRM. Free setup. No contract.</b>{e(covers)}</p><ul class="hs-adds">{adds}</ul>', round(end + 2.2, 1))
    a, da = one(10, 4, f"<span>{small}</span>", .4)
    b, db = one(12, 10, seq([0, small], [1.2, big]), 1.2)
    return stage("team", f"Sample: the CRM is {small} a month for a team of 1 to 10 people and {big} a month for 11 to 25. A phone line adds {phone_price} a month LedgerPro adds {ledger_price} a month, and a website is {site_price} one time.",
                 [("1 to 10 people", da, a), ("11 to 25 people", db, b)], cls="hs-duo", tag="", note=f'<a class="btn btn-ghost" href="#bundle-sec" data-total>{e(total)}</a>', height=536, narrow=536)


def contact():
    """The customer list comes over from a spreadsheet, row by row, with the notes. The names and colors follow the trade picked on another page."""
    def one(people):
        T = [0.9 + i * 1.2 for i in range(3)]
        xl = "".join(f'<li data-cls="{js([[t, "gone"]])}" class="gone"><span>{e(a)}<small>••• ••• ••{n}</small></span><span>{e(b)}</span></li>' for t, (a, n, b) in zip(T, people))
        rows = "".join(f'<div class="hs-row keep"{at(t)}><p><b>{e(a)}</b>{e(b)}</p></div>' for t, (a, n, b) in zip(T, people))
        moved = seq([0, "0 moved"], *[[t, f"{i + 1} moved"] for i, t in enumerate(T)])
        return (f'<p class="hs-lb hs-lx">Your spreadsheet</p><div class="hs-xl"><ol><li class="hd"><span>Customer</span><span>Notes</span></li>{xl}</ol></div>'
                + win("Customers", "", rows, "Your CRM", "hs-cust").replace("<span></span></p>", f"<span>{moved}</span></p>"))
    return stage("list", "Sample: a customer spreadsheet is moved into the CRM row by row, with each customer's name, number and notes.",
                 [("Home services", 4.9, one([("Maria Okafor", "34", "Dog in yard"), ("Derrick Owens", "71", "Text first"), ("Alan Whitfield", "26", "Gate code")])),
                  ("Salon", 4.9, one([("Maya Torres", "34", "Gloss, 6 wks"), ("Nora Blake", "71", "Text first"), ("Elise Grant", "26", "Wants Ava")])),
                  ("Auto shop", 4.9, one([("Will Harmon", "34", "Audi A4"), ("Gwen Ivey", "71", "Text first"), ("Omar Reyes", "26", "Two trucks")]))],
                 ask=ASK, cls="hs-duo", height=244, narrow=244)
