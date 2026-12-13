"""Animated heroes for the main pages. The markup is the FINAL frame, so each one reads fine without JS
or with reduced motion; assets/site/heroes.js rewinds it and plays it from the timings below.

data-at     seconds at which the part appears (data-out: goes away again)
data-seq    [[seconds, text], ...] text that changes; the markup holds the last one
data-cls    [[seconds, class], ...] classes added along the way
data-num    [[seconds, from, to], ...] a counting number, data-fmt usd|whole|int
data-type   seconds at which the text starts typing itself
data-tap    seconds at which a finger taps it"""
import html
import json

e = lambda s: html.escape(str(s), quote=True)
js = lambda v: e(json.dumps(v, ensure_ascii=False, separators=(",", ":")))
at = lambda t, out=None: f' data-at="{t}"' + (f' data-out="{out}"' if out else "")
seq = lambda *p: f'<span data-seq="{js(p)}">{e(p[-1][1])}</span>'


def stage(key, label, variants, *, note="", cls="", height, narrow):
    """`variants` is [(tab name, seconds, html)]. One plays after the other until the visitor picks one."""
    tabs = "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}">{e(n)}</button>' for i, (n, _, _) in enumerate(variants))
    tabs = f'<div class="hs-tabs" role="group" aria-label="Pick a sample business">{tabs}</div>' if len(variants) > 1 else ""
    st = "".join(f'<div class="hs-st" data-dur="{d}"{" hidden" if i else ""}>{h}</div>' for i, (_, d, h) in enumerate(variants))
    return (f'<div class="hero-stage hs hs-{key}{" " + cls if cls else ""}" style="--h:{height};--nh:{narrow}">{tabs}'
            f'<div class="hs-f"><div class="hs-box" role="img" aria-label="{e(label)}">{st}</div></div>'
            f'<div class="hs-ctl"><button type="button" class="hs-play" hidden>Pause</button><span class="hs-bar" aria-hidden="true"><i></i></span><span>Sample data</span></div>'
            f'{f"<p class=hs-note>{note}</p>" if note else ""}</div>')


phone = lambda x, lb="": f'<div class="hs-dev hs-ph">{f"<p class=hs-lb>{e(lb)}</p>" if lb else ""}<div class="hs-phb">{x}</div></div>'
win = lambda title, sub, x, lb="", cls="", extra="": (f'<div class="hs-dev hs-win {cls}"{extra}>{f"<p class=hs-lb>{e(lb)}</p>" if lb else ""}'
                                             f'<div class="hs-winb"><p class="hs-bar1"><b>{e(title)}</b><span>{e(sub)}</span></p><div class="hs-in">{x}</div></div></div>')
head = lambda biz, sub: f'<div class="hs-th"><span class="hs-av">{e(biz[0])}</span><b>{e(biz)}</b><small>{sub}</small></div>'
them = lambda t, x: f'<p class="hs-m"{at(t)}>{x}</p>'
me = lambda t, x: f'<p class="hs-m me"{at(t)}>{e(x)}</p>'
dots = lambda t, out: f'<p class="hs-m hs-dots"{at(t, out)}><i></i><i></i><i></i></p>'
link = lambda x: f"<u>{e(x)}</u>"


