"""Fit the preview in the 512-file limit. Preview copy only: same pages, fewer separate files. Run after stage2.py."""
import base64,json,re
from pathlib import Path
O=Path(__file__).parent/'site_stage'; F=set(json.load(open(O/'_files.json'))); drop={'websites/halcourt-vale/assets/img/detail.jpg'}
for site in sorted((O/'websites').iterdir()):
    a=site/'assets'; css=(a/'styles.css').read_text(encoding='utf-8'); js=(a/'app.js').read_text(encoding='utf-8')
    mark='data:image/svg+xml;base64,'+base64.b64encode((a/'logo-mark.svg').read_bytes()).decode()
    big={p.name.replace('-sm.','.') for p in (a/'img').glob('*-sm.*')}; assert all((a/'img'/b).is_file() for b in big)
    for h in site.glob('*.html'):
        t=h.read_text(encoding='utf-8')
        t,n=re.subn(r'<link rel="stylesheet" href="assets/styles\.css[^"]*">',lambda m:'<style>'+css+'</style>',t); assert n==1,h
        t,n=re.subn(r'<script src="assets/app\.js[^"]*" defer></script>','',t); assert n==1,h
        assert t.count('</body>')==1; t=t.replace('</body>','<script>'+js+'</script></body>')
        t=re.sub(r'assets/logo-mark\.svg(\?[^"]*)?',lambda m:mark,t)
        t=t.replace('assets/topshelf-logo.png','../everline-home-services/assets/topshelf-logo.png')
        t=re.sub(r'assets/img/[\w-]+-sm\.\w+ \d+w, ','',t).replace('-sm.webp','.webp').replace('-sm.jpg','.jpg')
        h.write_text(t,encoding='utf-8')
    p=site.relative_to(O).as_posix()
    drop|={p+'/assets/'+x for x in('styles.css','app.js','logo-mark.svg')}|{f for f in F if f.startswith(p+'/') and '-sm.' in f}
    if site.name!='everline-home-services': drop.add(p+'/assets/topshelf-logo.png')
m4=r',? ?(?:\.\./)?assets/img/websites/4k/[a-z-]+-home-m\.webp(?:\?v=\w+)? \d+w'
for f in F:
    if f.endswith('.html') and not f.startswith('websites/'):
        t=(O/f).read_text(encoding='utf-8'); u=re.sub(m4,'',t)
        if u!=t: (O/f).write_text(u,encoding='utf-8')
drop|={f for f in F if re.match(r'assets/img/websites/4k/.*-home-m\.webp$',f)}
rest=' '.join((O/f).read_text(encoding='utf-8') for f in F-drop if f.endswith(('.html','.js','.css')) and not f.startswith('websites/'))
for f in drop: assert f.startswith('websites/') or f not in rest,f
for f in drop: (O/f).unlink(missing_ok=True)
F-=drop; json.dump(sorted(F),open(O/'_files.json','w')); print(len(F),'files')
