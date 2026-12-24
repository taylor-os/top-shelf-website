// CRM page: native sticky stages driven by scroll, like home-a (no smooth-scroll library).
// Screens rest at transform:none so the 4K stills draw 1:1; transforms and clips exist only while something moves.
(function(){
const R=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),map=(x,a,b)=>cl((x-a)/(b-a)),ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
const dp=()=>devicePixelRatio||1,snap=v=>Math.round(v*dp())/dp();
function T(el,x,y,o){el.style.transform=(Math.abs(x)>.01||Math.abs(y)>.01)?`translate3d(${snap(x)}px,${snap(y)}px,0)`:'none';
  if(o!=null){el.style.opacity=o>=.999?'':o.toFixed(3);el.style.visibility=o>0?'visible':'hidden'}}
const clr=(els,props)=>els.forEach(e=>e&&props.forEach(p=>e.style.removeProperty(p)));
const lapGeo=lw=>{const lm=Math.round(lw*.06),sw=lw-2*lm-14,sh=sw*9/16;return{lm,sw,sh,h:sh+28}};
const lwForH=h=>Math.floor(((h-28)*16/9+14)/.88);
const hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),mix=(a,b,t)=>{const A=hex(a),B=hex(b);return'#'+A.map((v,i)=>Math.round(v+(B[i]-v)*t).toString(16).padStart(2,'0')).join('')};
R.classList.add('hjs');if(!RM)R.classList.add('hrv');
const wantHM=()=>!RM&&innerWidth>=1000&&innerHeight>=560&&innerWidth>innerHeight;
let HM=null;

/* 1. the tour ----------------------------------------------------------------- */
const TO={sec:$('#tour')};
Object.assign(TO,{pin:$('.c-tpin',TO.sec),head:$('.c-thead',TO.sec),rail:$('.c-rail',TO.sec),btns:$$('.c-rail button',TO.sec),lap:$('.c-tlap',TO.sec),scr:$('.c-tscr',TO.sec),
  shots:$$('.c-tshot',TO.sec),capsBox:$('.c-tcaps',TO.sec),caps:$$('.c-tcap',TO.sec),spot:$('.c-tspot',TO.sec),cue:$('.c-cue',TO.sec),fine:$('.c-tdesk .c-tfine',TO.sec),
  track:$('.c-mtrack',TO.sec),slides:$$('.c-mslide',TO.sec),cols:['#0B0906','#121a22','#0d2a3f','#13100c','#121a22','#2a1c12','#0d2a3f','#0B0906','#121a22']});
TO.N=TO.shots.length;TO.K=TO.N+1; // 1 unit to rise, N-1 swaps, 1 unit of hold at the end
TO.layout=()=>{const W=innerWidth,H=innerHeight,pad=W>=1600?48:32;
  TO.sec.style.height=Math.round(H+TO.K*.25*H)+'px';
  let capH=120,aT=140,aH,lw1,g1;
  for(let pass=0;pass<2;pass++){aH=H-capH-58-aT;lw1=Math.min(Math.floor(W*.9)-2*pad,2300,lwForH(aH));g1=lapGeo(lw1);
    TO.capsBox.style.width=Math.round(g1.sw)+'px';capH=Math.max(...TO.caps.map(c=>c.offsetHeight))||120}
  const hy=Math.round(Math.max(118,Math.min(170,H*.15)));TO.head.style.setProperty('--hy',hy+'px');
  const hb=hy+TO.head.offsetHeight;
  const lw0=Math.round(Math.min(lw1*.8,W-2*pad));
  TO.g={lw0,lw1,lm1:g1.lm,x1:Math.round((W-lw1)/2),y1:Math.round(aT+(aH-g1.h)/2),y0:Math.round(Math.max(hb+52,H*.52)),W,H};
  Object.assign(TO.capsBox.style,{left:Math.round((W-g1.sw)/2)+'px',width:Math.round(g1.sw)+'px',top:Math.round(TO.g.y1+g1.h+30)+'px'});
  Object.assign(TO.fine.style,{left:Math.round((W-g1.sw)/2)+'px',width:Math.round(g1.sw*.4)+'px'});
  TO.spot.style.left=Math.round(W/2-900)+'px';TO.spot.style.top=Math.round(TO.g.y1+g1.h/2-600)+'px';TO.lw=null};
