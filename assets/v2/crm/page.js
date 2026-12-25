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
  const sph=Math.round(Math.min(aH-40,920,W<1300?aW*.64:920)),phw=sph*390/844,gap=Math.min(72,Math.max(36,W*.034)),lw=Math.min(lwForH(Math.min(aH,sph*.8)),Math.floor(aW-phw-gap-8),1500);
  S.sec.style.height=Math.round(H*2.3)+'px';
  [['--colw',colW],['--sx',sx],['--sph',sph],['--slw',lw]].forEach(([k,v])=>S.sec.style.setProperty(k,v+'px'));S.sec.style.setProperty('--spx',Math.round(sx+aW/2)+'px')};
S.reset=()=>{S.sec.style.height='';['--colw','--sx','--sph','--slw','--spx'].forEach(k=>S.sec.style.removeProperty(k))};
S.render=p=>S.setT(Math.min(p*S.data[S.cur].dur*1.12,S.data[S.cur].dur+.01));
S.pick=i=>{S.cur=i;const g=S.tabs[i].dataset.slug;S.sec.dataset.brand=g;S.sec.dataset.cur={'home-services':'#081522','real-estate':'#13251e','salon-spa':'#2c1f2d','auto-repair':'#0E0F12'}[g];$$('.c-ticks',S.sec).forEach(u=>u.hidden=u.dataset.slug!==g);S.sts.forEach((st,j)=>st.hidden=j!==i);S.tabs.forEach((b,j)=>b.setAttribute('aria-pressed',j===i));
  S.note.href='industries.html#'+S.tabs[i].dataset.slug;S.fit();
  // autoplay (assets/v2/site/autoplay.js) drifts through this story at its own speed
  S.sec.dataset.autoplay=`0-1:${Math.round(S.data[i].dur*1120)}`;
  if(RM)S.setT(S.data[i].dur+.01);else if(HM)tick();else{S.t=0;S.setT(0)}};
S.tabs.forEach((b,i)=>b.addEventListener('click',()=>{S.pick(i);if(HM&&window.tsReplay)tsReplay(S.sec)}));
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
D.tick=H=>{const r=D.sec.getBoundingClientRect();// the 01-08 counter fades out as the section scrolls away
  D.pipBox.style.opacity=cl((r.bottom-H*.6)/(H*.35)).toFixed(3);if(!D.ld&&r.top<H*2.5){D.ld=1;$$('.c-dstage img',D.sec).forEach(m=>m.loading='eager')}
  if(r.bottom<0||r.top>H){if(D.cur>=0){D.devs.forEach(d=>$$('video',d).forEach(vstop))}return}
  let i=0;D.grps.forEach((g,k)=>{if(g.getBoundingClientRect().top<H*.55)i=k});D.set(i)};
D.reset=()=>{D.cur=-1;D.pipBox.style.opacity='';D.devs.forEach(d=>{d.classList.remove('is-on','is-rest');$$('video',d).forEach(vstop)});D.sec.style.backgroundColor='';delete D.sec.dataset.cur};
// phones: devices sit inline, videos play while they are on screen
const vio=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(HM||RM)return;e.isIntersecting?vplay(v):vstop(v)}),{threshold:.4});
$$('.c-gdm video',D.sec).forEach(v=>vio.observe(v));

/* 1. Try the CRM -------------------------------------------------------------------- */
// two frames show the same sample app (assets/v2/app/try.html); this keeps them on the same business and menu item, and walks the menu until a visitor takes over
const Y={sec:$('#try'),biz:'home-services',tab:'Today',on:!RM,vis:false};
Object.assign(Y,{frames:$$('iframe',Y.sec),tabs:$$('.c-trytabs button',Y.sec),sel:$('select',Y.sec),play:$('.c-tryplay',Y.sec)});
Y.fit=()=>Y.frames.forEach(f=>{const P=f.parentNode,k=P.clientWidth/(+f.dataset.w);if(!k)return;f.style.zoom=k;f.style.height=P.clientHeight/k+'px'});
Y.menu=()=>{for(const f of Y.frames)try{const t=f.contentWindow.TRY;if(t)return t}catch(_){}return null};   // the frames are on this site; the menus live in their data
Y.send=()=>Y.frames.forEach(f=>f.contentWindow&&f.contentWindow.postMessage({tsTry:{biz:Y.biz,tab:Y.tab,more:false}},'*'));
Y.items=k=>{const t=Y.menu();return t?t[k].nav.filter(n=>n[0]!=='-').map(n=>n.split(':')[0]):[]};
Y.pick=k=>{const b=Y.tabs.find(t=>t.dataset.slug===k);if(!b)return;Y.biz=k;Y.tab=Y.items(k)[0]||null;
  Y.tabs.forEach(t=>t.setAttribute('aria-pressed',t===b));Y.sel.value=k;const t=Y.menu();if(t)$('.c-trybiz',Y.sec).textContent=t[k].biz;Y.send()};
