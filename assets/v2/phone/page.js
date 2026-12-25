// Phone page: native sticky stages driven by scroll (no smooth-scroll library), like home-a.js.
// Text-heavy screens rest at transform:none; transforms exist only while something moves.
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
const px=(el,o)=>Object.entries(o).forEach(([k,v])=>el.style.setProperty(k,Math.round(v)+'px'));
if(!RM)R.classList.add('hrv');
R.classList.add('hpast');
const padOf=W=>W>=1600?48:W<=760?20:32;

/* 1. the call story ------------------------------------------------------------ */
const S={sec:$('#story')};
Object.assign(S,{pin:$('.p-pin',S.sec),open:$('.p-open',S.sec),scol:$('.p-scol',S.sec),devs:$('.p-devs',S.sec),team:$('.p-team',S.sec),bgs:$$('.p-bgs i',S.sec),spot:$('.p-spot',S.sec),prog:$('.p-sprog i',S.sec)});
// every element with data-at / data-out / data-seq / data-cls follows one clock t (seconds of the sample story)
S.tl=$$('[data-at],[data-out],[data-seq],[data-cls]',S.sec).map(el=>{const d=el.dataset;return{el,
  at:d.at!=null?+d.at:null,out:d.out!=null?+d.out:null,seq:d.seq?JSON.parse(d.seq):null,cls:d.cls?JSON.parse(d.cls):null,txt:null}});
S.setT=t=>S.tl.forEach(o=>{
  if(o.at!=null||o.out!=null)o.el.classList.toggle('off',!((o.at==null||t>=o.at)&&(o.out==null||t<o.out)));
  if(o.seq){let s=o.seq[0][1];for(const e of o.seq)if(t>=e[0])s=e[1];if(s!==o.txt){o.el.textContent=s;o.txt=s}}
  if(o.cls){const on={};o.cls.forEach(([a,c,b])=>{on[c]=on[c]||(t>=a&&(b==null||t<b))});for(const c in on)o.el.classList.toggle(c,on[c])}});
const KP=[0,.1,.17,.37,.45,.53,.86,.94],KT=[2.5,2.5,2.6,5.0,5.6,6.4,14.2,15.8];
const tOf=p=>{if(p>=KP[KP.length-1])return KT[KT.length-1];let i=1;while(p>KP[i])i++;return KT[i-1]+(KT[i]-KT[i-1])*map(p,KP[i-1],KP[i])};
// the pin's own height, not the window's: they differ on a phone once the address bar slides away
S.layout=()=>{const W=innerWidth,H=$('.p-pin',S.sec).offsetHeight||innerHeight,pad=padOf(W),narrow=W<900,noTeam=W<1180;
  R.classList.toggle('p-narrow',narrow);R.classList.toggle('p-nt',noTeam);const short=narrow&&H<800;R.classList.toggle('p-short',short);
  S.sec.style.height=Math.round(H*(narrow?2.6:3.0))+'px';
  const colW=narrow?W-2*pad:Math.min(480,Math.round(W*.26)),tw=Math.min(440,Math.round(W*.25));
  px(S.sec,{'--colw':colW,'--tw':tw});
  let sph,top,cx;
  if(narrow){top=96+S.scol.offsetHeight+12;sph=Math.min(H-top-42,700,Math.floor((W-2*pad)*844/390));cx=W/2}
  else{sph=Math.min(H-176,1000);top=Math.round(86+(H-86-64-sph)/2);const r=noTeam?W-pad:W-pad-tw;cx=(pad+colW+r)/2}
  const spw=short?Math.min(W-116,Math.round(sph/1.8)):Math.round(sph*390/844);px(S.devs,{'--spw':spw,'--sph':sph});
  S.devs.style.left=Math.round(cx-spw/2)+'px';S.devs.style.top=Math.round(top)+'px';
  if(!narrow)S.scol.style.top=Math.round(H/2-S.scol.offsetHeight/2)+'px';
  S.team.style.top=Math.round(H/2-S.team.offsetHeight/2)+'px';
  S.spot.style.transform=`translate3d(${Math.round(cx-550)}px,${Math.round(top+sph/2-550)}px,0)`;
  S.dy0=Math.max(0,S.open.offsetTop+S.open.offsetHeight+36-top)};
