// Industries: the showroom floor. Native scroll, sticky stages, no smooth-scroll library (same rules as home-a).
// Every device rests at transform:none so the 4K screens draw 1:1; transforms only exist while something moves.
(function(){
const R=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),map=(x,a,b)=>cl((x-a)/(b-a)),ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
const dp=()=>devicePixelRatio||1,snap=v=>Math.round(v*dp())/dp();
function T(el,x,y,o,extra){el.style.transform=(Math.abs(x)>.01||Math.abs(y)>.01||extra)?`translate3d(${snap(x)}px,${snap(y)}px,0)${extra||''}`:'none';
  if(o!=null){el.style.opacity=o>=.999?'':o.toFixed(3);el.style.visibility=o>0?'visible':'hidden'}}
const clr=(els,props)=>els.forEach(e=>props.forEach(p=>e.style.removeProperty(p)));
const vars=(el,o)=>Object.entries(o).forEach(([k,v])=>el.style.setProperty(k,v+'px'));
R.classList.add('ijs');if(RM)R.classList.add('irm');else R.classList.add('hrv');
const wantIM=()=>!RM&&innerWidth>=1000&&innerHeight>=640&&innerWidth>innerHeight;
// the deck: each bay slides in over DIN px of scroll, waits G, wipes over DW, waits; D is one bay's share of the run
let IM=null,D=0,G=0,DW=0,DIN=0,act=-1;
const lapGeo=lw=>{const lm=Math.round(lw*.06),sw=lw-2*lm-14,sh=sw*9/16;return{lm,sw,sh,h:sh+28}};
const lwForH=h=>Math.floor(((h-28)*16/9+14)/.88);

/* 1. opener: one laptop settles into a wall of twelve -------------------------- */
const O={sec:$('#i-open')};
Object.assign(O,{stage:$('.i-ostage',O.sec),head:$('.i-ohead',O.sec),hero:$('.i-hero',O.sec),wall:$('.i-wall',O.sec),tiles:$$('.i-wall li',O.sec)});
O.layout=()=>{const W=innerWidth,H=innerHeight,pad=W>=1600?48:32,oht=Math.round(Math.max(100,H*.13));
  O.sec.style.setProperty('--oht',oht+'px');
  let wt=oht+O.head.offsetHeight+Math.round(H*.05),aH=H-wt-96,aW=W-2*pad;
  // six across, two down: the wall fills what is left under the headline
  const gx=Math.round(Math.min(40,W*.022)),gy=Math.round(Math.min(40,H*.04)),lab=52;
  const tw=Math.max(130,Math.min(Math.floor((aW-5*gx)/6),lwForH(Math.floor((aH-gy)/2)-lab))),wh=2*(lapGeo(tw).h+lab)+gy;
  const wt0=wt;wt+=Math.max(0,Math.round((aH-wh)/2.4));
  const hw=Math.min(Math.floor(aW*.72),1500,lwForH(aH-24));
  vars(O.sec,{'--wt':wt,'--tw':tw,'--tlm':lapGeo(tw).lm,'--wgx':gx,'--wgy':gy,'--hw':hw,'--hlm':lapGeo(hw).lm});
  O.hero.style.transform='none';O.hero.style.left=Math.round((W-hw)/2)+'px';O.hero.style.top=Math.round(wt0+(aH-lapGeo(hw).h)/2-8)+'px';
  const a=O.hero.getBoundingClientRect(),b=$('.h-lap',O.tiles[0]).getBoundingClientRect();
  O.dx=b.left-a.left;O.dy=b.top-a.top;O.s=b.width/a.width};
O.render=q=>{const m=ease(map(q,.06,.46)),done=m>=1;
  // the hero laptop flies into the first slot of the wall, shrinking only while it moves
  if(done)O.hero.style.visibility='hidden';else{O.hero.style.visibility='visible';O.hero.style.transform=m<=0?'none':`translate3d(${(O.dx*m).toFixed(2)}px,${(O.dy*m).toFixed(2)}px,0) scale(${(1+(O.s-1)*m).toFixed(4)})`}
  O.tiles[0].style.visibility=done?'visible':'hidden';
  O.tiles.forEach((t,i)=>{if(!i)return;const v=ease(map(q,.26+i*.032,.5+i*.032));T(t,0,(1-v)*90,v)});
  const c=map(q,.55,.8);O.stage.lastElementChild.style.opacity=c.toFixed(3)};
O.reset=()=>{clr([O.hero,...O.tiles,O.stage.lastElementChild],['transform','opacity','visibility','left','top'])};

/* 2. bays: the website on the screen wipes over to the same business's CRM ------ */
const Bw=$('#i-bays'),deck=$('.i-deck',Bw),run=$('.i-run',Bw),bays=$$('.i-bay').map((sec,i)=>{const b={i,sec,flip:sec.classList.contains('flip'),pl:sec.classList.contains('pl'),stage:$('.i-stage',sec),ghost:$('.i-ghost',sec),duo:$('.i-duo',sec),btns:$$('.i-tog button',sec),
  crm:$$('.i-crm',sec),line:$$('.i-line',sec),fig:$('.i-lap',sec),ov:null,cur:-1};
  b.btns.forEach((bt,k)=>bt.addEventListener('click',()=>go(b,k)));
  {const a=$('.i-go',sec);if(a.hash==='#'+sec.id)a.addEventListener('click',e=>{e.preventDefault();go(b,1)})}b.vis=$('.i-vis',sec);b.cap=$('.i-cap',sec);return b});
const links=$$('.i-idx a'),idxin=$('.i-idxin');
function layoutBays(){const W=innerWidth,H=innerHeight,pad=W>=1600?48:32,colW=Math.round(Math.min(600,Math.max(360,W*.26)));
  const vl=pad+colW+36,vw=W-vl-pad,aH=H-92-92;
  // laptop + the phone hanging off its corner + the caption all fit the stage
  let lh=Math.floor((aH-56)/1.12),lw=lwForH(lh);
  const fit=w=>{const g=lapGeo(w),phh=Math.round(g.h*.84),phw=Math.round(phh*585/1266);return{g,phh,phw,ovx:Math.round(phw*.24),ovy:Math.round(phh*.12)}};
  let f=fit(lw);while(lw+f.ovx>vw*.98&&lw>300){lw-=8;f=fit(lw)}lw=Math.min(lw,1700);f=fit(lw);
  vars(Bw,{'--colw':colW,'--vl':vl,'--vw':vw,'--lw':lw,'--blm':f.g.lm,'--phh':f.phh,'--phw':f.phw,'--ovx':f.ovx,'--ovy':f.ovy});
  // phone-led bays: a tall phone in front, a smaller laptop behind it
  let pphh=Math.min(aH-56,980),pphw,plw;
  for(;;){pphw=Math.round(pphh*585/1266);plw=Math.min(lwForH(Math.round(pphh*.66)),Math.floor(vw*.98-pphw*.72));if(plw>=lapGeo(plw).h*1.6||pphh<360)break;pphh-=10}
  vars(Bw,{'--pphh':pphh,'--pphw':pphw,'--plw':plw,'--plm':lapGeo(plw).lm,'--plh':lapGeo(plw).h,'--pdw':plw+Math.round(pphw*.72)});
  // one pinned screen for all twelve: the run is set here, so the page length no longer grows a full screen per bay
  DIN=Math.round(H*.36);G=Math.round(H*.04);DW=Math.round(H*.24);D=DIN+G+DW+Math.round(H*.06);
  run.style.height=((bays.length-1)*D+G+DW+Math.round(H*.1))+'px';
  bays.forEach(b=>{b.gw=b.ghost.offsetWidth});
  // autoplay (assets/v2/site/autoplay.js) rests on each bay's website, then on its CRM once the wipe is done
  const ws=Math.max(1,Bw.offsetHeight-H);
  Bw.dataset.autoplay=bays.map((b,i)=>`${cl(i*D/ws).toFixed(4)}~1100 ${cl((i*D+G+DW)/ws).toFixed(4)}~1500`).join(' ')}
function resetBays(){run.style.removeProperty('height');bays.forEach(b=>{clr([b.sec,b.duo,b.ghost],['transform','opacity','visibility']);b.sec.classList.remove('gone');b.gone=false;b.cap.style.visibility=''})}
const bayY=(b,k)=>Bw.getBoundingClientRect().top+scrollY+b.i*D+(k?G+DW:0);
const warm=b=>{if(!b.warm){b.warm=1;$$('img',b.sec).forEach(m=>m.loading='eager')}};
function wipe(b,t){if(!b.crm.length)return;t.forEach((v,k)=>{const c=b.crm[k],l=b.line[k];c.style.clipPath=v>=1?'none':`inset(${((1-v)*100).toFixed(2)}% 0 0 0)`;
    l.style.top=((1-v)*100).toFixed(2)+'%';l.style.opacity=v>0&&v<1?1:0});
  const s=t[0]>=.5?1:0;if(s!==b.cur){b.cur=s;b.sec.classList.toggle('crm',!!s);b.btns.forEach((bt,k)=>bt.setAttribute('aria-pressed',k===s))}}
// The toggle: on the pinned stage it scrolls to the point where that screen is up; elsewhere it flips the screens in place.
function go(b,k){if(IM){scrollTo({top:Math.round(bayY(b,k)),behavior:'smooth'});return}
  reveal(b);const from=b.ov?b.ov.v:(b.last||0);b.ov={v:from,to:k};if(RM){b.ov.v=k;tick();return}
  const t0=performance.now(),step=n=>{if(!b.ov||b.ov.to!==k)return;const p=map(n-t0,0,650);b.ov.v=from+(k-from)*ease(p);tick();if(p<1)requestAnimationFrame(step)};requestAnimationFrame(step)}
function auto(b){const from=b.av,k=b.aw,t0=performance.now(),step=n=>{if(b.aw!==k)return;const p=map(n-t0,0,650);b.av=from+(k-from)*ease(p);tick();if(p<1)requestAnimationFrame(step)};requestAnimationFrame(step)}
// on phones the screens sit above the toggle and the link: bring them into view so the switch can be seen
function reveal(b){const r=b.vis.getBoundingClientRect(),top=hd.getBoundingClientRect().bottom+12,bot=innerHeight-idx.offsetHeight-8;
  if(r.top<top||r.bottom>bot)scrollTo({top:Math.round(scrollY+r.top-top),behavior:RM?'auto':'smooth'})}
const idx=$('.i-idx');
// the strip overlaps the last bay's bottom padding instead of adding length; its height depends on how the note wraps
const idxFit=()=>{idx.style.marginTop=-idx.offsetHeight+'px'};
function renderBays(){const H=innerHeight,W=innerWidth;let a=-1;
  // the index strip comes in with the bays (never over the opener's last line) and fades as they end, so it never rides up under the header
  const br=Bw.getBoundingClientRect(),ih=idx.offsetHeight,hb=hd.getBoundingClientRect().bottom,io=Math.min(map(br.bottom-ih,hb,hb+24),map(H-br.top,ih*.5,ih*1.5));idx.style.opacity=io>=1?'':io.toFixed(3);idx.style.visibility=io>0?'':'hidden';
  if(IM){const y=-Bw.getBoundingClientRect().top;
    bays.forEach((b,i)=>{const u=y-i*D,s=map(u,i?-DIN:-H,0),e=ease(s);if(s>=.5)a=i;
      // later bays wait just under the screen (their shadow too) and slide up over the one before
      if(i){const ty=(1-e)*(H+48);b.sec.style.transform=ty>.5?`translate3d(0,${snap(ty)}px,0)`:'none'}
      // a bay with the next one all the way over it drops its caption, so Play/Pause only ever lines up with the caption on screen
      const gone=i<bays.length-1&&u>=D;if(gone!==b.gone){b.gone=gone;b.sec.classList.toggle('gone',gone)}
      if(u>-DIN-2*D&&u<3*D)warm(b);
      if(s<=0||gone)return;
      const nx=bays[i+1],cv=nx&&nx.sec.getBoundingClientRect().top<b.cap.getBoundingClientRect().bottom+2;b.cap.style.visibility=cv?'hidden':'';
      // the devices slide in from their own side and stay put while the screens wipe; the name drifts behind
      T(b.duo,(b.flip?-1:1)*(1-e)*120,0,cl(.35+e*.65));
      b.ghost.style.transform=`translate3d(${((W-b.gw)/2+(.42-.84*map(u,-DIN,D))*W).toFixed(1)}px,0,0)`;
      const t=[ease(map(u,G,G+DW*.72)),ease(map(u,G+DW*.28,G+DW))];b.last=t[0];wipe(b,b.pl?[t[1],t[0]]:t)})}
  else bays.forEach((b,i)=>{const r=b.sec.getBoundingClientRect();if(r.top<=H*.5&&r.bottom>H*.5)a=i;
    if(r.bottom<-40||r.top>H+40){b.ov=null;return}
    let t;if(RM)t=[0,0];else{const fr=b.fig.getBoundingClientRect(),w=fr.top+fr.height/2<H*.5?1:0;   // the switch runs on a clock, so a stopped scroll never leaves a half-wiped screen
      if(b.aw==null)b.aw=b.av=w;else if(w!==b.aw){b.aw=w;auto(b)}t=[b.av,b.av]}
    b.last=t[0];if(b.ov)t=[b.ov.v,b.ov.v];wipe(b,b.pl?[t[1],t[0]]:t)});
  if(a!==act){act=a;links.forEach((l,i)=>l.toggleAttribute('aria-current',i===a));
    const l=links[a];if(l&&idxin.scrollWidth>idxin.clientWidth)idxin.scrollTo({left:l.offsetLeft-(idxin.clientWidth-l.offsetWidth)/2,behavior:RM?'auto':'smooth'})}}
// on the deck a bay that isn't up has no place on the page of its own: links to it scroll to where it is up, and so does focus landing in it
document.addEventListener('click',e=>{const l=IM&&e.target.closest&&e.target.closest('a[href^="#"]:not(.i-go)'),b=l&&bays.find(b=>'#'+b.sec.id===l.hash);
  if(!b)return;e.preventDefault();history.replaceState(null,'',l.hash);go(b,0)});
deck.addEventListener('focusin',e=>{const b=IM&&bays.find(b=>b.sec.contains(e.target));if(b&&b.i!==act)scrollTo({top:Math.round(bayY(b,b.cur>0?1:0)),behavior:'instant'})});

/* 3. closing: the laptop rises in, then its screen keeps changing businesses ---- */
const C={dev:$('.i-cdev'),cyc:$('.i-cyc'),cap:$('.i-cyccap')};C.imgs=$$('img',C.cyc);
function renderClose(){if(RM)return;const H=innerHeight,c=ease(map(C.dev.getBoundingClientRect().top,H,H*.4));T(C.dev,0,(1-c)*90)}
if(!RM){let n=0,tm=0;new IntersectionObserver(es=>es.forEach(e=>{clearInterval(tm);if(!e.isIntersecting)return;C.imgs.forEach(m=>m.loading='eager');
  C.cyc.classList.add('cy');if(!n)C.imgs[0].classList.add('on');
  tm=setInterval(()=>{const a=C.imgs[n%C.imgs.length],b=C.imgs[++n%C.imgs.length];if(!b.complete)return n--;b.classList.add('on');a.classList.remove('on');C.cap.textContent='Sample CRM · '+b.dataset.biz},2600)})).observe(C.cyc)}

/* header colour follows the section under it --------------------------------- */
const hd=$('.hd'),hs=[O.sec,...bays.map(b=>b.sec),$('#your-business')];
function header(){let s=null;for(const e of hs){const r=e.getBoundingClientRect();if(r.top<=70&&r.bottom>70)s=e}
  if(!s){R.classList.remove('hpast','hlight');hd.style.removeProperty('--hdbg');hd.style.removeProperty('--ink');return}
  const light=!!s.dataset.light;R.classList.add('hpast');R.classList.toggle('hlight',light);hd.style.setProperty('--hdbg',s.dataset.bg);hd.style.setProperty('--ink',light?'#16100a':'#f4f0e8')}

function tick(){const H=innerHeight;
  if(IM){const r=O.sec.getBoundingClientRect();if(r.bottom>-40)O.render(cl(-r.top/(O.sec.offsetHeight-H)))}
  renderBays();renderClose();header()}
function layout(){if(IM){O.layout();layoutBays()}}
function mode(){const m=wantIM();if(m!==IM){IM=m;R.classList.toggle('im',m);if(!m){O.reset();resetBays();bays.forEach(b=>b.ov=null)}else $$('.i-open .h-rv').forEach(e=>e.classList.add('in'))}
  idxFit();
  layout();tick()}
let raf=0;const req=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;tick()})};
addEventListener('scroll',req,{passive:true});
let rt=0;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(mode,120)});
// pictures in a bay sit outside the viewport box until they move in, so load them ahead (the deck warms its own, see renderBays)
const pre=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){$$('img',e.target).forEach(m=>m.loading='eager');pre.unobserve(e.target)}}),{rootMargin:'150% 0px'});
bays.forEach(b=>pre.observe(b.sec));
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -12% 0px'});
$$('.i-main .h-rv').forEach(e=>io.observe(e));
// a link like industries.html#auto-repair: the browser jumps before the stages get their height, so land it again once they have it
let moved=0;['wheel','touchstart','keydown','pointerdown'].forEach(t=>addEventListener(t,()=>moved=1,{once:true,passive:true}));
const land=()=>{const t=!moved&&location.hash&&document.getElementById(location.hash.slice(1)),b=t&&IM&&bays.find(b=>b.sec===t);if(t)scrollTo({top:Math.round(b?bayY(b,0):t.getBoundingClientRect().top+scrollY-(parseFloat(getComputedStyle(t).scrollMarginTop)||0)),behavior:'instant'})};
mode();land();
document.fonts.ready.then(()=>{layout();land();tick()});
addEventListener('load',()=>{layout();land();tick()});
})();
