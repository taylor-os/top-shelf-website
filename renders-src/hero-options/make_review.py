"""Build owner-review.html from the three owners' saved answers (owners/*.json).
Scores, votes and quotes come from the files; only SUM (the plain summaries) is written by hand."""
import json
from html import escape as e
from pathlib import Path

H = Path(__file__).resolve().parent
OWN = [json.loads((H / "owners" / f"{n}.json").read_text(encoding="utf-8")) for n in ("ray", "denise", "marcus")]
TITLES = {
    "CRM": ["A morning in one app", "One job card's trip", "The owner's phone"],
    "Websites": ["The request lands in the CRM", "Sample site reel", "Phone first, then desktop"],
    "Phone": ["Missed call, instant text back", "The whole team rings", "You choose where calls go"],
    "LedgerPro": ["CRM payments go into the books", "Snap a receipt", "Down to zero"],
    "Industries": ["Industry switcher", "Website to CRM flip", "Wall of screens"],
    "Pricing": ["The calculator in motion", "The team grows, the price holds", "Everything in one price"],
    "Contact": ["What happens next", "We bring your customer list over", "Pick your industry, see your CRM"]}
# per page: first pick before the review, (liked, disliked) for A, B, C, and the change to make when it's built
SUM = {
    "CRM": ("A", [("Seeing the exact texts the customer gets.", "Too much to read on the laptop, and it's all heating and plumbing."),
                  ("Easy to follow.", "Every software company shows a card sliding across a board."),
                  ("Money collected and tomorrow's jobs, on one phone.", "Only shows the owner's side, and the floating notes are distracting.")],
            "Make the customer's phone the star, simplify the laptop, and rotate in a second trade such as a salon."),
    "Websites": ("A", [("They see the point right away: a lead comes in with a name and number.", "It could look like the $499 site includes the CRM."),
                       ("Three sites that look nothing alike.", "It doesn't show how a site brings in business, and there's no salon."),
                       ("One tap to call is what their customers do.", "Working on a phone and a computer is the bare minimum now.")],
                 "Add a plain label saying the CRM is separate. Use the sample sites from option B further down the page."),
    "Phone": ("A", [("A missed call is a lost job. All three got it right away.", "It stopped before the job reached the schedule."),
                    ("Three ring, one answers, the others stop.", "Three phones at $99 a line made one owner think $297."),
                    ("Voicemail typed out is handy.", "It looked like a wiring diagram or a flow chart to all three.")],
              "End on the 2:00 appointment landing on the schedule with a name on it."),
    "LedgerPro": ("A", [("Nobody types payments in twice, and the totals add up.", "All three said a real deposit would be smaller, because of card fees."),
                        ("It waits for your OK, and the receipt adds up.", "It doesn't show the CRM, so it could be any receipt app."),
                        ("Ending at zero feels good.", "Two said that excites a bookkeeper, not an owner.")],
                  "Check how card fees come out of your deposits, then show them the same way."),
    "Industries": ("A", [("The salon screen made the salon owner believe it was built for her business.", "It moves on before you can read your own industry."),
                         ("It matches the headline word for word.", "Only three industries, so most people aren't in it."),
                         ("It shows you serve a lot of industries.", "Nobody could read a single screen.")],
                   "Let visitors tap their industry and have it stay there."),
    "Pricing": ("A", [("Every charge has its own line.", "Two said watching the bill climb isn't a good first look."),
                      ("It answers their first question: what happens when I hire someone?", "It ends on $199, and it doesn't say phone and LedgerPro cost extra."),
                      ("Short, with a big clear price.", "\"Everything\" isn't true once you add phone and LedgerPro.")],
                "End on $99 for up to 10, with $199 as a small note. Say under the price that phone and LedgerPro are extra."),
    "Contact": ("A", [("It's honest that a call comes next.", "A form about a form. The call came too fast to believe, so time now passes first."),
                      ("\"Free setup. We move it for you\" answers the thing that stops them from switching.", "They want to see more than names come across."),
                      ("Denise and Marcus both loved seeing their own industry's screen.", "It repeats the Industries page.")],
                "Show more than names coming over, such as notes and past jobs, once you confirm what you can import.")}
SHORT = ["Ray", "Denise", "Marcus"]