// the headline clears before the phone starts to rise, so the two never overlap
S.render=p=>{const rise=ease(map(p,.035,.1)),a=map(p,.05,.1),t=S.t=tOf(p),tb=p<.1?p*19:t;
  T(S.open,0,-90*ease(map(p,0,.06)),1-map(p,0,.045));T(S.devs,0,S.dy0*(1-rise));T(S.scol,0,(1-a)*20,a);T(S.team,0,(1-a)*20,a);
  S.setT(t);
  S.bgs[1].style.opacity=map(tb,.3,1.3).toFixed(3);S.bgs[2].style.opacity=map(t,5.6,6.5).toFixed(3);
  S.sec.dataset.cur=tb<.8?'#0B0906':t<6?'#121a22':'#0d2a3f';
  S.prog.style.transform=p>=1?'none':`scaleX(${map(p,.1,.94).toFixed(4)})`};
S.reset=()=>{S.t=15.8;S.sec.style.height='';clr([S.open,S.devs,S.scol,S.team],['transform','opacity','visibility','left','top']);clr([S.devs],['--spw','--sph']);delete S.sec.dataset.cur;S.setT(15.8)};

/* one story, four sample businesses: the buttons swap the sample words, the timeline stays the same */
const IND={"home":{"co":"Everline Home Services","b2":"My water heater is leaking. This is Renee Walsh.","b3s":"Dana, in your office","b3":"Hi Renee, this is Dana at Everline. Marcus can be there today at 2:00. Does that work?","b4":"Yes, thank you!","b5":"You're booked for today at 2:00.","cst":[[6.3,"Calling"],[7.4,"AI receptionist answered"],[14.0,"Booked for 4:00 PM"]],"out":"Two jobs booked.","r1a":[[0,"?"],[2.54,"R"]],"r1n":[[0,"New caller"],[2.54,"Renee Walsh"]],"r1s":[[0,"Missed call, just now"],[2.54,"Water heater is leaking"],[4.55,"Yes, thank you!"]],"r1e":[[0,"Missed call"],[1.87,"Auto text sent"],[2.92,"Dana replying"],[3.36,"Dana replied"],[5.0,"Booked"]],"r2a":"J","r2n":"Joel Barnes","r2e":[[6.3,"Incoming call"],[7.4,"AI is on the call"],[14.0,"Booked by AI"]],"s1n":"Rachel Stein","s1d":"Weak airflow, Kyle","s2n":"Renee Walsh","s2d":"Water heater, Marcus","s2e":"New job","s3n":"Joel Barnes","s3d":"No heat, Kyle","s3e":"Booked by AI"},"re":{"co":"Elena Marsh Real Estate","b2":"Is 412 Oak Street still available? This is Jordan Hale.","b3s":"Elena","b3":"Hi Jordan, this is Elena. Yes, it is. I can show it today at 2:00. Does that work?","b4":"Yes, see you there!","b5":"You're set for a showing at 2:00.","cst":[[6.3,"Calling"],[7.4,"AI receptionist answered"],[14.0,"Answers saved to the CRM"]],"out":"A showing set and a new lead saved.","r1a":[[0,"?"],[2.54,"J"]],"r1n":[[0,"New caller"],[2.54,"Jordan Hale"]],"r1s":[[0,"Missed call, just now"],[2.54,"Asked about 412 Oak St"],[4.55,"Yes, see you there!"]],"r1e":[[0,"Missed call"],[1.87,"Auto text sent"],[2.92,"Elena replying"],[3.36,"Elena replied"],[5.0,"Showing set"]],"r2a":"S","r2n":"Sam Patel","r2e":[[6.3,"Incoming call"],[7.4,"AI is on the call"],[14.0,"Summary in the inbox"]],"s1n":"Lisa Grant","s1d":"Showing, 18 Elm Ct","s2n":"Jordan Hale","s2d":"Showing, 412 Oak St","s2e":"New showing","s3n":"","s3d":"","s3e":""},"auto":{"co":"Apex Auto Werks","b2":"My brakes are grinding. Can you look at them today? This is Luis Ortega.","b3s":"Mia, at the service desk","b3":"Hi Luis, this is Mia at Apex. Bring it in at 2:00 and Sam will take a look. Does that work?","b4":"Perfect, see you then.","b5":"You're booked for today at 2:00.","cst":[[6.3,"Calling"],[7.4,"AI receptionist answered"],[14.0,"Booked for 4:00 PM"]],"out":"Two jobs booked.","r1a":[[0,"?"],[2.54,"L"]],"r1n":[[0,"New caller"],[2.54,"Luis Ortega"]],"r1s":[[0,"Missed call, just now"],[2.54,"Brakes are grinding"],[4.55,"Perfect, see you then."]],"r1e":[[0,"Missed call"],[1.87,"Auto text sent"],[2.92,"Mia replying"],[3.36,"Mia replied"],[5.0,"Booked"]],"r2a":"N","r2n":"Nora Blake","r2e":[[6.3,"Incoming call"],[7.4,"AI is on the call"],[14.0,"Booked by AI"]],"s1n":"Chris Long","s1d":"Oil change, Sam","s2n":"Luis Ortega","s2d":"Brake check, Sam","s2e":"New job","s3n":"Nora Blake","s3d":"Check engine light, Ray","s3e":"Booked by AI"},"salon":{"co":"Lumen Wellness","b2":"Hi! Do you have anything today for a cut? This is Maya Chen.","b3s":"Jo, at the front desk","b3":"Hi Maya, this is Jo at Lumen. Tess has an opening today at 2:00. Want it?","b4":"Yes please!","b5":"You're booked with Tess today at 2:00.","cst":[[6.3,"Calling"],[7.4,"AI receptionist answered"],[14.0,"Booked for 4:00 PM"]],"out":"Two appointments booked.","r1a":[[0,"?"],[2.54,"M"]],"r1n":[[0,"New caller"],[2.54,"Maya Chen"]],"r1s":[[0,"Missed call, just now"],[2.54,"Wants a cut today"],[4.55,"Yes please!"]],"r1e":[[0,"Missed call"],[1.87,"Auto text sent"],[2.92,"Jo replying"],[3.36,"Jo replied"],[5.0,"Booked"]],"r2a":"G","r2n":"Grace Kim","r2e":[[6.3,"Incoming call"],[7.4,"AI is on the call"],[14.0,"Booked by AI"]],"s1n":"Ava Reyes","s1d":"Color, Tess","s2n":"Maya Chen","s2d":"Cut, Tess","s2e":"New booking","s3n":"Grace Kim","s3d":"Facial, Nina","s3e":"Booked by AI"}};
S.t=15.8;S.ind=$$('.p-inds button',S.sec);
S.useInd=k=>{const d=IND[k];S.sec.classList.toggle('ind-re',k==='re');S.sec.dataset.ind=k;$$('.p-lg use',S.sec).forEach(u=>u.setAttribute('href','#mk-'+k));
  $$('[data-k]',S.sec).forEach(el=>{const v=d[el.dataset.k];if(Array.isArray(v)){const o=S.tl.find(o=>o.el===el);o.seq=v;o.txt=null}else el.textContent=v});
  S.ind.forEach(b=>b.setAttribute('aria-pressed',b.dataset.ind===k));S.setT(S.t)};