TO.setLap=(lw,x,y)=>{if(lw!==TO.lw){TO.lw=lw;TO.lap.style.width=lw+'px';TO.lap.style.setProperty('--lm',Math.round(lw*.06)+'px')}
  TO.lap.style.left=x+'px';TO.lap.style.top=y+'px'};
TO.render=p=>{const g=TO.g,a=ease(map(p,0,1));
  // the laptop rises out from under the headline and grows into the whole screen (its real width, never a scale)
  const lw=Math.round(g.lw0+(g.lw1-g.lw0)*a),x=Math.round((g.W-lw)/2),y=Math.round(g.y0+(g.y1-g.y0)*a);TO.setLap(lw,x,y);
  const ho=1-map(p,0,.5);T(TO.head,0,-120*ease(map(p,0,.7)),ho);TO.head.style.pointerEvents=ho>.5?'':'none';
  const ro=map(p,.55,.9);TO.rail.style.opacity=ro.toFixed(3);TO.fine.style.opacity=(.5*ro).toFixed(3);TO.rail.style.visibility=ro>0?'visible':'hidden';
  TO.cue.style.opacity=(.6*(1-map(p,0,.15))).toFixed(3);
  // screens change by a quick dip: the old one fades out, then the new one fades in, so two screens never mix and
  // nothing sweeps across the text (it never dips to nothing, so stopping halfway doesn't leave a blank laptop); the rail lights the new screen at the same moment it starts to appear
  let c=0;for(let k=1;k<TO.N;k++)if(p>=k+.6)c=k;
  TO.shots.forEach((s,k)=>{const v=k!==c?0:Math.max(.35,Math.min(k?ease(map(p,k+.6,k+.78)):1,k<TO.N-1?1-ease(map(p,k+1.42,k+1.6)):1));
    s.style.visibility=v>0?'visible':'hidden';s.style.opacity=v<1?v.toFixed(3):'';s.style.clipPath=''});
  TO.caps.forEach((c2,k)=>{const inn=k?map(p,k+.6,k+.82):map(p,.55,.95),out=k<TO.N-1?map(p,k+1.38,k+1.6):0;T(c2,0,(1-inn)*18-out*12,inn*(1-out))});
  TO.btns.forEach((b,i)=>b.toggleAttribute('aria-current',i===c));
  const w=[1];for(let k=1;k<TO.N;k++)w[k]=ease(map(p,k+.42,k+.78));
  const k=Math.min(TO.N-2,Math.max(0,Math.floor(p-.32))),f=w[k+1]||0,bg=mix(TO.cols[k],TO.cols[k+1],f);
  TO.pin.style.backgroundColor=bg;TO.sec.dataset.cur=bg;
  TO.spot.style.opacity=(.75+.25*Math.sin(Math.PI*cl(f))).toFixed(3)};
TO.reset=()=>{TO.sec.style.height='';clr([TO.lap],['width','left','top','--lm']);clr([TO.fine],['left','width','opacity']);clr([TO.head,TO.rail,TO.cue,...TO.caps,...TO.shots,TO.pin],['transform','opacity','visibility','clip-path','pointer-events','background-color']);delete TO.sec.dataset.cur};
TO.btns.forEach((b,i)=>b.addEventListener('click',()=>{
  if(HM){const H=innerHeight,top=TO.sec.getBoundingClientRect().top+scrollY;scrollTo({top:top+(i?i+.95:1)/TO.K*(TO.sec.offsetHeight-H),behavior:RM?'auto':'smooth'})}
  else{const s=TO.slides[i];TO.track.scrollTo({left:s.offsetLeft-TO.track.offsetLeft-parseFloat(getComputedStyle(TO.track).paddingLeft),behavior:RM?'auto':'smooth'})}}));
