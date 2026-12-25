// Pricing, in the showroom style. Native sticky stages driven by scroll, like home-a.js.
// Devices rest at transform:none so the 4K screens draw 1:1; transforms only exist while something moves.
// Money is never animated: a dollar figure is set whole, and only the whole figure fades or rises.
(function(){
const R=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),map=(x,a,b)=>cl((x-a)/(b-a)),ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
const dp=()=>devicePixelRatio||1,snap=v=>Math.round(v*dp())/dp();
function T(el,x,y,o){el.style.transform=(Math.abs(x)>.01||Math.abs(y)>.01)?`translate3d(${snap(x)}px,${snap(y)}px,0)`:'none';
  if(o!=null){el.style.opacity=o>=.999?'1':o.toFixed(3);el.style.visibility=o>0?'visible':'hidden'}}
const clr=(els,props)=>els.forEach(e=>props.forEach(p=>e.style.removeProperty(p)));
// one device swaps for the next on a short timer too, so a stage never rests on a dim or empty picture
const swap=(d,on,now)=>{if(d._on===on&&d.style.opacity!=='')return;d._on=on;d.style.transition=now?'none':on?'opacity .3s ease .16s':'opacity .18s ease,visibility 0s linear .18s';d.style.opacity=on?'1':'0';d.style.visibility=on?'visible':'hidden'};
const vars=(el,o)=>Object.entries(o).forEach(([k,v])=>el.style.setProperty(k,v+'px'));
if(!RM)R.classList.add('hrv');
const wantPM=()=>!RM&&innerWidth>=1000&&innerHeight>=560&&innerWidth>innerHeight;
let PM=null;
const lapGeo=lw=>{const lm=Math.round(lw*.06),sw=lw-2*lm-14,sh=sw*9/16;return{lm,sw,sh,h:sh+28}};
const lwForH=h=>Math.floor(((h-28)*16/9+14)/.88);
const play=v=>{if(!v||RM)return;if(!v.src&&v.dataset.src)v.src=v.dataset.src;v.muted=true;const p=v.play();if(p)p.catch(()=>{})};

/* 1. opener: rises into the light, glides aside, the seats fill and the price holds ---------------- */
const O={sec:$('#top')};
Object.assign(O,{head:$('.p-ohead',O.sec),dev:$('.p-odev',O.sec),price:$('.p-oprice',O.sec),spot:$('.p-spot',O.sec),
  seats:$$('.p-seats li',O.sec),still:$('.p-still',O.sec),n:-1});
O.setN=n=>{if(O.n===n)return;O.n=n;O.seats.slice(0,10).forEach((s,i)=>s.classList.toggle('on',i<n))};
O.layout=()=>{const W=innerWidth,H=innerHeight,pad=W>=1600?48:32,colW=Math.round(Math.min(500,W*.3)),gap=64,aT=92,aH=H-92-64;
  vars(O.sec,{'--colw':colW});
  const lw=Math.min(W-2*pad-colW-gap,1200,lwForH(aH-40)),g=lapGeo(lw);vars(O.sec,{'--lw':lw,'--lm':g.lm});
  // price and laptop are one group, centred, so wide screens don't strand the price at the edge
  const x0=Math.max(pad,Math.round((W-colW-gap-lw)/2)),left=x0+colW+gap,top=Math.round(aT+(aH-g.h)/2);O.price.style.left=x0+'px';
  O.dev.style.left=left+'px';O.dev.style.top=top+'px';
  O.price.style.top=Math.round(aT+(aH-O.price.offsetHeight)/2)+'px';
  const hb=O.head.offsetTop+O.head.offsetHeight;
  O.dx=Math.round((W-lw)/2)-left;O.dy=Math.max(Math.round(H*.5),hb+40)-top;O.c=[left+lw/2,top+g.h/2]};
O.render=p=>{const rise=ease(map(p,0,.26)),glide=ease(map(p,.24,.44));
  T(O.dev,O.dx*(1-glide),O.dy*(1-rise));
  const ho=map(p,.02,.2);T(O.head,0,-O.dy*rise,1-ho);
  const pin=ease(map(p,.3,.46));T(O.price,0,(1-pin)*28,pin);
  O.setN(5+[.6,.64,.68,.72,.76].filter(t=>p>=t).length);
  const done=p>=.82;O.seats.slice(10).forEach(s=>s.classList.toggle('show',done));O.still.classList.toggle('show',p>=.85);
  O.spot.style.transform=`translate3d(${(O.c[0]+O.dx*(1-glide)-600).toFixed(1)}px,${(O.c[1]+O.dy*(1-rise)-520).toFixed(1)}px,0)`};
O.reset=()=>{clr([O.dev,O.head,O.price,O.spot],['transform','opacity','visibility','left','top']);O.setN(10);O.seats.slice(10).forEach(s=>s.classList.add('show'));O.still.classList.add('show')};
// without the pinned stage (phones, tablets): the seats fill on a short clock once the price block is on screen; the $99 never changes
O.io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting||PM||RM)return;O.io.disconnect();O.setN(5);O.price.classList.add('seq');let n=5;
  const iv=setInterval(()=>{if(PM){clearInterval(iv);O.price.classList.remove('seq');return}O.setN(++n);if(n>=10){clearInterval(iv);setTimeout(()=>O.price.classList.remove('seq'),250)}},280)}),{threshold:.55});

