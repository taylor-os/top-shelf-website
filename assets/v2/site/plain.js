// text pages: the header takes the colour of the section under it, and blocks fade in once
(function(){const R=document.documentElement,hd=document.querySelector('.hd'),end=document.querySelector('.h-close');
 R.classList.add('hpast');const tick=()=>{const r=end&&end.getBoundingClientRect(),light=!!r&&r.top<=70&&r.bottom>70;R.classList.toggle('hlight',light);hd.style.setProperty('--hdbg',light?'#C9A86A':'#0B0906');hd.style.setProperty('--ink',light?'#16100a':'#f4f0e8')};
 addEventListener('scroll',tick,{passive:true});tick();
 if(matchMedia('(prefers-reduced-motion:reduce)').matches||!window.IntersectionObserver)return;
 R.classList.add('hrv');const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
 document.querySelectorAll('.h-rv').forEach(e=>io.observe(e))})();