// phones: the rail follows the swipe
const tio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&!HM){const i=+e.target.dataset.i;TO.btns.forEach((b,j)=>b.toggleAttribute('aria-current',j===i));
  const b=TO.btns[i];TO.rail.scrollTo({left:b.offsetLeft-TO.rail.clientWidth/2+b.offsetWidth/2,behavior:'smooth'})}}),{root:TO.track,threshold:.6});
TO.slides.forEach(s=>tio.observe(s));

/* 2. one job, two screens ------------------------------------------------------- */
const S={sec:$('#same')};
Object.assign(S,{col:$('.c-scol',S.sec),stage:$('.c-sstage',S.sec),sts:$$('.hs-st',S.sec),tabs:$$('.c-stabs button',S.sec),bar:$('.c-sbar i',S.sec),play:$('.c-splay',S.sec),note:$('.c-snote',S.sec),
  svg:$('.c-thread',S.sec),thg:$('.c-thg',S.sec),thc:$('.c-thc',S.sec),thd:$('.c-thd',S.sec),cur:0,t:0,paused:false});
S.data=S.sts.map(st=>{const J=s=>JSON.parse(s);const d={st,dur:+st.dataset.dur,
  at:$$('[data-at]',st).map(e=>[e,+e.dataset.at,e.dataset.out!=null?+e.dataset.out:1e9]),
  seq:$$('[data-seq]',st).map(e=>[e,J(e.dataset.seq)]),
  cls:$$('[data-cls]',st).map(e=>{const l=J(e.dataset.cls);return[e,l,[...new Set(l.map(x=>x[1]))]]}),
  tap:$$('[data-tap]',st).map(e=>[e,+e.dataset.tap]),
  msgs:$$('.hs-m:not(.me)',st),steps:$$('.hs-steps li',st),ph:$('.hs-ph .hs-scr',st),lscr:$('.hs-lap .hs-scr',st),pscn:$('.hs-ph .hs-scn',st),lscn:$('.hs-lap .hs-scn',st),crew:$('.hs-crew',st),stl:$('.hs-steps',st)};
  return d});
S.setT=t=>{const d=S.data[S.cur];S.t=t;
  d.at.forEach(([e,a,o])=>e.classList.toggle('vis',t>=a&&t<o));
  d.seq.forEach(([e,l])=>{let v=l[0][1];for(const[x,s]of l)if(t>=x)v=s;if(e.textContent!==v)e.textContent=v});
  d.cls.forEach(([e,l,names])=>{const on=new Set();l.forEach(([x,c,u])=>{if(t>=x&&(u==null||t<u))on.add(c)});names.forEach(n=>e.classList.toggle(n,on.has(n)))});
  d.tap.forEach(([e,x])=>e.classList.toggle('tap',t>=x-.3&&t<x+.32));
  S.bar.style.transform=`scaleX(${cl(t/d.dur).toFixed(4)})`;
  if(HM)S.thread(d)};