/* 2. the plan: one device on a moving color field; the phone wipes from one job step to the next ----- */
const L={sec:$('#plan')};
Object.assign(L,{feats:$$('.p-feat',L.sec),fields:$$('.p-fields i',L.sec),slap:$('.p-slap',L.sec),sph:$('.p-sph',L.sec),layers:$$('.p-layer',L.sec),wipes:$('.p-wipes',L.sec),
  lscr:$('.p-slap .h-scr',L.sec),chips:$$('.p-sph .h-chip span',L.sec),spot:$('.p-spot',L.sec),col:$('.p-pcol',L.sec),cols:['#121a22','#0d2a3f','#2a1c12','#0B0906'],cur:-1});
L.vids=L.feats.map(f=>$('video',f));L.homes=L.vids.map(v=>v.parentNode);
L.dom=m=>{L.vids.forEach(v=>{v.pause();v.removeAttribute('src');v.load()});L.cur=-1;
  if(m){L.lscr.append(L.vids[0]);L.layers.forEach((l,i)=>l.append(L.vids[i+1]))}else L.vids.forEach((v,i)=>L.homes[i].append(v))};
L.layout=()=>{const W=innerWidth,H=innerHeight,pad=Math.max(W>=1600?48:32,Math.round((W-1840)/2)),colW=Math.round(Math.min(440,W*.31)),aL=pad+colW+72,aW=W-pad-aL,aT=92,aH=H-92-60;
  const lw=Math.min(Math.floor(aW*.9),1150,lwForH(aH-50)),g=lapGeo(lw),phh=Math.round(Math.min(aH-46,760));
  L.col.style.left=pad+'px';vars(L.sec,{'--colw':colW,'--lw':lw,'--lm':g.lm,'--phh':phh,'--phw':Math.round(phh*585/1266)});
  const cx=aL+aW/2,cy=aT+aH/2;[L.slap,L.sph].forEach(d=>{d.style.left=Math.round(cx-d.offsetWidth/2)+'px';d.style.top=Math.round(cy-d.offsetHeight/2)+'px'});
  L.spot.style.transform=`translate3d(${Math.round(cx-600)}px,${Math.round(cy-500)}px,0)`};
L.render=p=>{const t=[0,1,2].map(i=>ease(map(p,i+.6,i+1)));
  L.fields.forEach((f,i)=>{if(i)f.style.opacity=t[i-1].toFixed(3)});
  T(L.slap,0,60*t[0]);swap(L.slap,t[0]<.5);T(L.sph,0,(1-t[0])*90);swap(L.sph,t[0]>=.5);
  [1,2].forEach(k=>{const v=t[k];L.layers[k].style.clipPath=v>=1?'none':`inset(${((1-v)*100).toFixed(2)}% 0 0 0)`});
  const w=t[1]>0&&t[1]<1?t[1]:t[2]>0&&t[2]<1?t[2]:-1;L.wipes.style.setProperty('--wy',w<0?'100%':((1-w)*100).toFixed(2)+'%');L.wipes.style.setProperty('--wo',w<0?0:1);
  const a=t.filter(v=>v>=.5).length;L.feats.forEach((f,i)=>{f.classList.toggle('on',i===a);f.classList.toggle('done',i<a)});
  L.chips.forEach((c,i)=>c.classList.toggle('on',i===Math.max(0,a-1)));L.sec.dataset.cur=L.cols[a];
  if(L.cur!==a){L.cur=a;L.vids.forEach((v,i)=>{if(i!==a)v.pause()});play(L.vids[a])}};
