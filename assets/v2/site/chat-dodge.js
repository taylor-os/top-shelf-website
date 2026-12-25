// The chat bubble is pinned to its corner on every screen: nothing here moves or hides it. This only turns it dark over a gold or cream section.
(()=>{const tick=()=>{const f=document.getElementById('tsChatFab');if(!f||document.hidden)return;const b=f.getBoundingClientRect();if(!b.width)return;
  // those sections fade in over their first 90px, and so does the one after them
  const mid=b.top+b.height/2-45;
  f.classList.toggle('on-gold',[...document.querySelectorAll('.h-close,.c-close,#costs,#own,#one-app,#feed,#math')].some(e=>{const r=e.getBoundingClientRect();return r.top<mid&&r.bottom>mid}))};
let q=0;const go=()=>{if(!q){q=1;requestAnimationFrame(()=>{q=0;tick()})}};
addEventListener('scroll',go,{passive:true});addEventListener('resize',go);setInterval(go,300)})();
