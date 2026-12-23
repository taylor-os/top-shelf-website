// shared phone menu: copies the header nav links into a full-screen panel opened by a button
(function(){const hd=document.querySelector('.hd'),nav=hd&&hd.querySelector('nav');if(!nav)return;
 const R=document.documentElement,b=document.createElement('button'),p=document.createElement('div');
 b.className='mbtn';b.type='button';b.setAttribute('aria-label','Menu');b.setAttribute('aria-expanded','false');b.setAttribute('aria-controls','mpanel');b.innerHTML='<i></i>';
 p.className='mpanel';p.id='mpanel';p.setAttribute('role','dialog');p.setAttribute('aria-label','Menu');
 const here=location.pathname.split('/').pop()||'index.html';
 [...nav.querySelectorAll('a')].forEach(a=>{const c=a.cloneNode(true);if(a.getAttribute('href')===here)c.setAttribute('aria-current','page');p.appendChild(c)});
 const tel=hd.querySelector('a.tel');if(tel){const c=document.createElement('a');c.href=tel.href;c.className='mcall';c.textContent=tel.textContent.trim();p.appendChild(c)}
 (hd.querySelector('.hr')||hd).appendChild(b);document.body.appendChild(p);
 const set=o=>{R.classList.toggle('mopen',o);b.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''};
 b.addEventListener('click',()=>set(!R.classList.contains('mopen')));p.addEventListener('click',e=>{if(e.target.closest('a'))set(false)});
 addEventListener('keydown',e=>{if(e.key==='Escape'&&R.classList.contains('mopen')){set(false);b.focus()}});
 matchMedia('(min-width:761px)').addEventListener('change',e=>{if(e.matches)set(false)});})();
