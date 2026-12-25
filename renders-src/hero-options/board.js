const $=(r,s)=>r.querySelector(s), calm=matchMedia("(prefers-reduced-motion:reduce)").matches, picks={};
const tween=(P,ms,fn)=>{if(P.now)return fn(1);const t0=performance.now(),g=P.gen;(function f(t){if(g!==P.gen)return;const k=Math.min(1,Math.max(0,(t-t0)/ms));fn(k);if(k<1)requestAnimationFrame(f)})(t0)};
const ACT={
 on:(e,v)=>e.classList.add(v||"on"), off:(e,v)=>e.classList.remove(v||"on"), txt:(e,v)=>{e.innerHTML=v},
 type:(e,[s,ms],P)=>tween(P,ms,k=>{e.textContent=s.slice(0,Math.round(k*s.length))}),
 count:(e,[a,b,ms,f],P)=>tween(P,ms,k=>{e.textContent=f(a+(b-a)*(1-(1-k)**3))}),
 arc:(e,v)=>{e.style.strokeDashoffset=1131*(1-v)},
 bump:e=>{e.classList.remove("bump");void e.offsetWidth;e.classList.add("bump")},
 tap:(e,v,P)=>tapAt(e,.5,.5,P), tapxy:(e,v,P)=>tapAt(e,v[0],v[1],P),
 run:(e,v,P)=>{if(!P.now)e.querySelectorAll("i").forEach((b,i)=>b.animate([{transform:"scaleY(.35)"},{transform:"scaleY(1.1)"},{transform:"scaleY(.5)"}],{duration:700+i%5*130,iterations:Infinity,direction:"alternate"}))},
 move:(e,v,P)=>{const a=e.getBoundingClientRect(),box=$(P.st,v),h=$(box,"h5");h?h.after(e):box.append(e);if(P.now)return;
  const b=e.getBoundingClientRect(),k=b.width/e.offsetWidth,z={zIndex:5,position:"relative"};e.animate([{transform:`translate(${(a.x-b.x)/k}px,${(a.y-b.y)/k}px)`,...z},{transform:"none",...z}],{duration:750,easing:"cubic-bezier(.6,0,.2,1)"})}};
function tapAt(e,x,y,P){if(P.now)return;const r=e.getBoundingClientRect(),s=P.st.getBoundingClientRect(),d=document.createElement("i");d.className="tap";d.style.left=(r.x-s.x+r.width*x)/P.k+"px";d.style.top=(r.y-s.y+r.height*y)/P.k+"px";P.st.append(d);setTimeout(()=>d.remove(),650)}

class Player{
 constructor(box,o){this.o=o;this.f=$(box,".frame");this.st=$(box,".st");this.bar=$(box,".ctl b");this.btn=$(box,".ctl button");this.gen=0;this.paused=calm;
  this.btn.onclick=()=>{this.paused=!this.paused;this.label();this.paused?this.halt():this.play()};
  this.fit();(this.ro=new ResizeObserver(()=>this.fit())).observe(this.f);
  this.draw();if(calm)this.final();this.label();
  (this.io=new IntersectionObserver(([x])=>{if(x.isIntersecting&&!this.live){this.live=1;if(!this.paused)this.play()}else if(!x.isIntersecting&&this.live){this.live=0;this.halt()}},{threshold:.35})).observe(this.f)}
 label(){this.btn.textContent=this.paused?"Play":"Pause"}
 fit(){const w=this.f.clientWidth,n=w<700,H=n?this.o.nh||940:620;this.f.classList.toggle("nar",n);this.k=w/(n?600:1160);this.st.style.height=H+"px";this.st.style.transform=`scale(${this.k})`;this.f.style.height=H*this.k+2+"px"}
 draw(){this.st.className="st "+(this.o.c||"");this.st.innerHTML=this.o.html()}
 step([t,a,s,v]){const e=$(this.st,s);if(!e)throw Error(`${this.o.t}: no ${s}`);ACT[a](e,v,this)}
 final(){this.now=1;[...this.o.steps].sort((a,b)=>a[0]-b[0]).forEach(s=>this.step(s));this.now=0}
 halt(){this.gen++;(this.T||[]).forEach(clearTimeout);this.T=[];this.an&&this.an.pause()}
 play(){this.halt();this.draw();const ms=this.o.dur*1000;this.an&&this.an.cancel();this.an=this.bar.animate([{width:0},{width:"100%"}],{duration:ms,fill:"forwards"});
  this.T=this.o.steps.map(s=>setTimeout(()=>this.step(s),s[0]*1000));this.T.push(setTimeout(()=>this.play(),ms+900))}
 kill(){this.halt();this.ro.disconnect();this.io.disconnect()}
}

