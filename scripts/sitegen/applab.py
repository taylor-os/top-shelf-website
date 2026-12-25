"""The live app hero: the sample CRM (desktop + phone) as a clickable app that fades out at the bottom.

The home page uses it (build.home calls build_screens and stage). On its own:
  python scripts/sitegen/applab.py      also writes hero-lab.html, a noindex test page

The app screens are the same HTML mockups the site's screenshots are rendered from
(renders-src/industry-crm/screens/home-services/). Each one is copied into assets/app/ with its
links fixed and a small script added: the menu (desktop sidebar, phone tab bar) switches screens,
nothing inside a page can be clicked. The page is noindex and not linked from the site.
"""
import json
import re
import shutil
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SRC = ROOT / "renders-src/industry-crm/screens/home-services"
KIT = ROOT / "renders-src/industry-crm/kit"
OUT = ROOT / "assets/app"

# menu label -> source screen. A label whose file doesn't exist yet stays unclickable.
DESK = {"Today": "beats/fp-today-d.html", "Schedule": "beats/fp-schedule-d.html", "Jobs": "app/app-jobs-d.html",
        "Customers": "app/app-customers-d.html", "Inbox": "beats/fp-inbox-open-d.html", "Estimates": "app/app-estimates-d.html",
        "Invoices": "app/app-invoices-d.html", "Reviews": "app/app-reviews-d.html", "Automations": "app/app-automations-d.html",
        "Team": "beats/fp-team-access-d.html"}
PHONE = {"Today": "app/app-today-m.html", "Jobs": "app/app-jobs-m.html", "Phone": "app/app-phone-m.html",
         "Inbox": "app/app-inbox-m.html"}
# The hero shows the CRM with the phone line, where the AI receptionist booked Gloria (the Inbox screen says so).
# The beats Today screen is shared with the site's screenshot, so the hero's copy is reworded here instead.
# Owner wording: "On the way", not "En route".
WORDING = {"beats/fp-today-d.html": [("won't light · booked online", "won't light · booked by AI"),
                                     ('class="chip violet">En route<', 'class="chip violet">On the way<')],
           "beats/fp-schedule-d.html": [('</i>En route<', '</i>On the way<'),
                                        ('class="chip violet">En route<', 'class="chip violet">On the way<')]}
FALLBACK = {"Jobs": "beats/fp-get-paid-m.html"}  # until the phone list screens exist
SIZE = {"d": (1000, 562), "m": (390, 844)}  # the phone screen is Phone C's 585 by 1266

# Inside a screen: the menu switches screens (the page above tells it which), the rest is inert.
INJECT = """<style>html,body{overflow:hidden}body{user-select:none;-webkit-user-select:none}
.app>.main,.phone>:not(.tabs){pointer-events:none}
.nav a,.tabs a{cursor:default}.nav a[href],.tabs a[href]{cursor:pointer}
.nav a[href]:not(.on):hover{background:rgba(255,255,255,.07)}.tabs a[href]:not(.on):hover{opacity:.85}
.nav a[href]:focus-visible,.tabs a[href]:focus-visible{outline:2px solid var(--focus,#d4a07a);outline-offset:-2px}</style>
<script>(function(){var go=%s;[].forEach.call(document.querySelectorAll(".nav a,.tabs a"),function(a){
var l=(a.querySelector(".lbl")||a).textContent.trim();if(!go[l]||a.classList.contains("on"))return;a.href="#"+go[l];
a.addEventListener("click",function(e){e.preventDefault();parent.postMessage({tsApp:go[l]},"*")})})})();</script>
"""

