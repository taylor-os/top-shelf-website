// Websites page: native sticky stages driven by scroll, the same way home-a.js works (no smooth-scroll library).
// Every screenshot rests at transform:none so the 4K pictures draw 1:1; transforms only exist while something moves.
(function(){
const R=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),map=(x,a,b)=>cl((x-a)/(b-a)),ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
const dp=()=>devicePixelRatio||1,snap=v=>Math.round(v*dp())/dp();
function T(el,x,y,o,extra){el.style.transform=(Math.abs(x)>.01||Math.abs(y)>.01||extra)?`translate3d(${snap(x)}px,${snap(y)}px,0)${extra||''}`:'none';
  if(o!=null){el.style.opacity=o>=.999?'':o.toFixed(3);el.style.visibility=o>0?'visible':'hidden'}}
const clr=(els,props)=>els.forEach(e=>e&&props.forEach(p=>e.style.removeProperty(p)));
// a step's text changes on a short timer, not with the scroll, so it never rests half faded
const cap=(c,on)=>{if(c._on===on&&c.style.opacity!=='')return;c._on=on;c.style.transition=on?'opacity .26s ease .14s,transform .3s ease .14s':'opacity .14s ease,transform .14s ease,visibility 0s linear .14s';
  c.style.opacity=on?'1':'0';c.style.visibility=on?'visible':'hidden';c.style.transform=on?'none':'translateY(14px)'};
const vars=(el,o)=>Object.entries(o).forEach(([k,v])=>el.style.setProperty(k,v+'px'));
const lapGeo=lw=>{const lm=Math.round(lw*.06),sw=lw-2*lm-14,sh=sw*9/16;return{lm,sw,sh,h:sh+28}};
const lwForH=h=>Math.floor(((h-28)*16/9+14)/.88);
const SITES=window.WSITES||[];
R.classList.add('hjs');if(!RM)R.classList.add('hrv');
const wantHM=()=>!RM&&innerWidth>=1000&&innerHeight>=560&&innerWidth>innerHeight;
let HM=null;

/* 0. opener: the big laptop pulls back into the wall of samples ------------------------------- */
const O={sec:$('#top')};
Object.assign(O,{text:$('.w-otext',O.sec),hero:$('.w-ohero',O.sec),ph:$('.w-oph',O.sec),wall:$('.w-wall',O.sec),rows:$$('.w-row',O.sec),tiles:$$('.w-tile',O.sec),cap:$('.w-ocap',O.sec)});
O.fade=[$('.w-olap>.h-base',O.sec),$('.w-olap>.h-chip',O.sec)];
O.center=O.tiles.find(t=>t.dataset.site==='0');
O.layout=()=>{const W=innerWidth,H=innerHeight;O.sec.style.setProperty('--tt',(H<800?92:108)+'px');
  const tb=O.text.offsetTop+O.text.offsetHeight,lw=Math.max(460,Math.min(Math.round(W*.64),1500,lwForH(H-tb-30-46))),g=lapGeo(lw),oph=Math.round(g.h*.8);
  vars(O.hero,{'--lw':lw,'--lm':g.lm,'--oph':oph,'--opw':Math.round(oph*585/1266)});
  const hl=Math.round((W-lw)/2),ht=Math.round(tb+30);O.hero.style.left=hl+'px';O.hero.style.top=ht+'px';
  O.cl=[hl+g.lm+7+g.sw/2,ht+7+g.sh/2];O.hero.style.transformOrigin=`${g.lm+7+g.sw/2}px ${7+g.sh/2}px`;
  // the wall: three rows of 4, Everline in the middle row; the outer tiles run off the edges, the zoom lands on Everline
  const tw=Math.round(Math.min(Math.max(W*.235,250),720,(H-260)/1.86)),th=tw*9/16,gap=Math.round(tw*.085)+10,cy=Math.round((84+H-64)/2);
  O.wall.style.setProperty('--tw',tw+'px');
  O.rows.forEach((r,ri)=>{const ts=$$('.w-tile',r),n=ts.length,y=Math.round(cy-th/2+(ri-1)*(th+gap));
    ts.forEach((t,k)=>{t.style.left=Math.round(W/2+(k-(n-1)/2)*(tw+gap)-tw/2)+'px';t.style.top=y+'px'})});
  O.ct=[parseFloat(O.center.style.left)+tw/2,cy];O.wall.style.transformOrigin=`${O.ct[0]}px ${cy}px`;
  O.S=g.sw/tw;O.W=W};
O.render=p=>{const e=ease(map(p,0,1)),S=O.S+(1-O.S)*e,dx=O.cl[0]-O.ct[0],dy=O.cl[1]-O.ct[1];
  // wall and laptop share one scale, so the laptop's screen sits exactly on Everline's tile the whole way
  const wo=map(e,.1,.3);O.wall.style.opacity=wo.toFixed(3);O.wall.style.visibility=wo>0?'visible':'hidden';
  O.wall.style.transform=e>=1?'none':`translate3d(${(dx*(1-e)).toFixed(2)}px,${(dy*(1-e)).toFixed(2)}px,0) scale(${S.toFixed(4)})`;
  const ho=1-map(e,.9,1);O.hero.style.transform=e<=0?'none':`translate3d(${(-dx*e).toFixed(2)}px,${(-dy*e).toFixed(2)}px,0) scale(${(S/O.S).toFixed(4)})`;
  O.hero.style.opacity=ho>=1?'':ho.toFixed(3);O.hero.style.visibility=ho>0?'visible':'hidden';
  O.center.style.opacity=e<.88?'0':e>=1?'':map(e,.88,1).toFixed(3);
  O.fade.forEach(f=>f.style.opacity=(1-map(e,0,.1)).toFixed(3));
  T(O.ph,170*map(e,0,.45),0,1-map(e,0,.1));T(O.text,0,-46*e,1-map(e,0,.1));
  const c=map(p,.95,1.15);O.cap.style.opacity=c.toFixed(3);
  // once the wall is up, its rows slide past each other
  const d=map(p,1,1.2);O.rows.forEach((r,i)=>T(r,(i%2?1:-1)*d*O.W*.05,0))};
O.reset=()=>{clr([O.hero,O.ph,O.text,O.wall,O.center,O.cap,...O.rows,...O.fade],['transform','opacity','visibility','left','top','transform-origin']);O.tiles.forEach(t=>clr([t],['left','top']))};

/* 1. includes: four focus sites wipe through one laptop and one phone -------------------------- */
const N={sec:$('#includes')};
Object.assign(N,{box:$('.w-icards',N.sec),cards:$$('.w-icard',N.sec),stage:$('.w-istage',N.sec),scr:$('.w-ilap .h-scr',N.sec),limgs:$$('.w-ilap .h-scr img',N.sec),
  pimgs:$$('.w-iph2 img',N.sec),chip:$('.w-ichip',N.sec),bgs:$$('.w-ibgs i',N.sec),names:$$('.w-inames span',N.sec),pips:$$('.w-ipips span',N.sec),spot:$('.w-spot-inc',N.sec)});
N.cols=N.cards.map(c=>c.dataset.bg);N.chips=N.cards.map(c=>$('.h-chip',c).textContent);
N.layout=()=>{const W=innerWidth,H=innerHeight,pad=W>=1600?48:32,colW=Math.round(Math.min(420,W*.29)),aL=pad+colW+56,aW=W-pad-aL,aT=96,aH=H-96-84;
  const lw=Math.min(Math.floor(aW*.8),1500,lwForH(aH-70)),g=lapGeo(lw),dph=Math.round(g.h*.66);
  vars(N.sec,{'--colw':colW,'--lw':lw,'--lm':g.lm,'--dph':dph,'--dpw':Math.round(dph*390/844)});
  const sw=Math.round(lw*1.06),sh=g.h+40;N.cx=aL+aW/2;N.cy=aT+aH/2;
  N.stage.style.left=Math.round(N.cx-sw/2)+'px';N.stage.style.top=Math.round(N.cy-sh/2)+'px';
  N.box.style.setProperty('--ich',Math.max(...N.cards.map(c=>c.offsetHeight))+'px');
  N.spot.style.transform=`translate3d(${Math.round(N.cx-600)}px,${Math.round(N.cy-500)}px,0)`;N.W=W;N.nsz=N.names.map(n=>[n.offsetWidth,n.offsetHeight]);
  // the pips sit just under the laptop, and the booking section slides up over the empty band left below them (the last site's background is the booking's own, so there's no seam)
  const pin=N.stage.parentElement,pt=pin.getBoundingClientRect().top,pp=N.pips[0].parentElement;pp.style.top=Math.round(Math.min(H-50,Math.max(N.stage.offsetTop+N.stage.offsetHeight,N.box.getBoundingClientRect().bottom-pt)+22))+'px';pp.style.bottom='auto';
  const ib=Math.max(...[N.stage,pp,N.box].map(e=>e.getBoundingClientRect().bottom-pt))+18;N.sec.nextElementSibling.style.marginTop=-Math.max(0,Math.round(H-ib))+'px'};
const wipe=(img,v)=>{img.style.visibility=v>0?'visible':'hidden';img.style.clipPath=v>0&&v<1?`inset(${((1-v)*100).toFixed(2)}% 0 0 0)`:''};
N.render=p=>{const t=[0,1,2].map(i=>ease(map(p,i+.55,i+1))),tp=[0,1,2].map(i=>ease(map(p,i+.64,i+1.06)));
  N.bgs.forEach((b,i)=>{if(i)b.style.opacity=t[i-1].toFixed(3)});
  N.limgs.forEach((m,i)=>{if(i)wipe(m,t[i-1])});N.pimgs.forEach((m,i)=>{if(i)wipe(m,tp[i-1])});
  const mv=t.find(v=>v>0&&v<1);N.scr.style.setProperty('--wy',(mv==null?100:(1-mv)*100).toFixed(2)+'%');N.scr.style.setProperty('--wo',mv==null?0:1);
  N.cards.forEach((c,i)=>cap(c,i===t.filter(v=>v>.5).length));
  N.names.forEach((n,i)=>{const d=p-i,x=(.5-map(d,-.5,1.2))*.6*N.W;n.style.transform=`translate3d(${(N.cx-N.nsz[i][0]/2+x).toFixed(1)}px,${(N.cy-N.nsz[i][1]/2-30).toFixed(1)}px,0)`;
    n.style.opacity=(.07*Math.min(map(d,-.2,.05),1-map(d,.55,.78))).toFixed(3)});
  const a=t.filter(v=>v>.5).length;N.pips.forEach((s,i)=>s.classList.toggle('on',i===a));N.sec.dataset.cur=N.cols[a];
  if(N.chip.textContent!==N.chips[a])N.chip.textContent=N.chips[a]};
N.reset=()=>{clr([N.pips[0].parentElement,N.sec.nextElementSibling],['top','bottom','margin-top']);clr([N.stage,N.scr,...N.cards,...N.limgs,...N.pimgs,...N.names,...N.bgs.slice(1)],['transform','opacity','visibility','left','top','clip-path','--wy','--wo']);N.chip.textContent=N.chips[0];delete N.sec.dataset.cur};

/* 2. with the CRM: the chat booking travels to the schedule ------------------------------------ */
const B={sec:$('#with-crm')};
Object.assign(B,{stage:$('.w-bstage',B.sec),phone:$('.w-bphone',B.sec),evs:$$('[data-at],[data-out]',B.sec),slot:$('.w-slot',B.sec),
  list:$('.w-mlist',B.sec),msgs:$('.w-msgs',B.sec),glow:$('.w-bglow',B.sec),core:$('.w-bcore',B.sec),spark:$('.w-bspark',B.sec),rows:$$('.w-free,.w-new',B.sec),spot:$('.w-spot-book',B.sec)});
const off=(el,anc)=>{let x=0,y=0;while(el&&el!==anc){x+=el.offsetLeft;y+=el.offsetTop;el=el.offsetParent}return[x,y]};
B.layout=()=>{const W=innerWidth,H=innerHeight,pad=W>=1600?48:32,colW=Math.round(Math.min(400,W*.28)),aL=pad+colW+56,aW=W-pad-aL,aT=96,aH=H-96-80;
  // the laptop sits to the right; the phone stands in front of its left edge, a little lower
  const bph=Math.round(Math.min(aH-76,700)),phw=Math.round(bph*585/1266),lw=Math.min(Math.floor(aW-phw*.6),1200,lwForH(aH-90)),g=lapGeo(lw);
  const lt=Math.round((aH-(30+g.h+30))/2),ll=aW-lw,pt=Math.round((aH-(30+bph+30))/2+14),pl=Math.max(0,Math.round(ll-phw*.5));
  vars(B.sec,{'--colw':colW,'--bph':bph,'--lw':lw,'--lm':g.lm,'--sl':aL,'--st':aT,'--sw':aW,'--sh':aH,'--ll':ll,'--lt':lt,'--pl':pl,'--pt':pt});
  B.spot.style.transform=`translate3d(${Math.round(aL+aW/2-550)}px,${Math.round(aT+aH/2-500)}px,0)`;B.path()};
B.path=()=>{const r=B.rows.find(e=>e.offsetParent);B.len=0;if(!r)return;const[px,py]=off(B.phone,B.stage),[rx,ry]=off(r,B.stage);
  const x1=px+B.phone.offsetWidth+6,y1=py+B.phone.offsetHeight*.66,x2=rx-8,y2=ry+r.offsetHeight/2,k=(x2-x1)*.5;
  const d=`M${x1} ${y1} C${x1+k} ${y1} ${x2-k} ${y2} ${x2} ${y2}`;B.glow.setAttribute('d',d);B.core.setAttribute('d',d);
  B.len=B.core.getTotalLength();[B.glow,B.core].forEach(e=>e.style.strokeDasharray=B.len)};
B.p=-1;
B.render=p=>{if(p===B.p)return;B.p=p;
  B.evs.forEach(el=>{const a=el.dataset.at,o=el.dataset.out;el.classList.toggle('on',(a==null||p>=+a)&&(o==null||p<+o))});
  B.slot.classList.toggle('pick',p>=.43);
  // keep the newest message in view, the way a chat scrolls
  const over=B.list.offsetHeight-B.msgs.clientHeight;B.list.style.transform=over>0?`translateY(${-Math.round(over)}px)`:'';
  if(HM&&!B.len)B.path();
  if(B.len){const v=ease(map(p,.7,.85)),o=(B.len*(1-v)).toFixed(1);B.glow.style.strokeDashoffset=o;B.core.style.strokeDashoffset=o;
    if(v>0&&v<1){const q=B.core.getPointAtLength(B.len*v);B.spark.setAttribute('cx',q.x.toFixed(1));B.spark.setAttribute('cy',q.y.toFixed(1));B.spark.style.opacity=1}else B.spark.style.opacity=0}};
// outside the pinned stage (phones, reduced motion) the same booking plays once on its own clock
B.play=()=>{if(B.played)return;B.played=1;if(RM){B.render(1);return}const t0=performance.now(),dur=10500;
  const f=now=>{if(HM)return;const p=Math.min(1,(now-t0)/dur);B.render(p);if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)};
B.reset=()=>{};

/* 3. samples viewer: tap a site, it wipes onto the laptop and the phone ------------------------- */
const V={sec:$('#samples')};
Object.assign(V,{btns:$$('.w-th',V.sec),lscr:$('.w-vlap .h-scr',V.sec),pscr:$('.w-vph .h-pscr',V.sec),ind:$('.w-vind',V.sec),name:$('.w-vname',V.sec),go:$('.w-vgo',V.sec),cur:0,busy:0});
const W4='assets/img/websites/4k/',vs=(s,k,ws,full)=>[...ws.map(w=>`${W4}w/${s}-home-${k}-${w}.webp ${w}w`),`${W4}${s}-home-${k}.webp ${full}w`].join(', ');
const src=(s,m)=>m?{src:`${W4}w/${s}-home-m-900.webp`,srcset:vs(s,'m',[320,900],1774)}:{src:`${W4}w/${s}-home-d-1600.webp`,srcset:vs(s,'d',[640,1600],3840)};
function load(scr,o){const a=$('.w-va',scr),b=$('.w-vb',scr);b.sizes=a.sizes;b.srcset=o.srcset;b.src=o.src;return b.decode().catch(()=>{}).then(()=>[a,b])}
function swap([a,b]){a.alt=b.dataset.alt||'';a.sizes=b.sizes;a.srcset=b.srcset;a.src=b.src;return a.decode().catch(()=>{}).then(()=>{b.classList.remove('go');b.style.clipPath='';b.removeAttribute('srcset');b.removeAttribute('src')})}
V.show=i=>{V.want=i;if(i===V.cur||V.busy)return;V.busy=1;V.cur=i;const s=SITES[i];
  V.btns.forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.site===i)));
  Promise.all([load(V.lscr,src(s[0])),load(V.pscr,src(s[0],1))]).then(([L,P])=>{L[1].dataset.alt='Sample website: '+s[1];
    V.ind.textContent=s[2];V.name.textContent=s[1];V.go.href=s[3]?'industries.html#'+s[3]:'industries.html';V.go.textContent=s[3]?'See this industry →':'See every industry →';
    const done=()=>Promise.all([swap(L),swap(P)]).then(()=>{V.lscr.style.setProperty('--wo',0);V.busy=0;V.show(V.want)});
    if(RM){L[1].classList.add('go');P[1].classList.add('go');L[1].style.clipPath=P[1].style.clipPath='none';done();return}
    const t0=performance.now(),dur=900;[L[1],P[1]].forEach(b=>{b.style.clipPath='inset(100% 0 0 0)';b.classList.add('go');b.style.transition='none'});
    const f=now=>{const v=ease(map(now-t0,0,dur)),w=ease(map(now-t0,120,dur+120));
      L[1].style.clipPath=`inset(${((1-v)*100).toFixed(2)}% 0 0 0)`;P[1].style.clipPath=`inset(${((1-w)*100).toFixed(2)}% 0 0 0)`;
      V.lscr.style.setProperty('--wy',((1-v)*100).toFixed(2)+'%');V.lscr.style.setProperty('--wo',v<1?1:0);
      if(w<1)requestAnimationFrame(f);else{[L[1],P[1]].forEach(b=>b.style.transition='');done()}};requestAnimationFrame(f)})};