let live=[];
const tabs=()=>[...document.querySelectorAll("#tabs button")];
function show(i,jump){live.forEach(p=>p.kill());const P=PAGES[i],m=$(document,"#main");
 tabs().forEach((b,j)=>{b.setAttribute("aria-selected",i==j);b.tabIndex=i==j?0:-1;if(i==j)b.scrollIntoView({block:"nearest",inline:"center"})});
 m.innerHTML=`<section class="hero"><div class="eye">${P.eye}</div><h2>${P.h}</h2><p>That's the headline on the ${P.k} page. Each option below would play next to it.</p></section>`+P.o.map((o,j)=>{const l="ABC"[j];return `<article class="opt"><div class="opt-h"><div><h3><span>${l}</span>${o.t}${o.best?'<b class="best">Recommended</b>':""}</h3><p>${o.d}</p><p class="vt">${o.v?`Picked by ${o.v} of the 3 AI business owners`:"No AI business owner picked this one"}</p></div><button type="button" class="pick" data-l="${l}" aria-label="Pick option ${l} for ${P.k}"></button></div><div class="frame" role="img" aria-label="Animated mockup: ${o.d.replace(/"/g,"&quot;")}"><div class="st" aria-hidden="true"></div></div><div class="ctl"><button type="button"></button><i><b></b></i><span>Sample data</span></div></article>`}).join("");
 live=[...m.querySelectorAll(".opt")].map((b,j)=>new Player(b,P.o[j]));
 const mark=()=>m.querySelectorAll(".pick").forEach(x=>{const on=picks[P.k]===x.dataset.l;x.setAttribute("aria-pressed",on);x.textContent=on?"Picked":"Pick this"});mark();
 m.querySelectorAll(".pick").forEach(b=>b.onclick=()=>{const l=b.dataset.l;picks[P.k]===l?delete picks[P.k]:picks[P.k]=l;mark();tally()});
 if(jump)scrollTo({top:$(document,".intro").offsetHeight,behavior:"instant"})}
const words=()=>PAGES.filter(p=>picks[p.k]).map(p=>`${p.k} ${picks[p.k]}`).join(", ");
function tally(){const n=Object.keys(picks).length;$(document,"#done").hidden=!n;$(document,"#sum").textContent=words();tabs().forEach((b,i)=>$(b,"small").textContent=picks[PAGES[i].k]||"")}
$(document,"#tabs").innerHTML=PAGES.map(p=>`<button type="button" role="tab">${p.k}<small></small></button>`).join("");
tabs().forEach((b,i,all)=>{b.onclick=()=>show(i,1);b.onkeydown=e=>{const d={ArrowRight:1,ArrowLeft:-1}[e.key];if(d){const n=(i+d+all.length)%all.length;show(n,1);all[n].focus()}}});
$(document,"#copy").onclick=async e=>{const b=e.target;try{await navigator.clipboard.writeText("Hero picks: "+words());b.textContent="Copied"}catch(_){b.textContent="Type them in chat"}setTimeout(()=>b.textContent="Copy my picks",2500)};
show(Math.max(0,PAGES.findIndex(p=>p.k.toLowerCase()===location.hash.slice(1))));
