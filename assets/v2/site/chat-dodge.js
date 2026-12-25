// The chat button lifts itself above a Play button, link, button or caption that would sit under it.
(()=>{let up=0;const G=12;
const tick=()=>{const f=document.getElementById('tsChatFab');if(!f||document.hidden)return;const ph=innerWidth<761,hero=document.querySelector('.vt')||document.querySelector('main section');
  // on a phone the first screen is all offer, so the button waits until it is scrolled past
  const wait=ph&&hero&&(hero.getBoundingClientRect().bottom>innerHeight*.5&&(hero.classList.contains('vt')||scrollY<innerHeight*.6));
  // the sample phone's own buttons live in a frame this page can't see into, so the button steps aside while it would cover either device
  const b=f.getBoundingClientRect(),fb=innerHeight-(parseFloat(getComputedStyle(f).bottom)||0),dev=[...document.querySelectorAll('.c-trydev figure')].some(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>b.left-G&&r.left<b.right+G&&r.bottom>fb-b.height-G&&r.top<fb+G});
  f.style.visibility=wait||dev?'hidden':'';if(wait||dev)return;if(!b.width)return;
  f.classList.toggle('on-gold',[...document.querySelectorAll('.h-close')].some(e=>{const r=e.getBoundingClientRect();return r.top<b.top+30&&r.bottom>b.top+30}));
  const x0=b.left,x1=b.right,h=b.height,base=innerHeight-parseFloat(getComputedStyle(f).bottom);let want=0;
  const R=[...document.querySelectorAll('a,button,input,select,textarea,label,summary,figcaption,.h-chip,.vt .cap p,.vt .cta-note')].filter(e=>e!==f&&!e.closest('.tsc-panel')&&!e.closest('header')).map(e=>[e,e.getBoundingClientRect()])
    .filter(([e,r])=>r.width&&r.right>x0-G&&r.left<x1+G&&r.bottom>innerHeight*.35&&r.top<innerHeight&&r.height<160&&(!ph||r.width<innerWidth*.5)&&(e.checkVisibility?e.checkVisibility({opacityProperty:true,visibilityProperty:true}):true)).map(e=>e[1]);
  for(let n=0;n<6;n++){const hit=R.find(r=>r.bottom>base-want-h-G&&r.top<base-want+G);if(!hit)break;want=base-hit.top+G}
  if(want>innerHeight*.55)want=0;
  if(Math.abs(want-up)>1){up=want;f.style.translate=up?`0 ${-Math.round(up)}px`:''}};
let q=0;const go=()=>{if(!q){q=1;requestAnimationFrame(()=>{q=0;tick()})}};
addEventListener('scroll',go,{passive:true});addEventListener('resize',go);setInterval(go,300)})();
