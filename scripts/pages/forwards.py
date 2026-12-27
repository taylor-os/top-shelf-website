#!/usr/bin/env python3
"""Points old page addresses in .htaccess at the closest new search page, and gives the new folders clean addresses.
Run after `build.py --live`. A forward changes only when its new page is in sitemap.xml, so held pages are skipped."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
W, A, S = "web-design/", "answering/", "software/"
TRADE = {  # words in the old address: (software pages, answering pages, website pages), best first; the first one that is live wins
    r"immigration": ([S + "immigration-crm", S + "law-firm-crm"], [A + "law-firm-answering-service"], [W + "law-firm-web-design"]),
    r"nail-salon": ([S + "nail-salon-software"], [A + "salon-answering-service"], [W + "salon-website-design"]),
    r"-movers|mover-|moving-company": ([S + "moving-company-crm"], [], []),
    r"painter|painting": ([S + "painting-contractor-software"], [], []),
    r"flooring": ([S + "flooring-software"], [], []),
    r"mobile-mechanic": ([S + "mobile-mechanic-software"], [], []),
    r"junk-removal": ([S + "junk-removal-software"], [], [W + "junk-removal-website-design"]),
    r"pressure-washing": ([S + "pressure-washing-software"], [], []),
    r"window-cleaning": ([S + "window-cleaning-crm"], [], []),
    r"house-cleaning|cleaning-business": ([S + "cleaning-business-software"], [], []),
    r"hvac": ([S + "crm-for-hvac"], [A + "hvac-answering-service"], [W + "hvac-web-design"]),
    r"plumb": ([S + "plumbing-crm"], [A + "answering-service-for-plumbers"], [W + "plumber-web-design"]),
    r"electrici": ([S + "crm-for-electrician"], [A + "electrician-answering-service"], [W + "electrician-web-design"]),
    r"general-contractor": ([S + "contractor-crm"], [A + "answering-service-for-contractors"], [W + "contractor-web-design", W + "construction-web-design"]),
    r"garage-door": ([S + "garage-door-software", S + "home-service-crm"], [A + "home-services-answering-service", A + "answering-service-for-contractors"], [W + "home-service-web-design"]),
    r"handyman": ([S + "handyman-software", S + "home-service-crm"], [A + "home-services-answering-service", A + "answering-service-for-contractors"], [W + "handyman-website-design", W + "home-service-web-design"]),
    r"roof": ([S + "roofing-crm", S + "contractor-crm"], [A + "roofing-answering-service", A + "answering-service-for-contractors"], [W + "roofing-web-design"]),
    r"landscap": ([S + "landscaping-business-software", S + "home-service-crm"], [A + "landscaping-answering-service"], [W + "landscaping-web-design"]),
    r"pest-control": ([S + "pest-control-software", S + "home-service-crm"], [A + "pest-control-answering-service"], [W + "pest-control-web-design"]),
    r"tree-service": ([S + "tree-service-software", S + "home-service-crm"], [], [W + "tree-service-website-design"]),
    r"appliance-repair": ([S + "appliance-repair-software", S + "home-service-crm"], [A + "appliance-repair-answering-service"], []),
    r"locksmith": ([S + "home-service-crm"], [A + "locksmith-answering-service"], []),
    r"home-inspector": ([], [A + "ai-receptionist-for-home-inspectors"], []),
    r"solar": ([S + "solar-crm"], [A + "solar-answering-service"], []),
    r"pool-service": ([S + "pool-service-software"], [A + "pool-service-answering-service"], []),
    r"property-management|property-manager": ([S + "property-management-crm"], [A + "property-management-answering-service"], []),
    r"personal-injury": ([S + "law-firm-crm"], [A + "personal-injury-answering-service", A + "law-firm-answering-service"], [W + "law-firm-web-design"]),
    r"criminal-defense": ([S + "law-firm-crm"], [A + "criminal-defense-answering-service", A + "law-firm-answering-service"], [W + "law-firm-web-design"]),
    r"law-|lawyer|attorney": ([S + "law-firm-crm"], [A + "law-firm-answering-service"], [W + "law-firm-web-design"]),
    r"mortgage": ([], [A + "answering-service-for-mortgage-brokers"], []),
    r"insurance-agen": ([S + "insurance-agency-crm"], [A + "insurance-answering-service"], [W + "insurance-agency-website-design"]),
    r"restaurant|industry-bars": ([S + "restaurant-crm"], [A + "restaurant-answering-service"], [W + "restaurant-web-design"]),
    r"auto-repair": ([S + "auto-repair-shop-management-software"], [A + "auto-repair-answering-service"], [W + "auto-repair-website-design", "guides/auto-repair-shop-website-cost"]),
    r"real-estate|realtor": ([S + "crm-for-real-estate-agent"], [A + "real-estate-answering-service"], [W + "real-estate-website-design"]),
    r"orthodontist": ([S + "crm-for-orthodontists"], [], [W + "dental-web-design"]),
    r"dentist|dental": ([S + "dental-crm"], [], [W + "dental-web-design"]),
    r"chiropractor": ([], [], [W + "chiropractor-web-design"]),
    r"veterinar": ([S + "veterinary-crm"], [A + "veterinary-answering-service"], [W + "veterinary-website-design"]),
    r"med-spa": ([S + "med-spa-crm", S + "spa-software"], [A + "salon-answering-service"], [W + "med-spa-web-design"]),
    r"massage": ([S + "massage-booking-software"], [A + "salon-answering-service"], [W + "spa-web-design"]),
    r"day-spa": ([S + "spa-software"], [A + "salon-answering-service"], [W + "spa-web-design", W + "med-spa-web-design"]),
    r"barber": ([S + "barber-shop-software"], [A + "salon-answering-service"], [W + "salon-website-design"]),
    r"hair-salon|for-salons": ([S + "hair-salon-software"], [A + "salon-answering-service"], [W + "salon-website-design"]),
    r"car-dealer|used-car|car-lot": ([S + "crm-for-car-dealership"], [], [W + "car-dealer-web-design"]),
    r"personal-trainer": ([S + "personal-trainer-crm"], [], [W + "personal-trainer-website-design"]),
    r"accountant|-cpa": ([], [], [W + "accountant-website-design"]),
    r"therapist": ([], [], [W + "web-design-for-therapists"]),
}
V = "alternatives/"
ONE = {"/auto-repair-shop-website-cost.html": ["guides/auto-repair-shop-website-cost"], "/gohighlevel-alternative.html": [V + "gohighlevel-alternative"], "/housecall-pro-alternative.html": [V + "housecall-pro-alternative", V + "housecall-pro-vs-jobber"], "/jobber-alternative.html": [V + "jobber-alternative", V + "housecall-pro-vs-jobber"], "/servicetitan-alternative.html": [V + "servicetitan-alternative"], "/birdeye-alternative.html": [V + "birdeye-alternative"], "/podium-alternative.html": [V + "podium-alternative"], "/vagaro-alternative.html": [V + "vagaro-alternatives", V + "vagaro-vs-glossgenius"], "/how-do-property-managers-get-more-doors.html": ["guides/how-to-get-more-property-management-doors"]}


def targets(old):
    if old in ONE:
        return ONE[old]
    for rx, (soft, ans, web) in TRADE.items():
        if re.search(rx, old):
            return ans if re.search(r"answering|receptionist", old) else web if "website" in old else [] if re.search(r"review|marketing|physical", old) else soft
    if re.search(r"website-costs?\.html$", old):
        return ["guides/how-much-does-a-website-cost"]
    if re.search(r"answering-service.*cost\.html$", old):
        return ["business-phone/answering-service-cost"]
    if "receptionist" in old and "-vs-" not in old:
        return ["business-phone/ai-receptionist-for-small-business"]
    return []


def main():
    f = ROOT / ".htaccess"
    s, n = f.read_text(encoding="utf-8"), 0
    live = (ROOT / "sitemap.xml").read_text(encoding="utf-8")

    def one(m):
        nonlocal n
        new = next((t for t in ([] if "gone" in m[0].split("/")[0] and m[1] not in ONE else targets(m[1])) if f"/{t}</loc>" in live), None)
        if new:
            n += 1
            return f"Redirect 301 {m[1]} /{new}"
        return m[0]
    s = re.sub(r"^Redirect (?:301|gone) (/\S+\.html)(?: (/\S+))?$", one, s, flags=re.M)
    rule = "  # Search pages: /software/crm-for-hvac serves software/crm-for-hvac.html.\n  RewriteRule ^(software|answering|web-design|alternatives|business-phone|features|guides|templates|bookkeeping)/([a-z0-9-]+)/?$ $1/$2.html [L]\n"
    if "# Search pages:" not in s:
        s = s.replace("  RewriteRule ^booking/?$ booking.html [L]\n", "  RewriteRule ^booking/?$ booking.html [L]\n\n" + rule, 1)
    s = re.sub(r"  # Search pages:.*\n  RewriteRule .*\n", lambda _: rule, s)  # a folder may be new since the last time
    f.write_text(s, encoding="utf-8", newline="\n")
    print(n, "old addresses now go to a search page")


assert targets("/crm-for-plumbers.html") == ["software/plumbing-crm"] and targets("/family-law-answering-service-cost.html") == ["answering/law-firm-answering-service"] and targets("/for-physical-therapists.html") == [] and targets("/crm-for-lawn-care.html") == []
if __name__ == "__main__":
    main()
