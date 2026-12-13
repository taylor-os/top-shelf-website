"""Restage the preview: site pages, hero board and owner report, with preview-only links."""
import json,shutil,subprocess,sys
from pathlib import Path
S=Path(__file__).parent; R=Path(r'C:\Users\taylo\top-shelf-website-home'); O=S/'site_stage'; D=R/'renders-src/hero-options'
p=S/'restage_site.py'; t=p.read_text(encoding='utf-8').replace(', "home-classic.html"',''); p.write_text(t,encoding='utf-8')
subprocess.run([sys.executable,str(p),str(R),str(O)],check=True)
files=json.load(open(O/'_files.json'))
import re
need=re.findall(r'(site|crm)\(',(D/'scenes.js').read_text(encoding='utf-8')) and []
for f in ('board.css','review.css','scenes.js','board.js','owner-review.html','final-review.html'): shutil.copy2(D/f,O/f); files.append(f)
(O/'hero-options.html').write_text((D/'hero-options.html').read_text(encoding='utf-8').replace('"../../assets/"','"assets/"'),encoding='utf-8'); files.append('hero-options.html')
(O/'shots').mkdir(exist_ok=True)
for f in sorted((D/'shots').glob('*.webp')): shutil.copy2(f,O/'shots'/f.name); files.append('shots/'+f.name)
h=(O/'index.html').read_text(encoding='utf-8')
go="<script>var g={'#heroes':'hero-options.html','#review':'owner-review.html','#scores':'final-review.html'}[location.hash];if(g)location.replace(g)</script>"
pill='<div data-preview-switch style="position:fixed;left:16px;bottom:16px;z-index:99;display:flex;gap:8px;flex-wrap:wrap;max-width:calc(100% - 32px)">'+''.join(f'<a href="{u}" style="min-height:44px;padding:0 18px;display:inline-flex;align-items:center;border-radius:99px;background:#C9A86A;color:#160f06;text-decoration:none;font:500 14px/1 system-ui">{n}</a>' for u,n in (('final-review.html','Preview: final scores'),('hero-options.html','Hero options')))+'</div>'
assert h.count('<head>')==1 and h.count('</body>')==1
(O/'index.html').write_text(h.replace('<head>','<head>'+go).replace('</body>',pill+'</body>'),encoding='utf-8')
json.dump(files,open(O/'_files.json','w'))
# every asset the board asks for must be in the stage
js=subprocess.run(['node','-e','const fs=require("fs"),vm=require("vm"),c={};vm.createContext(c);vm.runInContext("const A=\\"assets/\\";"+fs.readFileSync(process.argv[1],"utf8")+";globalThis.P=PAGES",c);const s=new Set();c.P.forEach(p=>p.o.forEach(o=>(o.html().match(/src="[^"]+"/g)||[]).forEach(x=>s.add(x.slice(5,-1)))));console.log([...s].join("\\n"))',str(D/'scenes.js')],capture_output=True,text=True,check=True).stdout.split()
for a in js:
    if not (O/a).is_file():
        (O/a).parent.mkdir(parents=True,exist_ok=True); shutil.copy2(R/a,O/a); files.append(a); print('added',a)
json.dump(files,open(O/'_files.json','w')); print(len(files),'files; missing',[f for f in files if not (O/f).is_file()])
