import re, shutil, json, sys, os
from pathlib import Path
R = Path(sys.argv[1]); O = Path(sys.argv[2])
PAGES = ["index.html", "crm.html", "websites.html", "phone.html", "ledgerpro.html", "industries.html", "pricing.html", "contact.html", "faq.html", "compare.html", "booking.html", "terms.html", "privacy.html", "thank-you.html"]
PAGES += sorted(p.relative_to(R).as_posix() for p in (R / "industries").glob("*.html"))
SKIP = {"assets/site/concierge.js", "assets/events.js", "assets/site/booking.js"}
shutil.rmtree(O, ignore_errors=True); O.mkdir()
refs = set()
for pg in PAGES:
    html = (R / pg).read_text(encoding="utf-8")
    (O / pg).parent.mkdir(exist_ok=True); (O / pg).write_text(html, encoding="utf-8")
    for m in re.findall(r'(?:src|href|srcset|data-[a-z]+)="([^"#]+)"', html):
        for part in m.split(","):
            p = part.strip().split(" ")[0].split("?")[0]
            if p and not p.startswith(("/", "http", "mailto", "tel", "data")): p = os.path.normpath((Path(pg).parent / p).as_posix()).replace("\\", "/")
            if p and not re.match(r"^(https?:|mailto:|tel:|data:|//)", p) and (R / p).is_file():
                refs.add(p)
for p in [r for r in refs if r.endswith(".css")]:
    css = (R / p).read_text(encoding="utf-8")
    for u in re.findall(r'url\(["\']?([^"\')]+)', css):
        if u.startswith(("data:", "http")): continue
        q = os.path.normpath((Path(p).parent / u.split("?")[0]).as_posix()).replace("\\", "/")
        if (R / q).is_file(): refs.add(q)
# files named only inside scripts or data (menu icons, the industry pictures)
for src in [R / pg for pg in PAGES] + sorted((R / "assets/site").glob("*.js")):
    for q in re.findall(r"assets/[\w./-]+\.(?:webp|svg|png|jpg|avif|mp4|woff2)", src.read_text(encoding="utf-8")):
        if (R / q).is_file(): refs.add(q)
refs |= {q.relative_to(R).as_posix() for q in (R / "assets/icons").glob("*.svg")}
out = []
for p in sorted(r for r in refs - SKIP if not r.endswith(".html")):
    (O / p).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(R / p, O / p); out.append(p)
# preview only: the Contact page works, but can't send; no analytics; the sample sites come along
js = (O / "assets/site/contact.js").read_text(encoding="utf-8"); i = js.index("      fetch(leadUrl(form.action"); j = js.index('.catch(function () { fail("We couldn\'t reach our server."); });', i)
js = js[:i] + '      btn.textContent = "Preview only. Nothing was sent.";' + js[js.index("\n", j):]
assert "fetch(" not in js; (O / "assets/site/contact.js").write_text(js, encoding="utf-8")
for f in sorted((R / "websites").rglob("*")):
    q = f.relative_to(R).as_posix()
    if f.is_file() and f.suffix not in (".md",) and f.name != ".htaccess":
        (O / q).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, O / q); out.append(q)
GA = re.compile(r'<script async src="https://www\.googletagmanager[^>]*></script>|<script>(?:(?!</script>).)*?gtag\((?:(?!</script>).)*</script>', re.S)
for pg in PAGES:
    t = GA.sub("", (O / pg).read_text(encoding="utf-8"))
    t = t.replace('action="https://top-shelf-production.up.railway.app/api/website-lead" method="post"', 'action="#" onsubmit="return false"')
    t = re.sub(r'<script src="(?:\.\./)?(?:assets/events|assets/site/concierge|assets/site/booking)\.js[^>]*></script>\n?', "", t)
    if pg == "booking.html": t = t.replace("</h1>", '</h1><p style="margin:12px 0;color:#E4C98A">Preview only: open times don\'t load here.</p>', 1)
    assert "website-lead" not in t and "googletagmanager" not in t, pg
    (O / pg).write_text(t, encoding="utf-8")
json.dump(PAGES + out, open(O / "_files.json", "w"))
print(len(out) + len(PAGES), "files", sum((O / p).stat().st_size for p in PAGES + out) // 1024 // 1024, "MB")
