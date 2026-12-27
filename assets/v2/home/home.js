// Home option A: the showroom. Native sticky stages driven by scroll, like the hero (no smooth-scroll library).
// Every device rests at transform:none so the 4K screens draw 1:1; transforms only exist while something moves.
(function(){
const R=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),map=(x,a,b)=>cl((x-a)/(b-a)),ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
const dp=()=>devicePixelRatio||1,snap=v=>Math.round(v*dp())/dp();
// move + fade; at rest the transform is cleared entirely
function T(el,x,y,o,extra){el.style.transform=(Math.abs(x)>.01||Math.abs(y)>.01||extra)?`translate3d(${snap(x)}px,${snap(y)}px,0)${extra||''}`:'none';
  if(o!=null){el.style.opacity=o>=.999?'':o.toFixed(3);el.style.visibility=o>0?'visible':'hidden'}}
const clr=(els,props)=>els.forEach(e=>props.forEach(p=>e.style.removeProperty(p)));
// one device swaps for the next on a short timer too, so a stage never rests on a dim or empty picture
const swap=(d,on,now)=>{if(d._on===on&&d.style.opacity!=='')return;d._on=on;d.style.transition=now?'none':on?'opacity .3s ease .16s':'opacity .18s ease,visibility 0s linear .18s';d.style.opacity=on?'1':'0';d.style.visibility=on?'visible':'hidden'};
// a step's text changes on a short timer, not with the scroll, so it never rests half faded
const cap=(c,on)=>{if(c._on===on&&c.style.opacity!=='')return;c._on=on;c.style.transition=on?'opacity .26s ease .14s,transform .3s ease .14s':'opacity .14s ease,transform .14s ease,visibility 0s linear .14s';
  c.style.opacity=on?'1':'0';c.style.visibility=on?'visible':'hidden';c.style.transform=on?'none':'translateY(14px)'};
const vars=(el,o)=>Object.entries(o).forEach(([k,v])=>el.style.setProperty(k,v+'px'));
R.classList.add('hjs');if(!RM)R.classList.add('hrv');
const wantHM=()=>!RM&&innerWidth>=1000&&innerHeight>=560&&innerWidth>innerHeight;
let HM=null;
// laptop frame maths shared by every stage: outer width -> base margin, screen size, total height
const lapGeo=lw=>{const lm=Math.round(lw*.06),sw=lw-2*lm-14,sh=sw*9/16;return{lm,sw,sh,h:sh+28}};
const lwForH=h=>Math.floor(((h-28)*16/9+14)/.88);

/* 1. products ---------------------------------------------------------------- */
const P={sec:$('#products')};
Object.assign(P,{rows:$$('.h-prow',P.sec),figs:$$('.h-pfig',P.sec),cards:$$('.h-pcard',P.sec),bgs:$$('.h-pbgs i',P.sec),names:$$('.h-gnames span',P.sec),pips:$$('.h-pips span',P.sec),pcards:$('.h-pcards',P.sec),spot:$('.h-spot',P.sec),
  wipe:$('.h-wipe',P.sec),wscr:$('.h-clear',P.sec),duoPh:$('.h-duo-ph',P.sec),cols:['#0B0906','#0d2a3f','#121a22','#2a1c12']});
P.layout=()=>{const W=innerWidth,H=innerHeight,pad=W>=1600?48:32,colW=Math.round(Math.min(420,W*.29)),aL=pad+colW+48,aW=W-pad-aL,aT=96,aH=H-96-84;
  const lw=Math.min(Math.floor(aW*.8),1150,lwForH(aH-56)),g=lapGeo(lw),dph=Math.round(g.h*.62),th=Math.round(Math.min(aH-48,780));
  vars(P.sec,{'--colw':colW,'--lw':lw,'--lm':g.lm,'--dph':dph,'--dpw':Math.round(dph*390/844),'--th':th-8,'--tw':Math.round((th-8)*2340/5154)});
  P.cx=aL+aW/2;P.cy=aT+aH/2;
  P.figs.forEach(f=>{f.style.left=Math.round(P.cx-f.offsetWidth/2)+'px';f.style.top=Math.round(P.cy-f.offsetHeight/2)+'px'});
  P.pcards.style.setProperty('--pch',Math.max(...P.cards.map(c=>c.offsetHeight))+'px');
  P.spot.style.left=Math.round(P.cx-600)+'px';P.spot.style.top=Math.round(P.cy-520)+'px';P.W=W;P.nsz=P.names.map(n=>[n.offsetWidth,n.offsetHeight])};
P.render=p=>{const t=[0,1,2].map(i=>ease(map(p,i+.6,i+1)));
  P.bgs.forEach((b,i)=>{if(i)b.style.opacity=t[i-1].toFixed(3)});
  const [crm,web,ph,led]=P.figs;
  T(crm,0,0,t[0]<1?1:0);crm.lastElementChild.style.opacity=(1-map(t[0],0,.45)).toFixed(3);
  // the website's screen wipes up over the CRM's in the same laptop, and its phone glides in beside it
  T(web,0,-40*t[1]);swap(web,t[0]>0&&t[1]<.5,t[1]===0);P.wipe.style.clipPath=t[0]<1?`inset(${((1-t[0])*100).toFixed(2)}% 0 0 0)`:'';
  // while it wipes, the website laptop's own frame is see-through so the CRM screen shows above the line (the two frames sit exactly on top of each other)
  P.wscr.parentNode.style.background=t[0]<1?'transparent':'';P.wscr.style.setProperty('--wy',((1-t[0])*100).toFixed(2)+'%');P.wscr.style.setProperty('--wo',(t[0]>0&&t[0]<1?1:0));
  T(P.duoPh,(1-t[0])*140,0,t[0]);web.lastElementChild.style.opacity=map(t[0],.55,1).toFixed(3);
  T(ph,0,(1-t[1])*70-40*t[2]);swap(ph,t[1]>=.5&&t[2]<.5);T(led,0,(1-t[2])*70);swap(led,t[2]>=.5);
  P.cards.forEach((c,i)=>cap(c,i===t.filter(v=>v>=.5).length));
  P.names.forEach((n,i)=>{const d=p-i,x=(.5-map(d,-.5,1.2))*.6*P.W;n.style.transform=`translate3d(${(P.cx-P.nsz[i][0]/2+x).toFixed(1)}px,${(P.cy-P.nsz[i][1]/2-40).toFixed(1)}px,0)`;
    n.style.opacity=(.07*Math.min(map(d,-.2,.05),1-map(d,.55,.78))).toFixed(3)});
  const a=t.filter(v=>v>.5).length;P.pips.forEach((s,i)=>s.classList.toggle('on',i===a));P.sec.dataset.cur=P.cols[a]};
P.reset=()=>{clr([P.wscr.parentNode],['background']);clr([...P.figs,...P.cards,P.duoPh,P.wipe,...P.names,...P.bgs.slice(1)],['transform','opacity','visibility','left','top','clip-path']);P.figs.forEach(f=>clr([f.lastElementChild],['opacity']));delete P.sec.dataset.cur};
P.dom=m=>{if(m)P.pcards.append(...P.cards);else P.rows.forEach((r,i)=>r.append(P.cards[i]))};

/* 3. industries ---------------------------------------------------------------- */
const I={sec:$('#pairs')};
Object.assign(I,{wrap:$('.h-iwrap',I.sec),track:$('.h-itrack',I.sec),slides:$$('.h-slide',I.sec),bar:$('.h-iprog i',I.sec)});
I.layout=()=>{const W=innerWidth,H=innerHeight;I.sec.style.height='';
  // the screens get what's left of the window under the heading once the card text (name, line, link) and the progress bar have their room
  const th=Math.max(0,...I.slides.map(s=>{const t=$('.h-itext',s);return t?t.offsetHeight:0})),wh=H-I.wrap.offsetTop-70,lw=Math.min(Math.floor(W*.44),900,lwForH(wh-th-100)),g=lapGeo(lw),phh=Math.round(g.h);
  vars(I.sec,{'--lw':lw,'--lm':g.lm,'--phh':phh,'--phw':Math.round(phh*585/1266),'--gap':Math.round(W*.06)});
  // the track ends with its last card ("Your business") in the middle of the screen, so it lands lit, not dimmed at the edge
  I.track.style.paddingRight=Math.max(32,Math.round((W-I.slides[I.slides.length-1].offsetWidth)/2))+'px';
  I.over=Math.max(0,I.track.scrollWidth-W);I.sec.style.height=Math.round(I.over/3+H)+'px';
  I.pos=I.slides.map(s=>[s.offsetLeft,s.offsetWidth]);I.W=W;
  // autoplay rests with each card centred (assets/v2/site/autoplay.js)
  I.sec.dataset.autoplay=[...new Set([0,...I.pos.map(([l,w])=>cl((l+w/2-W/2)/(I.over||1))),1].map(v=>v.toFixed(4)))].join(':4500 ')+':4500'};   // about 4.5s on each card
I.render=t=>{const x=-t*I.over;T(I.track,x,0);I.bar.style.transform=t>=1?'none':`scaleX(${t.toFixed(4)})`;
  const ds=I.slides.map((s,i)=>{const[l,w]=I.pos[i],d=Math.abs(l+w/2+x-I.W/2)/w;s.style.opacity=(1-.65*map(d,.3,1.1)).toFixed(3);return d}),near=ds.indexOf(Math.min(...ds));
  // the card nearest the middle carries the autoplay button, beside its own link and clear of the next card
  I.slides.forEach((s,i)=>s.classList.toggle('h-on',i===near))};
I.reset=()=>{I.sec.style.height='';clr([I.track,...I.slides],['transform','opacity','padding-right']);I.slides.forEach(s=>s.classList.remove('h-on'))};

/* 6. team ---------------------------------------------------------------------- */
const M={sec:$('#team')};
Object.assign(M,{devs:$$('.h-tdev',M.sec),tabs:$$('.h-tabs li',M.sec),tps:$$('.h-tp',M.sec),box:$('.h-tps',M.sec),spot:$('.h-spot',M.sec)});
M.shade=M.devs.map(d=>$('.h-shade',d));
M.layout=()=>{const W=innerWidth,H=innerHeight,pad=W>=1600?48:32,colW=Math.round(Math.min(460,W*.32)),aL=pad+colW+64,aW=W-pad-aL,aT=96,aH=H-96-56;
  const lw=Math.min(Math.floor(aW*.9),1150,lwForH(aH-56)),g=lapGeo(lw),phh=Math.round(Math.min(aH-56,720));
  vars(M.sec,{'--colw':colW,'--lw':lw,'--lm':g.lm,'--phh':phh,'--phw':Math.round(phh*585/1266)});
  const cx=aL+aW/2,cy=aT+aH/2;M.devs.forEach(d=>{d.style.left=Math.round(cx-d.offsetWidth/2)+'px';d.style.top=Math.round(cy-d.offsetHeight/2)+'px'});
  M.box.style.setProperty('--tph',Math.max(...M.tps.map(e=>e.offsetHeight))+'px');M.spot.style.transform=`translate3d(${Math.round(cx-500)}px,${Math.round(cy-500)}px,0)`};
// each change turns the device edge-on and the next one turns in from the other side, the way the hero swaps laptop and phone
M.render=p=>{const e=[0,1,2].map(i=>ease(map(p,i+.72,i+.96)));
  const a=e.filter(v=>v>=.5).length;
  // the turn plays on a short timer once a step changes, so it never rests edge-on: the old device turns away, then the new one turns in
  M.devs.forEach((d,k)=>{const on=k===a;if(d._k===(on?0:k<a?1:-1)&&d.style.transform!=='')return;const first=d._k==null||d.style.transform==='';d._k=on?0:k<a?1:-1;
    d.style.transition=first?'none':on?'transform .34s cubic-bezier(.2,.7,.3,1) .22s,visibility 0s linear .22s':'transform .22s ease-in,visibility 0s linear .22s';
    d.style.visibility=on?'visible':'hidden';d.style.transform=`perspective(1700px) rotateY(${on?0:90*d._k}deg)`;M.shade[k].style.opacity=0});
  M.tabs.forEach((t,i)=>t.classList.toggle('on',i===a));
  M.tps.forEach((c,i)=>cap(c,i===a))};
M.reset=()=>{clr([...M.devs,...M.tps],['transform','opacity','visibility','left','top'])};

const SC=[[P,3.65],[I,1],[M,3.75]];
function layout(){if(!HM)return;SC.forEach(([s])=>s.layout())}
function mode(){const m=wantHM();if(m!==HM){HM=m;R.classList.toggle('hm',m);P.dom(m);
    if(m)$$('.h-pin .h-rv').forEach(e=>e.classList.add('in'));else SC.forEach(([s])=>s.reset())}
  layout();tick()}

/* scroll-linked pieces that run in every layout ---------------------------------- */
const bars=$$('.h-bar'),fills=bars.map(b=>b.firstElementChild),cdev=$('.h-closedev'),hd=$('.hd'),hs=$$('.h-bridge,.h-sec,.foot');
function header(){let s=null,r;for(const e of hs){r=e.getBoundingClientRect();if(r.top<=70&&r.bottom>70){s=e;break}}
  if(!s){R.classList.remove('hpast','hlight');hd.style.removeProperty('--hdbg');hd.style.removeProperty('--ink');return}
  let bg=s.dataset.cur||s.dataset.bg||'#0B0906',light=!!s.dataset.light;
  if(s.classList.contains('h-bridge')&&(70-r.top)/r.height>=.5){bg='#0B0906'}
  R.classList.add('hpast');R.classList.toggle('hlight',light);hd.style.setProperty('--hdbg',bg);hd.style.setProperty('--ink',light?'#16100a':'#f4f0e8')}
function tick(){const H=innerHeight;
  // hidden devices in a stage never trigger lazy loading on their own, so each stage loads its pictures as it comes near
  if(HM)SC.forEach(([s,k])=>{const r=s.sec.getBoundingClientRect();if(!s.ld&&r.top<H*2.5){s.ld=1;$$('img',s.sec).forEach(m=>m.loading='eager')}if(r.bottom<-40||r.top>H+40)return;s.render(cl(-r.top/(s.sec.offsetHeight-H))*k)});
  if(!RM){
    // the cost bars grow in turn and Top Shelf lands last; side by side they share one clock, stacked each has its own
    const rs=bars.map(b=>b.getBoundingClientRect()),row=Math.abs(rs[0].top-rs[2].top)<4,q=map(rs[0].top,H*.96,H*.6);
    fills.forEach((f,i)=>{const v=row?ease(map(q,[0,.15,.3,.6][i],[.45,.6,.75,1][i])):ease(map(rs[i].top,H*.99,H*.8));f.style.transform=v>=1?'none':row?`scaleY(${v.toFixed(4)})`:`scaleX(${v.toFixed(4)})`;if(i===3)bars[3].classList.toggle('lit',v>=1)});
    const c=ease(map(cdev.getBoundingClientRect().top,H,H*.4));T(cdev,0,(1-c)*90)}
  header()}
let raf=0;const req=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;tick()})};
addEventListener('scroll',req,{passive:true});
let rt=0;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(mode,120)});

const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -12% 0px'});
$$('.h-rv').forEach(e=>io.observe(e));
mode();
// sizes depend on the font and on the diagram's images; settle once they arrive
document.fonts.ready.then(()=>{layout();tick()});
addEventListener('load',()=>{layout();tick()});
})();