# Each app's first screen marks one menu item (Inbox) with a breathing gold ring and a small label, so it's clear
# the app can be clicked: beside the desktop menu item, above the phone tab (the phone's only when the desktop app
# is hidden, i.e. on phones, so a computer shows one pointer). The first click on the menu (or the label) clears both.
HINT = """<style>:is(.nav,.tabs) a.ts-hint{background:rgb(201 168 106 / .12);color:#f3e6c8;border-radius:12px;animation:ts-breathe 2.4s ease-out infinite}
@keyframes ts-breathe{0%{box-shadow:inset 0 0 0 1.5px rgb(201 168 106 / .95),0 0 0 0 rgb(201 168 106 / .5)}
70%,100%{box-shadow:inset 0 0 0 1.5px rgb(201 168 106 / .95),0 0 0 7px rgb(201 168 106 / 0)}}
.ts-tip{position:fixed;z-index:50;padding:8px 13px;border:0;border-radius:10px;background:#C9A86A;color:#0B0906;font:600 13px/1.2 Figtree,system-ui,sans-serif;
white-space:nowrap;cursor:pointer;box-shadow:0 12px 28px -10px rgb(0 0 0 / .7);opacity:0;transition:opacity .45s,transform .45s}
.ts-tip::before{content:"";position:absolute;width:10px;height:10px;background:inherit;border-radius:2px;transform:rotate(45deg)}
.ts-tip.ts-side{transform:translate(-6px,-50%)}.ts-tip.ts-side.in{transform:translate(0,-50%)}.ts-tip.ts-side::before{left:-5px;top:50%;margin-top:-5px}
.ts-tip.ts-up{font-size:15px;padding:10px 15px;transform:translateY(6px)}.ts-tip.ts-up.in{transform:none}.ts-tip.ts-up::before{bottom:-5px;left:var(--ax);margin-left:-5px}
.ts-tip.in{opacity:1}
@media (prefers-reduced-motion:reduce){:is(.nav,.tabs) a.ts-hint{animation:none;box-shadow:inset 0 0 0 1.5px rgb(201 168 106 / .95)}.ts-tip{transition:none}}</style>
<script>(function(){var a=[].filter.call(document.querySelectorAll(".nav a,.tabs a"),function(x){return(x.querySelector(".lbl")||x).textContent.trim()=="Inbox"})[0];
if(!a||!a.href)return;var tab=!!a.closest(".tabs");
if(tab)try{var d=parent.document.querySelector(".ah-desk");if(d&&d.offsetParent)return}catch(e){}a.classList.add("ts-hint");var t=document.createElement("button");t.type="button";
t.className="ts-tip "+(tab?"ts-up":"ts-side");t.tabIndex=-1;t.textContent=(tab?"Tap":"Click")+" to look around";document.body.appendChild(t);
var put=function(){var r=a.getBoundingClientRect();if(!tab){t.style.left=(r.right+14)+"px";t.style.top=(r.top+r.height/2)+"px";return}
var c=r.left+r.width/2,w=t.offsetWidth,l=Math.max(10,Math.min(c-w/2,innerWidth-w-10));t.style.left=l+"px";t.style.top=(r.top-t.offsetHeight-12)+"px";t.style.setProperty("--ax",(c-l)+"px")};
put();addEventListener("resize",put);setTimeout(function(){put();t.classList.add("in")},900);
var done=function(){a.classList.remove("ts-hint");t.remove();document.removeEventListener("click",off,true)};
var off=function(e){if(e.target.closest(".nav a[href],.tabs a[href]"))done()};document.addEventListener("click",off,true);
t.addEventListener("click",function(){done();a.click()})})();</script>
"""

def slug(label, kind):
    return f"{label.lower()}-{kind}"


def copy_assets():
    """One stylesheet for every screen: kit + themes (without its font list; kit.css loads Figtree) + FieldPro look + Everline palette."""
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    parts = [(KIT / "kit.css").read_text(encoding="utf-8"),
             re.sub(r'@import url\([^)]*\);\s*', "", (KIT / "themes.css").read_text(encoding="utf-8"), count=1),
             (KIT / "fp.css").read_text(encoding="utf-8"), (SRC / "beats/everline-dark.css").read_text(encoding="utf-8")]
    (OUT / "app.css").write_text("\n".join(parts), encoding="utf-8", newline="\n")
    shutil.copyfile(KIT / "icons.js", OUT / "icons.js")
    shutil.copyfile(ROOT / "websites/everline-home-services/assets/logo-mark.svg", OUT / "logo-mark.svg")


