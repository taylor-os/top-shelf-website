#!/usr/bin/env python3
"""Checks every standalone search page's words before it is built.  python scripts/pages/check.py [slug ...]
Exits 1 if anything is wrong. Uniqueness: share of a page's six-word runs that appear on no other page (Google's scaled-content bar is 40%; ours is 85%)."""
import re
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).parent
P = {f"/{f.parent.name}/{f.stem}": runpy.run_path(str(f))["P"] for f in sorted((HERE / "content").rglob("*.py"))}
only = [a.strip("/").split("/")[-1] for a in sys.argv[1:]]
bad = []
BAN = {
    r"[–—]": "dash", r"(?i)\b(911|emergency|emergencies)\b": "emergency calls are never mentioned", r"(?i)coming soon": "coming soon",
    r"(?i)\b(seamless|robust|leverage|elevate|unlock(?!ed| your phone)|empower|streamline|game.?chang|cutting.edge|effortless|supercharge|revolutioni[sz]e|landscape|delve|hassle|peace of mind|one.stop)": "sales word",
    r"(?i)not just [^.]{3,60}(but|it's)": "not just X but Y", r"(?i)\bmissed? (the|a) leak\b": "say gap", r"(?i)signature plan": "signature plan",
    r"(?i)(guarantee|guaranteed) (rank|first|#1|result)": "promise", r"(?i)\bour (customers|clients) (say|love|save|report)": "customer result",
    r"(?i)AI (receptionist )?(books|booked|schedules) (the|your|a|an|jobs|appointments)": "the phone AI takes messages, it doesn't book",
    r"(?i)reply C\b|about \d+ minutes (out|away)": "no reply-C, no minutes in the text", r"\bWO \d": "work orders have no numbers",
    r"(?i)(ask|asks|asking) (your|the) (own )?questions (you|in your)": "the owner doesn't write the AI's questions", r"(?i)(?<!isn\'t )(?<!not )(?<!wrote )(?<!review )(?<!reviewer )(on|in|from) the (app|play) stores?\b(?! (review|on [A-Z]))": "not in the stores",
    r"(?i)pick(s|ed)? (a|their|their own|an open) (time|slot) (online|on your site)": "customers send a request, they don't pick a time",
    r"(?i)(start|try) (a |your |our )?free trial": "no trial", r"(?i)24/7 (live )?(human|person)": "no live people",
}


def strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            if k not in ("acc", "want", "trade", "kind", "biz", "tab", "site", "src", "more", "bg", "id", "on", "area", "k"):
                yield from strings(v)
    elif isinstance(x, (list, tuple)):
        for v in x:
            yield from strings(v)


words = {}
HELD = {u for u, p in P.items() if p.get("phone") or p.get("hold")}
for u, p in P.items():
    if not (p.get("phone") or p.get("hold")):  # a sentence that sends the reader to a held page has to leave with it
        for s in strings(p):
            for sen in re.split(r"(?<=[.!?”])\s+", re.sub(r"\{\?.*?\?\}", "", s)):
                if any(l.split("#")[0] in HELD for l in re.findall(r"\[\[([^|\]]+)\|", sen)) and re.search(r"(?i)\b(see|read|hear|here's|listen|more (on|at)|page|look at|compare that)\b", sen):
                    bad.append((u, "points at a held page: wrap it in {? ?}", sen))
    text = [re.sub(r"\[\[[^|\]]+\||\]\]|\*\*|\{\?|\?\}", "", s) for s in strings(p)]
    words[u] = text
    for s in text:
        for rx, why in BAN.items():
            m = re.search(rx, s)
            if m:
                bad.append((u, why, s[max(0, m.start() - 40):m.end() + 40]))
    for k in ("nav", "hub", "title", "desc", "hero", "body", "faq", "more", "close"):
        if not p.get(k):
            bad.append((u, "missing", k))
    if not 30 <= len(p["title"]) <= 72:
        bad.append((u, f"title is {len(p['title'])} characters", p["title"]))
    if not 110 <= len(p["desc"]) <= 170:
        bad.append((u, f"description is {len(p['desc'])} characters", p["desc"]))
    if len(p["faq"]) < 6:
        bad.append((u, "fewer than 6 questions", str(len(p["faq"]))))
    if len(p["body"]) < 4:
        bad.append((u, "fewer than 4 sections", str(len(p["body"]))))
    if len(p["more"]) < 5:
        bad.append((u, "fewer than 5 related pages", str(len(p["more"]))))
    n = sum(len(s.split()) for s in text)
    if n < 850:
        bad.append((u, "thin", f"{n} words"))
    links = len(re.findall(r"\[\[/", " ".join(strings(p))))
    if links < 2:
        bad.append((u, "fewer than 2 links in the words", str(links)))
    ph = p["folder"] if "folder" in p else u.split("/")[1]
    if ph in ("answering", "business-phone") and not p.get("phone"):
        bad.append((u, "phone page without phone=True", ""))

run = lambda ts: {tuple(w[i:i + 6]) for t in ts for w in [re.findall(r"[a-z0-9$']+", t.lower())] for i in range(len(w) - 5)}
sh = {u: run(t) for u, t in words.items()}
count = {}
for s in sh.values():
    for g in s:
        count[g] = count.get(g, 0) + 1
low = []
for u, s in sh.items():
    share = sum(count[g] == 1 for g in s) / max(1, len(s))
    low.append((share, u))
    if share < .85:
        rep = sorted((g for g in s if count[g] > 1), key=lambda g: -count[g])[:4]
        bad.append((u, f"only {share:.0%} its own words", " | ".join(" ".join(g) for g in rep)))
for field in ("title", "desc"):
    seen = {}
    for u, p in P.items():
        k = p[field].lower()
        if k in seen:
            bad.append((u, f"same {field} as {seen[k]}", p[field]))
        seen[k] = u
bad = [b for b in bad if not only or b[0].split("/")[-1] in only]
for b in bad:
    print(" :: ".join(b))
low.sort()
print(f"{len(P)} pages, {len(bad)} problems. Least unique: " + ", ".join(f"{u} {s:.0%}" for s, u in low[:3]))
sys.exit(bool(bad))
