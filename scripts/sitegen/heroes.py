"""Animated heroes for the main pages. The markup is the FINAL frame, so each one reads fine without JS
or with reduced motion; assets/site/heroes.js rewinds it and plays it from the timings below.

data-at     seconds at which the part appears (data-out: goes away again)
data-seq    [[seconds, text], ...] text that changes; the markup holds the last one
data-cls    [[seconds, class, until], ...] classes added along the way ("until" is optional: gone again after it)
data-tap    seconds at which a finger taps it
class "tmp" marks a part that is gone by the final frame, so it stays hidden when nothing plays"""
import html
import json
import re

e = lambda s: html.escape(str(s), quote=True)
js = lambda v: e(json.dumps(v, ensure_ascii=False, separators=(",", ":")))
at = lambda t, out=None: f' data-at="{t}"' + (f' data-out="{out}"' if out else "")
seq = lambda *p: f'<span data-seq="{js(p)}">{e(p[-1][1])}</span>'


def settle(h):
    """Give every data-cls part the classes its animation ends with, so the saved frame is the last frame."""
    def end(m):
        tag = m[0]
        cls = re.search(r'\sclass=(?:"([^"]*)"|([\w-]+))', tag)
        runs = json.loads(html.unescape(re.search(r'data-cls="([^"]*)"', tag)[1]))
        last = [c for _, c, *until in runs if not until or until[0] >= 1e8]
        have = (cls[1] or cls[2] or "").split() if cls else []
        names = " ".join(dict.fromkeys([c for c in have if c in last or c not in {r[1] for r in runs}] + last))
        return (tag.replace(cls[0], f' class="{names}"', 1) if cls else tag[:-1] + f' class="{names}">') if names else tag
    return re.sub(r"<[a-z0-9]+\b[^>]*\bdata-cls=[^>]*>", end, h)


def retime(h, pts):
    """Move every moment in a scene along a new clock. pts: [(old seconds, new seconds), ...], straight lines between them."""
    def m(t):
        t = float(t)
        for (a, x), (b, y) in zip(pts, pts[1:]):
            if t <= b or (b, y) == pts[-1]:
                return round(x + (t - a) * (y - x) / (b - a), 2)
    num = lambda g: f'{g[1]}="{m(g[2])}"'
    h = re.sub(r'(data-(?:at|out|tap))="([\d.]+)"', num, h)
    def runs(g):
        v = json.loads(html.unescape(g[2]))
        v = [[m(x[0]), *x[1:2], *[m(y) if y < 1e8 else y for y in x[2:]]] if g[1] == "data-cls" else [m(x[0]), *x[1:]] for x in v]
        return f'{g[1]}="{js(v)}"'
    return re.sub(r'(data-(?:cls|seq|seq-big))="([^"]*)"', runs, h)


def stage(key, label, variants, *, ask="", note="", cls="", tag="Sample data", role="img", aside="", height, narrow):
    """`variants` is [(tab name, seconds, html)]. The first one plays; the rest play when their tab is picked.
    With `ask`, the tabs are kinds of business and heroes.js remembers the pick on the next page."""
    slug = lambda i: f' data-slug="{TRADES[i]}"' if ask else ""
    tabs = "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}"{slug(i)}>{e(n)}</button>' for i, (n, _, _) in enumerate(variants))
    tabs = f'<div class="hs-tabs" role="group" aria-label="{e(ask or "Team size")}">{f"<p>{e(ask)}</p>" if ask else ""}{tabs}{f"<span class=hs-aside>{aside}</span>" if aside else ""}</div>' if len(variants) > 1 else ""
    st = "".join(f'<div class="hs-st"{slug(i)} data-dur="{d}"{" hidden" if i else ""}>{settle(h)}</div>' for i, (_, d, h) in enumerate(variants))
    return (f'<div class="hero-stage hs hs-{key}{" " + cls if cls else ""}"{" data-biz" if ask else ""} style="--h:{height};--nh:{narrow}">{tabs}'
            f'<div class="hs-f"><div class="hs-box" role="{role}" aria-label="{e(label)}">{st}</div></div>'
            f'<div class="hs-ctl"><button type="button" class="hs-play" hidden>Pause</button><span class="hs-bar" aria-hidden="true"><i></i></span>{f"<span>{tag}</span>" if tag else ""}</div>'
            f'{f"<p class=hs-note>{note}</p>" if note else ""}</div>')