L.reset=()=>{clr([L.col],['left']);clr([L.slap,L.sph,...L.layers,...L.fields.slice(1)],['transform','opacity','visibility','left','top','clip-path']);L.feats.forEach(f=>f.classList.remove('on','done'));delete L.sec.dataset.cur};
// without the stage, each video plays only while it is on screen
const vio=new IntersectionObserver(es=>es.forEach(e=>{if(PM)return;e.isIntersecting?play(e.target):e.target.pause()}),{threshold:.35});
L.vids.forEach(v=>vio.observe(v));

const SC=[[O,1],[L,3.75]];
function layout(){if(PM)SC.forEach(([s])=>s.layout())}
function mode(){const m=wantPM();if(m!==PM){const first=PM===null;PM=m;R.classList.toggle('pm',m);if(!first||m)L.dom(m);
    if(!m)SC.forEach(([s])=>s.reset())}
  layout();buildLayout();tick()}

/* 3. build your setup: an add-on's device lights up and a gold wire runs it into the CRM ------------ */
const PRICES={crm:{'1-10':99,'11-25':199},phone:99,ledgerpro:50,website:499};
const B={sec:$('#build'),st:{size:'1-10',phone:false,ledgerpro:false,website:false}};
Object.assign(B,{desk:$('.p-desk',B.sec),crm:$('.p-dk-crm',B.sec),sum:$('[data-sum]',B.sec),sum2:$('[data-sum2]',B.sec),brk:$('[data-break]',B.sec),web:$('[data-web]',B.sec),over:$('[data-over]',B.sec),go:$('[data-go]',B.sec),
  bgw:$$('.p-wbg path',B.sec),wires:Object.fromEntries($$('.p-wires>path',B.sec).map(p=>[p.dataset.w,p])),devs:Object.fromEntries($$('.p-dk[data-add]',B.sec).map(d=>[d.dataset.add,d]))});
// one copy of the sum; the website is one time and never part of the monthly total
const monthly=s=>PRICES.crm[s.size]+(s.phone?PRICES.phone:0)+(s.ledgerpro?PRICES.ledgerpro:0);
console.assert(monthly({size:'1-10',phone:true,ledgerpro:false})===198&&monthly({size:'11-25',phone:true,ledgerpro:true})===348&&monthly({size:'1-10',website:true})===99,'pricing sum');
function update(pop){const s=B.st,crm=PRICES.crm[s.size],t=monthly(s),txt='$'+t;
  B.sum2.textContent=txt;
  if(B.sum.textContent!==txt){B.sum.textContent=txt;if(!RM){B.sum.classList.remove('rise');void B.sum.offsetWidth;B.sum.classList.add('rise')}}
  B.brk.textContent=['CRM $'+crm].concat(s.phone?'phone $'+PRICES.phone:[],s.ledgerpro?'LedgerPro $'+PRICES.ledgerpro:[]).join(' + ');
  B.web.hidden=!s.website;B.over.hidden=!s.phone;
  const any=s.phone||s.ledgerpro||s.website;B.go.textContent=any?`Start with $${t} a month`+(s.website?` + $${PRICES.website} one time`:''):`Start with the CRM, $${crm} a month`;
  B.go.href='contact.html?want='+['crm','phone','ledgerpro','website'].filter(k=>k==='crm'||s[k]).join(',')+(s.size!=='1-10'?'&users='+s.size:'')+'#c-move';   // the form opens with these picks ticked
  $$('[data-size]',B.sec).forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.size===s.size)));
  $('[data-small]').hidden=s.size!=='1-10';
  $$('.p-adds [data-add]',B.sec).forEach(b=>b.setAttribute('aria-pressed',String(s[b.dataset.add])));
  Object.entries(B.devs).forEach(([k,d])=>{const was=d.classList.contains('on');d.classList.toggle('on',s[k]);if(pop===k&&s[k]&&!was&&!RM){d.classList.remove('pop');void d.offsetWidth;d.classList.add('pop')}});
  Object.entries(B.wires).forEach(([k,p])=>{p.classList.toggle('on',s[k]);p.style.strokeDashoffset=s[k]?'0':String(p._len||0)})}
