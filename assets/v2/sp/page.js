// Standalone search pages: header colour, reveals, the live samples, the calls and the price calculators.
(()=>{
const R=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches,$=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
R.classList.add('sjs','hpast');if(!RM)R.classList.add('hrv');
const hd=$('.hd'),ft=$('.foot'),secs=$$('main [data-bg]');if(ft){ft.dataset.bg='#0B0906';secs.push(ft)}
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
  else{try{const w=f.contentWindow,d=f.contentDocument,e=st.sel&&d.querySelector(st.sel),T=x=>x.getBoundingClientRect().top+w.scrollY;let y=0;
   if(e&&!/hero/.test(st.sel)){const c=e.closest('section')||e;let bar=0;d.querySelectorAll('header,nav').forEach(x=>{const p=w.getComputedStyle(x).position,h=x.offsetHeight;if(/fixed|sticky/.test(p)&&h<140&&x.offsetWidth>300)bar=Math.max(bar,h)}); // start at the section's heading, clear of the sample's own menu
    y=Math.max(0,(T(e)-T(c)<w.innerHeight*.5?T(c):T(e)-24)-bar)+(+g.dataset.dy||0)}
   w.scrollTo({top:y,behavior:RM?'instant':'smooth'})}catch(_){}}};
addEventListener('message',e=>{const f=fr.find(x=>x.contentWindow===e.source),d=e.data||{};if(!f)return;const g=f.closest('[data-demo]');if(d.tsTryReady)say(f);
  if(d.tsTryPick&&g){g.dataset.tab=d.tsTryPick;$$('iframe[src]',g).forEach(x=>x!==f&&say(x))}if(d.tsTryTouch&&g&&g._stop)g._stop()});

/* steps beside a sample: they run on their own until someone picks one */
$$('.s-story').forEach(S=>{const L=$$('.s-steps li',S),D=6500;let i=0,t=0,run=!RM&&innerWidth>1080,on=false,last=0;
  const go=n=>{i=n;t=0;L.forEach((l,k)=>{l.classList.toggle('on',k===n);$('button',l).setAttribute('aria-expanded',k===n);const b=$('i',l);if(b)b.style.transform='scaleX(0)'});const b=L[n].dataset;if(b.tab)S.dataset.tab=b.tab;if(b.sel){S.dataset.sel=b.sel;S.dataset.dy=b.dy||0}$$('iframe[src]',S).forEach(say)};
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

/* forms to fill in: they add themselves up, print, and go blank */
$$('.s-sheet').forEach(S=>{const F=$('.pg',S),ol=$('ol',F),num=v=>parseFloat(String(v).replace(/[^0-9.-]/g,''))||0,m=n=>(n<0?'-$':'$')+Math.abs(n).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});let blank=false;
  const sum=()=>{if(!ol)return;let s=0;$$('li',ol).forEach(l=>{const d=$('.d',l).value,q=$('.q',l).value,p=$('.p',l).value,x=(q.trim()===''?1:num(q))*num(p);s+=x;$('b',l).textContent=p.trim()===''?'':m(x);l.classList.toggle('e',!(d+q+p).trim())});const x=s*num($('.x',F).value)/100,put=(k,v)=>$(`[data-t=${k}]`,F).textContent=blank&&!s?'':m(v);put('sub',s);put('tax',x);put('tot',s+x)};
  const line=()=>{const l=ol.lastElementChild.cloneNode(true);$$('input,textarea',l).forEach(i=>{i.value='';i.dataset.v=''});l.classList.remove('k');ol.append(l);return l};
  F.addEventListener('input',sum);F.addEventListener('submit',e=>e.preventDefault());
  F.addEventListener('keydown',e=>{if(e.key==='Enter'&&(e.target.tagName==='INPUT'||e.target.className==='d'))e.preventDefault()});
  if(ol)$('.add',F).addEventListener('click',()=>{$('.d',line()).focus();sum()});
  $('[data-do=print]',S).addEventListener('click',()=>{document.querySelectorAll('.s-sheet').forEach(x=>x.classList.toggle('np',x!==S));print()});
  $('[data-do=blank]',S).addEventListener('click',e=>{const b=e.currentTarget,w=b.textContent;blank=!blank;$$('input:not([type=checkbox]),textarea',F).forEach(i=>i.value=blank?'':i.dataset.v);$$('[type=checkbox]',F).forEach(i=>i.checked=false);
    // a blank one prints with at least seven empty lines
    if(ol){while(blank&&ol.children.length<7)line();$$('li',ol).forEach(l=>{if(!blank&&!$$('input',l).some(i=>i.value))l.remove();else l.classList.toggle('k',blank)})}
    b.textContent=b.dataset.back;b.dataset.back=w;sum()});sum()});
/* scripts: type the name once, copy or hear any of them */
$$('.s-scr').forEach(S=>{const B=$$('.s-chips button',S),G=$$('.gp',S),sy=window.speechSynthesis;
  $$('.fl textarea',S).forEach(i=>{const v=i.value,f=()=>$$(`mark[data-k="${i.dataset.k}"]`,S).forEach(x=>x.textContent=i.value.trim()||v);i.addEventListener('input',f)});
  B.forEach((b,k)=>b.addEventListener('click',()=>{B.forEach((x,n)=>x.setAttribute('aria-pressed',n===k));G.forEach((g,n)=>g.hidden=n!==k);sy&&sy.cancel()}));
  $$('article',S).forEach(A=>{const tx=()=>$('.tx',A).textContent,c=$('[data-do=copy]',A),h=$('[data-do=say]',A),flash=(b,w,o)=>{b.textContent=w;setTimeout(()=>b.textContent=o,1800)};
    c.addEventListener('click',()=>navigator.clipboard.writeText(tx()).then(()=>flash(c,'Copied','Copy'),()=>{const r=document.createRange();r.selectNodeContents($('.tx',A));const s=getSelection();s.removeAllRanges();s.addRange(r);flash(c,'Selected, now copy','Copy')}));
    if(!sy)h.remove();else h.addEventListener('click',()=>{const on=sy.speaking&&h.textContent==='Stop';sy.cancel();if(on)return;const u=new SpeechSynthesisUtterance(tx());u.lang='en-US';h.textContent='Stop';u.onend=u.onerror=()=>h.textContent='Hear it';sy.speak(u)})})});
})();
if(!CSS.supports('field-sizing','content'))$$('.s-scr textarea,.pg textarea').forEach(x=>{const f=()=>{x.style.height='auto';x.style.height=x.scrollHeight+2+'px'};x.addEventListener('input',f);f()});
