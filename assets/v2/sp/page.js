// Standalone search pages: header colour, reveals, the live samples, the calls and the price calculators.
(()=>{
const R=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches,$=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
R.classList.add('sjs','hpast');if(!RM)R.classList.add('hrv');
const hd=$('.hd'),secs=$$('main [data-bg]');
const head=()=>{let s=secs[0];for(const x of secs)if(x.getBoundingClientRect().top<=(x.dataset.light?64:40))s=x;const l=!!s.dataset.light;R.classList.toggle('hlight',l);hd.style.setProperty('--hdbg',s.dataset.bg);hd.style.setProperty('--ink',l?'#16100a':'#f4f0e8')};
addEventListener('scroll',head,{passive:true});head();
const near=(els,fn,m)=>{const o=new IntersectionObserver(E=>E.forEach(e=>{if(e.isIntersecting){o.unobserve(e.target);fn(e.target)}}),{rootMargin:m});els.forEach(e=>o.observe(e))};
near($$('.h-rv'),e=>e.classList.add('in'),'0px 0px -8% 0px');

/* samples: a frame loads when it is close and shown, then scales to fit its device */
const fr=$$('iframe[data-src]'),fit=f=>{const w=f.parentNode.clientWidth;if(w)f.style.transform=`scale(${w/f.dataset.w})`};
fr.forEach(f=>{f.style.width=f.dataset.w+'px';f.style.height=f.dataset.h+'px'});
const ro=new ResizeObserver(E=>E.forEach(e=>fit($('iframe',e.target))));fr.forEach(f=>ro.observe(f.parentNode));
near(fr,f=>{f.src=f.dataset.src;f.addEventListener('load',()=>say(f))},'500px 0px');
const say=f=>{if(!f.contentWindow)return;const g=f.closest('[data-demo]');if(!g)return;const st=g.dataset;
  if(st.demo==='app')f.contentWindow.postMessage({tsTry:{biz:st.biz,tab:st.tab||'Today'}},'*');
  else{try{const d=f.contentDocument,e=st.sel&&d.querySelector(st.sel);f.contentWindow.scrollTo({top:e?Math.max(0,e.getBoundingClientRect().top+f.contentWindow.scrollY-(st.sel==='.hero'||/hero/.test(st.sel)?999:0)):0,behavior:RM?'instant':'smooth'})}catch(_){}}};
addEventListener('message',e=>{const f=fr.find(x=>x.contentWindow===e.source),d=e.data||{};if(!f)return;const g=f.closest('[data-demo]');if(d.tsTryReady)say(f);
  if(d.tsTryPick&&g){g.dataset.tab=d.tsTryPick;$$('iframe[src]',g).forEach(x=>x!==f&&say(x))}if(d.tsTryTouch&&g&&g._stop)g._stop()});

/* steps beside a sample: they run on their own until someone picks one */
$$('.s-story').forEach(S=>{const L=$$('.s-steps li',S),D=6500;let i=0,t=0,run=!RM&&innerWidth>1080,on=false,last=0;
  const go=n=>{i=n;t=0;L.forEach((l,k)=>{l.classList.toggle('on',k===n);$('button',l).setAttribute('aria-expanded',k===n);const b=$('i',l);if(b)b.style.transform='scaleX(0)'});const b=L[n].dataset;if(b.tab)S.dataset.tab=b.tab;if(b.sel)S.dataset.sel=b.sel;$$('iframe[src]',S).forEach(say)};
  S._stop=()=>{run=false;const b=$('i',L[i]);if(b)b.style.transform='scaleX(0)'};
  L.forEach((l,k)=>$('button',l).addEventListener('click',()=>{const y=l.getBoundingClientRect().top;S._stop();go(k);
    // on a phone each step holds its own picture: hold the tapped line still while the one above closes, then bring it up
    if(innerWidth<=1080){scrollBy({top:l.getBoundingClientRect().top-y,behavior:'instant'});scrollBy({top:l.getBoundingClientRect().top-76,behavior:RM?'instant':'smooth'})}}));
  const tick=n=>{if(!on||!run)return;t+=last?Math.min(60,n-last):0;last=n;$('i',L[i]).style.transform=`scaleX(${Math.min(1,t/D)})`;if(t>=D)go((i+1)%L.length);requestAnimationFrame(tick)};
  new IntersectionObserver(E=>{on=E[0].isIntersecting;last=0;if(on)requestAnimationFrame(tick)},{threshold:.35}).observe(S);go(0)});

/* calls: the lines arrive one by one, then the message */
// the lists sit at the bottom of their screen, so the oldest lines leave when there is no room
const trim=(o,v)=>{while(v.length>1&&v[0].getBoundingClientRect().top<o.getBoundingClientRect().top+8)v.shift().style.display='none'};
$$('.s-call').forEach(C=>{const T=$$('.s-take',C),B=$$('.s-chips button',C);let q=[];
  const play=a=>{q.forEach(clearTimeout);q=[];if(RM)return;const li=$$('.s-tr li',a),dl=$$('.s-msg dl div',a);dl.forEach(d=>d.classList.remove('on'));a.classList.add('play');a.classList.remove('done');li.forEach(l=>l.classList.remove('on'));let w=350;
    li.forEach((l,k)=>{q.push(setTimeout(()=>{l.classList.add('on');trim(l.parentNode,$$('li.on',l.parentNode));dl.slice(0,Math.floor(dl.length*(k+1)/li.length)).forEach(d=>d.classList.add('on'))},w));w+=600+l.textContent.length*15});q.push(setTimeout(()=>a.classList.add('done'),w))};
  const pick=n=>{B.forEach((b,k)=>b.setAttribute('aria-pressed',k===n));T.forEach((a,k)=>{a.hidden=k!==n;$$('.s-tr li',a).forEach(l=>l.style.display='')});play(T[n])};
  B.forEach((b,k)=>b.addEventListener('click',()=>pick(k)));if(!RM)T[0].classList.add('play');near([$('.h-ph',C)],()=>play(T[0]),'0px 0px -15% 0px')});
$$('.s-thread ol').forEach(o=>{const f=()=>{const l=$$('li',o);l.forEach(x=>x.style.display='');trim(o,l)};document.fonts.ready.then(f);addEventListener('resize',f)});

/* price */
const usd=n=>'$'+(Math.round(n*100)%100?n.toFixed(2):Math.round(n).toLocaleString('en-US'));
$$('.s-calc').forEach(C=>{const g=n=>$(`[name=${n}]`,C),v=n=>g(n)?+g(n).value:0,ck=n=>!!g(n)&&g(n).checked,set=(k,a,show=true)=>{const l=$(`[data-l=${k}]`,C);if(l){l.hidden=!show;$('b',l).textContent=a}};
  const f=()=>{$$('input[type=range]',C).forEach(r=>{const o=r.parentNode.querySelector('output');if(o)o.textContent=(+r.value).toLocaleString('en-US')+(r.dataset.u||'')});let tot=0,one=0;
    const S=C.dataset.k==='site',crm=v('people')>10?199:99,has=!S||ck('crm');if(has)tot+=crm;set('crm',usd(crm),has);
    const line=C.dataset.k==='calls'||ck('phone');if(line)tot+=99;set('phone','$99',line);
    if(C.dataset.k==='calls'){const m=v('calls')*v('mins'),x=Math.max(0,m-250)*.1;tot+=x;set('min',m.toLocaleString('en-US'));set('over',usd(x),x>0)}
    if(ck('books'))tot+=50;set('books','$50',ck('books'));if(ck('site')||C.dataset.k==='site')one=499;set('site','$499 one time',one>0);
    $('.n',C).textContent=usd(S&&!has?499:tot);const u=$('.u',C);if(u)u.textContent=S&&!has?'one time':'a month'+(one?', plus $499 once':'')};
  C.addEventListener('input',e=>{const t=e.target;if(C.dataset.k==='site'){if(t.name==='phone'&&t.checked)g('crm').checked=true;if(t.name==='crm'&&!t.checked)g('phone').checked=false}f()});f()});
})();