function buildLayout(){const dr=B.desk.getBoundingClientRect();if(!dr.width)return;
  const cf=$('.h-lap',B.crm).getBoundingClientRect(),cb=[cf.left-dr.left,cf.bottom-dr.top,cf.width],ends={website:.2,phone:.5,ledgerpro:.8};
  Object.entries(B.devs).forEach(([k,d],i)=>{const r=$('figure',d).getBoundingClientRect(),x1=r.left-dr.left+r.width/2,y1=r.top-dr.top-6,x2=cb[0]+cb[2]*ends[k],y2=cb[1]+4,m=(y1-y2)*.55;
    const p=B.wires[k],d0=`M${x1.toFixed(1)} ${y1.toFixed(1)} C${x1.toFixed(1)} ${(y1-m).toFixed(1)} ${x2.toFixed(1)} ${(y2+m).toFixed(1)} ${x2.toFixed(1)} ${y2.toFixed(1)}`;p.setAttribute('d',d0);B.bgw[i].setAttribute('d',d0);
    const len=p.getTotalLength();p._len=len;p.style.transition='none';p.style.strokeDasharray=len;p.style.strokeDashoffset=B.st[k]?0:len;void p.getBoundingClientRect();p.style.transition=''})}
$$('[data-add]',B.sec).forEach(b=>b.addEventListener('click',()=>{const k=b.dataset.add;B.st[k]=!B.st[k];update(k)}));
$$('[data-size]',B.sec).forEach(b=>b.addEventListener('click',()=>{B.st.size=b.dataset.size;update()}));

/* scroll-linked pieces that run in every layout ------------------------------------------------- */
const bars=$$('.p-rbar'),rows=$('.p-rows'),fills=bars.map(b=>b.firstElementChild);
const ptot=$('.p-total'),lastAdd=$('.p-adds li:last-child');const hd=$('.hd'),hs=$$('.p-main>.h-sec');
function header(){let s=null,r;for(const e of hs){r=e.getBoundingClientRect();if(r.top<=70&&r.bottom>70){s=e;break}}
  if(!s){R.classList.remove('hpast','hlight');hd.style.removeProperty('--hdbg');hd.style.removeProperty('--ink');return}
  const light=!!s.dataset.light;R.classList.add('hpast');R.classList.toggle('hlight',light);hd.style.setProperty('--hdbg',s.dataset.cur||s.dataset.bg);hd.style.setProperty('--ink',light?'#16100a':'#f4f0e8')}
function tick(){const H=innerHeight;
  // the total pins to the bottom only until the last add-on row comes into view, so no row is ever hidden under it
  ptot.classList.toggle('free',lastAdd.getBoundingClientRect().top<H);
  if(PM)SC.forEach(([s,k])=>{const r=s.sec.getBoundingClientRect();
    // hidden devices in a stage never trigger lazy loading on their own, so each stage loads as it comes near
    if(!s.ld&&r.top<H*2.5){s.ld=1;$$('img',s.sec).forEach(m=>m.loading='eager')}
    if(r.bottom<-40||r.top>H+40){if(s===L&&L.cur>=0){L.vids.forEach(v=>v.pause());L.cur=-1}return}
    s.render(cl(-r.top/(s.sec.offsetHeight-H))*k)});
  if(!RM){
    fills.forEach((f,i)=>{const q=ease(map(bars[i].getBoundingClientRect().top,H*.97,H*.76));f.style.transform=q>=1?'none':`scaleX(${q.toFixed(4)})`;if(i===3){bars[3].classList.toggle('lit',q>=1);rows.classList.toggle('lit',q>=1)}});
  }
  header()}
let raf=0;const req=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;tick()})};
addEventListener('scroll',req,{passive:true});
let rt=0;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(mode,120)});

const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -10% 0px'});
$$('.p-main .h-rv').forEach(e=>io.observe(e));
O.io.observe(O.price);
mode();update();
document.fonts.ready.then(()=>{layout();buildLayout();tick()});
addEventListener('load',()=>{layout();buildLayout();tick()});
$$('.p-desk img').forEach(m=>m.addEventListener('load',buildLayout));
})();
