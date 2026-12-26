#!/usr/bin/env python3
"""Points old page addresses in .htaccess at the closest new search page, and gives the new folders clean addresses.
Run after `build.py --live`. A forward changes only when its new page is in sitemap.xml, so held pages are skipped."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TRADE = {  # words in the old address: (software page, answering page, website page)
    r"hvac": ("software/crm-for-hvac", "answering/hvac-answering-service", "web-design/hvac-web-design"),
    r"plumb": ("software/plumbing-crm", "answering/answering-service-for-plumbers", "web-design/plumber-web-design"),
    r"electrici": ("software/crm-for-electrician", "answering/electrician-answering-service", None),
    r"general-contractor": ("software/contractor-crm", "answering/answering-service-for-contractors", "web-design/construction-web-design"),
    r"handyman|garage-door": ("software/home-service-crm", "answering/answering-service-for-contractors", None),
    r"roof": ("software/contractor-crm", "answering/answering-service-for-contractors", "web-design/roofing-web-design"),
    r"solar": (None, "answering/solar-answering-service", None),
    r"pool-service": (None, "answering/pool-service-answering-service", None),
    r"property-management": (None, "answering/property-management-answering-service", None),
    r"law|attorney": (None, "answering/law-firm-answering-service", "web-design/law-firm-web-design"),
    r"restaurant|industry-bars": (None, "answering/restaurant-answering-service", "web-design/restaurant-web-design"),
    r"auto-repair": (None, None, "guides/auto-repair-shop-website-cost"),
    r"real-estate|realtor": (None, None, "web-design/real-estate-website-design"),
}
ONE = {"/gohighlevel-alternative.html": "alternatives/gohighlevel-alternative", "/housecall-pro-alternative.html": "alternatives/housecall-pro-vs-jobber", "/jobber-alternative.html": "alternatives/housecall-pro-vs-jobber"}


def target(old):
    if old in ONE:
        return ONE[old]
    for rx, (soft, ans, web) in TRADE.items():
        if re.search(rx, old):
            if re.search(r"answering|receptionist", old):
                return ans
            if "website" in old:
                return web
            if re.search(r"review|marketing-agency", old):
                return None
            return soft
    if re.search(r"website-costs?\.html$", old):
        return "guides/how-much-does-a-website-cost"
    if re.search(r"answering-service.*cost\.html$", old):
        return "business-phone/answering-service-cost"
    if "receptionist" in old and "-vs-" not in old:
        return "business-phone/ai-receptionist-for-small-business"
    return None


def main():
    f = ROOT / ".htaccess"
    s, n = f.read_text(encoding="utf-8"), 0
    live = (ROOT / "sitemap.xml").read_text(encoding="utf-8")

    def one(m):
        nonlocal n
        new = target(m[1])
        if new and f"/{new}</loc>" in live:
            n += 1
            return f"Redirect 301 {m[1]} /{new}"
        return m[0]
    s = re.sub(r"^Redirect 301 (/\S+\.html) (/\S+)$", one, s, flags=re.M)
    rule = "  # Search pages: /software/crm-for-hvac serves software/crm-for-hvac.html.\n  RewriteRule ^(software|answering|web-design|alternatives|business-phone|features|guides)/([a-z0-9-]+)/?$ $1/$2.html [L]\n"
    if "# Search pages:" not in s:
        s = s.replace("  RewriteRule ^booking/?$ booking.html [L]\n", "  RewriteRule ^booking/?$ booking.html [L]\n\n" + rule, 1)
    f.write_text(s, encoding="utf-8", newline="\n")
    print(n, "old addresses now go to a search page")


assert target("/crm-for-plumbers.html") == "software/plumbing-crm" and target("/family-law-answering-service-cost.html") == "answering/law-firm-answering-service" and target("/crm-for-salons.html") is None
if __name__ == "__main__":
    main()