S.ind.forEach(b=>b.addEventListener('click',()=>{S.useInd(b.dataset.ind);if(window.tsReplay)tsReplay(S.sec,.1)}));

/* 2. the call log ---------------------------------------------------------------- */
const L={sec:$('#calls')};
Object.assign(L,{col:$('.p-lcol',L.sec),stage:$('.p-lstage',L.sec),ph:$('.p-lph',L.sec),hls:$$('.p-hl',L.sec),notes:$('.p-notes',L.sec),ns:$$('.p-note',L.sec),pips:$$('.p-pips li',L.sec),
  lead:$('.p-lead path',L.sec),dot:$('.p-lead circle',L.sec),spot:$('.p-spot-log',L.sec),a:-1});
L.layout=()=>{const W=innerWidth,H=innerHeight,pad=padOf(W),colW=Math.min(460,Math.round(W*.27)),aL=pad+colW+56,nw=Math.min(440,Math.round(W*.25)),gap=Math.round(Math.min(120,W*.07));
  L.sec.style.height=Math.round(H*2.4)+'px';
  const lph=Math.min(H-150,1100),lpw=Math.round(lph*2340/5154),free=W-pad-aL-(lpw+gap+nw),left=Math.round(aL+Math.max(0,free)/2),top=Math.round(84+(H-84-40-lph)/2);
  px(L.sec,{'--colw':colW,'--lph':lph,'--nw':nw});L.stage.style.left=left+'px';L.stage.style.top=top+'px';
  const nl=left+lpw+gap;L.notes.style.left=nl+'px';L.col.style.top=Math.round(H/2-L.col.offsetHeight/2)+'px';
  L.spot.style.transform=`translate3d(${Math.round(left+lpw/2-500)}px,${Math.round(top+lph/2-500)}px,0)`;
  L.pts=L.hls.map((h,i)=>{const x=parseFloat(h.style.getPropertyValue('--x')),y=parseFloat(h.style.getPropertyValue('--y')),w=parseFloat(h.style.getPropertyValue('--w')),hh=parseFloat(h.style.getPropertyValue('--h'));
    const ry=top+4+(lph-8)*(y+hh/2)/100,rx=left+4+(lpw-8)*(x+w)/100,n=L.ns[i],nh=n.offsetHeight,ny=Math.round(cl(ry-34,92,H-nh-40));
    n.style.top=ny+'px';return{x1:rx+16-left,y1:ry-top,x2:nl-16-left,y2:ny+16-top}});L.a=-1};
