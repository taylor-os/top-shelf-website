"""Build final-review.html from the last round of reviews (owners/final/*.json). Scores and quotes come from the files."""
import json
from html import escape as e
from pathlib import Path

H = Path(__file__).resolve().parent
WHO = {"ray": ("Ray", "HVAC and plumbing, 7 people"), "denise": ("Denise", "Salon, 9 people"),
       "marcus": ("Marcus", "Auto repair, 12 people"), "ceo": ("CEO", "Top Shelf")}
NAMES = {"crm": "CRM", "websites": "Websites", "phone": "Phone", "ledgerpro": "LedgerPro", "pricing": "Pricing",
         "contact": "Contact", "industries": "Industries"}
R = {k: json.loads((H / "owners/final" / f"{k}.json").read_text(encoding="utf-8")) for k in WHO}
P = {p: {k: next(x for x in R[k]["pages"] if x["page"] == p) for k in WHO} for p in NAMES}
AVG = {p: sum(v["score"] for v in P[p].values()) / 4 for p in NAMES}
# the reviewers type dashes; the page doesn't use them
t = lambda s: e(s.replace(" — ", ", ").replace("—", ", ").replace("–", " to "))
rows = "".join(f'<tr><th scope="row"><a href="#{p}">{n}</a></th>' + "".join(f'<td class="n">{P[p][k]["score"]:g}</td>' for k in WHO)
               + f'<td class="n"><b>{AVG[p]:.1f}</b></td></tr>' for p, n in NAMES.items())
secs = "".join(f'<section id="{p}"><h2>{n}: {AVG[p]:.1f}</h2><div class="q by2">' + "".join(
    f'<div><h4>{WHO[k][0]}, {v["score"]:g}</h4><p><b class="y">Liked</b>{t(v["like"])}</p><p><b class="x">Didn\'t like</b>{t(v["dislike"])}</p>'
    f'<p><b>Would change:</b> {t(v["changes"][0]) if v["changes"] else "Nothing named."}</p></div>' for k, v in P[p].items()) + "</div></section>"
    for p, n in NAMES.items())
who = "".join(f'<figure><blockquote>{t(R[k]["overall"])}</blockquote><figcaption><b>{n}</b>{w}</figcaption></figure>' for k, (n, w) in WHO.items())
nines = [n for p, n in NAMES.items() if AVG[p] >= 9]
top, low = max(AVG.values()), min(AVG, key=AVG.get)
best = " and ".join(n for p, n in NAMES.items() if AVG[p] == top)
(H / "final-review.html").write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Finished pages: final scores</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&family=DM+Serif+Display&display=swap">
<link rel="stylesheet" href="review.css"></head><body>
<header class="w"><p class="eye">AI owner and CEO review</p><h1>Final scores for the finished pages</h1>
<p class="lead">{len(nines) or "None"} of the 7 pages averaged 9 or higher, which was the goal. {best} came out highest at {top:.1f} and {NAMES[low]} lowest at {AVG[low]:.1f}.</p>
<a class="btn" href="crm.html">See the pages</a></header>
<main class="w"><section class="first sc5"><h2>Scores out of 10</h2><div class="tw"><table><thead><tr><th scope="col">Page</th>{"".join(f'<th scope="col" class="n">{n}</th>' for n, _ in WHO.values())}<th scope="col" class="n">Average</th></tr></thead><tbody>{rows}</tbody></table></div></section>
<section><h2>Overall</h2><div class="who four">{who}</div><p class="note">All four are AI reviewers playing a part, not real customers. Each was new to the site and wasn't shown earlier scores. The same page can move about half a point between reviewers.</p></section>
<section><h2>After the scores</h2><div class="two"><div><h3>Mistakes they found, now fixed</h3><p class="ask">The scores above are from before these fixes.</p><ul>
<li>On Contact, the total from Pricing stayed the same when you unticked a box. Now it goes away and links you back to Pricing for a new one.</li>
<li>On the salon board, green now means a visit is on track: booked, confirmed, in the chair or paid. "Not confirmed" and "Deposit asked" stand out.</li>
<li>Scenes no longer flash their finished frame when the page loads.</li>
<li>The team inbox on the Phone page no longer jumps on a phone.</li>
<li>A leftover label no longer shows behind the tap circle on LedgerPro.</li>
<li>The estimate and the invoice on the CRM page now name the job the same way.</li>
<li>Picking an industry no longer moves the buttons under your finger.</li>
<li>A law firm, gym or restaurant now sees its own name in the Contact headline.</li></ul>
<h3 class="sp">The main suggestions I left out</h3><ul>
<li>Shorter CRM, Websites and Phone scenes. They run 15 to 19 seconds. Cutting more would drop the parts other reviewers liked.</li>
<li>Everyday cars on the auto board. The sample shop, Apex, is a European specialist on its sample site and CRM screens, so that means redoing those too.</li>
<li>A "just the website" link in the Pricing opening. The Websites page already has its own button for that.</li>
<li>A different opening for LedgerPro. It's still the weakest page, and the next one I'd rework.</li></ul></div>
<div><h3>What only you can give them</h3><ul>
<li><b>A real photo of you,</b> one line about who you are, and how soon you call back. Three of the four asked for some of this on Contact, which scored 7.6.</li>
<li><b>Real customers.</b> Ray said every company on the site is a sample.</li>
<li><b>What website hosting costs a month.</b> Marcus called it the one open cost.</li>
<li><b>Whether a deposit can go out by itself</b> after the AI or the website chat books someone. Denise wants to see that.</li>
<li><b>Bigger totals in writing,</b> such as the CRM and LedgerPro for 11 to 25 people. Those sums aren't in your approved facts yet, so the site only works them out when someone taps.</li></ul></div></div></section>
{secs}</main></body></html>''', encoding="utf-8", newline="\n")
print({p: round(a, 2) for p, a in AVG.items()})
