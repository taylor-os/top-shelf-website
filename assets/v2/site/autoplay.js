// Autoplay for the scroll-driven stages. When a visitor stops on a stage it hasn't seen, the page scrolls itself through that one
// stage, resting on each step, then stops at the stage's end. Any wheel, touch, key, click or outside scroll hands control back at once,
// and that stage stays the visitor's until they press Play. Reduced motion: nothing here runs.
//
// Markup: <section data-autoplay="0-.55 1-1.55 3"> stops along the stage, in the page's own units, divided by data-ap-k (default 1).
//   "a"   rest at a          "a-b"  rest by drifting slowly from a to b          "~ms"  time to move into this stop          ":ms" rest/drift time
// data-ap-when="hm"   only while <html> has that class ("!hm" = only without it)
// data-ap-row         the element itself scrolls sideways (a phone-width card row); each card is a stop
// data-ap-pick        on a row: press each card's button as autoplay reaches it (a picker that changes a preview)
// data-ap-btn="end:.sel"   the button sits above the right end of that line;  "after:.sel"  just right of it;
//   data-rp-fig / data-rp-from: see "phones: the page moves a card row" below
//   "before:.sel"  just left of it;  "below:.sel"  under its right end;  "top"  top right, under the header;  none = bottom right, above the chat bubble (phones: top right)
// data-ap-delay="ms"  wait this long after load before playing a stage that is already on screen (an opener that is still running)
(function(){
if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
// HOLD: a page's opening screen stays put this long after load, so its headline can be read; card rows rest longer on each card
const R=document.documentElement,MOVE=1000,DWELL=2600,ROW_DWELL=4500,IDLE=700,VCAP=8000,HOLD=5500;
const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const items=[...document.querySelectorAll('[data-autoplay],[data-ap-row]')].map(el=>({el,row:el.hasAttribute('data-ap-row'),st:'fresh'}));
if(!items.length)return;

/* geometry: a position is a fraction of the stage's scroll span (window stages) or a scrollLeft (rows) ---------------------------- */
const on=it=>{const w=it.el.dataset.apWhen;return !w||(w[0]==='!'?!R.classList.contains(w.slice(1)):R.classList.contains(w))};
const side=it=>it.row&&!it.pin;   // a row that moves by itself; a held row (it.pin) moves with the page, so it counts as a stage
const span=it=>it.pin?it.pin.over:it.row?1:Math.max(1,it.el.offsetHeight-innerHeight);
const top=it=>it.pin?it.pin.sec.getBoundingClientRect().top+scrollY+it.pin.off:it.el.getBoundingClientRect().top+scrollY;
const pos=it=>side(it)?it.el.scrollLeft:(scrollY-top(it))/span(it);
const toPx=(it,f)=>side(it)?f:top(it)+f*span(it);
function stops(it){
  if(it.row){const e=it.el,max=e.scrollWidth-e.clientWidth,l=e.getBoundingClientRect().left,pl=parseFloat(getComputedStyle(e).scrollPaddingLeft)||0,seen=new Set();
    const C=[...(e.children.length>1?e:e.firstElementChild).children];
    if(it.pin&&e.hasAttribute('data-ap-pick'))return C.map((c,i)=>({a:i/(C.length-1),b:i/(C.length-1),move:MOVE,dwell:ROW_DWELL}));
    return C.map(c=>Math.round(Math.min(max,Math.max(0,c.getBoundingClientRect().left-l+e.scrollLeft-pl))))
      .map((x,i)=>[x,i]).filter(([x])=>e.hasAttribute('data-ap-pick')||!seen.has(x)&&seen.add(x)).map(([x,i])=>{const a=it.pin?x/max:x;return{a,b:a,move:MOVE,dwell:ROW_DWELL,i}})}   // a picker keeps every card, even two that end at the same spot
  const k=+it.el.dataset.apK||1;
  return it.el.dataset.autoplay.trim().split(/\s+/).map(t=>{const m=/^([\d.]+)(?:-([\d.]+))?(?:~(\d+))?(?::(\d+))?$/.exec(t);if(!m)return null;
    const a=+m[1]/k,b=m[2]!=null?+m[2]/k:a;return{a:Math.min(1,a),b:Math.min(1,b),move:m[3]?+m[3]:MOVE,dwell:m[4]?+m[4]:DWELL}}).filter(Boolean)}

/* the plan: a list of moves (eased), drifts (linear) and rests, starting from wherever the page is now ----------------------------- */
function plan(it,manual,hold){const S=stops(it);if(!S.length)return null;const eps=side(it)?2:2/span(it);let p=pos(it),i=S.findIndex(s=>s.b>p+eps);
  if(i<0){if(!manual)return null;i=0}   // at the end: Play starts the stage over
  const pk=side(it)&&it.el.hasAttribute('data-ap-pick'),out=hold>0?[{k:'rest',at:p,dur:hold}]:[];let first=!(hold>0);
  for(;i<S.length;i++){const s=S[i],last=i===S.length-1;
    const far=p<s.a-eps||p>s.b+eps;if(far||pk&&out.length){out.push({k:'move',from:p,to:s.a,dur:far?s.move:1,i:s.i});p=s.a;first=false}
    if(s.b>s.a+eps){out.push({k:'drift',from:Math.max(p,s.a),to:s.b,dur:s.dwell*(s.b-Math.max(p,s.a))/(s.b-s.a)});p=s.b}
    else if(!last)out.push({k:'rest',at:p,dur:first?s.dwell/2:s.dwell});
    first=false}
  return out.length?out:null}

/* running ------------------------------------------------------------------------------------------------------------------- */
let run=null,raf=0,lastSet=null,idle=0,loaded=false;
const playing=it=>[...it.el.querySelectorAll('video')].some(v=>!v.loop&&!v.paused&&!v.ended&&v.readyState>2);
function set(it,px){if(side(it)){it.el.scrollLeft=px;lastSet=it.el.scrollLeft}else{scrollTo({top:px,behavior:'instant'});lastSet=scrollY}}
function frame(now){raf=0;if(!run)return;const r=run,it=r.it;
  if(/\b[mq]open\b/.test(R.className)||!on(it))return stop('user');
  // a background tab or a stalled frame never skips steps: the clock moves at most 50ms a frame
  r.t+=Math.min(50,now-(r.last||now));r.last=now;
  let g=r.segs[r.i];
  while(g&&r.t>=g.dur&&!(g.k==='rest'&&playing(it)&&r.t<g.dur+VCAP)){r.t-=g.dur;if(g.k!=='rest'){set(it,toPx(it,g.to));pick(it,g)}g=r.segs[++r.i];r.t=Math.min(r.t,50)}
  if(!g)return stop('done');
  const q=Math.min(1,r.t/g.dur);
  set(it,toPx(it,g.k==='rest'?g.at:g.k==='move'?g.from+(g.to-g.from)*ease(q):g.from+(g.to-g.from)*q));
  raf=requestAnimationFrame(frame)}
function pick(it,g){const c=side(it)&&g.i!=null&&it.el.hasAttribute('data-ap-pick')&&[...(it.el.children.length>1?it.el:it.el.firstElementChild).children][g.i],b=c&&(c.matches('button')?c:c.querySelector('button'));if(b)b.click()}
function start(it,manual,hold){const segs=plan(it,manual,hold);if(!segs){if(!manual)it.st='done';return}
  stop();run={it,segs,i:0,t:0};it.st='run';if(side(it))it.el.classList.add('ap-run');raf=requestAnimationFrame(frame);ui()}
function stop(why,touch){if(!run)return;const it=run.it;run=null;cancelAnimationFrame(raf);raf=0;lastSet=null;
  if(side(it)){if(touch)settle(it);else it.el.classList.remove('ap-run')}it.st=why==='done'?'done':'user';ui()}

// a page can play a stage again from its start (or from a fraction of it), e.g. when a picker changes the story
window.tsReplay=(el,f=0)=>{const it=items.find(i=>i.el===el);if(!it||!on(it))return;stop('user');scrollTo({top:Math.ceil(toPx(it,f)),behavior:'instant'});start(it,true)};

/* hand-off: the visitor's first input wins, before the next frame is drawn -------------------------------------------------------- */
const mine=e=>btn.contains(e.target);
const user=e=>{if(run&&!mine(e))stop('user',e.type.startsWith('touch')||e.pointerType==='touch')};
// a finger on a moving card row: snapping stays off until the finger lifts and the row stops, then it glides to the nearest card (no jump)
let down=0;['touchstart','touchend','touchcancel'].forEach(t=>addEventListener(t,e=>{down=e.touches.length},{capture:true,passive:true}));
function settle(it){const el=it.el;let x=el.scrollLeft,still=0;const iv=setInterval(()=>{if(run&&run.it===it)return clearInterval(iv);
  if(down||Math.abs(el.scrollLeft-x)>.5){x=el.scrollLeft;still=0;return}if(++still<3)return;clearInterval(iv);
  const row=el.children.length>1?el:el.firstElementChild,L=el.getBoundingClientRect().left+parseFloat(getComputedStyle(el).scrollPaddingLeft||0),max=el.scrollWidth-el.clientWidth;
  const d=[...row.children].map(c=>c.getBoundingClientRect().left-L).reduce((a,b)=>Math.abs(b)<Math.abs(a)?b:a);
  el.scrollTo({left:Math.min(max,el.scrollLeft+d),behavior:'smooth'});setTimeout(()=>{if(!(run&&run.it===it))el.classList.remove('ap-run')},450)},50)}
['wheel','touchstart','touchmove','pointerdown'].forEach(t=>addEventListener(t,user,{capture:true,passive:true}));
addEventListener('keydown',e=>{if(!run||/^(Shift|Control|Alt|Meta|Tab)$/.test(e.key))return;if(mine(e)&&(e.key===' '||e.key==='Enter'))return;stop('user')},true);
// a deep link or an anchor jump is the visitor choosing where to be: every stage it lands in or passes through stays theirs until Play
function claim(hash,from){let t=null;try{t=hash.length>1&&document.getElementById(decodeURIComponent(hash.slice(1)))}catch(e){}if(!t)return;stop('user');
  const a=t.getBoundingClientRect().top+scrollY,lo=Math.min(from,a),hi=Math.max(from,a)+innerHeight;
  items.forEach(it=>{const r=it.el.getBoundingClientRect(),y=r.top+scrollY;if(it.el.contains(t)||(r.height&&y<hi&&y+r.height>lo))it.st='user'})}
addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href*="#"]');if(a&&a.origin===location.origin&&a.pathname===location.pathname)claim(a.hash,scrollY)},true);
addEventListener('hashchange',()=>claim(location.hash,scrollY));
// a click into an embedded app (an iframe) never reaches this page, but this window loses focus: stop then too
addEventListener('blur',()=>stop('user'));
// anything else that moves the page (scrollbar drag, find in page, focus jumps) shows up as a position we didn't set
const moved=(it,v)=>run&&run.it===it&&lastSet!=null&&Math.abs(v-lastSet)>3;
addEventListener('scroll',()=>{if(run&&!side(run.it)){if(moved(run.it,scrollY))stop('user')}else{clearTimeout(idle);idle=setTimeout(wake,IDLE)}ui()},{passive:true});
items.filter(i=>i.row).forEach(it=>it.el.addEventListener('scroll',()=>{if(side(it)&&moved(it,it.el.scrollLeft))stop('user')},{passive:true}));

/* phones: the page moves a card row ------------------------------------------------------------------------------------------- */
// Scrolling down holds the row still on the screen and moves its cards sideways, one pixel for one, until the last card; then the page
// goes on. The section gets the row's sideways length as extra height (.rp::after) and its content sticks (.rp-pin), so it is ordinary
// scrolling: nothing is blocked, and a sideways swipe still works (the page then moves to the matching spot, unseen).
//   data-rp-fig="310"   the row's picture height in pixels, or the picture itself (".sel"); on a short screen --rpf shrinks it until a whole card fits
//   data-rp-btn=".sel"  the Play button sits at the right of this line instead of under the header
//   data-rp-from=".sel" hold from this element down to the row (a preview above its picker)
// A screen too short for a whole card keeps the plain swipe row.
const HD=document.querySelector('.hd'),ruler=document.createElement('div');ruler.style.cssText='position:fixed;top:0;left:0;width:0;height:100svh;visibility:hidden;pointer-events:none';document.body.appendChild(ruler);
const small=()=>ruler.offsetHeight||innerHeight;   // the window with a phone's address bar showing, so nothing shifts when it hides
function fit(it){const el=it.el,sec=el.closest('section'),pin=[...sec.children].find(c=>c.contains(el));
  it.pin=null;sec.classList.remove('rp','rp-tight','rp-tiny','rp-cut');['--rpo','--rpt','--rpf'].forEach(v=>sec.style.removeProperty(v));el.classList.remove('rp-row');pin.classList.remove('rp-pin');
  sec.querySelectorAll('.rp-off').forEach(e=>e.classList.remove('rp-off'));
  if(!on(it)||el.scrollWidth-el.clientWidth<40)return;
  const from=el.dataset.rpFrom&&sec.querySelector(el.dataset.rpFrom)||el,fg=el.dataset.rpFig,F=+fg||fg&&sec.querySelector(fg).offsetHeight||0,hd=HD.offsetHeight-14,room=small()-hd-12;
  const tall=()=>el.getBoundingClientRect().bottom-from.getBoundingClientRect().top;
  sec.classList.add('rp','rp-fit');el.classList.add('rp-row');let h=tall();   // .rp-fit: measured without the reveal's 28px slide
  if(h>room){sec.classList.add('rp-tight');h=tall();
    if(h>room&&F){if(F-(h-room)<130){sec.classList.add('rp-tiny');h=tall()}const f=Math.floor(F-(h-room));if(f>=120){sec.style.setProperty('--rpf',f+'px');h=tall()}}}
  if(h>room+4){sec.classList.remove('rp','rp-tight','rp-tiny','rp-fit');sec.style.removeProperty('--rpf');el.classList.remove('rp-row');return}
  const P=pin.getBoundingClientRect(),whole=P.height<=room,a=whole?0:from.getBoundingClientRect().top-P.top,t=Math.round(hd+(room-(whole?P.height:h))/2-a);
  // when the heading doesn't fit too, it fades as the row takes its place, so no half line of it shows under the header
  if(!whole)for(let e=from;e!==pin;e=e.parentElement)for(let q=e.previousElementSibling;q;q=q.previousElementSibling)q.classList.add('rp-off');
  const over=el.scrollWidth-el.clientWidth;sec.style.setProperty('--rpo',over+'px');sec.style.setProperty('--rpt',t+'px');pin.classList.add('rp-pin');sec.classList.remove('rp-fit');
  it.x=el.scrollLeft;it.pin={sec,over,whole,off:parseFloat(getComputedStyle(sec).paddingTop)-t}}
let shape='';
function refit(){const k=[innerWidth,small(),R.classList.contains('hm')].join();if(k===shape)return;shape=k;const y=scrollY;rows.forEach(fit);if(scrollY!==y)scrollTo({top:y,behavior:'instant'});ride()}
const rows=items.filter(i=>i.row);
function ride(){for(const it of rows){if(!it.pin)continue;const{sec,over,whole}=it.pin,p=pos(it),el=it.el;
  // cards still off to the side never load their pictures or fade in on their own in time
  if(!it.near&&p*over>-innerHeight*2.5){it.near=1;el.querySelectorAll('img[loading]').forEach(m=>m.loading='eager');el.querySelectorAll('.h-rv').forEach(e=>e.classList.add('in'))}
  if(!whole)sec.classList.toggle('rp-cut',p*over>-70&&p*over<over+70);
  if(it.swiped)continue;
  if(it.glide!=null){if(Math.abs(scrollY-it.glide)>2)continue;it.glide=null;setTimeout(near,60,it)}
  const q=Math.min(1,Math.max(0,p)),x=q*over;if(Math.abs(el.scrollLeft-x)>.4)el.scrollLeft=x;it.x=el.scrollLeft;
  if(el.hasAttribute('data-ap-pick')){const n=el.children.length-1,i=Math.round(q*n);
    if(it.at==null)it.at=i;else if(i!==it.at){it.at=i;clearTimeout(it.pk);it.pk=setTimeout(()=>{if(it.tap!=null){if(it.tap===i)it.tap=null;return}el.children[i].querySelector('button').click()},90)}}}}
// a sideways swipe, or a card reached with the Tab key: once the row rests, the page goes to the spot that matches it, then on to the nearest card
function match(it,now){clearTimeout(it.tm);if(down&&!now){it.tm=setTimeout(match,120,it);return}it.swiped=0;if(!it.pin)return;const y=top(it)+it.el.scrollLeft,p=pos(it);it.x=it.el.scrollLeft;
  if(p>=0&&p<=1||now){scrollTo({top:y,behavior:'instant'});if(!now)near(it)}else{it.glide=Math.round(y);scrollTo({top:it.glide,behavior:'smooth'});setTimeout(()=>{if(it.glide!=null){it.glide=null;ride()}},1200)}}
function near(it){const p=pos(it),s=stops(it).reduce((a,b)=>Math.abs(b.a-p)<Math.abs(a.a-p)?b:a);if(Math.abs(s.a-p)*span(it)>2)scrollTo({top:toPx(it,s.a),behavior:'smooth'})}
rows.forEach(it=>{it.el.addEventListener('scroll',()=>{if(!it.pin||Math.abs(it.el.scrollLeft-it.x)<=1.5&&!it.swiped)return;it.swiped=1;stop('user');clearTimeout(it.tm);it.tm=setTimeout(match,120,it)},{passive:true});
  // a tapped picker card becomes the page's spot too, without running through the cards between
  if(it.el.hasAttribute('data-ap-pick'))it.el.addEventListener('click',e=>{const c=e.isTrusted&&it.pin&&e.target.closest('li'),p=pos(it);if(!c||p<0||p>1)return;const i=[...it.el.children].indexOf(c);if(i===it.at)return;it.tap=i;scrollTo({top:toPx(it,i/(it.el.children.length-1)),behavior:'smooth'})})});
addEventListener('touchstart',()=>rows.forEach(it=>{it.tap=null;if(it.swiped)match(it,true)}),{capture:true,passive:true});
let rq=0;const soon=()=>{if(!rq)rq=requestAnimationFrame(()=>{rq=0;ride()})};
if(rows.length){addEventListener('scroll',soon,{passive:true});addEventListener('resize',()=>requestAnimationFrame(refit));document.fonts&&document.fonts.ready.then(()=>{shape='';refit()})}

/* which stage is on screen, and starting one when the visitor rests on it ----------------------------------------------------------- */
function current(){if(run)return run.it;const H=innerHeight;
  for(const it of items){if(!on(it))continue;const r=it.el.getBoundingClientRect();
    if(it.pin){const p=pos(it);if(p>-.03&&p<1.03)return it;continue}
    if(it.row?(r.top>=-r.height*.3&&r.bottom<=H+r.height*.3):(r.top<=H*.15&&r.bottom>=H*.9))return it}
  return null}
function wake(hold){if(!loaded||run||/\b[mq]open\b/.test(R.className))return;const H=innerHeight;
  for(const it of items){if(it.st!=='fresh'||!on(it))continue;const r=it.el.getBoundingClientRect();
    const here=it.pin?pos(it)>-.03&&pos(it)<1:it.row?(r.top>=0&&r.bottom<=H):(r.top<=H*.15&&r.bottom>=H*.85);if(here){start(it,false,hold?HOLD-(performance.now()-loadAt-(+it.el.dataset.apDelay||0)):0);return}}}

/* the button ----------------------------------------------------------------------------------------------------------------------- */
const btn=document.createElement('button');btn.type='button';btn.className='ap-btn';
btn.innerHTML='<svg viewBox="0 0 16 16" aria-hidden="true"><path class="ap-play" d="M4.5 2.6v10.8L13.2 8z"/><path class="ap-pause" d="M4 2.5h2.8v11H4zM9.2 2.5H12v11H9.2z"/></svg>';
document.body.appendChild(btn);
btn.addEventListener('click',()=>{const it=current();if(!it)return;if(run)stop('user');else start(it,true)});
function ui(){const it=current(),vis=!!it&&!/\b[mq]open\b/.test(R.className)&&place(it);btn.classList.toggle('on',vis);
  const p=!!run;if(btn.dataset.p!==String(p)){btn.dataset.p=p;btn.setAttribute('aria-label',p?'Pause':'Play');btn.title=p?'Pause':'Play';btn.setAttribute('aria-pressed',p)}}
function place(it){const W=R.clientWidth,H=innerHeight,pad=W>=1600?48:W<=760?20:32,s=44,spec=it.pin?'top':it.el.dataset.apBtn||'',m=/^(end|after|before|below):(.+)$/.exec(spec);
  const c=Math.min(32,Math.max(16,W*.03)),
  chat=H-c-66-12-s;   // just above the chat bubble (66px, in the corner; chat.css)
  let x=W-c-33-s/2,y=chat;if(W<=760){x=W-10-s;y=document.querySelector('.hd').getBoundingClientRect().bottom+4}   // phones: in the margin under the header, off the words
  const under=()=>{const r=it.el.getBoundingClientRect();x=Math.min(W-pad-s,r.right-pad-s);y=r.bottom+6;return y+s<=H-8};   // under a card row; never on top of it
  // the anchor is the matching element on screen (below the header) nearest the middle (stacked bays each have one); none: the stage's own spot instead
  let a=null,ar=null;if(m){let l=[...it.el.querySelectorAll(m[2])];if(!l.length)l=[...document.querySelectorAll(m[2])];const hb=document.querySelector('.hd').getBoundingClientRect().bottom;
    for(const e of l){const q=e.getBoundingClientRect();if(q.width&&q.top>hb+24&&q.top<H&&(!ar||Math.abs(q.top+q.height/2-H/2)<Math.abs(ar.top+ar.height/2-H/2))){a=e;ar=q}}}
  const by=it.pin&&it.el.dataset.rpBtn&&it.pin.sec.querySelector(it.el.dataset.rpBtn);
  if(by){x=W-10-s;y=by.getBoundingClientRect().top-26}
  else if(side(it)&&!a){if(!under())return false}
  // phones: the device fills the middle, so the button sits in the narrow margin beside it
  else if(spec==='top'){y=document.querySelector('.hd').getBoundingClientRect().bottom+4;if(W<=760)x=W-10-s}
  else if(a){{const r=ar,k=a.children,stack=k.length>1&&k[k.length-1].getBoundingClientRect().top>=k[0].getBoundingClientRect().bottom-1,
      // a stacked list (tabs, a checklist): sit just past its longest line of text, not out at the column's far edge
      l=k.length>1&&m[1]==='after'?stack?{right:Math.max(...[...k].map(c=>{const g=document.createRange();g.selectNodeContents(c);return g.getBoundingClientRect().right}))}:a.lastElementChild.getBoundingClientRect():r;
    if(m[1]==='after'||m[1]==='before'){x=m[1]==='after'?l.right+16:r.left-16-s;y=r.top+r.height/2-s/2}else{x=m[1]==='end'&&W<=760?W-6-s:r.right-s;y=m[1]==='below'?r.bottom+12:r.top-12-s}}}   // phones: past the device's edge, in the margin
  // never on top of the strip that rides along the bottom of the industries bays
  const strip=document.querySelector('.i-idx');if(strip&&getComputedStyle(strip).visibility!=='hidden'){const r=strip.getBoundingClientRect();if(r.top<H&&r.bottom>0&&y+s>r.top-12)y=r.top-12-s}
  if(x+s>W-c-66-8)y=Math.min(y,chat);   // never under the chat bubble
  x=Math.min(Math.max(x,6),W-6-s);btn.style.transform=`translate3d(${Math.round(x)}px,${Math.round(y)}px,0)`;return true}
addEventListener('resize',()=>{ui()});
// turning a tablet or phone changes the page's layout: remember the section at the top and how far through it the visitor was, and go back there
let spot=null,turn=0,wide=innerWidth;const secs=[...document.querySelectorAll('main>*,.vt,.h-sec')].filter((e,i,a)=>a.indexOf(e)===i&&!e.querySelector('.h-sec,.vt'));
const reach=r=>Math.max(1,r.height>innerHeight*1.5?r.height-innerHeight:r.height);
function mark(){if(turn||Math.abs(innerWidth-wide)>=wide*.15)return;   // the new width is here before its resize event: keep the old place
  for(const e of secs){const r=e.getBoundingClientRect();if(r.height&&r.top<=80&&r.bottom>80){spot={e,f:Math.max(0,-r.top)/reach(r)};return}}}
addEventListener('scroll',mark,{passive:true});
addEventListener('resize',()=>{if(Math.abs(innerWidth-wide)<wide*.15)return;wide=innerWidth;clearTimeout(turn);const s=spot;
  turn=setTimeout(()=>{if(s){const r=s.e.getBoundingClientRect();if(r.height)scrollTo({top:Math.round(scrollY+r.top+Math.min(1.2,s.f)*reach(r)),behavior:'instant'})}turn=0},320)},true);
new MutationObserver(()=>{if(/\b[mq]open\b/.test(R.className))stop('user');if(rows.length)refit();ui()}).observe(R,{attributes:true,attributeFilter:['class']});

// a stage already on screen at load plays once the page (and any opener) has settled
let loadAt=0;addEventListener('load',()=>{loadAt=performance.now();shape='';refit();claim(location.hash,0);const it=current(),d=it&&+it.el.dataset.apDelay||0;setTimeout(()=>{loaded=true;ui();wake(true)},Math.max(IDLE,d))});
if(rows.length)refit();
ui();
})();