TRADES = ("home-services", "salon-spa", "auto-repair")  # the order of the tabs; the CRM windows take that trade's colors
ASK = "What kind of business do you run?"
STATUS = '<p class="hs-stat" aria-hidden="true"><span>9:04</span><span class="sc-icons"><span class="sc-sig"><i></i><i></i><i></i><i></i></span><span class="sc-bat"></span></span></p>'
# Phone C and Laptop C, the same two frames and sizes the rest of the site uses (--dp and --dl in style.css)
phone = lambda x, lb="": f'<div class="hs-dev hs-ph"><p class="hs-lb">{lb}</p><div class="phone-body"><div class="hs-scr"><div class="hs-scn">{STATUS}{x}</div></div></div></div>'
laptop = lambda x, lb="": f'<div class="hs-dev hs-lap"><p class="hs-lb">{lb}</p><div class="lap-screen"><div class="hs-scr"><div class="hs-scn">{x}</div></div></div><div class="lap-base"></div></div>'
app = lambda title, sub, x, cls="", extra="": f'<div class="hs-app {cls}"{extra}><p class="hs-bar1"><b>{e(title)}</b><span>{sub}</span></p><div class="hs-in">{x}</div></div>'
typing = lambda x: f'<p class="hs-type" aria-hidden="true"><span>{x}</span><i></i></p>'  # where the phone's owner writes
win = lambda title, sub, x, lb="", cls="", extra="": (f'<div class="hs-dev hs-win {cls}"{extra}>{f"<p class=hs-lb>{e(lb)}</p>" if lb else ""}'
                                             f'<div class="hs-winb"><p class="hs-bar1"><b>{e(title)}</b><span>{e(sub)}</span></p><div class="hs-in">{x}</div></div></div>')
head = lambda biz, sub: f'<div class="hs-th"><span class="hs-av">{e(biz[0])}</span><b>{e(biz)}</b><small>{sub}</small></div>'
them = lambda t, x: f'<p class="hs-m"{at(t)}>{x}</p>'
me = lambda t, x: f'<p class="hs-m me"{at(t)}>{e(x)}</p>'
dots = lambda t, out: f'<p class="hs-m hs-dots tmp"{at(t, out)}><i></i><i></i><i></i></p>'
follow = lambda text, hrefs: f'<a href="{hrefs[0]}" data-hrefs="{js(dict(zip(TRADES, hrefs)))}">{e(text)}</a>'  # a link that goes to the picked trade's page
link = lambda x, tap="": f'<u{f" data-tap={chr(34)}{tap}{chr(34)}" if tap else ""}>{e(x)}</u>'


AMT = "<strong>$•••</strong>"
COST = "<em>$•••</em>"  # a price, hidden like the sample phone numbers