V.btns.forEach(b=>b.addEventListener('click',()=>V.show(+b.dataset.site)));
O.tiles.forEach(t=>t.addEventListener('click',()=>V.show(+t.dataset.site)));

/* layout and the scroll loop -------------------------------------------------------------------- */
const SC=[[O,1.2],[N,3.6],[B,1.06]];
function layout(){if(HM)SC.forEach(([s])=>s.layout())}
function mode(){const m=wantHM();if(m!==HM){HM=m;R.classList.toggle('hm',m);
    if(m)$$('.w-main .h-pin .h-rv').forEach(e=>e.classList.add('in'));else{SC.forEach(([s])=>s.reset());B.p=-1;B.played=0;B.render(0)}}
  layout();tick()}
const deal=$('.w-deal'),dphs=$$('.w-dph'),cdev=$('.w-closedev'),hd=$('.hd'),hs=$$('.w-main .h-sec');
function header(){let s=null,r;for(const e of hs){r=e.getBoundingClientRect();if(r.top<=70&&r.bottom>70){s=e;break}}
  R.classList.add('hpast');if(!s){R.classList.remove('hlight');hd.style.removeProperty('--hdbg');hd.style.removeProperty('--ink');return}
  const light=!!s.dataset.light;R.classList.toggle('hlight',light);hd.style.setProperty('--hdbg',s.dataset.cur||s.dataset.bg);hd.style.setProperty('--ink',light?'#16100a':'#f4f0e8')}