// a thread runs from the newest text on the phone to the step it moved on the laptop. It never crosses text:
// out of the bubble's own row, down the gap between the devices, into the laptop through the empty lane under
// the job list, up the gap between the two columns, then a few pixels across to the step's dot.
S.thread=d=>{const m=d.msgs.filter(e=>e.classList.contains('vis')).pop(),s=d.steps.filter(e=>e.classList.contains('on')||e.classList.contains('hold')).pop();
  const pr=d.ph.getBoundingClientRect();// a sheet still sliding away covers the bubbles, so the thread waits until it is gone
  if(!m||!s||d.st.querySelector('.hs-sheet.vis')||[...d.st.querySelectorAll('.hs-sheet')].some(h=>h.getBoundingClientRect().top<pr.bottom-1)){S.hide();return}
  const o=S.stage.getBoundingClientRect(),R=e=>e.getBoundingClientRect(),a=R(m),b=R(s.querySelector('i')),pb=R(d.ph.closest('.phone-body')),ls=R(d.lscr),cr=R(d.crew),sr=R(d.stl);
  const mr=R(m.parentNode);// the bubble's middle row must be inside the visible message list, never up under the header
  if(a.bottom<pb.top+20||a.top+a.height/2<mr.top+14){S.hide();return}
  const X=v=>v-o.left,Y=v=>v-o.top,y1=Y(a.top+a.height/2),gx=X((pb.right+ls.left)/2),cx=X((cr.right+sr.left)/2),
    yl=Y(Math.min(ls.bottom-8,cr.bottom+Math.max(14,(ls.bottom-cr.bottom)*.45))),y2=Y(b.top+b.height/2),
    pts=[[X(a.right)+6,y1],[gx,y1],[gx,yl],[cx,yl],[cx,y2],[X(b.left)-5,y2]];
  // rounded corners: each corner is a quadratic curve, radius capped by the shorter of its two legs
  let path=`M${pts[0][0].toFixed(1)} ${pts[0][1].toFixed(1)}`;
  for(let i=1;i<pts.length-1;i++){const[p,c,n]=[pts[i-1],pts[i],pts[i+1]],l1=Math.hypot(c[0]-p[0],c[1]-p[1]),l2=Math.hypot(n[0]-c[0],n[1]-c[1]),r=Math.min(22,l1/2,l2/2);
    const u=(q,l)=>l?[(q[0]-c[0])/l*r,(q[1]-c[1])/l*r]:[0,0],[ax,ay]=u(p,l1),[bx,by]=u(n,l2);
    path+=` L${(c[0]+ax).toFixed(1)} ${(c[1]+ay).toFixed(1)} Q${c[0].toFixed(1)} ${c[1].toFixed(1)} ${(c[0]+bx).toFixed(1)} ${(c[1]+by).toFixed(1)}`}
  const e=pts[pts.length-1];path+=` L${e[0].toFixed(1)} ${e[1].toFixed(1)}`;
  S.thg.setAttribute('d',path);S.thc.setAttribute('d',path);S.thd.setAttribute('cx',e[0].toFixed(1));S.thd.setAttribute('cy',e[1].toFixed(1));S.svg.style.transition='';S.svg.style.opacity=1};
// it fades in, but leaves at once so it never sits over a sheet sliding up
S.hide=()=>{S.svg.style.transition='none';S.svg.style.opacity=0};
S.fit=()=>{S.data.forEach(d=>{const pw=d.ph.clientWidth,lw=d.lscr.clientWidth;if(pw)d.pscn.style.setProperty('--z',(pw/390).toFixed(5));if(lw)d.lscn.style.setProperty('--z',(lw/960).toFixed(5))})};
S.layout=()=>{const nd=matchMedia('(max-width:1099px)').matches,W=innerWidth,H=innerHeight,pad=W>=1600?48:32,colW=Math.round(Math.min(W>=1900?520:400,Math.max(W*.25,nd?304:362))),sx=pad+colW+(nd?24:56),aW=W-pad-sx,aH=H-96-40-90;
  const sph=Math.round(Math.min(aH-40,920)),phw=sph*390/844,gap=Math.min(72,Math.max(36,W*.034)),lw=Math.min(lwForH(Math.min(aH,sph*.8)),Math.floor(aW-phw-gap-8),1500);
  S.sec.style.height=Math.round(H*2.3)+'px';
  [['--colw',colW],['--sx',sx],['--sph',sph],['--slw',lw]].forEach(([k,v])=>S.sec.style.setProperty(k,v+'px'));S.sec.style.setProperty('--spx',Math.round(sx+aW/2)+'px')};