def crm():
    """One customer, start to finish: what lands on their phone, and the same job moving along in the CRM."""
    def one(biz, day, crew, texts, steps, sheets, person="customer", end=None):
        sheet = ""
        for t, tap, out, title, lines, ask, done in sheets:  # the estimate, then the payment, open on the customer's phone and they tap
            sheet += (f'<div class="hs-sheet tmp"{at(t, out)}><b>{e(title)}</b>{"<small>Comes off your bill</small>" if title == "Hold your spot" else ""}<ul>' + "".join(f"<li>{x}</li>" for x in lines)
                      + f'</ul><span class="hs-ok" data-tap="{tap}"{f""" data-cls="{js([[0, "wait", ask[0]]])}" """ if type(ask) is tuple else ""}>{seq(*([[0, ask[1]], [ask[0], ask[2]]] if type(ask) is tuple else [[0, ask]]), [round(tap + .4, 1), done])}</span></div>')
        msgs = "".join((me if who_ == "me" else them)(t, x) for who_, t, x in texts)
        GOOD = ("Booked", "Confirmed", "Approved", "Paid", "Done", "In the chair", "Part is in", "Ready")  # green on the board; anything still open is not
        HOT = ("Deposit paid", "Confirmed") if person == "client" else ("Paid",)  # what it rests on

        def step(t, a, b, wait=None):  # wait: from when, what it says while the customer decides, what it ends as
            cls = [[t, "on"]] + ([[t, "hot"]] if a in HOT else []) + ([[wait[0], "hold", t]] if wait else [])
            return f'<li data-cls="{js(cls)}" class="on{" hot" if a in HOT else ""}"><i></i><b>{seq([0, a], [wait[0], wait[1]], [t, wait[2]]) if wait else e(a)}</b><span{at(t)}>{e(b)}</span></li>'
        rows = "".join(step(*x) for x in steps)
        board = "".join(f'<li{" class=mine" if i == 0 else ""}><small>{e(n)}</small><div><b>{e(c)}</b><span>{e(x)}</span><em{f""" class="done" """ if st[-1][1] in GOOD else ""} data-cls="{js([[t, "done", nxt] for (t, w), nxt in zip(st, [x[0] for x in st[1:]] + [1e9]) if w in GOOD and w])}">{seq(*st)}</em></div></li>' for i, (n, c, x, st) in enumerate(crew))
        end_ = f'<p class="hs-end keep"{at(steps[-1][0] + .4)}>{end[0]}<b>{end[1]}</b></p>' if end else ""
        return (phone(head(biz, "Text messages") + f'<div class="hs-msgs">{msgs}{end_}</div>' + typing("Text message") + sheet, f"What your {person} gets")
                + laptop(app(biz, e(day), f'<ul class="hs-crew">{board}</ul><ol class="hs-steps">{rows}</ol>'), "What you see"))
    def pick(name, t, yes=True, pic=""):  # one job on the estimate, with the customer's own answer
        hit = lambda a: f' data-tap="{t}" data-cls="{js([[round(t + .3, 1), "on"]])}" class="on"' if a == yes else ""
        return (f'<img src="assets/img/heroes/{pic}" alt="" width="737" height="308"><small>Pads worn thin</small>' if pic else "") + f'<b>{e(name)}</b>{COST}<span{hit(True)}>Yes</span><span{hit(False)}>No</span>'
    home = one("Everline Home Services", "Thursday", [("Kyle", "Gloria Banks", "8:00, no heat", [[0, "Booked"], [2.5, "On the way"], [4.9, "Estimate sent"], [8.9, "Approved"], [13.4, "Paid"]]), ("Marcus", "Owen Fischer", "7:00, leak", [[0, "Working"], [11.4, "Done"]]), ("Tia", "Andre Mitchell", "7:30, tune-up", [[0, "On the way"], [6.4, "Working"]])], [
        ("", 0, "You're booked for Thursday, 8:00 to 10:00. Reply C to confirm."), ("me", 1.3, "C"),
        ("", 2.5, "Kyle from Everline is on the way, about 20 minutes out."),
        ("", 4.9, "Your estimate is ready. " + link("View and approve", 5.6)), ("me", 9.8, "Approved, thank you!"),
        ("", 10.8, "All done. " + link("View and pay your invoice", 11.5)),
        ("", 14.2, "Paid, thank you! " + link("Leave us a Google review"))],
        [(0, "Booked", "Thursday, 8:00 AM"), (2.5, "On the way", "Kyle, one tap"), (8.9, "Estimate approved", "Online", (4.9, "Waiting on Gloria", "Estimate approved")), (13.4, "Paid", "By card, before Kyle left"), (14.3, "Review request sent", "On its own")],
        [(5.9, 8.5, 9.7, "Your estimate", [f'<img src="assets/img/heroes/furnace.webp" alt="" width="737" height="308"><small>Photo from Kyle</small><b>1. Replace motor</b>{COST}<span data-tap="7.1" data-cls="{js([[7.4, "on"]])}" class="on">{seq([0, "Pick"], [7.4, "Picked"])}</span>', f"<b>2. New furnace</b>{COST}<span>Pick</span>"], (7.4, "Pick an option", "Approve the repair"), "Approved"),
         (11.9, 13.0, 14.1, "Your invoice", ["Replace motor" + COST, "Labor" + COST, f"<b>Total</b>{COST}"], "Pay by card", "Paid")], end=("Approved by text.", "Paid before Kyle left."))
    salon = one("Lumen Wellness", "Friday", [("Ava", "Maya Torres", "10:00, balayage", [[0, "Deposit asked"], [3.3, "Booked"], [7.6, "Confirmed"], [12.1, "Paid"]]), ("Jade", "Rosa Diaz", "11:30, color", [[0, "Not confirmed"], [6.6, "Confirmed"]]), ("Lena", "Claire Blakely", "9:00, highlights", [[0, "Booked"], [5.0, "Confirmed"], [8.8, "In the chair"]])], [
        ("", 0, "We're holding Friday at 10:00 with Ava. " + link("Pay your deposit", .9)),
        ("", 4.0, "Deposit paid. You're booked with Ava for Friday at 10:00."),
        ("", 5.6, "Reminder: you're with Ava tomorrow at 10:00. Reply C to confirm."), ("me", 7.2, "C"),
        ("", 8.8, "You look great! " + link("View and pay", 9.6)),
        ("", 12.8, "Paid, thank you! " + link("Leave us a Google review"))],
        [(3.3, "Deposit paid", "Holds the spot"), (3.9, "Booked", "Friday, 10:00 AM"), (7.6, "Confirmed", "Reply to a reminder"), (12.1, "Paid", "By card, with tip"), (12.9, "Review request sent", "On its own")],
        [(1.3, 2.8, 3.9, "Hold your spot", ["Friday at 10:00, with Ava", "Balayage and gloss"], "Pay deposit", "Deposit paid"), (10.0, 11.7, 12.7, "Your visit", ["Balayage and gloss" + COST, '<b>Add a tip</b><span>No tip</span><span data-tap="10.9" class="on">Tip added</span>'], "Pay by card", "Paid")], "client", ("Deposit paid. Reminder answered.", "Chair filled."))
    auto = one("Apex Auto Werks", "Thursday", [("Wade", "Brenda Ormsby", "F-150, brakes", [[0, "Booked"], [2.6, "Estimate sent"], [9.0, "Approved"], [11.5, "Ready"], [14.2, "Paid"]]), ("Caleb", "Hannah Purcell", "Honda CR-V", [[0, "Needs part"], [10.6, "Part is in"]]), ("Tony", "Darnell Price", "Toyota Camry", [[0, "Working"], [6.2, "Ready"]])], [
        ("", 0, "You're booked to drop off Thursday at 8:00. Reply C to confirm."), ("me", 1.3, "C"),
        ("", 2.6, "Your estimate is ready. " + link("View and approve", 3.3)), ("me", 10.1, "Do the brakes. I'll wait on the flush."),
        ("", 11.5, "Your car is ready. " + link("View and pay your invoice", 12.3)),
        ("", 15.0, "Paid, thank you! " + link("Leave us a Google review"))],
        [(0, "Booked", "Thursday, 8:00 AM"), (9.0, "Estimate answered", "Answered in 12 min", (2.6, "Waiting on Brenda", "Brakes yes, flush no")), (11.5, "Ready for pickup", "Text sent"), (14.2, "Paid", "By card, before pickup"), (15.1, "Review request sent", "On its own")],
        [(3.7, 8.6, 10.0, "Your estimate", [pick("Front brakes", 6.0, True, "brake-pads.webp"), pick("Fluid flush", 7.3, False)], (7.6, "Answer each one", "Send my answer"), "Sent"), (12.7, 13.8, 14.9, "Your invoice", ["Front brake pads and rotors" + COST, "Labor" + COST, f"<b>Total</b>{COST}"], "Pay by card", "Paid")], end=("Brakes approved by text.", "Paid before pickup."))
    T_HOME = [(0, 0), (1.3, 1.0), (2.5, 1.8), (4.9, 3.1), (7.4, 5.7), (9.8, 9.6), (10.8, 10.3), (11.9, 10.9), (16.2, 14.7)]  # the picked estimate stays up about four seconds
    T_SALON = [(0, 0), (4.0, 4.0), (7.6, 6.4), (14.8, 13.6)]
    T_AUTO = [(0, 0), (1.3, 1.0), (2.6, 2.0), (10.1, 9.6), (11.5, 10.4), (12.7, 11.0), (15.1, 13.1), (17.1, 14.9)]
    home, salon, auto = retime(home, T_HOME), retime(salon, T_SALON), retime(auto, T_AUTO)
    return stage("crm", "Sample: on the phone, the texts a customer gets. On the laptop, the same job in the CRM, from booked to paid to the review request.",
                 [("Home services", 14.7, home), ("Salon", 13.6, salon), ("Auto shop", 14.9, auto)], ask=ASK, cls="hs-dv", height=0, narrow=0,
                 note=follow("See more CRM screens for this business", [f"industries/{t}-crm.html" for t in TRADES]))


