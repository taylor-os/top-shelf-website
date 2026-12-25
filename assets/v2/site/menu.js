// shared phone menu: copies the header nav links into a full-screen panel opened by a button
(function(){const hd=document.querySelector('.hd'),nav=hd&&hd.querySelector('nav');if(!nav)return;
 const R=document.documentElement,b=document.createElement('button'),p=document.createElement('div');
 b.className='mbtn';b.type='button';b.setAttribute('aria-label','Menu');b.setAttribute('aria-expanded','false');b.setAttribute('aria-controls','mpanel');b.innerHTML='<i></i>';
 p.className='mpanel';p.id='mpanel';p.setAttribute('role','dialog');p.setAttribute('aria-label','Menu');
 const here=location.pathname.split('/').pop()||'index.html';
 [...nav.querySelectorAll('a')].forEach(a=>{const c=a.cloneNode(true);if(a.getAttribute('href')===here)c.setAttribute('aria-current','page');p.appendChild(c)});
 const tel=hd.querySelector('a.tel');{const c=document.createElement('a');c.href='https://crm.topshelfsolutions.io/login';c.textContent='Log in';p.appendChild(c)}
 if(tel){const c=document.createElement('a');c.href=tel.href;c.className='mcall';c.textContent=tel.textContent.trim();p.appendChild(c)}
 (hd.querySelector('.hr')||hd).appendChild(b);document.body.appendChild(p);
 const set=o=>{R.classList.toggle('mopen',o);b.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''};
 b.addEventListener('click',()=>set(!R.classList.contains('mopen')));p.addEventListener('click',e=>{if(e.target.closest('a'))set(false)});
 addEventListener('keydown',e=>{if(e.key==='Escape'&&R.classList.contains('mopen')){set(false);b.focus()}});
 matchMedia('(min-width:761px)').addEventListener('change',e=>{if(e.matches)set(false)});})();
// a link to a section (pricing.html#math): the browser jumps before the stages get their height, so land again once they have it
(function(){if(location.hash.length<2||document.querySelector('.i-bays'))return;const t=document.getElementById(location.hash.slice(1));if(!t)return;
 let moved=0;['wheel','touchstart','keydown','pointerdown'].forEach(e=>addEventListener(e,()=>moved=1,{once:true,passive:true}));
 const land=()=>{if(!moved)scrollTo({top:Math.max(0,Math.round(t.getBoundingClientRect().top+scrollY-(parseFloat(getComputedStyle(t).scrollMarginTop)||0))),behavior:'instant'})};
 document.fonts.ready.then(()=>setTimeout(land));addEventListener('load',()=>setTimeout(land))})();