S.reset=()=>{S.sec.style.height='';['--colw','--sx','--sph','--slw','--spx'].forEach(k=>S.sec.style.removeProperty(k))};
S.render=p=>S.setT(Math.min(p*S.data[S.cur].dur*1.12,S.data[S.cur].dur+.01));
S.pick=i=>{S.cur=i;const g=S.tabs[i].dataset.slug;S.sec.dataset.brand=g;S.sec.dataset.cur={'home-services':'#081522','real-estate':'#13251e','salon-spa':'#2c1f2d','auto-repair':'#0E0F12'}[g];$$('.c-ticks',S.sec).forEach(u=>u.hidden=u.dataset.slug!==g);S.sts.forEach((st,j)=>st.hidden=j!==i);S.tabs.forEach((b,j)=>b.setAttribute('aria-pressed',j===i));
  S.note.href='industries.html#'+S.tabs[i].dataset.slug;S.fit();
  // autoplay (assets/v2/site/autoplay.js) drifts through this story at its own speed
  S.sec.dataset.autoplay=`0-1:${Math.round(S.data[i].dur*1120)}`;
  if(RM)S.setT(S.data[i].dur+.01);else if(HM)tick();else{S.t=0;S.setT(0)}};
S.tabs.forEach((b,i)=>b.addEventListener('click',()=>{S.pick(i);L.pick(b.dataset.slug);if(HM&&window.tsReplay)tsReplay(S.sec)}));// Look around follows the business picked here
// redraw the thread once anything it depends on finishes moving: a sheet sliding, a bubble popping in, a font arriving, the page loading
const sRedraw=()=>{if(HM&&!RM)S.thread(S.data[S.cur])};
S.sts.forEach(st=>{st.addEventListener('transitionend',e=>{if(e.target.classList.contains('hs-sheet'))sRedraw()});st.addEventListener('animationend',sRedraw)});
if(document.fonts)document.fonts.addEventListener('loadingdone',sRedraw);addEventListener('load',()=>{layout();tick();sRedraw()});
// phones: the story plays on its own clock while it is on screen
let sVis=false,sLast=0;
const sLoop=now=>{if(HM||RM||!sVis){sLast=0;return}const dt=sLast?Math.min(.1,(now-sLast)/1000):0;sLast=now;
  if(!S.paused){let t=S.t+dt;if(t>S.data[S.cur].dur+2.6)t=0;S.setT(t)}requestAnimationFrame(sLoop)};
new IntersectionObserver(es=>{sVis=es[0].isIntersecting;if(sVis&&!HM&&!RM)requestAnimationFrame(sLoop)},{threshold:.25}).observe($('.hs-box',S.sec));
S.play.addEventListener('click',()=>{S.paused=!S.paused;S.play.textContent=S.paused?'Play':'Pause'});

/* 3. what it does ----------------------------------------------------------------- */
const D={sec:$('#does')};
Object.assign(D,{grps:$$('.c-grp',D.sec),devs:$$('.c-dv',D.sec),pips:$$('.c-dpips li',D.sec),pipBox:$('.c-dpips',D.sec),cur:-1,ld:0});
const vplay=v=>{if(!v)return;if(!v.src&&v.dataset.src){v.src=v.dataset.src;v.preload='auto'}
  const go=()=>{if(v.dataset.from&&!v._f){v._f=1;try{v.currentTime=+v.dataset.from}catch(e){}}const r=v.play();if(r)r.then(()=>v.parentNode.classList.add('is-play')).catch(()=>{})};
  if(v.readyState>=1)go();else v.addEventListener('loadedmetadata',go,{once:true})};
const vstop=v=>{if(v&&!v.paused)v.pause()};
D.set=i=>{if(i===D.cur)return;D.cur=i;D.devs.forEach((d,k)=>{const on=k===i;if(on&&!d.classList.contains('is-on')){d.classList.remove('is-rest');d.classList.add('is-on');clearTimeout(d._t);d._t=setTimeout(()=>d.classList.add('is-rest'),1050)}
    if(!on){d.classList.remove('is-on','is-rest');clearTimeout(d._t)}$$('video',d).forEach(v=>on&&!RM?vplay(v):vstop(v))});
  D.pips.forEach((p,k)=>p.classList.toggle('on',k===i));D.sec.style.backgroundColor=D.grps[i].dataset.bg;D.sec.dataset.cur=D.grps[i].dataset.bg};
