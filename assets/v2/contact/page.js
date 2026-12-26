// Contact: native sticky stages driven by scroll, like home-a. Screens rest at transform:none so the 4K stills draw 1:1.
(function(){
const R=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),map=(x,a,b)=>cl((x-a)/(b-a)),ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
const dp=()=>devicePixelRatio||1,snap=v=>Math.round(v*dp())/dp();
const T=(el,x,y)=>{el.style.transform=(Math.abs(x)>.01||Math.abs(y)>.01)?`translate3d(${snap(x)}px,${snap(y)}px,0)`:''};
const fade=(el,o)=>{el.style.opacity=o>=.999?'':o.toFixed(3);el.style.visibility=o>0?'':'hidden'};
// one device swaps for the next on a short timer too, so a stage never rests on a dim or empty picture
const swap=(d,on,now)=>{if(d._on===on&&d.style.opacity!=='')return;d._on=on;d.style.transition=now?'none':on?'opacity .3s ease .16s':'opacity .18s ease,visibility 0s linear .18s';d.style.opacity=on?'1':'0';d.style.visibility=on?'visible':'hidden'};
// a step's text changes on a short timer, not with the scroll, so it never rests half faded
const cap=(c,on)=>{if(c._on===on&&c.style.opacity!=='')return;c._on=on;c.style.transition=on?'opacity .26s ease .14s,transform .3s ease .14s':'opacity .14s ease,transform .14s ease,visibility 0s linear .14s';
  c.style.opacity=on?'1':'0';c.style.visibility=on?'visible':'hidden';c.style.transform=on?'none':'translateY(14px)'};
const vars=(el,o)=>Object.entries(o).forEach(([k,v])=>el.style.setProperty(k,v+'px'));
const lapGeo=lw=>{const lm=Math.round(lw*.06),sw=lw-2*lm-14;return{lm,h:sw*9/16+28}};
const lwForH=h=>Math.floor(((h-28)*16/9+14)/.88);
if(!RM)R.classList.add('hrv');
const wantCM=()=>!RM&&innerWidth>=1000&&innerHeight>=560&&innerWidth>innerHeight;
let CM=null;
// draw part of a glowing path; the spark sits at its head while it draws
function trail(glow,core,spark,L,v,o){const off=(L*(1-v)).toFixed(1);glow.style.strokeDashoffset=core.style.strokeDashoffset=off;glow.style.opacity=core.style.opacity=(v>0?o:0).toFixed(3);
  if(v>0&&v<1){const q=core.getPointAtLength(L*v);spark.setAttribute('cx',q.x.toFixed(1));spark.setAttribute('cy',q.y.toFixed(1));spark.style.opacity=1}else spark.style.opacity=0}
function setPath(glow,core,d){glow.setAttribute('d',d);core.setAttribute('d',d);const L=core.getTotalLength();glow.style.strokeDasharray=core.style.strokeDasharray=L;return L}

/* 1. opener: each spreadsheet row travels along a gold line into the CRM -------- */
const O={sec:$('#top')};
Object.assign(O,{pin:$('.c-pin',O.sec),rig:$('.c-rig',O.sec),sheet:$('.c-sheet',O.sec),src:$$('.c-sheet li:not(.c-shd)',O.sec),dst:$$('.c-wrows li',O.sec),count:$('.c-count',O.sec),
  glow:$$('.c-tg path',O.sec),core:$$('.c-tc path',O.sec),sparks:$$('.c-spark',O.sec),ghost:$$('.c-ghost span',O.sec),cue:$('.c-cue',O.sec)});
O.seq=O.count.dataset.seq.split('|');O.n=-1;
O.layout=()=>{const W=innerWidth;O.pin.style.setProperty('--colw',Math.round(Math.min(600,W*.325))+'px');
  const rr=O.rig.getBoundingClientRect();
  O.len=O.src.map((s,i)=>{const a=s.getBoundingClientRect(),b=O.dst[i].getBoundingClientRect();
    // beside the laptop (desktop) the line leaves the row sideways; under it (phone) it rises from the row
    const side=a.top<b.bottom,x1=side?a.right-rr.left+6:a.left-rr.left+a.width*.3,y1=side?a.top+a.height/2-rr.top:a.top-rr.top+6,x2=b.left-rr.left+8,y2=b.top+b.height/2-rr.top;
    const lift=Math.max(60,Math.abs(x2-x1)*.3),f=n=>n.toFixed(1);
    const d=side?`M${f(x1)} ${f(y1)} C${f(x1+lift)} ${f(y1)} ${f(x2-lift)} ${f(y2)} ${f(x2)} ${f(y2)}`:`M${f(x1)} ${f(y1)} C${f(x1)} ${f(y1-lift)} ${f(x2-40)} ${f(y2)} ${f(x2)} ${f(y2)}`;
    return setPath(O.glow[i],O.core[i],d)});
  O.W=W;O.gw=O.ghost[0].parentNode.offsetWidth;O.gsz=O.ghost.map(g=>[g.offsetWidth,g.offsetHeight])};
O.render=p=>{let n=0;
  O.src.forEach((s,i)=>{const a=.1+.22*i,v=ease(map(p,a,a+.2));trail(O.glow[i],O.core[i],O.sparks[i],O.len[i],v,1-map(p,a+.22,a+.34));
    s.classList.toggle('gone',v>.02);O.dst[i].classList.toggle('in',v>=1);if(v>=1)n++});
  if(n!==O.n){O.n=n;O.count.textContent=O.seq[n]}
    if(CM){const H=innerHeight;O.ghost.forEach((g,i)=>{const v=i?map(p,.7,.92):1-map(p,.66,.82),x=(.62-p)*.3*O.W;
      g.style.transform=`translate3d(${(O.gw/2-O.gsz[i][0]/2+x).toFixed(1)}px,${(H*.5-O.gsz[i][1]/2).toFixed(1)}px,0)`;g.style.opacity=(.07*v).toFixed(3)});
    O.cue.style.opacity=(.6*(1-map(p,0,.05))).toFixed(3)}};
O.prog=()=>{const H=innerHeight;if(RM)return 1;
  if(CM){const r=O.sec.getBoundingClientRect();return cl(-r.top/(O.sec.offsetHeight-H))}
  return map(H*.78-O.rig.getBoundingClientRect().top,0,H*.62)};
O.reset=()=>{O.pin.style.removeProperty('--colw');O.ghost.forEach(g=>g.removeAttribute('style'))};

/* 2. the form and the dock ------------------------------------------------------ */
const form=$('#contact-form'),sel=form.elements.industry,boxes=$$('input[name="interests"]',form),need=form.elements.need;
// ?want=crm,phone ticks the boxes, like the live site
try{const m=/[?&]want=([^&]*)/.exec(location.search);if(m){const w=decodeURIComponent(m[1]).toLowerCase().split(',').map(s=>s.trim());boxes.forEach(b=>{if(w.includes(b.value))b.checked=true});
  if(w.length&&!w.includes('crm')){const h=$('#c-move');h.textContent='Tell us about your business.';h.dataset.by='{}'}}   // the list-moving line is about the CRM
  const iv=/[?&]industry=([a-z-]+)/.exec(location.search);if(iv&&[...sel.options].some(o=>o.value===iv[1]))sel.value=iv[1];
  if(m&&m[1]==='website'){const put=(q,x)=>{const e=$(q);if(e){e.textContent=x;if(e.dataset.by)e.dataset.by='{}'}},st=$$('.c-nstep')[2];put('#c-h1','Tell us about your business. We’ll call about your website.');put('.h-lede','Fill out the form. Taylor calls you to hear about your business and what the site needs to do.');put('.c-hsub','A custom site for $499, one time. We call to talk through what you need.');
    $('h3',st).textContent='We go over the plan';$('p:not(.c-nn)',st).textContent='We talk through the design, your photos, the hosting and the terms before you buy.';$('ul',st).innerHTML='<li>It’s $499, one time, with no monthly fee to us.</li><li>You pay the hosting company directly.</li><li>The site is yours when it’s done.</li>';const l=$('.h-more',st);l.href='websites.html';l.textContent='See the website details →';const n=$$('.c-ntabs li')[2];if(n)n.lastChild.textContent='We go over the plan'}
  const u=/[?&]users=([^&#]*)/.exec(location.search),us=form.elements.users;if(u&&[...us.options].some(o=>o.value===u[1])){us.value=u[1];us.closest('details').open=true}}catch(e){}
// phone shows as (469) 555-0123 while typed; edits mid-number are left alone so the caret never jumps
const ph=$('#c-phone',form);ph.addEventListener('input',()=>{if(ph.selectionStart!==ph.value.length)return;
  const d=ph.value.replace(/\D/g,'').replace(/^1(?=\d{10})/,'').slice(0,10);
  ph.value=d.length>6?`(${d.slice(0,3)}) ${d.slice(3,6)}-${d.slice(6)}`:d.length>3?`(${d.slice(0,3)}) ${d.slice(3)}`:d});
const byEls=$$('[data-by]');byEls.forEach(e=>e.dataset.def=e.textContent);
const phs=JSON.parse(need.dataset.ph),phDef=need.placeholder;
// sample CRM screen and sample website for each industry in the form's list
const IND={'home-services':['home-services/today-d','everline-home-services'],'car-lots':['car-lots/fx-1-home-d','bramlett-motor-co'],'auto-repair':['auto-repair/fx-1-owner-home-d','apex-auto-werks'],
  'auto-detailing':['auto-detailing/fx-1-owner-home-d','kestrel-lane-detail'],'real-estate':['real-estate/fx-1-today-d','elena-marsh-realty'],fitness:['fitness/fx-2-classes-week-d','larkspur-strength-club'],
  'salon-spa':['salon-spa/fx-1-owner-today-d','lumen-wellness'],restaurants:['restaurants/fx-2-floor-plan-d','ember-and-oak'],'medical-dental':['medical-dental/fx-3-front-desk-d','brightwater-dental'],
  legal:['legal/fx-2-matters-d','halcourt-vale'],retail:['retail/fx-2-hold-shelf-d','field-and-fawn'],vet:['vet/fx-1-today-d','wellspring-animal-hospital']};
const D={dock:$('.c-dock')};
Object.assign(D,{nodes:$$('.c-dn',D.dock),crm:$('.c-dn-crm',D.dock),scr:$('.c-dn-crm .h-scr',D.dock),web:$('.c-dn-web .h-pscr',D.dock),ind:$('.c-dind',D.dock),
  glow:$$('.c-tg path',D.dock),core:$$('.c-tc path',D.dock),sparks:$$('.c-spark',D.dock),cur:'home-services',v:[0,0,0],raf:[0,0,0]});
D.k=v=>D.nodes.find(n=>n.dataset.k===v);D.sat=['website','phone','ledgerpro'];
D.layout=()=>{const box=n=>{const f=n.firstElementChild;return{x:n.offsetLeft+f.offsetLeft,y:n.offsetTop+f.offsetTop,w:f.offsetWidth,h:f.offsetHeight}};
  const c=box(D.crm),[w,ph,l]=D.sat.map(k=>box(D.k(k))),cb=c.y+c.h-12;
  const d=[`M${w.x+w.w} ${w.y+w.h*.3} C${w.x+w.w+40} ${w.y+w.h*.3} ${c.x+c.w*.16} ${cb+50} ${c.x+c.w*.16} ${cb}`,
    `M${ph.x+ph.w} ${ph.y+ph.h*.55} C${ph.x+ph.w+30} ${ph.y+ph.h*.55} ${c.x-30} ${c.y+c.h*.42} ${c.x+c.w*.06} ${c.y+c.h*.42}`,
    `M${l.x+l.w*.5} ${l.y} C${l.x+l.w*.5} ${l.y-30} ${c.x+c.w*.6} ${cb+30} ${c.x+c.w*.6} ${cb}`];
  D.len=d.map((s,i)=>setPath(D.glow[i],D.core[i],s));D.v.forEach((v,i)=>trail(D.glow[i],D.core[i],D.sparks[i],D.len[i],v,1));
};
// a satellite lights up and its line draws into the CRM
D.line=(i,on)=>{cancelAnimationFrame(D.raf[i]);const to=on?1:0;
  if(RM||!D.len){D.v[i]=to;if(D.len)trail(D.glow[i],D.core[i],D.sparks[i],D.len[i],to,1);return}
  const from=D.v[i],t0=performance.now(),dur=on?950:450;
  const step=now=>{const k=map(now-t0,0,dur),v=from+(to-from)*ease(k);D.v[i]=v;trail(D.glow[i],D.core[i],D.sparks[i],D.len[i],v,1);if(k<1)D.raf[i]=requestAnimationFrame(step)};D.raf[i]=requestAnimationFrame(step)};
D.sync=()=>boxes.forEach(b=>{const n=D.k(b.value);if(b.value==='crm'){n.classList.toggle('lit',b.checked);return}
  if(n.classList.contains('on')!==b.checked){n.classList.toggle('on',b.checked);D.line(D.sat.indexOf(b.value),b.checked)}});
// the CRM screen wipes up to the new industry behind a gold line, like the home page's products stage
let wipe=0;
D.swap=k=>{const [crm,web]=IND[k];
  const im=new Image();im.alt='';im.decoding='async';im.sizes='(min-width:1000px) 27vw, 56vw';
  const c4=crm.replace('/','/4k/'),cw=crm.replace('/','/4k/w/');im.srcset=`assets/img/crm/industries/${cw}-640.webp 640w, assets/img/crm/industries/${cw}-1600.webp 1600w, assets/img/crm/industries/${c4}.webp 3840w`;im.src=`assets/img/crm/industries/${cw}-1600.webp`;
  const wi=new Image();wi.alt='';wi.decoding='async';wi.sizes='(min-width:1000px) 7vw, 13vw';
  wi.srcset=`assets/img/websites/4k/w/${web}-home-m-320.webp 320w, assets/img/websites/4k/w/${web}-home-m-900.webp 900w, assets/img/websites/4k/${web}-home-m.webp 1774w`;wi.src=`assets/img/websites/4k/w/${web}-home-m-900.webp`;
  const id=++wipe;
  im.decode().catch(()=>{}).then(()=>{if(id!==wipe)return;const old=$$('img',D.scr);
    const done=()=>{$$('img',D.scr).forEach(x=>{if(x!==im)x.remove()});im.style.clipPath='';D.scr.style.setProperty('--wo',0)};
    D.scr.appendChild(im);if(RM){done();return}
    old.slice(0,-1).forEach(x=>x.remove());const t0=performance.now();
    const step=now=>{if(id!==wipe){done();return}const v=ease(map(now-t0,0,900));im.style.clipPath=`inset(${((1-v)*100).toFixed(2)}% 0 0 0)`;
      D.scr.style.setProperty('--wy',((1-v)*100).toFixed(2)+'%');D.scr.style.setProperty('--wo',v<1?1:0);if(v<1)requestAnimationFrame(step);else done()};
    im.style.clipPath='inset(100% 0 0 0)';requestAnimationFrame(step)});
  wi.decode().catch(()=>{}).then(()=>{if(id!==wipe)return;const old=$$('img',D.web);wi.style.opacity=RM?'':0;D.web.appendChild(wi);
    requestAnimationFrame(()=>{wi.style.opacity='';setTimeout(()=>old.forEach(x=>x.remove()),RM?0:520)})})};
sel.addEventListener('change',()=>{const v=sel.value;
  byEls.forEach(e=>{const m=JSON.parse(e.dataset.by);e.textContent=m[v]||e.dataset.def});need.placeholder=phs[v]||phDef;
  D.ind.textContent=IND[v]?' · '+sel.selectedOptions[0].textContent:'';
  const k=IND[v]?v:'home-services';if(k!==D.cur){D.cur=k;D.swap(k)}});
boxes.forEach(b=>b.addEventListener('change',D.sync));

/* 3. what happens next: each step's screen hands off to the next -------- */
const N={sec:$('#next')};
Object.assign(N,{col:$('.c-ncol',N.sec),devs:$$('.c-nd',N.sec),tabs:$$('.c-ntabs li',N.sec),rail:$('.c-ntabs',N.sec),steps:$$('.c-nstep',N.sec),box:$('.c-nsteps',N.sec),spot:$('.c-nspot',N.sec),vid:$('.c-nd video',N.sec)});
N.layout=()=>{const W=innerWidth,H=innerHeight,pad=W>=1600?48:32,colW=Math.round(Math.min(470,W*.32)),aL=pad+colW+72,aW=W-pad-aL,aT=96,aH=H-96-56;
  const lw=Math.min(Math.floor(aW*.92),1200,lwForH(aH-56)),g=lapGeo(lw),nph=Math.round(Math.min(aH-56,740));
  vars(N.sec,{'--colw':colW,'--lw':lw,'--lm':g.lm,'--nph':nph});
  const cx=aL+aW/2,cy=aT+aH/2;N.devs.forEach(d=>{const w=d.offsetWidth,h=d.offsetHeight,x=Math.round(cx-w/2),y=Math.round(cy-h/2);d.style.left=x+'px';d.style.top=y+'px'});
  N.box.style.setProperty('--nsh',Math.max(...N.steps.map(s=>s.offsetHeight))+'px');N.spot.style.transform=`translate3d(${Math.round(cx-500)}px,${Math.round(cy-500)}px,0)`};
N.render=p=>{const e=[0,1].map(i=>ease(map(p,i+.5,i+1)));
  const a=e.filter(v=>v>=.5).length;N.devs.forEach((d,k)=>{swap(d,k===a);T(d,0,(k?1-map(e[k-1],.5,1):0)*28)});
  N.tabs.forEach((t,i)=>{t.classList.toggle('on',i===a);t.classList.toggle('done',i<a)});N.rail.style.setProperty('--np',map(p,0,2.2).toFixed(4));
  N.steps.forEach((c,i)=>cap(c,i===a));
  const vOn=N.devs[1].style.visibility==='visible';if(N.vid){if(vOn&&N.vid.paused)N.vid.play().catch(()=>{});else if(!vOn&&!N.vid.paused)N.vid.pause()}};
N.reset=()=>{[...N.devs,...N.steps].forEach(e=>['transform','opacity','visibility','left','top'].forEach(k=>e.style.removeProperty(k)));if(N.vid)N.vid.pause()};

/* 4. customers: the two side phones slide out from behind the middle one --------- */

/* 5. closing: laptop and phone rise at different speeds ------------------------- */
const Z={dev:$('.c-cdev'),lap:$('.c-clap'),ph:$('.c-cph')};
Z.render=()=>{if(RM)return;const H=innerHeight,t=ease(map(Z.dev.getBoundingClientRect().top,H,H*.42));T(Z.lap,0,(1-t)*70);T(Z.ph,0,(1-t)*170)};

/* modes, header, scroll ----------------------------------------------------------- */
const PINS=[[O,1],[N,2.2]];
function layout(){O.layout();D.layout();if(CM)N.layout()}
function mode(){const m=wantCM();if(m!==CM){CM=m;R.classList.toggle('cm',m);if(!m){O.reset();N.reset()}}layout();tick()}
const hd=$('.hd'),hs=$$('.c-main>.h-sec');
function header(){let s=null,r;for(const e of hs){r=e.getBoundingClientRect();if(r.top<=70&&r.bottom>70){s=e;break}}
  if(!s){R.classList.remove('hpast','hlight');hd.style.removeProperty('--hdbg');hd.style.removeProperty('--ink');return}
  const light=!!s.dataset.light;R.classList.add('hpast');R.classList.toggle('hlight',light);hd.style.setProperty('--hdbg',s.dataset.bg);hd.style.setProperty('--ink',light?'#16100a':'#f4f0e8')}
function tick(){const H=innerHeight;
  O.render(O.prog());
  if(CM){const r=N.sec.getBoundingClientRect();
    // hidden devices in a stage never trigger lazy loading on their own, so the stage loads its pictures as it comes near
    if(!N.ld&&r.top<H*2.5){N.ld=1;$$('img',N.sec).forEach(m=>m.loading='eager');if(N.vid)N.vid.preload='auto'}
    if(r.bottom>-40&&r.top<H+40)N.render(cl(-r.top/(N.sec.offsetHeight-H))*2.2)}
  Z.render();header()}
let raf=0;const req=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;tick()})};
addEventListener('scroll',req,{passive:true});
let rt=0;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(mode,120)});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -12% 0px'});
$$('.c-main .h-rv').forEach(e=>io.observe(e));
D.sync();mode();
document.fonts.ready.then(()=>{layout();tick()});
addEventListener('load',()=>{layout();tick()});
$$('img',D.dock).forEach(m=>m.addEventListener('load',()=>{D.layout()}));
})();
