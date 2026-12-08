#!/usr/bin/env python3
"""Regenerate sitemap.xml from the pages the site generator builds (minus thank-you.html).
lastmod is the file's mtime as a date.

Usage:  python scripts/build_sitemap.py   (from repo root, after python scripts/sitegen/build.py)
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitegen.build import PAGES, ROOT, SITE  # noqa: E402

PRIORITY = {"index.html": ("weekly", "1.0"), "booking.html": ("weekly", "0.8"), "pricing.html": ("weekly", "0.8"),
            "contact.html": ("weekly", "0.8"), "privacy.html": ("yearly", "0.3"), "terms.html": ("yearly", "0.3")}


def entries():
    """[(loc, lastmod, changefreq, priority)] for every page in PAGES except thank-you.html."""
    rows = []
    for p in PAGES:
        if p == "thank-you.html":
            continue
        loc = SITE + "/" if p == "index.html" else SITE + "/booking" if p == "booking.html" else f"{SITE}/{p}"
        cf, pr = PRIORITY.get(p, ("monthly", "0.7"))
        lm = datetime.date.fromtimestamp(os.path.getmtime(ROOT / p)).isoformat()
        rows.append((loc, lm, cf, pr))
    return rows


def main():
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    rows = entries()
    for url, lm, cf, pr in rows:
        lines.append(f'  <url><loc>{url}</loc><lastmod>{lm}</lastmod><changefreq>{cf}</changefreq><priority>{pr}</priority></url>')
    lines.append('</urlset>\n')
    (ROOT / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote sitemap.xml with {len(rows)} URLs")


if __name__ == "__main__":
    main()
