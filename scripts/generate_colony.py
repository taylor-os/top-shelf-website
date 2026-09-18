#!/usr/bin/env python3
"""Colony page generator (plan §5 "Problem / symptom" template + §6 link sculpting).
Reuses the same shell/mechanics as generate_corpus.py (GA4, nav, footer, events) but a
LIGHTER body: one real question as H1, a 40-60 word direct answer first (AEO), then
depth, then a bridge to the ONE money page it most implies + up to its trade hub.
Schema: FAQPage (the H1 question + 2 supporting FAQs) + BreadcrumbList — no Service
schema, colony pages don't sell one specific SKU.

Colony specs are NOT invented here — every H1 question in scripts/colony_specs.py is
grounded in a real DataForSEO People-Also-Ask pull (see the handoff for the seed
keywords used). This script owns only the mechanics.

Run:  python scripts/generate_colony.py
"""
import os, re, json, sys, io

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

from generate_corpus import extract_shell, esc, title_case, section, final_cta, EVENTS

SITE = "https://www.topshelfsolutions.io"


def hero(spec):
    return f'''<section class="page-hero">
  <div class="container page-hero-inner">
    <span class="eyebrow reveal">{esc(spec["eyebrow"])}</span>
    <h1 class="display display-lg reveal">{spec["h1_html"]}</h1>
    <p class="page-hero-sub reveal">{spec["answer_block"]}</p>
  </div>
</section>'''


def bridge_block(spec):
    b = spec["bridge"]
    return f'''<section class="section rule-top">
  <div class="container" style="text-align:center">
    <span class="eyebrow reveal">Where Top Shelf Fits</span>
    <h2 class="display reveal" style="margin:1rem 0 1rem">{b["h2_html"]}</h2>
    <p class="reveal" style="color:var(--ink-2);max-width:60ch;margin:0 auto 1.6rem;line-height:1.8">{b["body_html"]}</p>
    <div class="reveal" style="display:flex;gap:.8rem;justify-content:center;flex-wrap:wrap">
      <a href="{b["money_href"]}" class="btn btn-gold">{esc(b["money_cta"])} <span class="arr">&rarr;</span></a>
      <a href="{spec["hub_slug"]}" class="btn btn-line">{esc(spec["hub_cta"])}</a>
    </div>
  </div>
</section>'''


def faq_block(spec):
    rows = "\n".join(
        f'''      <div class="qa-row reveal"><span class="qa-num">{i:02d}</span><div><p class="qa-q">{esc(q)}</p><p class="qa-a">{a}</p></div></div>'''
        for i, (q, a) in enumerate(spec["faqs"], 1))
    return f'''<section class="section rule-top">
  <div class="container">
    <span class="eyebrow reveal">Related Questions</span>
    <h2 class="display reveal" style="margin:1rem 0 1.6rem">More From {title_case(spec["trade_plural"])}</h2>
    <div class="qa-list">
{rows}
    </div>
  </div>
</section>'''


def jsonld(spec):
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": spec["hub_name"], "item": f"{SITE}/{spec['hub_slug']}"},
        {"@type": "ListItem", "position": 3, "name": spec["breadcrumb_leaf"], "item": f"{SITE}/{spec['slug']}.html"}]}
    strip = lambda t: re.sub(r"<[^>]+>", "", t)
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": spec["h1_text"], "acceptedAnswer": {"@type": "Answer", "text": strip(spec["answer_block"])}}
    ] + [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}}
        for q, a in spec["faqs"]]}
    return "\n".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>' for o in (crumb, faq))


def build_page(spec, shell=None):
    shell = shell or extract_shell()
    body_sections = "\n".join(section(s["h2_html"], s["body_html"]) for s in spec["sections"])
    head_extra = f'''<title>{esc(spec["title"])}</title>
<meta name="description" content="{esc(spec["meta_desc"])}">
<link rel="canonical" href="{SITE}/{spec["slug"]}.html">
<meta name="robots" content="index,follow">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(spec["og_title"])}">
<meta property="og:description" content="{esc(spec["meta_desc"])}">
<meta property="og:url" content="{SITE}/{spec["slug"]}.html">
<meta property="og:image" content="{shell["og_img"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(spec["og_title"])}">
<meta name="twitter:description" content="{esc(spec["meta_desc"])}">
{jsonld(spec)}'''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
{shell["head"]}
{head_extra}
</head>
<body data-trade="{esc(spec["trade_slug"])}">
{shell["nav"]}
<main>
{hero(spec)}
{body_sections}
{bridge_block(spec)}
{faq_block(spec)}
{final_cta(spec)}
</main>
{shell["footer"]}
{shell["tail"]}
{EVENTS}
</body>
</html>'''


try:
    from colony_specs import SPECS
except Exception as _e:
    print(f"note: no colony specs loaded yet ({_e})")
    SPECS = []


def _selfcheck(spec, shell):
    page = build_page(spec, shell)
    assert page.count("<h1") == 1, f"{spec['slug']}: must have exactly one h1"
    assert page.count("application/ld+json") == 2, f"{spec['slug']}: expected 2 schema blocks (Breadcrumb+FAQ)"
    assert 'rel="canonical"' in page and "og:title" in page and "twitter:card" in page
    words = len(re.sub(r"<[^>]+>", " ", re.search(r"<main>(.*?)</main>", page, re.S).group(1)).split())
    assert words >= 400, f"{spec['slug']}: only {words} body words (need >=400)"
    desc_len = len(spec["meta_desc"])
    assert 50 <= desc_len <= 165, f"{spec['slug']}: meta description {desc_len} chars (need 50-165)"
    return words


if __name__ == "__main__":
    if not SPECS:
        print("no SPECS to build — add scripts/colony_specs.py")
        sys.exit(0)
    shell = extract_shell()
    for spec in SPECS:
        words = _selfcheck(spec, shell)
        out = f"{spec['slug']}.html"
        open(out, "w", encoding="utf-8", newline="").write(build_page(spec, shell))
        print(f"wrote {out} ({words} words)")
    print(f"\n{len(SPECS)} colony pages built + selfchecked OK")