def esc(s):
    assert "—" not in s and "–" not in s, s
    return e(s)


def page_rows():
    rows = []
    for i, (name, (mine, opts, change)) in enumerate(SUM.items()):
        ps = [o["pages"][i] for o in OWN]
        assert all(p["page"] == name for p in ps)
        avg = {l: sum(p["options"][l]["score"] for p in ps) / 3 for l in "ABC"}
        votes = {l: [SHORT[k] for k, p in enumerate(ps) if p["pick"] == l] for l in "ABC"}
        win = max("ABC", key=lambda l: (len(votes[l]), avg[l]))
        assert avg[win] == max(avg.values()), name  # votes and scores agree on every page
        rows.append(dict(name=name, mine=mine, opts=opts, change=change, ps=ps, avg=avg, votes=votes, win=win))
    return rows


R = page_rows()
and_ = lambda x: x[0] if len(x) == 1 else ", ".join(x[:-1]) + " and " + x[-1]


def line(r):
    t = TITLES[r["name"]]["ABC".index(r["win"])]
    moved = '<span class="new">Changed from A</span>' if r["win"] != r["mine"] else ""
    return (f'<tr><th scope="row"><a href="#{r["name"].lower()}">{r["name"]}</a></th><td><b class="l">{r["win"]}</b>{esc(t)}{moved}</td>'
            f'<td class="n">{len(r["votes"][r["win"]])} of 3</td><td class="n">{r["avg"][r["win"]]:.1f}</td></tr>')


def opt(r, j):
    l = "ABC"[j]
    like, dis = r["opts"][j]
    v = r["votes"][l]
    return f'''<article class="o{" win" if l == r["win"] else ""}">
<img src="shots/{r["name"].lower()}-{l}.webp" width="900" height="481" loading="lazy" alt="Option {l}: {esc(TITLES[r["name"]][j])}">
<h3><span>{l}</span>{esc(TITLES[r["name"]][j])}</h3>
<div class="sc"><b>{r["avg"][l]:.1f}</b><i style="--w:{r["avg"][l] * 10:.0f}%"></i><span>{"Picked by " + and_(v) if v else "No picks"}</span></div>
<p><b class="y">Liked</b>{esc(like)}</p><p><b class="x">Didn't like</b>{esc(dis)}</p></article>'''


def quotes(r):
    out = ""
    for k, p in enumerate(r["ps"]):
        rows = "".join(f'<li><b>{l} scored {o["score"]}.</b> {esc(o["like"])} {esc(o["dislike"])}</li>' for l, o in p["options"].items())
        out += f'<div><h4>{SHORT[k]} picked {p["pick"]}</h4><p>{esc(p["why"])}</p><ul>{rows}</ul><p><b>Would change:</b> {esc(p["change"])}</p></div>'
    return f'<details><summary>What each owner said about {r["name"]}</summary><div class="q">{out}</div></details>'


def sec(r):
    return f'''<section id="{r["name"].lower()}"><h2>{r["name"]}</h2>
<div class="os">{"".join(opt(r, j) for j in range(3))}</div>
<p class="ch"><b>When we build {r["win"]}</b>{esc(r["change"])}</p>{quotes(r)}</section>'''


WHO = [("Ray", "HVAC and plumbing, 7 people", "The ones that show a real job, a real call or a real price got me. The ones that show off a bunch of screens lost me."),
       ("Denise", "Salon, 9 people", "You have the right thing. You're hiding it."),
       ("Marcus", "Auto repair, 12 people", "The ones that show a real day, a real text or a real number got my attention.")]
for (n, _, q), o in zip(WHO, OWN):
    assert q in o["overall"], n

