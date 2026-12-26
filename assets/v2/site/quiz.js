/* The pop-up: "What do you pay now?" The visitor types what they pay, we set it next to our prices, then offer a call or text back.
   Opens once a visit when they have scrolled 45% of the page themselves (the page's own auto-play never counts) or head for the
   browser's close button; stays quiet for 7 days after they close it. The footer link opens it any time. */
// Phone and accounting are only sold with the CRM, so a total that has them also has the CRM. The website is paid once and never in a monthly total.
// "$99", "1,200", "100/mo" and "100 a month" are all numbers; anything else is null
function quizNum(v){const m=/^\$?(\d+(?:\.\d+)?)(?:(?:\/|a|per)*(?:mo|mth|month)\.?)?$/i.exec(String(v==null?'':v).replace(/[,\s]/g,''));return m?+m[1]:null}
function quizCompare(a,users,lines){const P={crm:{'1-10':99,'11-25':199},phone:99,books:50,site:499};
  const num=quizNum;
  const n=Math.max(1,parseInt(lines,10)||1),crm=P.crm[users]||null,ours={crm,phone:n>20?null:P.phone*n,books:P.books};
  const rows=['crm','phone','books','site'].map(k=>({k,theirs:num(a[k]),ours:k==='site'?P.site:ours[k]})).filter(r=>r.theirs!==null);
  const mon=rows.filter(r=>r.k!=='site'),added=mon.length&&!mon.some(r=>r.k==='crm');
  const call=mon.some(r=>r.ours===null)||(added&&crm===null),theirs=mon.reduce((s,r)=>s+r.theirs,0),mine=call?null:mon.reduce((s,r)=>s+r.ours,added?crm:0);
  return {rows,theirs,mine,added:added&&!call?crm:0,monthly:!!mon.length,lines:n}}