Y.run=on=>{Y.on=on;clearTimeout(Y.t);Y.play.dataset.p=on;Y.play.setAttribute('aria-pressed',on);Y.play.setAttribute('aria-label',on?'Pause':'Play');Y.play.title=on?'Pause':'Play';if(on&&Y.vis)Y.t=setTimeout(Y.next,Y.first?3400:900)};
Y.next=()=>{const l=Y.items(Y.biz),i=l.indexOf(Y.tab);if(l.length){if(i<l.length-1){Y.tab=l[i+1];Y.send()}else Y.pick(Y.tabs[(Y.tabs.findIndex(t=>t.dataset.slug===Y.biz)+1)%Y.tabs.length].dataset.slug)}
  Y.t=setTimeout(Y.next,3400)};
Y.first=true;Y.play.addEventListener('click',()=>{Y.first=false;Y.run(!Y.on)});
Y.user=k=>{try{localStorage.setItem('ts-trade',k)}catch(e){}Y.run(false);Y.pick(k);if(S.tabs.some(b=>b.dataset.slug===k))S.pick(S.tabs.findIndex(b=>b.dataset.slug===k))};
Y.tabs.forEach(t=>t.addEventListener('click',()=>Y.user(t.dataset.slug)));Y.sel.addEventListener('change',()=>Y.user(Y.sel.value));
addEventListener('message',e=>{const d=e.data;if(!d||!Y.frames.some(f=>f.contentWindow===e.source))return;
  if(d.tsTryTouch)Y.run(false);if(d.tsTryPick){Y.tab=d.tsTryPick;Y.send()}if(d.tsTryReady){if(!Y.tab)Y.tab=Y.items(Y.biz)[0];Y.pick2()}});
Y.pick2=()=>{const t=Y.tab;Y.pick(Y.biz);if(t&&Y.items(Y.biz).includes(t)&&t!==Y.tab){Y.tab=t;Y.send()}};
new IntersectionObserver(es=>{const v=es[0].isIntersecting;if(v===Y.vis)return;Y.vis=v;if(Y.on)Y.run(true)},{threshold:.35}).observe($('.c-trydev',Y.sec));

/* layout + scroll ----------------------------------------------------------------- */
const SC=[[S,1]];
function layout(){S.fit();Y.fit();if(!HM)return;S.layout();S.fit();
  // autoplay rests on each group once it is the one on show (it switches when its top passes 55% of the screen); the first rest is where the devices pin
  const H=innerHeight,t0=D.sec.getBoundingClientRect().top,sp=Math.max(1,D.sec.offsetHeight-H),pin=$('.c-dside',D.sec).getBoundingClientRect().top-t0;
  D.sec.dataset.autoplay=D.grps.map((g,k)=>cl((k?g.getBoundingClientRect().top-t0-H*.4:pin)/sp).toFixed(4)+(k?'~1200:3000':'')).join(' ')+' 1'}
function mode(){const m=wantHM();if(m!==HM){HM=m;R.classList.toggle('hm',m);
    if(m)$$('.c-spin .h-rv,.c-dlist .h-rv').forEach(e=>e.classList.add('in'));else{S.reset();S.svg.style.opacity=0;D.reset()}
    if(!m){S.t=0;S.setT(RM?S.data[S.cur].dur+.01:0);if(sVis&&!RM)requestAnimationFrame(sLoop)}}
  layout();tick()}
const checks=$$('.c-check li'),incl=$$('.c-incl li'),boot=$('.c-how .h-boot'),steps=$$('.c-how .h-step'),hd=$('.hd'),hs=$$('.h-sec');
function header(){let s=null,r;for(const e of hs){r=e.getBoundingClientRect();if(r.top<=70&&r.bottom>70){s=e;break}}
  const bg=s?(s.dataset.cur||s.dataset.bg):'#0B0906',light=!!(s&&s.dataset.light);
  R.classList.toggle('hlight',light);hd.style.setProperty('--hdbg',bg);hd.style.setProperty('--ink',light?'#16100a':'#f4f0e8')}
function tick(){const H=innerHeight;
  if(HM){for(const[s]of SC){const r=s.sec.getBoundingClientRect();if(r.bottom<-40||r.top>H+40)continue;const q=cl(-r.top/(s.sec.offsetHeight-H));s.render(q)}}
  if(HM)D.tick(H);
  if(!RM){checks.forEach(li=>li.classList.toggle('on',li.getBoundingClientRect().top<H*.72));
    incl.forEach(li=>li.classList.toggle('on',li.getBoundingClientRect().top<H*.78));
    if(boot){const b=map(boot.getBoundingClientRect().top,H*.88,H*.42);boot.firstElementChild.style.transform=b>=1?'none':`scaleX(${b.toFixed(4)})`;steps.forEach((s,i)=>s.classList.toggle('on',b>=(i+.4)/3))}}
  header()}
let raf=0;const req=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;tick()})};
addEventListener('scroll',req,{passive:true});
let rt=0;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(mode,120)});

const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -12% 0px'});
$$('.c-main .h-rv,.c-secgrid').forEach(e=>io.observe(e));
{const q=/[?&]biz=([a-z-]+)/.exec(location.search),i=q?S.tabs.findIndex(b=>b.dataset.slug===q[1]):-1;S.pick(Math.max(0,i));if(q&&Y.tabs.some(b=>b.dataset.slug===q[1])){Y.tab=null;Y.pick(q[1])}}Y.run(Y.on);if(RM)Y.play.hidden=true;mode();
document.fonts.ready.then(()=>{layout();tick()});
addEventListener('load',()=>{layout();tick()});
})();