def crm():
    """One customer, start to finish: what lands on their phone, and the same job moving along in the CRM."""
    def one(biz, day, who, need, when, texts, steps):
        T = [0.8, 2.6, 4.4, 7.2, 9.6]
        msgs = "".join((me if who_ == "me" else lambda t, x: them(t, x))(t, x) for who_, t, x in texts)
        rows = "".join(f'<li data-cls="{js([[t, "on"]])}" class="on"><i></i><b>{e(a)}</b><span{at(t)}>{e(b)}</span></li>' for t, (a, b) in zip(T, steps))
        return (phone(head(biz, "Text messages") + f'<div class="hs-msgs">{msgs}</div>', "What your customer gets")
                + win(biz, day, f'<div class="hs-job"><span class="hs-av">{e(who[0])}</span><p><b>{e(who)}</b>{e(need)}</p><em>{e(when)}</em></div><ol class="hs-steps">{rows}</ol>', "What you see"))
    home = one("Everline Home Services", "Thursday", "Gloria Banks", "Furnace, no heat", "8:00 AM, Kyle", [
        ("", 1.1, "You're booked for Thursday, 8:00 to 10:00. Reply C to confirm."), ("me", 2.2, "C"),
        ("", 3.0, "Kyle from Everline is on the way, about 20 minutes out."),
        ("", 4.6, "Your estimate is ready. " + link("View and approve")), ("me", 5.9, "Approved, thank you!"),
        ("", 7.5, "Paid $450.58 by card, tip included. Thanks, Gloria."),
        ("", 9.9, "Thanks for choosing Everline. " + link("Leave a Google review"))],
        [("Booked", "Thursday, 8:00 AM"), ("On the way", "Kyle, one tap"), ("Estimate approved", "$391.81"), ("Paid", "$450.58 with tip"), ("Review request sent", "On its own")])
    salon = one("Lumen Wellness", "Friday", "Maya Torres", "Balayage and gloss", "10:00 AM, Ava", [
        ("", 1.1, "You're booked with Ava for Friday at 10:00. Reply C to confirm."), ("me", 2.2, "C"),
        ("", 3.0, "See you tomorrow at 10:00, Maya."),
        ("", 7.5, "Paid $207.00 by card, tip included. Thanks, Maya."),
        ("", 9.9, "Thanks for coming in. " + link("Leave a Google review"))],
        [("Booked", "Friday, 10:00 AM"), ("Reminder sent", "On its own"), ("In the chair", "With Ava"), ("Paid", "$207.00 with tip"), ("Review request sent", "On its own")])
    return stage("crm", "Sample: on the left, the texts a customer gets on their phone. On the right, the same job in the CRM, from booked to paid to the review request.",
                 [("Home services", 11.5, home), ("Salon", 11.5, salon)], height=606, narrow=742)


def websites(img, note):
    """The chat on a sample website answers a question and books the visitor; the booking lands on the CRM schedule."""
    def one(key, biz, hello, q1, a1, q2, a2, slots, name, done, day, rows, new):
        pills = "".join(f'<span{f" data-tap=8.9 data-cls={chr(34)}{js([[9.2, 'on']])}{chr(34)} class=on" if i == 0 else ""}>{e(s)}</span>' for i, s in enumerate(slots))
        chat = (f'<div class="hs-chat"{at(1.1)}><div class="hs-chh"><span class="hs-av">{e(biz[0])}</span><p><b>{e(biz)}</b>AI assistant</p></div><div class="hs-msgs">'
                + them(1.3, e(hello)) + me(2.8, q1) + dots(3.3, 4.1) + them(4.1, e(a1)) + me(6.0, q2) + dots(6.5, 7.3) + them(7.3, e(a2))
                + f'<p class="hs-slots"{at(7.6)}>{pills}</p>' + them(9.8, "Great. What's your name and number?") + me(11.2, name) + them(12.2, e(done)) + "</div></div>")
        sched = "".join(f'<li><b>{e(t)}</b><p><b>{e(n)}</b>{e(x)}</p></li>' for t, n, x in rows[:1])
        sched += f'<li class="new"{at(13.0)}><b>{e(new[0])}</b><p><b>{e(new[1])}</b>{e(new[2])}</p><em>Booked by chat</em></li>'
        sched += "".join(f'<li><b>{e(t)}</b><p><b>{e(n)}</b>{e(x)}</p></li>' for t, n, x in rows[1:])
        return (f'<div class="hs-dev hs-site"><p class="hs-lb">Your website</p><div class="hs-winb"><p class="hs-dotsbar"><i></i><i></i><i></i></p><img src="{img(key + "-d.webp")}" alt="" width="1920" height="1200"></div></div>'
                + phone(f'<img class="hs-shot" src="{img(key + "-m.webp")}" alt="" width="780" height="1400"><span class="hs-bub" data-tap="0.7"></span>' + chat)
                + win("Your CRM schedule", day, f'<ol class="hs-day">{sched}</ol>', "With the CRM", "hs-cal", at(12.6)))
    lumen = one("lumen", "Lumen Wellness", "Hi, I'm the AI assistant for Lumen. Ask me anything, or I can book you in.",
                "How much is a balayage?", "Balayage starts at $180. Your stylist confirms the price at your consultation.",
                "Can I come in Saturday?", "Yes. Saturday has two openings:", ["10:00 AM", "1:30 PM"], "Nora Blake, (469) 555-0171",
                "You're booked for Saturday at 10:00 AM. See you then, Nora.", "Saturday",
                [("9:00 AM", "Maya Torres", "Precision cut"), ("12:00 PM", "Elise Grant", "Facial")], ("10:00 AM", "Nora Blake", "Balayage"))
    apex = one("apex", "Apex Auto Werks", "Hi, I'm the AI assistant for Apex. Ask me anything, or I can book your car in.",
               "Do you work on Audis?", "Yes. We service Audi, BMW, Mercedes-Benz, Porsche and more.",
               "Check engine light is on. Any time Thursday?", "Yes. Thursday has two drop-off times:", ["8:00 AM", "1:00 PM"], "Will Harmon, (469) 555-0126",
               "You're booked for Thursday at 8:00 AM. See you then, Will.", "Thursday",
               [("7:30 AM", "Renee Walsh", "Brake service"), ("10:30 AM", "Omar Reyes", "Oil and filter")], ("8:00 AM", "Will Harmon", "Check engine light"))
    return stage("web", "Sample: a visitor asks a question in the AI chat on a website, gets an answer, picks a time, and the appointment shows up on the business's CRM schedule.",
                 [("Salon", 15, lumen), ("Auto shop", 15, apex)], note=note, height=606, narrow=736)