if(typeof module==='object'&&module.exports)module.exports=quizCompare;
if(typeof document!=='undefined')(()=>{
const R=document.documentElement,WEEK=6048e5,$=n=>'$'+n.toLocaleString('en-US',{maximumFractionDigits:2});
const NAME={crm:'CRM or scheduling software',phone:'Business phone',books:'Accounting software',site:'Website'};
const get=(s,k)=>{try{return s.getItem(k)}catch(_){return null}},put=(s,k,v)=>{try{s.setItem(k,v)}catch(_){}};
const el=document.createElement('div');el.className='qz';el.hidden=true;
el.innerHTML=`<div class="qz-card" role="dialog" aria-modal="true" aria-labelledby="qz-h" tabindex="-1">
<button type="button" class="qz-x" aria-label="Close">&times;</button>
<p class="h-eb">Your numbers next to ours</p><h2 id="qz-h">What do you pay now?</h2>
<form novalidate><p class="qz-sub">Type what you pay each month. Skip anything you don't have. We'll put your numbers next to ours.</p>
<div class="qz-g">${Object.keys(NAME).map(k=>`<label><span>${NAME[k]}</span><i><b>$</b><input name="${k}" type="text" inputmode="decimal" autocomplete="off" placeholder="0"></i></label>`).join('')}
<label><span>People who use it</span><select name="users"><option value="1-10">1 to 10</option><option value="11-25">11 to 25</option><option value="26+">26 or more</option></select></label>
<label><span>Phone numbers you need</span><input name="lines" type="number" min="1" max="20" value="1" inputmode="numeric"></label></div>
<p class="qz-err" role="alert" hidden>Type at least one number and we'll show you.</p>
<div class="qz-act"><button class="btn" type="submit">Compare my numbers</button><button class="qz-lnk" type="button" data-lead>Skip this, call or text me</button></div></form>
<div class="qz-out" aria-live="polite" hidden></div></div>`;
document.body.appendChild(el);
const card=el.firstElementChild,form=el.querySelector('form'),out=el.querySelector('.qz-out'),err=el.querySelector('.qz-err');let open=false,back=null,need='';
function show(){const f=form.elements,a={};['crm','phone','books','site'].forEach(k=>a[k]=f[k].value);
  const r=quizCompare(a,f.users.value,f.lines.value);const bad=['crm','phone','books','site'].find(k=>a[k].trim()&&quizNum(a[k])===null);err.textContent=bad?`Use just the number for ${NAME[bad].toLowerCase()}, like 99.`:'Type at least one number and we’ll show you.';err.hidden=!bad&&!!r.rows.length;if(!err.hidden){f[bad||'crm'].focus();return}
  // the Contact form sends these along too, under the names it already reads
  const o={};r.rows.forEach(x=>o[{crm:'crm',phone:'phone',books:'accounting',site:'website'}[x.k]]=x.theirs);put(sessionStorage,'ts_spend',JSON.stringify(o));
  need='What they pay now: '+r.rows.map(x=>NAME[x.k]+' '+$(x.theirs)+' a month').join(', ')+'. Team: '+f.users.value+' people, '+r.lines+' phone number'+(r.lines>1?'s':'')+'.';
  const note={phone:'1,000 talk minutes, 2,000 texts and 250 AI receptionist minutes on each line, then 2.5¢ a talk minute, 1.5¢ a text and 10¢ an AI minute. Without the AI, 2,000 talk minutes. It’s in the CRM, so there’s no second app.',books:'LedgerPro is added to the CRM.',site:'Paid once. You own it and pay its upkeep, such as the server, directly.'};
  const less=r.mine!==null&&r.theirs>r.mine?r.theirs-r.mine:0;
  out.innerHTML=`<table><thead><tr><td></td><th scope="col">You pay</th><th scope="col">Top Shelf</th></tr></thead><tbody>${r.rows.map(x=>`<tr><th scope="row">${NAME[x.k]}</th><td>${$(x.theirs)}</td><td>${x.ours===null?'Call us':$(x.ours)+(x.k==='site'?' once':'')}</td></tr>${note[x.k]?`<tr class="qz-n"><td colspan="3">${note[x.k]}</td></tr>`:''}`).join('')}
${r.added?`<tr><th scope="row">CRM</th><td></td><td>${$(r.added)}</td></tr><tr class="qz-n"><td colspan="3">The phone line and LedgerPro are sold with the CRM, so it’s in our total.</td></tr>`:''}
${r.monthly?`<tr class="qz-t"><th scope="row">A month${r.rows.some(x=>x.k==='site')?'<small>without the website</small>':''}</th><td>${$(r.theirs)}</td><td>${r.mine===null?'Call us':$(r.mine)}</td></tr>`:''}</tbody></table>
${less?`<p class="qz-less">Ours is ${$(less)} less a month.</p>`:''}
<p class="qz-sub">Want us to go over it with you? Leave your name and number, and we’ll call or text you back.</p>
<div class="qz-act"><button class="btn" type="button" data-lead>Get a call or text back</button><button class="qz-lnk" type="button" data-edit>Change my numbers</button></div>`;
  form.hidden=true;out.hidden=false;card.scrollTop=0;out.querySelector('.btn').focus({preventScroll:true})}
function openIt(){if(open)return;open=true;back=document.activeElement;el.hidden=false;R.classList.add('qopen');put(sessionStorage,'ts_sq_shown','1');card.focus({preventScroll:true})}
function close(){if(!open)return;open=false;el.hidden=true;R.classList.remove('qopen');put(localStorage,'ts_sq_dismissed',String(Date.now()));if(back&&back.focus&&back!==document.body)back.focus({preventScroll:true})}
form.addEventListener('submit',e=>{e.preventDefault();show()});
el.addEventListener('click',e=>{const t=e.target;if(t===el||t.closest('.qz-x'))return close();
  if(t.closest('[data-edit]')){out.hidden=true;form.hidden=false;form.elements.crm.focus();return}
  if(t.closest('[data-lead]')){close();if(window.__tsChat&&window.__tsChat.lead)window.__tsChat.lead(need);else location.href='contact.html'}});
addEventListener('keydown',e=>{if(!open)return;if(e.key==='Escape')return close();if(e.key!=='Tab')return;
  const f=[...card.querySelectorAll('button,input,select')].filter(x=>x.offsetParent),a=document.activeElement,i=f.indexOf(a);
  if(e.shiftKey?i<=0:i===f.length-1){e.preventDefault();f[e.shiftKey?f.length-1:0].focus()}});
// always there in the footer
const nav=document.querySelector('.foot-nav');if(nav){const b=document.createElement('button');b.type='button';b.className='qz-foot';b.textContent='What do you pay now?';b.addEventListener('click',openIt);nav.appendChild(b)}
// the once-a-visit opening
if(!document.querySelector('.s-hero')&&!get(sessionStorage,'ts_sq_shown')&&Date.now()-(+get(localStorage,'ts_sq_dismissed')||0)>WEEK){let hand=0;
  ['wheel','touchmove','keydown'].forEach(t=>addEventListener(t,()=>{hand=Date.now()},{passive:true}));
  const busy=()=>R.classList.contains('mopen')||document.querySelector('.tsc-panel.open')||/^(INPUT|TEXTAREA|SELECT)$/.test((document.activeElement||{}).tagName||'');
  const go=()=>{if(open||busy()||get(sessionStorage,'ts_sq_shown'))return;openIt()};
  addEventListener('scroll',()=>{const m=document.documentElement.scrollHeight-innerHeight;if(m>0&&scrollY/m>=.45&&Date.now()-hand<1500&&!document.querySelector('.ap-btn[data-p="true"]'))go()},{passive:true});
  document.addEventListener('mouseout',e=>{if(hand&&!e.relatedTarget&&e.clientY<=0)go()})}
})();
