/* Draws any industry and menu item from try-data-*.js, as a laptop (#d) or a phone (#m) screen.
   The page tells it what to show with postMessage {tsTry:{biz,tab}}; a click here tells the page {tsTryPick:tab}. */
(()=>{const T=window.TRY,M=/^#m/.test(location.hash),app=document.getElementById('app');
const q=new URLSearchParams(location.search);let biz=T[q.get('biz')]?q.get('biz'):'home-services',tab=q.get('tab');
const I=n=>`<svg class="i" aria-hidden="true"><use href="#${n}"/></svg>`,p=s=>String(s).split('|');
const TONE={g:'green',a:'amber',b:'blue',v:'violet',r:'red',n:'n'},isChip=s=>/^[gabvrn]:/.test(s||'');
const chip=s=>isChip(s)?`<span class="chip ${TONE[s[0]]}">${s.slice(2)}</span>`:'';
const ini=n=>{const w=n.replace(/^Dr\. /,'').replace(/[^\p{L}\s]/gu,' ').trim().split(/\s+/);return(w[0][0]+(w.length>1?w[w.length-1][0]:'')).toUpperCase()};
const lead=(l,n)=>{if(!l)return'';if(l==='@')return`<span class="in">${ini(n)}</span>`;if(l[0]==='#')return`<span class="ic">${I(l.slice(1))}</span>`;
  const w=l.split(' '),k=Math.max(0,w.findIndex(x=>/\d/.test(x)));return`<span class="ld"><b>${w[k]}</b><small>${w.filter((_,i)=>i!==k).join(' ')}</small></span>`};
const row=(s,go)=>{const[l,n,a,c,e]=p(s),x=isChip(c)?chip(c):'',r=e?`<span class="en">${e}</span>`:'',g=go?`button type="button" data-go="${go}"`:'div';
  return`<${g} class="rw">${lead(l,n)}<span class="tx"><b>${n}</b>${a?`<span>${a}</span>`:''}</span>${M&&x&&r?`<span class="rt">${r}${x}</span>`:x+r}</${go?'button':'div'}>`};
const tm=h=>{const m=Math.round(h%1*60),H=Math.floor(h);return`${H%12||12}:${String(m).padStart(2,'0')} ${H<12?'AM':'PM'}`};
const lab=c=>c.t?`<p class="lab">${c.t}${c.n?`<span class="count">${c.n}</span>`:''}${c.go?`<button type="button" class="go" data-go="${c.go}">${c.go==='Website leads'?'Leads':c.go}</button>`:''}</p>`:'';
const B={
 rows:(v,c)=>v.map(s=>row(s,c.go)).join(''),
 kv:v=>`<div class="tkv">${v.map(s=>{const[k,x,t]=p(s);return`<p${t?' class="total"':''}>${k}<b>${x}</b></p>`}).join('')}</div>`,
 note:v=>`<p class="tnote">${v}</p>`,
 set:v=>`<div class="set">${v.map(s=>{const[n,a,o]=p(s);return`<div class="rw"><span class="tx"><b>${n}</b>${a?`<span>${a}</span>`:''}</span>${o?`<i class="sw ${o}"></i>`:''}</div>`}).join('')}</div>`,
 pick:v=>`<div class="pick">${v.map(s=>{const[n,a,o]=p(s);return`<span class="${o||''}">${n}${a?`<small>${a}</small>`:''}</span>`}).join('')}</div>`,
 bars:v=>{const m=Math.max(...v.v);return`<div class="bars">${v.v.map((x,i)=>`<div><b>${v.p||''}${v.s?x.toFixed(1):x}${v.s||''}</b><i style="height:${Math.round(x/m*62)}%"></i>${v.l[i]}</div>`).join('')}</div>`},
 rev:v=>v.map(s=>{const[n,k,w,x,r]=p(s);return`<div class="rev"><p class="h">${n}<span class="tst" aria-label="${k} stars">${'★'.repeat(k)}</span><small>${w}</small></p><p class="q">${x}</p>${r?`<p class="re">${r}</p>`:''}</div>`}).join(''),
 floor:v=>`<div class="fl">${v.map(s=>{const[n,k,c,x]=p(s);return`<span class="${c}"><b>${n}</b>${x}</span>`}).join('')}</div>`,
 tog:v=>`<div class="set">${v.map(s=>{const[n,a,o]=p(s);return`<div class="rw"><span class="ic">${I('bolt')}</span><span class="tx"><b>${n}</b><span>${a}</span></span>${M?'':`<span class="chip n">${o}</span>`}<i class="sw on"></i></div>`}).join('')}</div>`};
const KEYS=Object.keys(B);
const card=c=>{const k=KEYS.filter(k=>c[k]);return`<section class="sect">${lab(c)}<div class="card">${k.map(k=>B[k](c[k],c)).join('')}</div></section>`};
const full={
 tbl:v=>{if(M)return`<section class="sect"><div class="card">${v.r.map(s=>{const c=p(s),h=v.h,ch=c.find(isChip),mid=c.slice(1,-1).map((x,i)=>isChip(x)?'':/^\d+$/.test(x)?`${x} ${h[i+1].toLowerCase()}`:x).filter(Boolean).join(' · ');return row(`|${c[0]}|${mid}|${ch||''}|${c[c.length-1]}`)}).join('')}</div></section>`;
  return`<div class="card"><table class="tb"><thead><tr>${v.h.map(x=>`<th>${x}</th>`).join('')}</tr></thead><tbody>${v.r.map(s=>`<tr>${p(s).map(x=>`<td>${chip(x)||x}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`},
 tog:v=>`<section class="sect"><div class="card">${B.tog(v)}</div></section>`,
 board:v=>{const E=Object.entries(v).map(([k,r])=>{const[t,n=r.length]=k.split('|'),x=M?Math.min(2,r.length):r.length;return[t,r,x<n?x+' of '+n:n]});if(M)return E.map(([t,r,n])=>`<section class="sect"><p class="lab">${t}<span class="count">${n}</span></p><div class="card">${r.slice(0,2).map(s=>{const[n,a,c]=p(s);return row(`|${n}|${a||''}|${c||''}|`)}).join('')}</div></section>`).join('');
  return`<div class="tbd" style="--n:${E.length}">${E.map(([t,r,n])=>`<div><p class="lab">${t}<span class="count">${n}</span></p>${r.map(s=>{const[n,a,c]=p(s);return`<div class="card bc"><span class="tx"><b>${n}</b>${a?`<span>${a}</span>`:''}</span>${chip(c)}</div>`}).join('')}</div>`).join('')}</div>`},
 sched:v=>{const S=v.staff.map(p),E=v.ev.map(p);if(M){const d=S.findIndex(s=>/today/.test(s[0])),l=E.filter(e=>d<0||+e[0]===d).sort((a,b)=>a[1]-b[1]);
   const li=(l,h)=>l.length?`<section class="sect"><p class="lab">${h}<span class="count">${l.length}</span></p><div class="card">${l.map(e=>row(`${tm(+e[1])}|${e[3]}|${e[4]}|${d<0?`${e[5]==='o'?'n':e[5]}:${S[e[0]][0].replace(/^(?!Exam|Op |Bay|Cat)(\S+) .*/,'$1')}`:''}|`)).join('')}</div></section>`:'';
   return li(l,d<0?'By time':S[d][0].replace(' · ',', '))+(d<0?'':S.slice(d+1).map((x,i)=>li(E.filter(e=>+e[0]===d+1+i),x[0])).join(''))}
  const H=v.to-v.from,step=H>11?3:1,y=h=>(h-v.from)/H*100,ph=398/H;
  return`<div class="card sc" style="--n:${S.length}"><div class="sh"><div></div>${S.map(s=>`<div><b>${s[0]}</b><span>${/^\d+$/.test(s[1])?`${s[1]} booked`:s[1]||''}</span></div>`).join('')}</div><div class="sg">${Array.from({length:Math.ceil(H/step)},(_,i)=>`<div class="thr" style="top:${y(v.from+i*step)}%"><span>${tm(v.from+i*step).replace(':00','')}</span></div>`).join('')}<div class="cl"></div>${S.map((_,i)=>`<div class="cl">${E.filter(e=>+e[0]===i).map(e=>`<div class="tev ${e[5]}${e[2]*ph<41?' one':''}" style="top:calc(${y(+e[1])}% + 1px);height:calc(${e[2]/H*100}% - 2px)"><b>${e[3]}</b>${e[2]*ph<41?'':`<span>${e[4]}</span>`}</div>`).join('')}</div>`).join('')}</div></div>`},
 chat:v=>{const o=v.open,th=v.list.map(s=>{const[n,w,x,u]=p(s);return`<div class="rw${u?' u':''}${n===o.n?' on':''}"><span class="in">${ini(n)}</span><span class="tx"><b><i>${n}</i><small>${w}</small></b><span>${x}</span></span></div>`}),
  ms=o.m.map(s=>{const[k,x,t]=p(s);return k==='call'?`<div class="m c"><span class="ic">${I('phone')}</span><div><b>${x}</b><span class="t">${t}</span></div></div>`:`<div class="m ${k==='in'?'':'o'}"><p>${x}</p><small>${k==='auto'?'Sent automatically · ':''}${t}</small></div>`}).join('');
  const cv=`<div class="card cv"><div class="thd"><span class="in">${ini(o.n)}</span><span class="tx"><b>${o.n}</b><span>${o.s}</span></span></div><div class="ms">${ms}</div><div class="cp">Text ${o.n.split(' ')[0]}<i>${I('paper-airplane')}</i></div></div>`;
  return M?`<div class="chatwrap">${cv}</div>`:`<div class="tch"><div class="card th">${th.join('')}</div>${cv}</div>`},
 cards:v=>`<div class="cg">${v.map(s=>{const[n,a,e,c,k]=p(s);return`<div class="card cc"><div class="tph" style="background-image:url(../app/img/${k}.webp)"></div><div class="bx"><span class="tx"><b>${n}</b><span>${M?a.split(' · ').slice(0,2).join(' · '):a}</span></span><p class="pr">${e}${M?'':chip(c)}</p></div></div>`}).join('')}</div>`,
 grid:v=>`<div class="gd">${v.map(s=>{const[k,n,a,c]=p(s);return`<div class="card ${c==='o'?'o':''}"><p class="sl">${k}${chip(c)}</p><span class="tx"><b>${n||a}</b>${n?`<span>${a}</span>`:''}</span></div>`}).join('')}</div>`};
const items=t=>t.nav.filter(x=>x[0]!=='-').map(x=>x.split(':'));
function draw(anim){const t=T[biz],N=items(t);if(!N.some(n=>n[0]===tab))tab=N[0][0];const s=t.s[tab],h=s.h||tab;document.body.className='t-'+t.theme;
 const kp=s.k?`<div class="kp k${s.k.length}" style="--n:${s.k.length}">${s.k.map(x=>{const[l,v,u,c]=p(x);return`<div class="tile"><p class="l">${l}</p><p class="v ${c||''}">${v}</p><p class="s">${u||''}</p></div>`}).join('')}</div>`:'';
 const L=(s.l||[]).map(card).join(''),R=(s.r||[]).map(card).join(''),F=(s.b||[]).map(b=>Object.entries(b).map(([k,v])=>full[k](v)).join('')).join('');
 const bd=(b)=>b?`<span class="badge">${b}</span>`:'';
 if(!M){const sec=t.nav.length-N.length,nh=Math.min(30,Math.floor((540-52-10-sec*22)/N.length));
  app.innerHTML=`<div class="app"><aside class="side" style="--nh:${nh}px"><div class="brand"><span class="mk">${I(t.mark)}</span><span>${t.biz}</span></div><nav class="nav" aria-label="${t.biz} menu">${t.nav.map(x=>{if(x[0]==='-')return`<p class="sec">${x.slice(1)}</p>`;const[n,i,b]=x.split(':');return`<button type="button" data-tab="${n}" class="${n===tab?'on':''}"${n===tab?' aria-current="page"':''}>${I(i)}<span class="lbl">${n}</span>${bd(b)}</button>`}).join('')}</nav></aside>
<main class="main"><header class="band"><div><h1>${h}</h1><p class="sub">${s.sub}</p></div>${s.btn?`<span class="btn primary">${s.btn}</span>`:`<span class="search">${I('magnifying-glass')}Search</span>`}</header><div class="pg">${kp}${F}${L||R?`<div class="cols"${R?'':' style="grid-template-columns:1fr"'}><div class="tcol l">${L}</div>${R?`<div class="tcol">${R}</div>`:''}</div>`:''}</div></main></div>`}
 else{const talk=N.filter(n=>/^(phone|chat|inbox)/.test(n[1])).map(n=>n[0]),four=t.tabs.some(n=>talk.includes(n))||!talk.length?t.tabs:[...t.tabs.slice(0,3),talk[0]],on=four.includes(tab),ic=n=>N.find(x=>x[0]===n);
  app.innerHTML=`<div class="phone"><div class="statusbar"><span>${t.clk||'9:41'}</span><span class="icons">${I('wifi')}${I('battery-100')}</span></div><header class="band"><div><h1>${h}</h1><p class="sub">${s.sub}</p></div><span class="av">${ini(t.who.split(' · ')[0])}</span></header><div class="pg">${kp}${F}${L}${R}</div>
<div class="mo"><div class="bx"><p>${t.biz}</p>${N.filter(n=>!four.includes(n[0])).map(n=>`<button type="button" data-tab="${n[0]}" class="${n[0]===tab?'on':''}">${I(n[1])}${n[0]}</button>`).join('')}</div></div>
<nav class="tabs" aria-label="${t.biz} menu">${four.map(n=>`<button type="button" data-tab="${n}" class="${n===tab?'on':''}"${n===tab?' aria-current="page"':''}>${I(ic(n)[1])}${n}${bd(ic(n)[2])}</button>`).join('')}<button type="button" class="more${on?'':' on'}" aria-expanded="false">${I('ellipsis-horizontal')}More</button></nav></div>`}
 if(M)glassBar(app);fit();if(anim)app.querySelector('.pg').classList.add('sw-in')}
/* nothing is ever cut in half: rows and cards that don't fit whole are left out */
function fit(){const g=app.querySelector('.pg'),end=()=>Math.max(0,...[...g.querySelectorAll('.card,.tile')].map(e=>e.getBoundingClientRect().bottom));if(end()<innerHeight*(M?.6:.68))g.classList.add('roomy');const end2=g.getBoundingClientRect().bottom;
 /* a phone keeps the rows that fit above a flat bar, then closes up (--sq) until the round button is clear of the last one */
 for(const lim of M?[end2-8,end2-26]:[end2-12])for(const c of M?[g]:g.querySelectorAll('.tcol,.tbd>div,.card:has(>.tb),.th,.sect:only-child')){const low=()=>{let b=0;c.querySelectorAll('.sect,.bc,tr,.gd>.card,.rw').forEach(e=>b=Math.max(b,e.getBoundingClientRect().bottom));return b};if(M&&lim<end2-8)for(let q=1;q<8&&low()>lim;q++){g.classList.add('sq');g.style.setProperty('--sq',q)}
  for(let i=0;i<60&&low()>lim-(c.matches('.tbd>div')?8:0);i++){const l=[...c.querySelectorAll('.rw,.rev,tbody tr,.bc,.gd>.card,.tnote,.tkv,.bars,.pick')];const e=l[l.length-1];if(!e)break;const box=e.closest('.sect');e.remove();
   if(box&&!box.querySelector('.rw,.rev,.tnote,.tkv,.bars,.pick,.fl'))box.remove()}}
 const ms=g.querySelector('.ms');if(ms&&ms.scrollHeight>ms.clientHeight+1){ms.classList.add('tight');while(ms.scrollHeight>ms.clientHeight+1&&ms.children.length>2)ms.children[ms.children.length>3?1:0].remove()}}
const mo=o=>{const m=app.querySelector('.mo'),b=app.querySelector('.more');if(!m)return;m.classList.toggle('op',o);b.setAttribute('aria-expanded',o)};
const pick=n=>{tab=n;draw(true);parent.postMessage({tsTryPick:n,biz},'*')};
addEventListener('click',e=>{const a=e.target.closest('[data-tab],[data-go]');parent.postMessage({tsTryTouch:1},'*');if(a){const f=document.activeElement===a&&a.dataset.tab;pick(a.dataset.tab||a.dataset.go);if(f)app.querySelector(`.nav [data-tab="${f}"],.tabs [data-tab="${f}"]`)?.focus({preventScroll:true});return}
 if(e.target.closest('.more'))return mo(!app.querySelector('.mo').classList.contains('op'));if(e.target.closest('.mo .bx'))return;mo(false);
 const n=app.querySelector('.nav,.tabs');n.classList.remove('pulse');void n.offsetWidth;n.classList.add('pulse')});
addEventListener('keydown',e=>{if(e.key==='Escape')mo(false)});
addEventListener('message',e=>{const d=e.data&&e.data.tsTry;if(!d||!T[d.biz])return;const same=d.biz===biz&&d.tab===tab;if('more' in d){mo(d.more);if(same)return}if(same)return;const nb=d.biz!==biz;biz=d.biz;tab=d.tab;draw(!nb||true)});
draw(false);document.fonts?.ready.then(()=>draw(false));parent.postMessage({tsTryReady:M?'m':'d'},'*');
window.TRYDRAW=(b,t)=>{biz=b;tab=t;draw(false)};
})();