def screen(src, kind, menu):
    html = (SRC / src).read_text(encoding="utf-8")
    # app.css takes the place of the first kit link, so the screen's own <style> still comes after it
    links = re.compile(r'<link rel="stylesheet" href="[^"]*(?:kit/kit|kit/themes|kit/fp|everline-dark)\.css">\n?')
    html = links.sub("", links.sub('<link rel="stylesheet" href="app.css">\n', html, count=1))
    html = re.sub(r'src="[./]*kit/icons\.js"', 'src="icons.js"', html)
    html = re.sub(r'src="[./]*websites/everline-home-services/assets/logo-mark\.svg"', 'src="logo-mark.svg"', html)
    assert '"../' not in html, f"{src}: a link still points outside assets/app"
    for old, new in WORDING.get(src, ()):
        assert old in html, f"{src}: {old!r} not found"
        html = html.replace(old, new)
    go = {k: slug(k, kind) for k in menu}
    hint = HINT if src in (DESK["Today"], PHONE["Today"]) else ""
    return html.replace("</body>", INJECT % json.dumps(go) + hint + "</body>", 1)


def frames(menu, kind, first):
    w, h = SIZE[kind]
    out = []
    for label in menu:
        name = slug(label, kind)
        attr = f'src="assets/app/{name}.html"' if label == first else f'data-src="assets/app/{name}.html"'
        out.append(f'<iframe class="ah-scr{" on" if label == first else ""}" name="{name}" {attr} width="{w}" height="{h}" '
                   f'title="Sample CRM, {"desktop" if kind == "d" else "phone"}: {label}" loading="lazy" scrolling="no"></iframe>')
    return "".join(out)


def stage(desk, phone, biz):
    """The hint line and the desk + phone stage, placed right after a hero's .wrap (the section gets class app-hero)."""
    first_m = "Today" if "Today" in phone else next(iter(phone))
    return f'''<p class="ah-hint"><span>Sample app: {escape(biz)}</span> The CRM with the phone line added. Click or tap the menu to look around.</p>
  <div class="ah-stage">
    <div class="ah-desk"><div class="ah-frame" data-w="1000">{frames(desk, "d", "Today")}</div></div>
    <div class="ah-phone"><div class="ah-frame" data-w="390">{frames(phone, "m", first_m)}</div></div>
  </div>'''


def build_screens():
    """Writes assets/app/ (one page per menu item) and returns the desktop and phone menus that got a screen."""
    copy_assets()
    built = {}
    for kind, menu in (("d", DESK), ("m", PHONE)):
        have = {k: v if (SRC / v).is_file() else FALLBACK[k] for k, v in menu.items()
                if (SRC / v).is_file() or k in FALLBACK and kind == "m"}
        for label, src in have.items():
            (OUT / f"{slug(label, kind)}.html").write_text(screen(src, kind, have), encoding="utf-8", newline="\n")
        built[kind] = have
    return built["d"], built["m"]


def page(b, desk, phone):
    c = b.C["crm"]
    cx = b.Ctx(0)
    biz = next(p["business"] for p in b.PAIRS if p["slug"] == "home-services")
    body = f'''<link rel="stylesheet" href="{b.ver("assets/site/app-hero.css")}">
<section class="hero hero-page hero-split app-hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in">{b.eyebrow(c["eyebrow"])}<h1 class="h1 h-split">{b.split_words(c["h1"])}</h1>
  <div class="hero-side"><p class="lede hero-sub">{b.e(c["sub"])}</p>{b.ctas(cx, note=False)}</div></div>
  {stage(desk, phone, biz)}
</section>
<section class="sec"><div class="wrap narrow center"><h2 class="h2">The page carries on here</h2>
<p class="lede">Hero lab: this section is only here to show the app fading into the page.</p></div></section>
'''
    return b.shell(cx, "hero-lab.html", "Hero lab: the live sample app", c["sub"], body, "crm.html",
                   robots="noindex,nofollow", scripts=("assets/site/app-hero.js",))


def main():
    sys.path.insert(0, str(HERE.parent))
    from sitegen import build as b
    desk, phone = build_screens()
    html = page(b, desk, phone)
    for bad in ("—", "–"):
        assert bad not in html
    (ROOT / "hero-lab.html").write_text(html, encoding="utf-8", newline="\n")
    print("desktop:", ", ".join(desk), "| phone:", ", ".join(phone) or "none yet")


if __name__ == "__main__":
    main()