def websites(img, note, site_price, crm_price, big_price):
    """The sample website on a laptop and on a phone. The visitor opens the AI assistant button and books, and the visit lands on the CRM schedule."""
    PG = {"everline": "-51%", "lumen": "-45%", "apex": "-60%"}  # how far each laptop site scrolls: down to its services
    O, BK = 2.4, 10.4  # the chat is open, the visit is booked
    tag = lambda price: [[0, f"Your {site_price} website, on a phone"], [1.4, f"Add the CRM, {price} a month, for AI chat"], [11.4, f"{site_price} site. AI chat comes with the CRM"]]
    label = f'<span data-seq="{js(tag("from " + crm_price))}" data-seq-big="{js(tag(big_price))}">{e(tag(crm_price)[-1][1])}</span>'

    def one(key, biz, hello, want, offer, slots, name, done, day, first, new, ask_="Great. What's your name and number?"):
        lazy = ' loading="lazy"' if key != "everline" else ""
        pills = "".join(f'<span{f" data-tap=6.6 data-cls={chr(34)}{js([[6.9, 'on']])}{chr(34)} class=on" if i == 0 else ""}>{e(x)}</span>' for i, x in enumerate(slots))
        chat = (f'<div class="hs-chat"{at(O)}><div class="hs-chh"><span class="hs-av">{e(biz[0])}</span><p><b>{e(biz)}</b>AI assistant</p><i></i></div><div class="hs-msgs">'
                + them(O, e(hello)) + me(3.9, want) + dots(4.3, 5.2) + them(5.2, e(offer))
                + f'<p class="hs-slots"{at(5.4)}>{pills}</p>' + them(7.3, e(ask_)) + me(8.8, name) + dots(9.3, BK) + them(BK, e(done)) + f'<p class="hs-end keep"{at(BK + 1)}>The site works on its own.<b>AI chat comes with the CRM.</b></p>' + "</div>" + typing("Write a message") + "</div>")
        day_row = lambda t, n, x: f'<li><b>{e(t)}</b><p><b>{e(n)}</b>{e(x)}</p></li>'
        sched = (day_row(*first) + f'<li class="open tmp"{at(0, BK + .3)}><b>{e(new[0])}</b><p><b>Open</b>Nobody booked yet</p></li>'
                 + f'<li class="new"{at(BK + .3)}><b>{e(new[0])}</b><p><b>{e(new[1])}</b>{e(new[2])}</p><em>Booked by AI chat</em></li>')
        return (phone(f'<img class="hs-shot" src="{img(key + "-m.webp")}" alt="" width="663" height="3230"{lazy}><span class="hs-bub" data-tap="1.7">AI assistant</span>' + chat, label)
                + laptop(f'<img class="hs-pg" style="--pg:{PG[key]}" data-cls="{js([[.3, "go"]])}" src="{img(key + "-d.webp")}" alt="" width="1632" height="2520"{lazy}>' + app("Schedule", f'<em class="hs-tagc">Comes with the CRM</em>{e(day)}', f'<ol class="hs-day">{sched}</ol>', "hs-cal", at(O + .3)), seq([0, f"Your {site_price} website"], [O + .3, "Site and CRM schedule"])))
    site = follow("Open sample site", [f"websites/{d}/index.html" for d in ("everline-home-services", "lumen-wellness", "apex-auto-werks")])
    home = one("everline", "Everline Home Services", "Hi, I'm the AI assistant. Want to book a visit?",
               "My water heater quit. Can someone come today?", "Yes. Today has two openings:", ["10:00 AM", "2:00 PM"], "Renee Walsh, ••• ••• ••34, 212 Cedar Street",
               "You're booked for today at 10:00 AM. See you then, Renee.", "Today",
               ("8:00 AM", "Gloria Banks", "Furnace, no heat"), ("10:00 AM", "Renee Walsh", "Water heater"), "Great. Your name, number and address?")
    lumen = one("lumen", "Lumen Wellness", "Hi, I'm the AI assistant. Want to book a visit?",
                "Can I get balayage this Saturday?", "Yes. Saturday has two openings:", ["10:00 AM", "1:30 PM"], "Nora Blake, ••• ••• ••71",
                "You're booked with Ava for Saturday at 10:00 AM. See you then, Nora.", "Saturday",
                ("9:00 AM", "Maya Torres", "Precision cut"), ("10:00 AM", "Nora Blake", "Balayage, Ava"))
    apex = one("apex", "Apex Auto Werks", "Hi, I'm the AI assistant. Want to book your car in?",
               "My check engine light is on. Any time Thursday?", "Yes. Thursday has two drop-off times:", ["8:00 AM", "1:00 PM"], "Will Harmon, ••• ••• ••26",
               "You're booked for Thursday at 8:00 AM. See you then, Will.", "Thursday",
               ("7:30 AM", "Renee Walsh", "Brake service"), ("8:00 AM", "Will Harmon", "Check engine light"))
    return stage("web", "Sample: a visitor on a business's website taps the AI assistant button, picks a time, and the appointment fills an open spot on the business's CRM schedule.",
                 [("Home services", 12.6, home), ("Salon", 12.6, lumen), ("Auto shop", 12.6, apex)], ask=ASK, cls="hs-dv", height=0, narrow=0, note=note, aside=site, tag=f'Sample data <span class="hs-only-m">{site}</span>')