D.tick=H=>{const r=D.sec.getBoundingClientRect();// the 01-08 counter fades out as the section scrolls away, so it never trails into Look around
  D.pipBox.style.opacity=cl((r.bottom-H*.6)/(H*.35)).toFixed(3);if(!D.ld&&r.top<H*2.5){D.ld=1;$$('.c-dstage img',D.sec).forEach(m=>m.loading='eager')}
  if(r.bottom<0||r.top>H){if(D.cur>=0){D.devs.forEach(d=>$$('video',d).forEach(vstop))}return}
  let i=0;D.grps.forEach((g,k)=>{if(g.getBoundingClientRect().top<H*.55)i=k});D.set(i)};
D.reset=()=>{D.cur=-1;D.pipBox.style.opacity='';D.devs.forEach(d=>{d.classList.remove('is-on','is-rest');$$('video',d).forEach(vstop)});D.sec.style.backgroundColor='';delete D.sec.dataset.cur};
// phones: devices sit inline, videos play while they are on screen
const vio=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(HM||RM)return;e.isIntersecting?vplay(v):vstop(v)}),{threshold:.4});
$$('.c-gdm video',D.sec).forEach(v=>vio.observe(v));

/* 4. the live app ------------------------------------------------------------------ */
const L={duo:$('.c-lduo'),frames:$$('.c-lduo iframe')};
L.fit=()=>{L.frames.forEach(f=>{const P=f.parentNode,k=P.clientWidth/(+f.dataset.w);if(!k)return;f.style.zoom=k;f.style.height=P.clientHeight/k+'px'});
  // the hint sits just above the first device on show, pointing into it
  const h=$('.c-lhint'),dv=L.frames.map(f=>f.closest('figure')).find(g=>g.offsetParent);if(!h||!dv)return;
  const o=h.offsetParent.getBoundingClientRect(),r=dv.getBoundingClientRect();h.style.left=Math.round(r.left-o.left+r.width/2-h.offsetWidth/2)+'px';h.style.top=Math.round(r.top-o.top-h.offsetHeight-12)+'px'};
new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){o.disconnect();L.frames.forEach(f=>{if(f.offsetParent)f.src=f.dataset.src})}},{rootMargin:'600px 0px'}).observe(L.duo);
// the sample app's menu and tabs post the screen to open; the page swaps that frame's page (same contract as engine.js)
addEventListener('message',e=>{const n=e.data&&e.data.tsApp;if(typeof n!=='string'||!/^[a-z]+-[dm]$/.test(n))return;
  L.frames.forEach(f=>{if(f.contentWindow===e.source)f.src='assets/v2/app/'+n+'.html'});lUsed()});
// the look-around hint lives above the devices (never over the rows) and goes away for good after the first screen change;
// inside the frames the app's own floating tip is off, and menu items with no screen behind them (Settings, Help, More) are dimmed and inert
L.sec=$('#live');L.tabs=$$('.c-lpick button',L.sec);
// only Everline is the clickable sample app; the other businesses show their own real screens in the same devices
L.pick=k=>{const b=L.tabs.find(t=>t.dataset.slug===k);if(!b)return;L.tabs.forEach(t=>t.setAttribute('aria-pressed',t===b));$('.c-lbiz',L.sec).textContent=b.dataset.biz;
  $$('.c-lduo',L.sec).forEach(d=>d.hidden=(d.dataset.slug||'home-services')!==k);L.sec.classList.toggle('alt',k!=='home-services');L.fit();
  const alt={'real-estate':'What it looks like for real estate.','auto-repair':'What it looks like for an auto shop.','salon-spa':'What it looks like for a salon.'}[k];   // still screens: don't promise a click-around
  $('#live-h').textContent=alt||'Look around.';$('.c-lkind',L.sec).textContent=alt?'Sample CRM':'Sample app';const m=$('.c-lmore',L.sec);m.hidden=!alt;m.href='industries.html#'+k};