L.render=p=>{const k=Math.min(p*5,4.999),a=Math.floor(k),f=k-a,out=a<4?map(f,.84,1):0;
  L.hls.forEach((h,i)=>h.style.opacity=(i<a?.35:i===a?map(f,0,.12)*(1-.65*out):0).toFixed(3));
  L.ns.forEach((n,i)=>cap(n,i===a));
  if(a!==L.a){L.a=a;const q=L.pts[a];L.lead.setAttribute('d',`M${q.x1} ${q.y1} C${q.x1+60} ${q.y1} ${q.x2-60} ${q.y2} ${q.x2} ${q.y2}`);L.len=L.lead.getTotalLength();L.lead.style.strokeDasharray=L.len;
    L.dot.setAttribute('cx',q.x1);L.dot.setAttribute('cy',q.y1);L.pips.forEach((s,i)=>s.classList.toggle('on',i===a))}
  L.lead.style.strokeDashoffset=(L.len*(1-map(f,.04,.22))).toFixed(1);L.lead.parentNode.style.opacity='1'};
L.reset=()=>{L.sec.style.height='';clr([L.col,L.stage,L.notes,...L.ns,...L.hls],['transform','opacity','visibility','left','top']);clr([L.lead.parentNode],['opacity'])};

/* 5. call flow lines --------------------------------------------------------------- */
const F={fd:$('.p-fd'),nodes:$$('.p-fn'),glow:$$('.p-fglow path'),core:$$('.p-fcore path')};
F.layout=()=>{const b=F.nodes.map(n=>{let x=0,y=0,e=n;while(e&&e!==F.fd){x+=e.offsetLeft;y+=e.offsetTop;e=e.offsetParent}return{x:x+n.offsetWidth/2,t:y,b:y+n.offsetHeight}});
  const seg=(A,B)=>{const m=(A.b+B.t)/2;return`M${A.x} ${A.b} C${A.x} ${m} ${B.x} ${m} ${B.x} ${B.t}`};
  const ds=[seg(b[0],b[1]),seg(b[1],b[2]),seg(b[1],b[3]),seg(b[1],b[4])];
  F.len=ds.map((d,i)=>{F.glow[i].setAttribute('d',d);F.core[i].setAttribute('d',d);const l=F.core[i].getTotalLength();if(!RM)[F.glow[i],F.core[i]].forEach(e=>e.style.strokeDasharray=l);return l});
  F.glow[4].style.display=F.core[4].style.display='none'};