def phone_line():
    """Two calls, one after the other: the CRM texts a missed caller back and the team books them. Then, with the phone line added, the AI answers and books the next one."""
    def one(biz, who, short, need, reply, yes, done, day, first, new, tag, ai, asks, jobs="jobs", desk="in your office", more=("Want me to book it?", "Yes, please.")):
        A = 8.8  # the AI's call starts here
        T = lambda t: round(A + t, 1)
        BK = 7.8  # booked, this long after it rings
        call = lambda t, over, out, state: f'<div class="hs-call{" tmp" if out else ""}"{at(t, out)}><span class="hs-av">{e(biz[0])}</span><b>{e(biz)}</b>{state}<i class="keep{"" if out else " gone"}"{at(0, over)}></i></div>'
        when = day.split("'")[0]
        says = [(1.4, "AI receptionist", f"Thanks for calling {biz.split()[0]}. I'm the AI receptionist. How can I help?"), (3.5, ai[0], asks), (5.1, "AI receptionist", f"{when} at {ai[1]} is open. {more[0]}"), (6.7, ai[0], more[1]), (BK, "AI receptionist", f"You're booked for {when.lower() if when == "Today" else when} at {ai[1]} with {ai[2].split(', ')[1]}.")]
        heard = (f'<p class="hs-heard keep"{at(T(1.4))} data-cls="{js([[T(3.5), "you", T(5.1)], [T(6.7), "you2", T(BK)]])}"><small>{seq(*[[T(t), w] for t, w, _ in says])}</small>{seq(*[[T(t), x] for t, _, x in says])}</p>')
        thread = (call(0, 1.2, 2.3, f'<small data-cls="{js([[1.2, "no"]])}">{seq([0, "Calling"], [1.2, "Missed call"])}</small>')
                  + call(A, T(BK), None, f'<small data-cls="{js([[T(1.2), "ai"], [T(BK), "ok"]])}" class="ai ok">{seq([A, "Calling"], [T(1.2), "AI receptionist answered"], [T(BK), f"Booked for {ai[1]}"])}</small><span class="hs-wave tmp"{at(A, T(BK + .6))} data-cls="{js([[T(1.2), "go", T(BK)]])}">{"<s></s>" * 7}</span>{heard}<p class="hs-end keep"{at(T(BK + .9))}>Two calls you couldn\'t take.<b>Two {jobs} booked.</b></p>')
                  + head(biz, "Text messages") + '<div class="hs-msgs">'
                  + them(2.5, "Sorry we missed your call. What can we help with?") + me(3.3, need) + them(4.6, f"<small>Carla, {desk}</small>{e(reply)}") + me(6.0, yes) + them(6.6, e(done)) + "</div>" + typing("Text message")
                  + f'<div class="hs-cut tmp"{at(7.6, 9.2)}><b>Now add the phone line</b>The AI answers the next call.<small>+$99 a month with up to $99 of usage. Anything over is billed as overage.</small></div>')
        day_row = lambda t, n, x: f'<li><b>{e(t)}</b><p><b>{e(n)}</b>{e(x)}</p></li>'
        inbox = (f'<div class="hs-row"{at(1.3)} data-cls="{js([[1.3, "live", T(-.4)], [A, "past", T(BK + .6)], [A, "aside"]])}"><span class="hs-av">{seq([0, "?"], [3.5, who[0]])}</span><p><b>{seq([0, "New caller"], [3.5, who])}</b>{seq([0, "Missed call, just now"], [3.5, short], [6.2, yes])}</p>'
                 f'<em data-cls="{js([[4.0, "g"]])}" class="g">{seq([0, "Missed call"], [2.6, "Auto text sent"], [4.0, "Carla replying"], [4.6, "Carla replied"], [6.8, "Booked"])}</em></div>'
                 f'<div class="hs-row"{at(T(.3))} data-cls="{js([[T(.3), "live"]])}"><span class="hs-av">{e(ai[0][0])}</span><p><b>{e(ai[0])}</b>{seq([A, "Calling now"], [T(1.2), "Answered by the AI"])}</p><em data-cls="{js([[T(BK), "g"]])}" class="g">{seq([A, "Incoming call"], [T(1.2), "AI is on the call"], [T(BK), "Booked by AI"])}</em></div>'
                 f'<h5>{e(day)}</h5><ol class="hs-day">{day_row(*first)}'
                 f'<li class="open tmp"{at(0, 6.9)}><b>{e(new[0])}</b><p><b>Open</b>Nobody booked yet</p></li>'
                 f'<li class="new"{at(6.9)} data-cls="{js([[A, "past", T(BK + .6)]])}"><b>{e(new[0])}</b><p><b>{e(who)}</b>{e(new[1])}</p><em>{e(tag)}</em></li>'
                 f'<li class="open tmp"{at(0, T(BK + .2))}><b>{e(ai[1])}</b><p><b>Open</b>Nobody booked yet</p></li>'
                 f'<li class="new ai"{at(T(BK + .2))}><b>{e(ai[1])}</b><p><b>{e(ai[0])}</b>{e(ai[2])}</p><em>Booked by AI</em></li></ol>')
        return retime(phone(thread, seq([0, "1. Just the CRM: they get a text back"], [7.6, "2. Add the phone line: the AI answers"])) + laptop(app("Inbox", "Shared by the team", inbox), "What your team sees"), T_PHONE)
    T_PHONE = [(0, 0), (1.2, 1.0), (2.5, 1.8), (6.8, 5.0), (7.6, 5.4), (9.2, 6.6), (18.4, 15.8)]  # to the AI's call by about 6 seconds
    home = one("Everline Home Services", "Renee Walsh", "Water heater is leaking", "My water heater is leaking. This is Renee Walsh.",
               "Hi Renee, this is Carla at Everline. Marcus can be there today at 2:00. Does that work?", "Yes, thank you!", "You're booked for today at 2:00.",
               "Today's schedule", ("9:00 AM", "Rachel Stein", "Weak airflow, Kyle"), ("2:00 PM", "Water heater, Marcus"), "New job", ("Joel Barnes", "4:00 PM", "No heat, Kyle"), "Our heat just went out.", more=("What's the address?", "418 Alder Street."))
    salon = one("Lumen Wellness", "Nora Blake", "A cut on Saturday?", "Hi, it's Nora Blake. Do you have anything for a cut Saturday?",
                "Hi Nora, this is Carla at Lumen. Ava has 2:00 on Saturday. Want it?", "Yes please!", "You're booked with Ava, Saturday at 2:00.",
                "Saturday's book", ("9:00 AM", "Elise Grant", "Gloss, Ava"), ("2:00 PM", "Cut, Ava"), "New booking", ("Priya Raman", "3:30 PM", "Blowout, Jade"), "Can I get a blowout Saturday?", "visits", "at your front desk")
    auto = one("Apex Auto Werks", "Omar Reyes", "My brakes are grinding", "My brakes are grinding. This is Omar Reyes.",
               "Hi Omar, this is Carla at Apex. Can you drop it off today at 2:00?", "Yes, thank you!", "You're set for today at 2:00.",
               "Today's drop-offs", ("8:00 AM", "Will Harmon", "Engine light, Dana"), ("2:00 PM", "Brakes grinding, Wade"), "New job", ("Gwen Ivey", "3:30 PM", "Oil service, Dana"), "Can I drop my car off for an oil change?")
    return stage("phone", "Sample: a call is missed, the CRM texts the caller back right away, the team replies from the shared inbox, and the job fills an open spot at 2:00. Then, with the phone line added, the AI receptionist answers the next call and books it.",
                 [("Home services", 15.8, home), ("Salon", 15.8, salon), ("Auto shop", 15.8, auto)], ask=ASK,
                 cls="hs-dv", height=0, narrow=0)