def phone_line():
    """A missed call is texted back, the team answers from one inbox, and the job ends up on today's schedule."""
    thread = (f'<div class="hs-call"{at(0, 2.7)}><span class="hs-av">E</span><b>Everline Home Services</b><small>{seq([0, "Calling"], [1.9, "No answer"])}</small><i></i></div>'
              + head("Everline Home Services", "Text messages") + '<div class="hs-msgs">'
              + them(3.3, "Sorry we missed your call. What can we help with?") + me(5.0, "My water heater is leaking. This is Renee Walsh.")
              + them(7.4, "Hi Renee, this is Tia at Everline. Someone can be there today at 2:00. Does that work?") + me(9.2, "Yes, thank you!") + them(10.6, "You're booked for today at 2:00.") + "</div>")
    inbox = (f'<div class="hs-row hot"{at(2.1)}><p><b>{seq([0, "(469) 555-0137"], [5.4, "Renee Walsh"])}</b>{seq([0, "Missed call, just now"], [5.4, "My water heater is leaking"], [9.4, "Yes, thank you!"])}</p>'
             f'<em data-cls="{js([[6.4, "g"]])}" class="g">{seq([0, "Missed call"], [3.4, "Texted back"], [6.4, "Tia is replying"], [10.2, "Booked"])}</em></div>'
             '<div class="hs-row"><p><b>Gloria Banks</b>See you Thursday</p><em>Confirmed</em></div>'
             '<h5>Today\'s schedule</h5><ol class="hs-day"><li><b>9:00 AM</b><p><b>Andre Mitchell</b>Tune-up, Kyle</p></li><li><b>11:30 AM</b><p><b>Rachel Stein</b>Weak airflow, Marcus</p></li>'
             f'<li class="new"{at(10.9)}><b>2:00 PM</b><p><b>Renee Walsh</b>Water heater leaking, Tia</p><em>New job</em></li></ol>')
    return stage("phone", "Sample: a call is missed, the caller gets a text back right away, the team replies from the shared inbox, and the job lands on today's schedule at 2:00 with the caller's name.",
                 [("Home services", 12.5, phone(thread, "What the caller sees") + win("Inbox", "Shared by the team", inbox, "What your team sees"))], height=606, narrow=778)


