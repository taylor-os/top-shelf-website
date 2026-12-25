// When the chat button shows, and its colours over a gold or cream section. It never moves: it stays in its corner while the page and its rows scroll.
(()=>{const G=12;
const tick=()=>{const f=document.getElementById('tsChatFab');if(!f||document.hidden)return;const ph=innerWidth<761,hero=document.querySelector('.vt')||document.querySelector('main section');
  // on a phone the first screen is all offer, so the button waits until it is scrolled past
  const wait=ph&&hero&&(hero.getBoundingClientRect().bottom>innerHeight*.5&&(hero.classList.contains('vt')||scrollY<innerHeight*.6));
  // the sample phone's own buttons live in a frame this page can't see into, so the button steps aside while it would cover either device
  const b=f.getBoundingClientRect(),fb=innerHeight-(parseFloat(getComputedStyle(f).bottom)||0),dev=[...document.querySelectorAll('.c-trydev figure')].some(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>b.left-G&&r.left<b.right+G&&r.bottom>fb-b.height-G&&r.top<fb+G});
  f.style.visibility=wait||dev?'hidden':'';if(wait||dev)return;if(!b.width)return;
  // the gold and cream sections fade in over their first 90px, and so does the one after them
  const mid=b.top+b.height/2-45;
  f.classList.toggle('on-gold',[...document.querySelectorAll('.h-close,.c-close,#costs,#own,#one-app,#feed,#math')].some(e=>{const r=e.getBoundingClientRect();return r.top<mid&&r.bottom>mid}))};
let q=0;const go=()=>{if(!q){q=1;requestAnimationFrame(()=>{q=0;tick()})}};
addEventListener('scroll',go,{passive:true});addEventListener('resize',go);setInterval(go,300)})();