F.render=()=>{if(RM)return;const r=F.fd.getBoundingClientRect(),H=innerHeight,q=map(r.top,H*.82,H*.22),v=[ease(map(q,0,.4)),ease(map(q,.4,1))];
  F.len.forEach((l,i)=>{const o=(l*(1-v[i?1:0])).toFixed(1);F.glow[i].style.strokeDashoffset=o;F.core[i].style.strokeDashoffset=o});
  F.nodes.forEach((n,i)=>n.classList.toggle('on',i===0?q>0:i===1?v[0]>=1:v[1]>=1))};

/* mode switching ------------------------------------------------------------------- */
let PM=null,PL=null;
function mode(){const W=innerWidth,H=innerHeight,pm=!RM&&H>=480,pl=!RM&&W>=1000&&H>=560&&W>H;
  if(pm!==PM){PM=pm;R.classList.toggle('pm',pm);if(!pm){S.reset();R.classList.remove('p-narrow','p-nt','p-short')}}
  if(pl!==PL){PL=pl;R.classList.toggle('pl',pl);if(!pl)L.reset()}
  if(PM)S.layout();if(PL)L.layout();F.layout();tick()}

/* scroll-linked pieces ---------------------------------------------------------------- */
const ai=$('.p-tilt'),aidev=$('.p-aidev'),ghost=$('.p-ghost'),aiSec=$('#ai'),dock=$('.p-dockdev'),dockPh=$('.p-dockph'),cdev=$('.p-closedev'),hd=$('.hd'),hs=$$('.h-sec');
function header(){let s=null;for(const e of hs){const r=e.getBoundingClientRect();if(r.top<=70&&r.bottom>70){s=e;break}}
  const bg=s?(s.dataset.cur||s.dataset.bg):'#0B0906',light=!!(s&&s.dataset.light);
  R.classList.toggle('hlight',light);hd.style.setProperty('--hdbg',bg);hd.style.setProperty('--ink',light?'#16100a':'#f4f0e8')}
function tick(){const H=innerHeight,W=innerWidth;
  [[S,PM],[L,PL]].forEach(([s,on])=>{if(!on)return;const r=s.sec.getBoundingClientRect();
    if(!s.ld&&r.top<H*2.5){s.ld=1;$$('img',s.sec).forEach(m=>m.loading='eager')}
    if(r.bottom<-40||r.top>H+40)return;s.render(cl(-r.top/(s.sec.offsetHeight-H)))});
  if(!RM){
    const q=ease(map(aidev.getBoundingClientRect().top,H,H*.6));ai.style.transform=q>.98?'none':`perspective(1600px) translate3d(0,${(70*(1-q)).toFixed(1)}px,0) rotateX(${(26*(1-q)).toFixed(2)}deg) scale(${(.88+.12*q).toFixed(4)})`;
    const g=aiSec.getBoundingClientRect();ghost.style.transform=`translate3d(${(W*.12-map(g.top,H,-g.height)*W*.55).toFixed(1)}px,0,0)`;
    const d=ease(map(dock.getBoundingClientRect().top,H,H*.4));T(dockPh,180*(1-d),0);dock.classList.toggle('docked',d>=1);
    T(cdev,0,90*(1-ease(map(cdev.getBoundingClientRect().top,H,H*.4))));
    F.render()}
  header()}
let raf=0;const req=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;tick()})};
addEventListener('scroll',req,{passive:true});
let rt=0,lw=innerWidth,lh=innerHeight;
// phones fire resize when the toolbar hides; only re-layout when the width or a big height change happens
const ft=$('.foot'),setFh=()=>document.documentElement.style.setProperty('--fh',ft.offsetHeight+'px');setFh();addEventListener('resize',setFh);if(window.ResizeObserver)new ResizeObserver(setFh).observe(ft);
addEventListener('resize',()=>{if(innerWidth===lw&&Math.abs(innerHeight-lh)<120)return req();lw=innerWidth;lh=innerHeight;clearTimeout(rt);rt=setTimeout(mode,120)});

const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -12% 0px'});
$$('main .h-rv').forEach(e=>io.observe(e));
// the inbox video plays only while it is on screen, and never with reduced motion
const vid=$('.p-aidev video');
if(vid&&!RM)new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){vid.play().catch(()=>{})}else vid.pause()}),{threshold:.25}).observe(vid);
S.setT(15.8);
mode();
document.fonts.ready.then(mode);
addEventListener('load',mode);
})();