def ledgerpro():
    """Paid in the CRM, in the books a moment later, with card fees on their own line and the bank deposit matched."""
    jobs = [("Renee Walsh", "Front brakes", "$450.58"), ("Omar Reyes", "Battery", "$389.96"), ("Will Harmon", "Oil service", "$264.50")]
    left = "".join(f'<div class="hs-row"><p><b>{e(n)}</b>{e(x)}</p><strong>{a}</strong><em class="g">{seq([0, "Paid"], [1.2 + i * 1.5, "In your books"])}</em></div>' for i, (n, x, a) in enumerate(jobs))
    book = "".join(f'<div class="hs-row"{at(1.3 + i * 1.5)}><p><b>{e(n)}</b>Card payment</p><strong>{a}</strong></div>' for i, (n, _, a) in enumerate(jobs))
    tot = js([[1.5, 0, 450.58], [3.0, 450.58, 840.54], [4.5, 840.54, 1105.04]])
    right = (f'<div class="hs-books">{book}</div><p class="hs-total">Card payments<b data-num="{tot}" data-fmt="usd">$1,105.04</b></p>'
             f'<div class="hs-row"{at(6.0)}><p><b>Card fees</b>On their own line</p><em class="g">Recorded</em></div>'
             f'<div class="hs-row hot"{at(7.4)}><p><b>Bank deposit</b>What reached your bank</p><em data-cls="{js([[8.5, "g"]])}" class="g">{seq([0, "Checking"], [8.5, "Matched"])}</em></div>')
    return stage("books", "Sample: three card payments in the CRM go into LedgerPro, the card fees are recorded on their own line, and the bank deposit is matched.",
                 [("Auto shop", 10, win("Apex Auto Werks CRM", "Paid today", left, "Your CRM", "hs-a") + '<span class="hs-arrow" aria-hidden="true"></span>' + win("LedgerPro", "Card payments", right, "Your books", "hs-b"))],
                 note="Nobody types it in twice.", height=600, narrow=770)


def pricing():
    """People join one at a time and the price stays put through the tenth."""
    seats = "".join(f'<li{at(0.6 + i * .55) if i else ""} class="keep"><span class="hs-av">{c}</span></li>' for i, c in enumerate("RKTMAJSDLC"))
    n = [[0.6 + i * .55, i, i + 1] for i in range(1, 10)]
    return stage("team", "Sample: a team grows from 1 person to 10 and the CRM price stays at $99 a month. 11 to 25 people is $199 a month.",
                 [("Team", 8.5, f'<ol class="hs-seats">{seats}</ol><p class="hs-price"><b>$99</b><span>a month for <i data-num="{js(n)}" data-fmt="int">10</i> <span data-seq="{js([[0, "person"], [1.15, "people"]])}">people</span></span></p>'
                   f'<p class="hs-more"{at(6.4)}><b>Same price, 1 to 10 people.</b> 11 to 25 people is $199.</p>')],
                 note="That's the CRM. Top Shelf Phone and LedgerPro are extra if you want them.", cls="hs-duo", height=400, narrow=400)


def contact():
    """The customer list comes over from a spreadsheet, row by row, with the notes."""
    R = [("Maria Okafor", "(469) 555-0142", "Text first"), ("Derrick Owens", "(469) 555-0119", "Weekends only"), ("Priya Raman", "(469) 555-0176", "Two dogs"), ("Alan Whitfield", "(469) 555-0108", "Side gate")]
    xl = "".join(f'<li data-cls="{js([[0.9 + i * 1.3, "gone"]])}" class="gone"><span>{e(a)}</span><span>{e(b)}</span><span>{e(c)}</span></li>' for i, (a, b, c) in enumerate(R))
    rows = "".join(f'<div class="hs-row keep"{at(1.2 + i * 1.3)}><span class="hs-av">{a[0]}</span><p><b>{e(a)}</b>{e(b)}</p><em>{e(c)}</em></div>' for i, (a, b, c) in enumerate(R))
    n = js([[1.2 + i * 1.3, i, i + 1] for i in range(4)])
    return stage("list", "Sample: a customer spreadsheet is moved into the CRM row by row, with each customer's name, phone number and notes.",
                 [("List", 7.5, f'<p class="hs-lb hs-lx">Your spreadsheet</p><div class="hs-xl"><h5>customers.xlsx</h5><ol><li class="hd"><span>Name</span><span>Phone</span><span>Notes</span></li>{xl}</ol></div>'
                   + win("Customers", "", rows, "Your CRM", "hs-cust").replace("<span></span></p>", f'<span><i data-num="{n}" data-fmt="int">4</i> moved over</span></p>'))],
                 note="When you sign up, we move your customer list over for free.", cls="hs-duo", height=600, narrow=600)