L.tabs.forEach(t=>t.addEventListener('click',()=>L.pick(t.dataset.slug)));try{if(sessionStorage.tsLook)L.sec.classList.add('used')}catch(_){}
const lCalm=d=>d.querySelectorAll('.ts-hint').forEach(a=>a.classList.remove('ts-hint'));
function lUsed(){L.sec.classList.add('used');try{sessionStorage.tsLook=1}catch(_){}L.frames.forEach(f=>{try{lCalm(f.contentDocument)}catch(_){}})}
L.frames.forEach(f=>f.addEventListener('load',()=>{try{const d=f.contentDocument,st=d.createElement('style');
  st.textContent='.ts-tip{display:none!important}:is(.nav,.tabs) a:not([href]):not(.on){opacity:.3;cursor:default;pointer-events:none}';d.head.appendChild(st);
  if(L.sec.classList.contains('used'))lCalm(d)}catch(_){}}));

/* layout + scroll ----------------------------------------------------------------- */
const SC=[[TO,'k'],[S,1]];
function layout(){S.fit();L.fit();if(!HM)return;TO.layout();S.layout();S.fit();
  // autoplay rests on each group once it is the one on show (it switches when its top passes 55% of the screen); the first rest is where the devices pin
  const H=innerHeight,t0=D.sec.getBoundingClientRect().top,sp=Math.max(1,D.sec.offsetHeight-H),pin=$('.c-dside',D.sec).getBoundingClientRect().top-t0;
  D.sec.dataset.autoplay=D.grps.map((g,k)=>cl((k?g.getBoundingClientRect().top-t0-H*.4:pin)/sp).toFixed(4)+(k?'~1200:3000':'')).join(' ')+' 1'}
function mode(){const m=wantHM();if(m!==HM){HM=m;R.classList.toggle('hm',m);
    if(m)$$('.c-spin .h-rv,.c-dlist .h-rv').forEach(e=>e.classList.add('in'));else{TO.reset();S.reset();S.svg.style.opacity=0;D.reset()}
    if(!m){S.t=0;S.setT(RM?S.data[S.cur].dur+.01:0);if(sVis&&!RM)requestAnimationFrame(sLoop)}}
  layout();tick()}
const checks=$$('.c-check li'),incl=$$('.c-incl li'),boot=$('.c-how .h-boot'),steps=$$('.c-how .h-step'),hd=$('.hd'),hs=$$('.h-sec');
function header(){let s=null,r;for(const e of hs){r=e.getBoundingClientRect();if(r.top<=70&&r.bottom>70){s=e;break}}
  const bg=s?(s.dataset.cur||s.dataset.bg):'#0B0906',light=!!(s&&s.dataset.light);
  R.classList.toggle('hlight',light);hd.style.setProperty('--hdbg',bg);hd.style.setProperty('--ink',light?'#16100a':'#f4f0e8')}
function tick(){const H=innerHeight;
  if(HM){for(const[s,k]of SC){const r=s.sec.getBoundingClientRect();if(r.bottom<-40||r.top>H+40)continue;const q=cl(-r.top/(s.sec.offsetHeight-H));s.render(k==='k'?q*TO.K:q)}}
  if(HM)D.tick(H);
  if(!RM){checks.forEach(li=>li.classList.toggle('on',li.getBoundingClientRect().top<H*.72));
    incl.forEach(li=>li.classList.toggle('on',li.getBoundingClientRect().top<H*.78));
    if(boot){const b=map(boot.getBoundingClientRect().top,H*.88,H*.42);boot.firstElementChild.style.transform=b>=1?'none':`scaleX(${b.toFixed(4)})`;steps.forEach((s,i)=>s.classList.toggle('on',b>=(i+.4)/3))}}
  header()}
let raf=0;const req=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;tick()})};
addEventListener('scroll',req,{passive:true});
let rt=0;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(mode,120)});

const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -12% 0px'});
$$('.c-main .h-rv,.c-secgrid,.c-lduo').forEach(e=>io.observe(e));
{const q=/[?&]biz=([a-z-]+)/.exec(location.search),i=q?S.tabs.findIndex(b=>b.dataset.slug===q[1]):-1;S.pick(Math.max(0,i));if(i>0)L.pick(q[1])}mode();
document.fonts.ready.then(()=>{layout();tick()});
addEventListener('load',()=>{layout();tick()});
})();