def ledgerpro(note):
    """Paid in the CRM, in the books a moment later, with card fees on their own line. The bank deposit lands, and is matched, the next day."""
    def one(biz, jobs, third, tips=False, day="Monday"):
        T = [0.8, 2.3]  # each payment leaves the CRM here and lands in the books .9 later
        left = "".join(f'<div class="hs-row"><span class="hs-av">{e(n[0])}</span><p><b>{e(n)}</b>{e(x)}</p><em class="g">{seq([0, "Paid by card"], [t, "Sent to your books"])}</em></div>' for t, (n, x) in zip(T, jobs))
        left += '<p class="hs-foot2" data-cls="' + js([[9.0, "fin"]]) + '">' + seq([0, "Cash and checks you record come over too."], [9.0, f"{day}'s books, done in two taps."]) + "</p>" + f'<p class="hs-foot3 keep"{at(9.4)}>One receipt approved. One deposit matched.</p>'
        fly = "".join(f'<span class="hs-fly tmp"{at(t, round(t + 1, 1))} style="--y:{i}"><span class="hs-av">{e(n[0])}</span><b>{e(n)}</b>{AMT}</span>' for i, (t, (n, x)) in enumerate(zip(T, jobs)))
        book = "".join(f'<div class="hs-row keep" data-w="Payment"{at(round(t + .9, 1))}><p><b>{e(n)}</b>{e(x)}</p><em class="g">Card payment</em>{"<u>+</u>" if i else ""}{AMT}</div>' for i, (t, (n, x)) in enumerate(zip(T, jobs)))
        fees = (f'<div class="hs-row hs-late keep" data-w="Tips"{at(3.5)}><p><b>Tips</b>On their own line</p><u>+</u>{AMT}</div>' if tips else "") + f'<div class="hs-row hs-late keep" data-w="Card fees"{at(3.9)}><p><b>Less card fees</b>On their own line</p><u>&minus;</u>{AMT}</div>'
        rec = (f'<div class="hs-row hs-rec hs-late keep" data-w="Receipt"{at(4.5)}><i></i><p><b>{e(third)}</b>{seq([0, "Money out. Snap a photo"], [6.0, "Money out. In your books"])}</p><em data-tap="5.6" data-cls="{js([[6.0, "g"]])}" class="g">{seq([0, "Tap 1: Approve"], [6.0, "Approved"])}</em></div>')
        pain = f'<p class="hs-pain tmp"{at(0, 1.6)}>Card payments land here on their own.<b>No typing them in twice.</b></p>'
        right = pain + (f'<div class="hs-paid" data-cls="{js([[6.8, "sum"]])}">{book}{fees}</div>'
                 f'<div class="hs-row hs-bank hs-late keep on" data-w="Bank deposit"{at(7.0)} data-tap="8.2" data-cls="{js([[8.6, "on"]])}"><i></i><p><b>{seq([0, "Match found"], [8.6, "Equals 1 bank deposit"])}</b>{seq([0, "Tap 2: confirm the match"], [8.6, f"{day}'s card payments match."])}</p><u>=</u>{AMT}</div>' + rec)
        return (phone(app(f"{biz} CRM", f"Paid {day}", left), "Your CRM") + fly + laptop(app("LedgerPro", f'<span class="hs-date">{seq([0, day], [6.6, "Tuesday"])}</span>', right), "Your books"))
    return stage("books", "Sample: two card payments in the CRM go into LedgerPro the same day, and the card fees are recorded on their own line. When the deposit lands, the owner confirms the match with the bank deposit.",
                 [("Home services", 10.6, one("Everline", [("Renee Walsh", "Water heater"), ("Gloria Banks", "Furnace repair")], "Supply house receipt")),
                  ("Salon", 10.6, one("Lumen", [("Maya Torres", "Balayage and gloss"), ("Nora Blake", "Precision cut")], "Color supply receipt", True, "Saturday")),
                  ("Auto shop", 10.6, one("Apex Auto Werks", [("Brenda Ormsby", "Front brakes"), ("Omar Reyes", "Rear brakes")], "Parts store receipt"))],
                 ask=ASK, cls="hs-dv", note=note, height=0, narrow=0)


def pricing(small, big, phone_price, ledger_price, site_price, usage, covers, covers_by, total):
    """People join one at a time and the price holds through the tenth. The second tab carries on past it."""
    def one(people, start, price, step, price_now, extra=0):
        seats = "".join(f'<li{at(step * (i - start + 1)) if i >= start else ""} class="keep"><span class="hs-av">{c}</span></li>' for i, c in enumerate("RKTMAJSDLCWP"[:people])) + "".join(f'<li class="keep out"{at(round(step * (people - start + 1) + .2, 1))}><span class="hs-av">{c}</span></li>' for c in "WP"[:extra])  # on the team, but no login
        n = [[0, f"a month for {start} {'person' if start == 1 else 'people'}"]] + [[step * (i - start + 1), f"a month for {i + 1} people"] for i in range(start, people)]
        end = step * (people - start) + .6
        adds = "".join(f'<li><button type="button" aria-pressed="false" data-add="{k}" data-cls="{js([[round(end + i * .5, 2), "lit", round(end + i * .5 + .5, 2)]])}"><b>{e(a)}</b><span>{e(b)}</span>{f"<small>{e(u)}</small>" if u else ""}</button></li>'
                       for i, (k, a, u, b) in enumerate([("phone", "Phone line", usage, f"+{phone_price} a month"), ("ledgerpro", "LedgerPro books", "Payments go to your books on their own.", f"+{ledger_price} a month"), ("website", "Website", "You own it and pay hosting directly.", f"{site_price} one time")]))
        return (f'<p class="hs-team-l">{"""<span data-by="%s">Only people who log in count. </span>""" % e(json.dumps(dict(zip(TRADES[1:2], ["Booth renters count only if they log in. "])))) if extra else f"Only 10 of your 12 log in? Pick 1 to 10 and pay {small}."}{f"<span class=hs-no-m>12 on the team, 10 log in? Still {small}.</span>" if extra else ""}</p><ol class="hs-seats">{seats}</ol><p class="hs-price"><b>{price}</b>{seq(*n)}</p><p class="hs-mine" aria-live="polite" hidden><b data-sum>{price_now}</b><span data-sum-note>a month in all</span></p><p class="hs-more"><b>Top Shelf CRM. Free setup. No contract.</b><span data-by="{e(json.dumps(covers_by))}">{e(covers)}</span></p><p class="hs-opt">Add only what you want. Tap to see your total.</p><ul class="hs-adds">{adds}</ul><p class="hs-go"><a class="btn btn-main" href="contact.html?want=crm" data-go>Start with the CRM, {price_now} a month</a><small>No credit card. We call you first.<a href="contact.html?want=website">Just the website? {site_price}, no CRM needed</a></small></p>', round(end + 1.9, 1))
    a, da = one(10, 4, f"<span>{small}</span>", .4, small, 2)
    b, db = one(12, 10, seq([0, small], [1.2, big]), 1.2, big)
    return stage("team", f"Sample: the CRM is {small} a month for a team of 1 to 10 people and {big} a month for 11 to 25. A phone line adds {phone_price} a month, LedgerPro adds {ledger_price} a month, and a website is {site_price} one time.",
                 [("1 to 10 people", da, a), ("11 to 25 people", db, b)], cls="hs-duo", tag="", note=f'<a href="#bundle-sec" data-total>{e(total)}</a>', role="group", height=676, narrow=680)


def contact():
    """The customer list comes over from a spreadsheet, row by row, with the notes. The names and colors follow the trade picked on another page."""
    def one(people, sheet="Your spreadsheet", who="Customer"):
        T = [0.9 + i * 1.2 for i in range(3)]
        xl = "".join(f'<li data-cls="{js([[t, "gone"]])}" class="gone"><span>{e(a)}<small>••• ••• ••{n}</small></span><span>{e(b)}</span></li>' for t, (a, n, b) in zip(T, people))
        rows = "".join(f'<div class="hs-row keep"{at(t)}><p><b>{e(a)}</b><i>••{n} · </i>{e(b)}</p></div>' for t, (a, n, b) in zip(T, people))
        moved = seq([0, "0 moved"], *[[t, f"{i + 1} moved" if i < 2 else "All moved"] for i, t in enumerate(T)])
        return (f'<p class="hs-lb hs-lx">{sheet}</p><div class="hs-xl"><ol><li class="hd"><span>{who}</span><span>Notes</span></li>{xl}</ol></div>'
                + win(f"{who}s", "", rows, "Your CRM", "hs-cust").replace("<span></span></p>", f"<span>{moved}</span></p>"))
    return stage("list", "Sample: a customer spreadsheet is moved into the CRM row by row, with each customer's name, number and notes.",
                 [("Home services", 4.9, one([("Maria Okafor", "34", "Dog in yard"), ("Derrick Owens", "71", "Text first"), ("Alan Whitfield", "26", "Gate code")])),
                  ("Salon", 4.9, one([("Maya Torres", "34", "Gloss 9N + 9V"), ("Nora Blake", "71", "Text first"), ("Elise Grant", "26", "Wants Ava")], "Your client list", "Client")),
                  ("Auto shop", 4.9, one([("Will Harmon", "34", "Toyota RAV4"), ("Gwen Ivey", "71", "Text first"), ("Omar Reyes", "26", "Ford F-150")]))],
                 ask=ASK, cls="hs-duo", height=244, narrow=244)
