import threading,functools,http.server,re,sys
from pathlib import Path
from urllib.parse import urljoin
from playwright.sync_api import sync_playwright
O=Path(__file__).parent/'site_stage'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
class T(http.server.ThreadingHTTPServer):
    def handle_error(s,*a): pass
srv=T(('127.0.0.1',0),functools.partial(H,directory=str(O))); threading.Thread(target=srv.serve_forever,daemon=True).start(); R=f'http://127.0.0.1:{srv.server_port}/'
dead=set()
for h in O.rglob('*.html'):
    for u in re.findall(r'(?:href|src)="([^"#]+)',h.read_text(encoding='utf-8')):
        if re.match(r'https?:|mailto:|tel:|data:|javascript:|sms:|//',u): continue
        t=(h.parent/u.split('?')[0].split('#')[0]).resolve()
        if not t.is_file(): dead.add((h.relative_to(O).as_posix(),u))
print('dead links',len(dead),sorted(dead)[:12])
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for m in (1,0):
        c=b.new_context(viewport={'width':390 if m else 1366,'height':844 if m else 768},is_mobile=bool(m),has_touch=bool(m)); p=c.new_page(); er=[]; bad=[]; out=[]
        p.on('pageerror',lambda e:er.append(str(e))); p.on('response',lambda r:bad.append((r.status,r.url)) if r.status>399 else None); p.on('request',lambda r:out.append((r.method,r.url)) if not r.url.startswith((R,'data:','https://fonts','https://cdnjs','https://cdn.jsdelivr')) else None)
        p.goto(R+'crm.html'); p.locator('.hs-tabs button').nth(1).click()
        p.goto(R+'pricing.html'); p.wait_for_timeout(400); p.locator('.hs-tabs button').nth(1).click(); p.wait_for_timeout(300)
        for i in range(3): p.locator('.hs-st:not([hidden]) .hs-adds button').nth(i).click(); p.wait_for_timeout(100)
        p.goto(R+'contact.html'); p.wait_for_timeout(600)
        print(m,p.locator('.h1.for-crm').inner_text(),'|',p.locator('.cf-build').inner_text().replace('\n',' / '),'|',p.locator('#industry').input_value(),p.locator('#users').input_value()if 1 else'',p.locator('input[name=interests]:checked').count())
        p.fill('#c-name','Test'); p.fill('#c-phone','5555550100'); p.locator('#contact-form button[type=submit]').click(); p.wait_for_timeout(600); print('  send ->',p.locator('#contact-form button[type=submit]').inner_text(),p.url.split('/')[-1])
        p.goto(R+'websites.html'); p.wait_for_timeout(400); p.locator('.hs-tabs button').nth(0).click(); l=p.locator('a:visible',has_text='Open this sample site').first; l.click(); p.wait_for_timeout(1200); print('  sample ->',p.url.replace(R,''),p.title())
        p.goto(R+'contact.html?want=website'); p.wait_for_timeout(500); print('  website buyer ->',p.locator('.h1.for-web').inner_text(),p.locator('.h1.for-crm').is_visible())
        p.goto(R+'industries.html'); p.wait_for_timeout(500)
        for i in range(12): p.locator('.syb-chip').nth(i).evaluate('b=>b.click()'); p.wait_for_timeout(350)
        for pg in ('industries/salon-spa-crm.html','industries/legal-website.html','faq.html','compare.html','booking.html','ledgerpro.html','hero-options.html'): p.goto(R+pg); p.wait_for_timeout(400); p.evaluate('(async()=>{for(let y=0;y<document.body.scrollHeight;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,40))}})()'); p.wait_for_timeout(300)
        p.goto(R+'index.html'); p.wait_for_timeout(500); p.locator('[data-preview-switch] a').first.click(); p.wait_for_timeout(500); print('  scores ->',p.title()); p.screenshot(path=f'st-{m}.png',full_page=True)
        print('  errors',er,'4xx',bad[:5],'outside',out[:5])
    # every sample page, both sizes
    c2=0
    for m in (1,0):
        c=b.new_context(viewport={'width':390 if m else 1366,'height':844 if m else 768},is_mobile=bool(m)); p=c.new_page(); er=[]
        p.on('pageerror',lambda e:er.append((p.url,str(e)))); p.on('response',lambda r:er.append((r.status,r.url)) if r.status>399 else None)
        for h in sorted((O/'websites').glob('*/*.html')):
            p.goto(R+h.relative_to(O).as_posix()); p.wait_for_timeout(250); c2+=1
            bad=p.evaluate("[...document.images].filter(i=>i.complete&&!i.naturalWidth&&i.loading!='lazy').map(i=>i.src.slice(0,90))"); ov=p.evaluate("document.documentElement.scrollWidth-innerWidth")
            if bad or ov>1: er.append((h.name,h.parent.name,bad,ov))
        print('sample pages',m,c2,er[:6])