function tick(){const H=innerHeight;
  // hidden pictures in a stage never trigger lazy loading on their own, so each stage loads its pictures as it comes near
  if(HM)SC.forEach(([s,k])=>{const r=s.sec.getBoundingClientRect();if(!s.ld&&r.top<H*2.5){s.ld=1;$$('img[loading]',s.sec).forEach(m=>m.loading='eager')}if(r.bottom<-40||r.top>H+40)return;s.render(cl(-r.top/(s.sec.offsetHeight-H))*k)});
  else if(!B.played){const r=B.phone.getBoundingClientRect();if(r.top<H*.3&&r.bottom>H*.4)B.play()}
  if(!RM){
    // three phones deal out from a stack as the cream section comes up; solid the whole way so the stack never reads as ghosted, and phone width shows one still phone
    const q=innerWidth<761?1:ease(map(deal.getBoundingClientRect().top,H*.95,H*.3)),mid=deal.offsetWidth/2;
    dphs.forEach(d=>T(d,(mid-(d.offsetLeft+d.offsetWidth/2))*(1-q)*.9,(1-q)*60,1));
    const c=ease(map(cdev.getBoundingClientRect().top,H,H*.4));T(cdev,0,(1-c)*90)}
  header()}
let raf=0;const req=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;tick()})};
addEventListener('scroll',req,{passive:true});
let rt=0;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(()=>{mode();if(HM){B.p=-1}},120)});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -12% 0px'});
$$('.w-main .h-rv').forEach(e=>io.observe(e));
if(RM)B.render(1);
mode();
document.fonts.ready.then(()=>{layout();tick()});
addEventListener('load',()=>{layout();B.p=-1;tick()});
})();