HTML = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Hero ideas: business owner review</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&family=DM+Serif+Display&display=swap">
<link rel="stylesheet" href="review.css"></head><body>
<header class="w"><p class="eye">AI business owner review</p>
<h1>Show a real job. Skip the wall of screens.</h1>
<p class="lead">Three AI business owners looked at all 21 hero ideas. They agreed with five of my seven first picks and changed my mind on Pricing and Contact.</p>
<a class="btn" href="hero-options.html">Watch the animations</a></header>
<main class="w">
<section class="first"><h2>The lineup I'd build</h2>
<div class="tw"><table><thead><tr><th scope="col">Page</th><th scope="col">Option</th><th scope="col" class="n">Picked by</th><th scope="col" class="n">Score out of 10</th></tr></thead><tbody>{"".join(line(r) for r in R)}</tbody></table></div></section>
<section><h2>Who looked</h2><div class="who">{"".join(f'<figure><blockquote>"{esc(q)}"</blockquote><figcaption><b>{n}</b>{w}</figcaption></figure>' for n, w, q in WHO)}</div>
<p class="note">Ray, Denise and Marcus are AI reviewers playing typical owners, not real customers. They saw four still moments from each animation and weren't told which ones I preferred. Treat this as a strong gut check, and show your favorites to a real owner or two before launch.</p></section>
<section><h2>What they told us</h2><ol class="les">
<li><h3>Too much of it is heating and plumbing</h3><p>Denise nearly gave up until she saw the salon screen. The CRM, Phone and Websites heroes should show more than one trade.</p></li>
<li><h3>Finish the story</h3><p>A missed call that ends as a booked job beats one that ends with "thank you." Ray and Denise both asked for that ending.</p></li>
<li><h3>Say what costs extra</h3><p>They add up the bill in their heads. Phone, LedgerPro and the CRM need to be clearly separate wherever a price shows.</p></li></ol></section>
{"".join(sec(r) for r in R)}
<section class="fix"><h2>Mistakes they caught</h2><div class="two"><div><h3>Fixed in the mockups</h3><ul>
<li>A customer approved $391.81 and then paid $450.58. The difference was a tip, and now it says so.</li>
<li>A call showed as saved while the person was still talking.</li>
<li>The owner's phone said "Good morning" at 4:20 PM.</li>
<li>Phone numbers and cities now come across with the imported customer list.</li>
<li>The 11th person never showed up in the Pricing circles.</li>
<li>The calculator now goes on to the 11 to 25 size, so a 12 person shop sees its own total of $348.</li>
<li>All three asked if one $99 phone line covers a whole team. It does, and the calculator now says so.</li>
<li>On Contact, the call no longer comes the second the form is sent.</li>
<li>Every mockup now says Sample data underneath.</li></ul>
<h3 class="sp">Fixed on your sample websites</h3><ul>
<li>The owners noticed cut off buttons, and the problem was in the sample sites themselves. On 10 of the 13, the menu button ran off the edge of some phone screens. All 13 now fit on every page, and the phone pictures were retaken.</li>
<li>The word "scroll" ran into other text near the phone number. It's now hidden on phones.</li>
<li>On five of them, the phone icon filled the menu. It's now a normal size.</li>
<li>These fixes are on the preview only. They aren't live yet.</li></ul></div>
<div><h3>Still open</h3><ul>
<li><b>Are callers told they're being recorded?</b> Two asked. The phone plan lets you play a "calls are recorded" message, so the Phone page could show it.</li>
<li><b>Is the AI receptionist extra?</b> Two asked after seeing it on the auto repair screen. It only comes with the phone line, so that picture needs a note.</li>
<li><b>Where do card fees go?</b> All three doubted a deposit with no fee taken out. I need your answer before LedgerPro A is built.</li>
<li><b>Who do I call when it breaks?</b> Marcus asked. Your rule is to keep support details off the site, so I left it alone. Do you want to keep it that way? He also asked about canceling, which your Pricing page already covers.</li>
<li>Sample sites show 123-456-7890 and a 4.9 Google rating. All three noticed both.</li>
<li>The sample CRM screens don't agree on the date. Some say Tuesday, December 2 and others say Wednesday.</li></ul></div></div>
<details><summary>Read the full list of problems each owner wrote down</summary><p class="ask">These were written before the fixes above.</p><div class="q">{"".join(f'<div><h4>{n}</h4><ul>' + "".join(f"<li>{esc(x)}</li>" for x in o["problems"]) + "</ul></div>" for n, o in zip(SHORT, OWN))}</div></details></section>
</main></body></html>'''
(H / "owner-review.html").write_text(HTML, encoding="utf-8", newline="\n")
for r in R:
    print(r["name"], r["win"], r["votes"], {k: round(v, 1) for k, v in r["avg"].items()})
