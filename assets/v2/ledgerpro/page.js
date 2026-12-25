// LedgerPro page. Native sticky stages driven by scroll, the same way home-a.js does it (no smooth-scroll library).
// Devices rest at transform:none so the 4K screens draw 1:1; sizes that change are set as real width/height, never as scale.
// Money is never animated here: figures only arrive inside whole screenshots or the recorded app video.
(function(){
const R=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),map=(x,a,b)=>cl((x-a)/(b-a)),ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2,lerp=(a,b,t)=>a+(b-a)*t;
const dp=()=>devicePixelRatio||1,snap=v=>Math.round(v*dp())/dp();
function T(el,x,y,o){el.style.transform=(Math.abs(x)>.01||Math.abs(y)>.01)?`translate3d(${snap(x)}px,${snap(y)}px,0)`:'none';
  if(o!=null){el.style.opacity=o>=.999?'':o.toFixed(3);el.style.visibility=o>0?'visible':'hidden'}}
const clr=(els,props)=>els.forEach(e=>e&&props.forEach(p=>e.style.removeProperty(p)));
const vars=(el,o)=>Object.entries(o).forEach(([k,v])=>el.style.setProperty(k,v+'px'));
const lapGeo=lw=>{const lm=Math.round(lw*.06),sw=lw-2*lm-14,sh=sw*9/16;return{lm,sw,sh,h:sh+28}};
const lwForH=h=>Math.floor(((h-28)*16/9+14)/.88);
R.classList.add('hjs');if(!RM)R.classList.add('hrv');
const wantHM=()=>!RM&&innerWidth>=1000&&innerHeight>=640&&innerWidth>innerHeight;
let HM=null;

/* 0. opener: the payment leaves the phone and lands in the books ---------------- */
const O={sec:$('#hero')};
Object.assign(O,{ph:$('.l-oph',O.sec),lap:$('.l-olap',O.sec),fly:$('.l-fly',O.sec),pg:$('.l-pg',O.sec),pc:$('.l-pc',O.sec),spark:$('.l-spark',O.sec),
  after:$('.l-after',O.sec),scr:$('.l-olap .h-scr',O.sec),field:$('.l-field',O.sec),spot:$('.l-spot',O.sec),ghost:$('.l-ghost',O.sec),path:$('.l-path',O.sec),vid:$('.l-pvid',O.sec)});
const pw=h=>h*585/1266;
O.layout=()=>{const W=innerWidth,H=innerHeight,pad=W>=1600?48:32,colW=Math.round(Math.min(640,W*.3)),aL=pad+colW+56,aW=W-pad-aL,aT=92,aH=H-aT-60;
  // leave room left of the books for a phone wide enough to read (240px), so it never shrinks to a thumbnail
  const lw=Math.min(Math.floor(aW/1.2),aW-200,1200,lwForH(aH-80)),g=lapGeo(lw);
  vars(O.sec,{'--colw':colW,'--lw':lw,'--lm':g.lm});
  const lx=Math.round(aL+aW-lw),ly=Math.round(aT+(aH-g.h)/2-16);O.lap.style.left=lx+'px';O.lap.style.top=ly+'px';
  // first the phone stands alone in the middle of the stage, then it tucks over the books' lower left corner
  const h0=Math.round(Math.min(aH-50,820)),h1=Math.round(Math.max(g.h*.9,Math.min(240*1266/585,aH-40)));
  O.a={x:aL+(aW-pw(h0))/2,y:aT+(aH-h0)/2-12,h:h0};O.b={x:lx+g.lm+3-pw(h1),y:ly+g.h-h1+40,h:h1}; // the phone's right edge just overlaps the bezel, so no app text is hidden
  // the path runs from the phone's "Payment accepted" button to Gloria's row in the Dec 1 deposit (bank-dec1-d.webp)
  const sx=O.b.x+pw(h1)*.5,sy=O.b.y+h1*.71,ex=lx+g.lm+7+g.sw*.695,ey=ly+7+g.sh*.587;
  const d=`M${sx.toFixed(1)} ${sy.toFixed(1)} C${(sx+30).toFixed(1)} ${(sy-g.sh*.75).toFixed(1)} ${(ex-g.sw*.35).toFixed(1)} ${(ey-g.sh*.42).toFixed(1)} ${ex.toFixed(1)} ${ey.toFixed(1)}`;
  O.pg.setAttribute('d',d);O.pc.setAttribute('d',d);O.len=O.pc.getTotalLength();[O.pg,O.pc].forEach(e=>e.style.strokeDasharray=O.len);
  O.fw=O.fly.offsetWidth;O.fh=O.fly.offsetHeight;O.W=W;O.H=H;O.gw=O.ghost.offsetWidth;O.gh=O.ghost.offsetHeight;
  O.c0=[O.a.x+pw(h0)/2,O.a.y+h0/2];O.c1=[lx+lw/2,ly+g.h/2]};
O.render=p=>{const e=ease(map(p,.12,1)),h=lerp(O.a.h,O.b.h,e);
  Object.assign(O.ph.style,{left:Math.round(lerp(O.a.x,O.b.x,e))+'px',top:Math.round(lerp(O.a.y,O.b.y,e))+'px',height:Math.round(h)+'px'});
  const lo=map(p,.3,.95);T(O.lap,0,(1-ease(lo))*80,lo);
  O.field.style.opacity=ease(map(p,.5,2.3)).toFixed(3);
  // the payment travels
  const d=ease(map(p,1.02,1.8)),off=(O.len*(1-d)).toFixed(1);O.pg.style.strokeDashoffset=off;O.pc.style.strokeDashoffset=off;
  O.path.style.opacity=d>0?(1-map(p,2.05,2.5)).toFixed(3):0; // round caps draw a dot at zero length
  if(d>0&&d<1){const q=O.pc.getPointAtLength(O.len*d);O.spark.setAttribute('cx',q.x.toFixed(1));O.spark.setAttribute('cy',q.y.toFixed(1));O.spark.style.opacity=1;
    O.fly.style.opacity=Math.min(map(d,0,.1),1-map(d,.88,1)).toFixed(3);O.fly.style.transform=`translate3d(${Math.min(q.x-O.fw/2,O.W-O.fw-24).toFixed(1)}px,${(q.y-O.fh-18).toFixed(1)}px,0)`}
  else{O.spark.style.opacity=0;O.fly.style.opacity=0}
  O.sec.classList.toggle('landed',p>=1.8);
  // the books reconcile: the new screen sweeps down over the old one behind a gold line
  const w=ease(map(p,1.85,2.55));O.after.style.clipPath=w>=1?'none':`inset(0 0 ${((1-w)*100).toFixed(2)}% 0)`;
  O.scr.style.setProperty('--wy',(w*100).toFixed(2)+'%');O.scr.style.setProperty('--wo',w>0&&w<1?1:0);
  const gx=(O.W-O.gw)/2+(.25-p/3*.5)*O.W*.6;O.ghost.style.transform=`translate3d(${gx.toFixed(1)}px,${(O.H*.56-O.gh/2).toFixed(1)}px,0)`;
  const s=ease(map(p,.2,1.9));O.spot.style.transform=`translate3d(${(lerp(O.c0[0],O.c1[0],s)-650).toFixed(1)}px,${(lerp(O.c0[1],O.c1[1],s)-560).toFixed(1)}px,0)`;
  O.sec.dataset.cur=p>1.4?'#2a1c12':'#0B0906';
  // once the story moves on, the phone holds its last frame (the accepted payment)
  if(p>.12&&R.classList.contains('lplay')){O.vid.pause();R.classList.remove('lplay')}};
O.reset=()=>{clr([O.ph],['left','top','height']);clr([O.lap],['left','top','transform','opacity','visibility']);clr([O.fly,O.ghost,O.spot,O.field,O.after,O.path],['transform','opacity','clip-path']);
  clr([O.scr],['--wy','--wo']);O.sec.classList.remove('landed');delete O.sec.dataset.cur};

/* 2. features: the light moves across one real screen ---------------------------- */
const F={sec:$('#features')};
Object.assign(F,{col:$('.l-fcol',F.sec),stage:$('.l-fstage',F.sec),tabs:$$('.l-tabs li',F.sec),fps:$$('.l-fp',F.sec),box:$('.l-fps',F.sec),bgs:$$('.l-fbgs i',F.sec),spot:$('.l-fspot',F.sec),
  cols:['#0B0906','#0d2a3f','#121a22','#2a1c12'],keys:['ax','ay','aw','ah','nx','ny','nw','nh']});
F.fig=$('.h-lap',F.stage);F.nav=$('.l-nav',F.stage);
F.tg=$$('.l-ffig',F.sec).map(f=>F.keys.map(k=>parseFloat(f.style.getPropertyValue('--'+k))));
F.layout=()=>{const W=innerWidth,H=innerHeight,pad=W>=1600?48:32,colW=Math.round(Math.min(560,W*.31)),aL=pad+colW+64,aW=W-pad-aL,aT=96,aH=H-96-56;
  const lw=Math.min(Math.floor(aW*.96),1240,lwForH(aH-60)),g=lapGeo(lw);
  vars(F.sec,{'--colw':colW});vars(F.stage,{'--lw':lw,'--lm':g.lm});
  F.stage.style.left=Math.round(aL+(aW-lw)/2)+'px';F.stage.style.top=Math.round(aT+(aH-g.h-30)/2)+'px';
  F.box.style.setProperty('--fph',Math.max(...F.fps.map(e=>e.offsetHeight))+'px');
  F.spot.style.transform=`translate3d(${Math.round(aL+aW/2-550)}px,${Math.round(aT+aH/2-500)}px,0)`;
  // the pinned column is centred, which leaves empty dark space above it on the way in: tuck that under the feed's fade
  F.sec.style.marginTop='';const pt=$('.h-pin',F.sec).getBoundingClientRect().top,et=$('.h-eb',F.col).getBoundingClientRect().top;
  F.sec.style.marginTop=-Math.max(0,Math.round(et-pt-112))+'px'};
// one step at a time: the tab, its text and the light on the screen switch together and
// finish on a timer, so wherever the scroll stops the text is fully readable (no half-faded rest)
F.render=p=>{const t=[0,1,2].map(i=>ease(map(p,i+.62,i+1)));
  F.bgs.forEach((b,i)=>{if(i)b.style.opacity=t[i-1].toFixed(3)});
  const a=t.filter(v=>v>=.5).length;if(a===F.a)return;F.a=a;
  F.keys.forEach((k,j)=>F.fig.style.setProperty('--'+k,F.tg[a][j]));
  F.nav.style.opacity=a>=2?0:1;
  F.tabs.forEach((e,i)=>e.classList.toggle('on',i===a));F.fps.forEach((c,i)=>c.classList.toggle('on',i===a));F.sec.dataset.cur=F.cols[a]};
F.reset=()=>{F.a=-1;F.sec.style.marginTop='';F.fps.forEach(c=>c.classList.remove('on'));clr([F.stage],['left','top']);delete F.sec.dataset.cur};
F.a=-1;
// each name in the list goes to its step
F.tabs.forEach((e,i)=>e.firstElementChild.addEventListener('click',()=>{const top=F.sec.getBoundingClientRect().top+scrollY;scrollTo({top:top+(i+.3)/3.6*(F.sec.offsetHeight-innerHeight),behavior:'smooth'})}));

const SC=[[O,3],[F,3.6]];
function layout(){if(HM)SC.forEach(([s])=>s.layout())}
function mode(){const m=wantHM();if(m!==HM){HM=m;R.classList.toggle('hm',m);R.classList.toggle('lmob',!m&&!RM);
    if(m)$$('.h-pin .h-rv').forEach(e=>e.classList.add('in'));else SC.forEach(([s])=>s.reset())}
  layout();tick()}

/* scroll-linked pieces in every layout ------------------------------------------------ */
const cdev=$('.l-cdev'),hd=$('.hd'),hs=$$('.h-sec');
function header(){let s=null;for(const e of hs){const r=e.getBoundingClientRect();if(r.top<=70&&r.bottom>70){s=e;break}}
  if(!s){R.classList.remove('hpast','hlight');hd.style.removeProperty('--hdbg');hd.style.removeProperty('--ink');return}
  const light=!!s.dataset.light;R.classList.add('hpast');R.classList.toggle('hlight',light);
  hd.style.setProperty('--hdbg',s.dataset.cur||s.dataset.bg);hd.style.setProperty('--ink',light?'#16100a':'#f4f0e8')}
function tick(){const H=innerHeight;
  if(HM)SC.forEach(([s,k])=>{const r=s.sec.getBoundingClientRect();
    // pictures in a stage are positioned, not scrolled into view, so load them as the stage comes near
    if(!s.ld&&r.top<H*2.5){s.ld=1;$$('.h-pin img',s.sec).forEach(m=>m.loading='eager')}
    if(r.bottom<-40||r.top>H+40)return;s.render(cl(-r.top/(s.sec.offsetHeight-H))*k)});
  if(!RM){
    const k=ease(map(cdev.getBoundingClientRect().top,H,H*.4));T(cdev,0,(1-k)*90)}
  header()}
let raf=0;const req=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;tick()})};
addEventListener('scroll',req,{passive:true});
let rt=0;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(mode,120)});

/* reveals, the phone video, the books catching up ---------------------- */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -12% 0px'});
$$('.h-rv').forEach(e=>io.observe(e));
if(!RM){
  // phones and small windows: the books reconcile on their own once the laptop is in view
  // nothing reaches the books before the phone shows the payment accepted (the video's end, or its end still if it can't play)
  const paidCb=[],paidNow=()=>{R.classList.remove('lplay');paidCb.splice(0).forEach(f=>f())},whenPaid=f=>R.classList.contains('lplay')?paidCb.push(f):f();
  new IntersectionObserver((es,ob)=>es.forEach(e=>{if(e.isIntersecting&&!HM){ob.disconnect();whenPaid(()=>setTimeout(()=>O.sec.classList.add('wiped','landed'),700))}}),{threshold:.6}).observe(O.lap);
  R.classList.add('lplay');O.vid.addEventListener('ended',paidNow);
  const pl=O.vid.play();if(pl)pl.catch(paidNow);
}else O.sec.classList.add('wiped','landed');
mode();
document.fonts.ready.then(()=>{layout();tick()});
addEventListener('load',()=>{layout();tick()});
})();
