// One pinned device; chapters scroll past behind and around it (pattern studied on arcord.studio).
(function(){
const C=window.HERO, N=C.chapters.length, mob=()=>innerWidth<=760;
const $=(t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e};
const vt=document.querySelector('.vt'), st=$('div','stage');vt.replaceChildren(st); // the plain words in the page (.vt-said) give way to the same words on the stage
// SC: how much page scroll one chapter takes, in screens (1 = a full screen each)
const SC=C.sc||1;vt.style.height=`calc(${(N+(C.rv?1.55:1.2))*SC+1}*100svh)`;
// backgrounds
const bgs=[C.intro,...C.chapters].map(o=>{const b=$('div','bg');b.style.background=o.bg;st.appendChild(b);return b});
st.appendChild($('div','grain'));
const MK=C.mark||'assets/v2/a/logo-mark.png',mk=$('div','mark',`<img src="${MK}" alt="">`);if(C.rv)document.documentElement.classList.add('rv');st.appendChild(mk);if(C.nomark)mk.style.display='none';if(C.center)document.documentElement.classList.add('ctr');if(C.side)document.documentElement.classList.add('side');if(C.labels)document.documentElement.classList.add('lbl');if(C.brand)document.documentElement.classList.add('brand','b'+C.brand);
const names=$('div','names');st.appendChild(names);
const nms=C.chapters.map(c=>{const n=$('div','nm',c.name);n.style.color=c.nameInk||c.ink;names.appendChild(n);return n});
// a long name is shrunk until it fits across the window when centred, so it never runs off both edges at once
const fitNames=()=>nms.forEach(n=>{n.style.fontSize='';const w=n.offsetWidth,W=innerWidth*.92;if(w>W)n.style.fontSize=(parseFloat(getComputedStyle(n).fontSize)*W/w).toFixed(1)+'px'});
fitNames();document.fonts.ready.then(fitNames);addEventListener('resize',fitNames);
// device
const dev=$('div','dev '+C.device),tilt=$('div','tilt');dev.appendChild(tilt);st.appendChild(dev);
// Every screen, still or playing, is drawn by the same high quality (Lanczos) resize to exactly the pixels it covers. Left to the
// browser, big stills shrink softer than video does, so the screens would not match. Without WebGL the plain picture shows as before.
const crisp=(()=>{const g=document.createElement('canvas'),gl=C.rv&&g.getContext('webgl',{alpha:false,antialias:false,depth:false});if(!gl)return ()=>{};
  const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o},pr=gl.createProgram();
  gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}'));
  // one pass per direction: k = source pixels per screen pixel, o = where the picture starts, n = source size, v = the vertical pass
  gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,`precision highp float;uniform sampler2D t;uniform vec2 n;uniform float k,o,v,h;
float L(float x){if(x<1e-4)return 1.;if(x>=3.)return 0.;x*=3.14159265;return 3.*sin(x)*sin(x/3.)/(x*x);}
void main(){vec2 p=gl_FragCoord.xy;float i=v>.5?h-p.y:p.x,c=i*k+o,s=max(k,1.),a=floor(c-3.*s)+.5,m=v>.5?n.y:n.x,w=0.;vec3 r=vec3(0.);
for(int j=0;j<96;j++){float q=a+float(j);if(q>c+3.*s)break;float f=L(abs(q-c)/s),u=clamp(q,.5,m-.5);r+=f*texture2D(t,(v>.5?vec2(p.x,u):vec2(u,p.y))/n).rgb;w+=f;}gl_FragColor=vec4(r/w,1.);}`));
  gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))return ()=>{};gl.useProgram(pr);
  gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.bindAttribLocation(pr,0,'a');gl.vertexAttribPointer(gl.getAttribLocation(pr,'a'),2,gl.FLOAT,false,0,0);
  const U={};['n','k','o','v','h'].forEach(x=>U[x]=gl.getUniformLocation(pr,x));const max=gl.getParameter(gl.MAX_TEXTURE_SIZE),fb=gl.createFramebuffer();
  const tex=()=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);[[gl.TEXTURE_MIN_FILTER,gl.NEAREST],[gl.TEXTURE_MAG_FILTER,gl.NEAREST],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]].forEach(a=>gl.texParameteri(gl.TEXTURE_2D,...a));return t};
  // draws src (a picture or a video frame) into the canvas over el, cropped like object-fit: cover from the top; _s is how far a phone is scaled down at rest
  const draw=(el,src,sw,shh)=>{const b=el.parentNode,cs=getComputedStyle(b),d=devicePixelRatio*(b._s?b._s():1),h=parseFloat(cs.height)*d,W=Math.round(parseFloat(cs.width)*d),H=Math.ceil(h);let c=el._c;if(!W||!H||!sw)return;
    if(gl.isContextLost()||sw>max||shh>max||W>=sw){if(c)c.style.display='none';return}
    if(g.width!==W||g.height!==H){g.width=W;g.height=H}
    const k=Math.min(sw/W,shh/h),a=tex(),m=tex();
    try{gl.bindTexture(gl.TEXTURE_2D,a);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,src);
      gl.bindTexture(gl.TEXTURE_2D,m);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,W,shh,0,gl.RGBA,gl.UNSIGNED_BYTE,null);
      gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,m,0);
      gl.uniform1f(U.k,k);gl.bindTexture(gl.TEXTURE_2D,a);gl.viewport(0,0,W,shh);gl.uniform2f(U.n,sw,shh);gl.uniform1f(U.o,(sw-W*k)/2);gl.uniform1f(U.v,0);gl.drawArrays(gl.TRIANGLES,0,3);
      gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.bindTexture(gl.TEXTURE_2D,m);gl.viewport(0,0,W,H);gl.uniform2f(U.n,W,shh);gl.uniform1f(U.o,0);gl.uniform1f(U.v,1);gl.uniform1f(U.h,H);gl.drawArrays(gl.TRIANGLES,0,3);
      if(!c){c=el._c=$('canvas','crisp'+(el.classList.contains('lpost')?' lpost':''));c.setAttribute('aria-hidden','true');el.after(c)}
      if(c.width!==W||c.height!==H){c.width=W;c.height=H}c.style.cssText=`width:${W/d}px;height:${H/d}px`;c.getContext('2d',{alpha:false}).drawImage(g,0,0)}
    catch(_){if(c)c.style.display='none'}finally{gl.deleteTexture(a);gl.deleteTexture(m)}};
  return d=>{const im=d.querySelector('img'),v=d.querySelector('video');let cur=()=>{};
    if(im)cur=()=>im.decode().then(()=>draw(im,im,im.naturalWidth,im.naturalHeight)).catch(()=>{});
    if(v){const p=new Image();p.src=v.poster;let on=0;cur=()=>on?draw(v,v,v.videoWidth,v.videoHeight):p.decode().then(()=>on||draw(v,p,p.naturalWidth,p.naturalHeight)).catch(()=>{});
      const f=()=>{if(!v.isConnected)return;on=1;cur();v.requestVideoFrameCallback(f)};
      if(v.requestVideoFrameCallback)v.requestVideoFrameCallback(f);else cur=()=>{};v.addEventListener('ended',()=>{on=0;cur()});v.addEventListener('playing',()=>on=1)}
    d._cr=()=>cur();let r=0;new ResizeObserver(()=>{cancelAnimationFrame(r);r=requestAnimationFrame(cur)}).observe(d)}})();
function screen(s,host){const d=$('div','sc');
  if(s.video)d.innerHTML=`<video muted playsinline ${C.rv?'preload="none"':'loop preload="auto"'} poster="assets/v2/a/${s.poster}" aria-hidden="true"><source src="assets/v2/a/${s.video}" type="video/mp4"></video>`;
  else if(s.iframe)d.innerHTML=`<iframe src="${s.iframe}" title="${s.alt}" scrolling="no" tabindex="-1" data-w="${s.w||390}" style="width:${s.w||390}px;height:${s.h||844}px"></iframe>`;
  else d.innerHTML=`<img src="assets/v2/a/${s.img}" alt="${s.alt||''}">`;
  d.appendChild($('i','dim'));host.appendChild(d);if(!s.iframe)crisp(d);return d}
let lapS=[],phS=[];
if(C.device!=='phone'&&C.device!=='swap'){const l=$('div','lap','<div class="bez"><div class="scr"></div></div><div class="base"></div>');tilt.appendChild(l);
  const h=l.querySelector('.scr');lapS=[C.intro.lap,...C.chapters.map(c=>c.lap)].map(s=>screen(s,h))}
if(C.device==='phone'||C.device==='duo'){const p=$('div','ph','<div class="scr"></div>');(C.device==='duo'?tilt.querySelector('.lap'):tilt).appendChild(p);
  const h=p.querySelector('.scr');phS=[C.intro.phone,...C.chapters.map(c=>c.phone),...(C.live?[{iframe:C.live.src,alt:C.live.alt}]:[])].map(s=>screen(s,h))}
// in the duo, the phone must still show on mobile where the laptop is hidden
if(C.device==='duo'){const m=matchMedia('(max-width:760px)');const fix=()=>{const p=tilt.querySelector('.ph');(m.matches?tilt:tilt.querySelector('.lap')).appendChild(p)};fix();m.addEventListener('change',fix)}
// copy
const intro=$('div','intro'+(C.intro.logo?' haslogo':''),`${C.intro.logo?`<img class="ilogo" src="assets/v2/a/${C.intro.logo}" alt="Top Shelf Business Solutions">`:''}<h1>${C.intro.h1}</h1>${C.intro.price?`<p class="price">${C.intro.price}</p>`:''}<p>${C.intro.lede}</p><div class="mctas"><a class="btn" href="crm.html#try">${C.intro.cta}${C.rv?' <span aria-hidden="true">→</span>':''}</a>${C.rv?`<span class="cta-note">${C.intro.note}</span>`:''}</div>`);st.appendChild(intro);
const ctas=$('div','ctas',`<a class="btn" href="crm.html#try">${C.intro.cta} <span aria-hidden="true">→</span></a><span class="cta-note">${C.rv&&C.live.cap.note||C.intro.note}</span>`);st.appendChild(ctas);
const caps=C.chapters.map(c=>{const e=$('div','cap',`<h2>${c.title}</h2><p class="tag"><span class="td">${c.tag}</span><span class="tm">${c.mtag||c.tag}</span></p><p>${c.body}</p>`);st.appendChild(e);return e});
const gos=C.rv?[]:C.chapters.map(c=>{const e=$('a','capgo btn ghost',`${c.go||'See how it works'} <span aria-hidden="true">→</span>`);e.href='#';st.appendChild(e);return e});
const hint=C.live?$('p','hint',C.live.hint):null;if(hint)st.appendChild(hint);
// A: the last screen gets its own caption bottom left, inviting a look around, in place of the centred hint
const lc=C.live&&C.live.cap,lcap=lc?$('div','cap',`<h2>${lc.title}</h2><p class="tag">${lc.tag}</p><p><span class="td">${lc.body}</span><span class="tm">${lc.mbody}</span></p>${C.rv?`<div class="lcta"><a class="btn" href="crm.html#try">${C.intro.cta} <span aria-hidden="true">→</span></a><span class="cta-note">${lc.note}</span></div>`:''}`):null;if(lcap){st.appendChild(lcap);hint.style.display='none'}
const pg=$('div','prog','<i></i>'),ph=$('div','progh',`<img src="${MK}" alt="">`);st.appendChild(pg);st.appendChild(ph);
// the progress line split into the steps, each named under its stretch
const segs=C.labels?$('div','segs'):null,segL=[];
if(segs){C.chapters.forEach((c,i)=>{const b=$('b');b.style.left=(i+1)/(N+1)*100+'%';segs.appendChild(b);const s=$('span','',c.name);segs.appendChild(s);segL.push(s);if(C.rv)s.onclick=()=>scrollTo({top:vt.offsetTop+(i+1.1-(C.lead||0))*innerHeight*SC,behavior:'smooth'})});st.appendChild(segs)}
// C: the tile layouts a screen comes apart into (x, y, w, h as fractions; then the push out: dx, dy as fractions, z in px)
const XL=[[0,0,.212,1,-.05,0,90],[.212,0,.788,.104,0,0,90],[.212,.104,.394,.896,-.02,.03,40],[.606,.104,.394,.896,.05,.02,115]];
const XP=[[0,0,1,.2,0,.02,20],[0,.2,1,.35,-.05,0,40],[0,.55,1,.35,.05,0,60],[0,.9,1,.1,0,0,20]];
const shot=s=>s.iframe?'assets/v2/a/x_'+s.iframe.split('/').pop().slice(0,-5)+'.webp':'assets/v2/a/'+(s.img||s.poster);
let iframes=[...st.querySelectorAll('iframe')];
// swap: laptop for office steps, phone for field steps; it spins and changes shape edge-on
let SH=0,SW=null,FI=null,FV=null,FC=[];const S0=C.brand?1:C.rv?.86:.78;
// B on phones: how far the phone shrinks and lifts so the opening text and the last screen's button sit below it, not over it
// phones: on every step the device sits halfway between the header bar and that step's first line of text, 12px or more from both
function fits(){if(!C.rv||!mob()||!SW){FC=[];return FI=FV=null}const H=st.clientHeight,hd=document.querySelector('.hd').offsetHeight-8,cy=dev.offsetTop,h=SW.P.offsetHeight/2,f=el=>{const top=H-parseFloat(getComputedStyle(el).bottom)-el.offsetHeight,s=Math.min(1,(top-hd-24)/(2*h));return{s,y:(hd+top)/2-cy}},o=[FI,FV].map(x=>x&&x.s).join();FI=f(intro);FC=caps.map(f);FV=lcap?f(lcap):null;if(o!==[FI,FV].map(x=>x&&x.s).join())SW.items.forEach(i=>i.el._cr&&i.el._cr())}
if(C.device==='swap'){
  const sp=$('div','spin'),L=$('div','lap','<div class="bez"><div class="scr"></div></div><div class="base"></div>'),P=$('div','ph','<div class="scr"></div>');
  sp.appendChild(L);sp.appendChild(P);tilt.appendChild(sp);const lh=L.querySelector('.scr'),hh=P.querySelector('.scr');
  // 3D model: thin rounded slices give the phone a solid edge and the lid its thickness; the deck sits in front of the lid
  // a few slices round the corners and close the back; the side panels carry the straight edges (each full-size slice costs frame time)
  const bez=L.querySelector('.bez'),add=(host,cls,z,l)=>{const e=$('i','f3 '+cls);if(z!=null){e.style.setProperty('--z',z);e.style.setProperty('--l',l)}host.appendChild(e);return e};
  add(P,'sl rim',.06,20);add(P,'sl',1,20);add(P,'side sr');add(P,'side sl2');
  // the band continues round each 20px corner as two chords of the curve (inside it, so nothing pokes out), so the edge has no notch at the corners
  [0,1,2,3].forEach(c=>[22.5,67.5].forEach(a=>{const e=add(P,'side cs');e.style.left=c===1||c===2?'20px':'calc(100% - 20px)';e.style.top=c<2?'20px':'calc(100% - 20px)';
    e.style.transform=`rotate(${-(c*90+a)}deg) translate(18.48px,-7.65px) rotateY(90deg)`}));['kp','kv1','kv2'].forEach(k=>add(P,'key '+k));
  add(bez,'ls',.15);add(bez,'ls',1);add(bez,'side sr');add(bez,'side sl2');add(L,'deck');add(L,'dside dr');add(L,'dside dl');
  P.appendChild($('i','glare','<b></b><s></s>'));bez.appendChild($('i','glare','<b></b><s></s>'));const gs=$('i','gshadow');dev.appendChild(gs);
  // sizes the model from the rendered frames: deck depth 62% of the lid, and a lens long enough that the deck's front edge
  // lands exactly where the approved flat base sits (it is drawn 12% wider than the lid)
  // every edge of the device, its screen and where it hangs is put on a whole device pixel, so the screens are never drawn between two
  const snap=()=>{const d=devicePixelRatio||1,q=v=>Math.round(v*d)/d,cs=(e,k)=>parseFloat(getComputedStyle(e)[k])||0,R=(e,o)=>Object.entries(o).forEach(([k,v])=>e.style[k]=v&&v+'px');
    R(dev,{marginLeft:'',marginTop:''});R(L,{width:''});R(bez,{margin:'',padding:''});R(lh,{height:''});R(P,{width:'',height:'',padding:''});
    if(L.offsetWidth){const[a,b,c]=[cs(bez,'paddingLeft'),cs(bez,'paddingTop'),cs(bez,'paddingBottom')].map(q),m=q(cs(bez,'marginLeft')),w=q(cs(lh,'width'));R(L,{width:w+2*a+2*m});bez.style.margin=`0 ${m}px`;bez.style.padding=`${b}px ${a}px ${c}px`;R(lh,{height:q(w*9/16)})}
    if(P.offsetWidth){const a=q(cs(P,'paddingLeft'));R(P,{width:q(cs(P,'width')),height:q(cs(P,'height')),padding:a})}
    const o=dev.style.transform;dev.style.transform='none';const r=dev.getBoundingClientRect(),s=st.getBoundingClientRect();dev.style.transform=o;const x=r.left-s.left,y=r.top-s.top;R(dev,{marginLeft:q(x)-x,marginTop:SW.my=q(y)-y})};
  const geo=()=>{snap();const lw=bez.offsetWidth,pw=P.offsetWidth,T=.045*P.offsetHeight,D=.62*lw,Pp=lw?D/.12:3500;
    SW.g={lw,pw,T,D,P:Pp,W:L.offsetWidth,lh:L.offsetHeight,ph:P.offsetHeight,oy:lw?L.offsetHeight/2-10:0,pt:P.offsetTop};P.style.setProperty('--T',T+'px');
    L.style.setProperty('--D',D+'px');L.style.setProperty('--k',(Pp-D)/Pp);L.style.setProperty('--Tl',lw*.016+'px');
    dev.style.perspective=Pp+'px';dev.style.perspectiveOrigin=`0px ${lw?L.offsetHeight/2-10:0}px`;
    if(SW.spots)Object.values(SW.spots).forEach(s=>{s.W=s.offsetWidth;s.H=s.offsetHeight});
    if(SW.xp)Object.values(SW.xp).forEach(x=>{const s=x.scr;x.W=s.offsetWidth;x.H=s.offsetHeight;Object.assign(x.style,{left:s.offsetLeft+'px',top:s.offsetTop+'px',width:x.W+'px',height:x.H+'px'});
      x.sets.flat().forEach(e=>{e.style.backgroundSize=`${x.W}px auto`;e.style.backgroundPosition=`${-e.r[0]*x.W}px ${-e.r[1]*x.H}px`})})};
  // the laptop only where its screen comes out wide enough to read; tablets and phones get the phone story
  SW={sp,L,P,small(){if(!C.rv)return innerWidth<1200||innerHeight>innerWidth||matchMedia('(pointer:coarse)').matches||L.querySelector('.scr').offsetWidth/960<.72;
    // B: a short laptop window keeps the laptop, moved right of the caption column, before it falls back to the phone
    const R=document.documentElement,w=()=>L.querySelector('.scr').offsetWidth/960,k=[R.classList.contains('swap-ph'),R.classList.contains('short')];R.classList.remove('swap-ph','short');let m='ph';
    if(innerWidth>=1200&&innerHeight<innerWidth&&!matchMedia('(pointer:coarse)').matches){if(w()>=.72)m='lap';else{R.classList.add('short');if(w()>=.72)m='short';R.classList.remove('short')}}
    R.classList.toggle('swap-ph',k[0]);R.classList.toggle('short',k[1]);this.m=m;return m==='ph'},build(){this.was=this.small();this.sm=this.m;document.documentElement.classList.toggle('swap-ph',this.was);document.documentElement.classList.toggle('short',this.m==='short');lh.innerHTML='';hh.innerHTML='';const m=this.was,all=[C.intro,...C.chapters];
    this.devs=all.map(o=>m?'ph':o.dev);this.items=all.map((o,k)=>{const d=this.devs[k],s=d==='lap'?o.lap:o.phone;return {k,d,el:screen(s,d==='lap'?lh:hh),src:shot(s),f:o.focus&&o.focus[d]}});
    if(C.live){const d=m?'ph':C.live.dev;this.devs.push(d);const el=screen(d==='lap'?{iframe:C.live.lap,alt:C.live.alt,w:C.live.w,h:C.live.h}:{iframe:C.live.src,alt:C.live.alt},d==='lap'?lh:hh);el.classList.add('live');
      // a 4K still of the same screen sits on top until the visitor reaches for it, then the live app underneath takes over
      const lp=d==='lap'?C.live.lposter:C.live.mposter;if(lp){const im=$('img','lpost');im.src='assets/v2/a/'+lp;im.alt='';el.insertBefore(im,el.querySelector('.dim'));crisp(el);const on=()=>{el._on=1;el.classList.add('on')};['pointerenter','pointerdown','focusin'].forEach(e=>el.addEventListener(e,on));el._lp=1}
      this.items.push({k:N+1-.25,d,el,live:true});el._s=()=>FV?FV.s:1}
    this.items[0].el._s=()=>FI?FI.s:1;
    this.items.forEach((it,i)=>{const prev=this.items.slice(0,i).reverse().find(o=>o.d===it.d);it.first=!prev;it.jump=!!prev&&this.devs[Math.ceil(it.k)-1]!==it.d;const nx=this.items.slice(i+1).find(o=>o.d===it.d);it.next=nx&&this.devs[Math.ceil(nx.k)-1]===it.d?nx.k:null;it.after=nx?nx.k:null});
    if(C.fx==='zoom'){const sp=()=>$('i','spot','<b></b><b></b><b></b><b></b><s></s>');this.spots={lap:sp(),ph:sp()};lh.appendChild(this.spots.lap);hh.appendChild(this.spots.ph)}
    if(C.fx==='explode'){this.items.forEach(it=>{if(it.src)new Image().src=it.src});this.xp={};[['lap',bez,lh,XL],['ph',P,hh,XP]].forEach(([d,host,scr,T])=>{host.querySelectorAll('.xpl').forEach(e=>e.remove());const x=$('div','xpl');x.scr=scr;
      x.sets=[0,1].map(()=>T.map(r=>{const e=$('i');e.r=r;Object.assign(e.style,{left:r[0]*100+'%',top:r[1]*100+'%',width:r[2]*100+'%',height:r[3]*100+'%'});x.appendChild(e);return e}));host.appendChild(x);this.xp[d]=x})}
    iframes=[...st.querySelectorAll('iframe')];capH();fitFrames();geo();side();fits()},gs};
  // phones size the device to the room left above the tallest caption
  const capH=()=>{const r=document.documentElement.style;r.setProperty('--capH',Math.max(...(C.rv?caps:[...st.querySelectorAll('.cap,.intro')]).map(e=>e.offsetHeight))+'px');r.setProperty('--capD',Math.max(...[...caps,...(lcap?[lcap]:[]),...(C.brand?[intro]:[])].map(e=>e.offsetHeight+(e===intro?20:0)))+'px')};
  // A: how far right of centre the laptop starts, so it sits beside the opening text at 78% size
  function side(){if(C.side&&SW)SH=C.brand?0:Math.max(0,innerWidth/2-32-S0*.56*SW.L.offsetWidth)}side();addEventListener('resize',side);
  SW.build();document.fonts.ready.then(()=>{capH();geo();fits()});addEventListener('resize',fits);new ResizeObserver(()=>{fits();frame()}).observe(document.querySelector('.hd'));addEventListener('resize',()=>{capH();geo();if(SW.small()!==SW.was||C.rv&&SW.m!==SW.sm){SW.build();frame()}});
}
// only the live screen at the end is clickable, so its "look around" tip is the only one shown
st.addEventListener('load',e=>{const f=e.target;if(f.tagName!=='IFRAME')return;
  // on the laptop the tip would sit on the first customer; the lit menu item and the caption say the same thing. Menu items with no screen behind them are dimmed
  if(f.closest('.sc.live')){try{const d=f.contentDocument,s=d.createElement('style');s.textContent='.ts-tip.ts-side{display:none!important}:is(.nav,.tabs) a:not([href]):not(.on){opacity:.3;cursor:default;pointer-events:none}';d.head.appendChild(s)}catch(_){}return}
  try{const d=f.contentDocument,s=d.createElement('style');s.textContent='.ts-tip{display:none!important}';d.head.appendChild(s);d.querySelectorAll('.ts-hint').forEach(a=>a.classList.remove('ts-hint'))}catch(_){}} ,true);
// the live sample app's menu asks the page to open another screen
addEventListener('message',e=>{const n=e.data&&e.data.tsApp;if(typeof n!=='string'||!/^[a-z]+-[dm]$/.test(n))return;
  st.querySelectorAll('.sc.live iframe').forEach(f=>{if(f.getAttribute('src').endsWith(n.slice(-2)+'.html'))f.src='assets/v2/app/'+n+'.html'})});
// the app is laid out to the screen's own shape, so a phone made shorter by a tall caption never cuts off its bottom tabs
function fitFrames(){iframes.forEach(f=>{const P=f.parentNode,S=f.closest('.scr'),k=P.clientWidth/(+f.dataset.w);f.style.zoom=k;if(S&&S.clientHeight)f.style.height=S.clientHeight/k+'px'})}
addEventListener('resize',fitFrames);
// fonts and caption heights settle after the first fit and change the phone's size, so refit whenever a screen changes size
const fro=new ResizeObserver(()=>fitFrames());st.querySelectorAll('.scr').forEach(s=>fro.observe(s));
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), map=(x,a,b)=>cl((x-a)/(b-a)), ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
// brand openers (options 1 to 6): the laptop or phone is centred and full size from the first moment; each option shows the Top Shelf brand its own way
let BR=null;
if(C.brand&&SW){const R=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches,hl=document.querySelector('.hd .lg'),anims=[],scr=[SW.L,SW.P].map(d=>d.querySelector('.scr'));
  // any scroll, tap or key ends a timed opener at once, so nobody waits on it
  const skip=()=>{R.classList.add('bdone');anims.forEach(a=>{try{a.finish()}catch(_){}})};
  if(!RM&&[1,2,6].includes(C.brand)){['wheel','touchstart','keydown','pointerdown'].forEach(t=>addEventListener(t,skip,{once:true,passive:true}));addEventListener('scroll',()=>{if(scrollY>innerHeight*.03)skip()},{passive:true})}
  // 1: the logo lights up on a dark screen, then flies into the header while the laptop rises into place
  if(C.brand===1&&!RM){const box=$('div','bflash','<i></i><img src="assets/v2/a/logo-full-4k.webp" alt="">');document.body.appendChild(box);const im=box.lastChild,D=2000,ez='cubic-bezier(.65,0,.25,1)';
    const a=im.getBoundingClientRect(),b=hl.getBoundingClientRect(),k=Math.min(b.width/a.width,b.height/a.height)*1.15,dx=b.left+b.width/2-(a.left+a.width/2),dy=b.top+b.height/2-(a.top+a.height/2);
    anims.push(im.animate([{opacity:0,transform:'scale(.9)',filter:'drop-shadow(0 0 0 rgba(201,168,106,0))'},{opacity:1,transform:'scale(1)',filter:'drop-shadow(0 0 34px rgba(201,168,106,.55))',offset:.3},{opacity:1,transform:'scale(1)',filter:'drop-shadow(0 0 18px rgba(201,168,106,.35))',offset:.58},{opacity:0,transform:`translate(${dx}px,${dy}px) scale(${k})`,filter:'drop-shadow(0 0 0 rgba(201,168,106,0))'}],{duration:D,easing:ez}));
    anims.push(box.firstChild.animate([{opacity:1},{opacity:1,offset:.6},{opacity:0,offset:.9},{opacity:0}],{duration:D}));
    anims.push(hl.animate([{opacity:0},{opacity:0,offset:.86},{opacity:1}],{duration:D}));
    anims.push(dev.animate([{opacity:0,translate:'0 70px',scale:.9},{opacity:0,translate:'0 70px',scale:.9,offset:.56},{opacity:1,translate:'0 0',scale:1}],{duration:D,easing:ez}));
    anims.push(intro.animate([{opacity:0},{opacity:0,offset:.7},{opacity:1}],{duration:D}));
    anims[0].onfinish=()=>box.remove()}
  // 2: the screen boots up with the Top Shelf mark and a loading line, then the CRM comes on; 6: a gold light crosses the glass with the mark in its reflection
  if((C.brand===2||C.brand===6)&&!RM)scr.forEach(h=>{const d=$('div',C.brand===2?'boot':'sheen',C.brand===2?`<img src="assets/v2/a/logo-full.webp" alt=""><p></p><b><i></i><em></em></b>`:`<b></b><img src="${MK}" alt="">`);if(C.brand===2)d.querySelector('p').textContent=C.tagline||(intro.querySelector('h1')||{}).textContent||'';h.appendChild(d)});
  // 3: a giant TOP SHELF cut out of a dark sheet; the laptop shows through the letters, and scrolling flies the view through the T
  if(C.brand===3&&!RM&&C.letters){const f=$('div','bfly','<svg width="100%" height="100%"><defs><mask id="bfm" maskUnits="userSpaceOnUse"><rect x="-5%" y="-5%" width="110%" height="110%" fill="#fff"/><g class="bz" fill="#000"></g></mask></defs><rect x="-5%" y="-5%" width="110%" height="110%" fill="#0B0906" mask="url(#bfm)"/><g class="bz bo" fill="none" stroke="#C9A86A" stroke-width="1.5"></g></svg>');st.appendChild(f);
    const gs=[...f.querySelectorAll('.bz')],LT=C.letters,o={x:0,y:0,S:100};
    // the letters are outlines from the page's own font, so they scale without the browser's limit on text size; the zoom centres on the H, where its bar meets the stem
    const lay=()=>{const W=st.clientWidth,H=st.clientHeight,m=mob(),L=m?LT.two:[LT.one],cap=LT.cap,lh=cap*1.3,mw=Math.max(...L.map(l=>l.w)),k=m?Math.min(W*.86/mw,H*.42/(lh*L.length)):Math.min(W*.88/mw,H*.4/cap),cy=m?H*.4:H*.44;
      gs.forEach(g=>{g.removeAttribute('transform');g.innerHTML=L.map((l,i)=>{const rc=cy+(i-(L.length-1)/2)*lh*k,x0=W/2-l.w*k/2;if(l.hx!=null){o.x=x0+l.hx*k;o.y=rc}
        return `<path transform="translate(${x0.toFixed(1)} ${(rc+cap*k/2).toFixed(1)}) scale(${k.toFixed(5)})" d="${l.d}" vector-effect="non-scaling-stroke"/>`}).join('')});
      o.S=Math.max(W,H)*1.6/(LT.stem/2*k)};
    lay();addEventListener('resize',lay);
    BR=p0=>{const z=ease(map(p0,0,.42)),s=Math.pow(o.S,z),t=`translate(${o.x.toFixed(1)} ${o.y.toFixed(1)}) scale(${s.toFixed(3)}) translate(${(-o.x).toFixed(1)} ${(-o.y).toFixed(1)})`;gs.forEach(g=>g.setAttribute('transform',t));gs[1].style.opacity=(1-map(z,0,.35)).toFixed(3);f.style.opacity=(1-map(p0,.38,.46)).toFixed(3);f.style.display=p0>.47?'none':''}}
  // 4: the big logo over a smaller device; the first half screen of scrolling shrinks the logo into the header and grows the device to full size
  if(C.brand===4&&!RM){const lg=$('img','bhand');lg.src='assets/v2/a/logo-full-4k.webp';lg.alt='Top Shelf Business Solutions';lg.style.display='none';st.appendChild(lg);const m={};
    const lay=()=>{dev.style.scale=dev.style.translate=lg.style.transform='';m.on=SW.m==='lap'||mob()&&innerHeight>=740;lg.style.display=m.on?'':'none';hl.style.opacity='';if(!m.on)return;
      const a=lg.getBoundingClientRect(),b=hl.getBoundingClientRect(),r=(SW.was?SW.P:SW.L).getBoundingClientRect(),dv=dev.getBoundingClientRect(),Dc=dv.top+dv.height/2,it=intro.getBoundingClientRect().top;
      m.s=Math.max(.4,Math.min(.62,(it-24-(a.bottom+22))/r.height));m.ty=a.bottom+22-(Dc+(r.top-Dc)*m.s);m.k=Math.min(b.width/a.width,b.height/a.height)*1.15;m.dx=b.left+b.width/2-(a.left+a.width/2);m.dy=b.top+b.height/2-(a.top+a.height/2)};
    document.fonts.ready.then(()=>{lay();frame()});addEventListener('resize',()=>{lay();frame()});
    BR=p0=>{if(!m.on||m.s==null)return;const e=ease(map(p0,0,.5));dev.style.scale=(m.s+(1-m.s)*e).toFixed(4);dev.style.translate=`0 ${(m.ty*(1-e)).toFixed(1)}px`;
      lg.style.transform=`translate(${(m.dx*e).toFixed(1)}px,${(m.dy*e).toFixed(1)}px) scale(${(1+(m.k-1)*e).toFixed(4)})`;lg.style.opacity=(1-map(e,.86,1)).toFixed(3);hl.style.opacity=map(e,.86,1).toFixed(3)}}
}
function frame(){
  const r=vt.getBoundingClientRect(),vh=innerHeight,p0=cl(-r.top/(vh*SC),0,N+(C.rv?1.55:1.2)),p=p0+(C.lead||0)*map(p0,0,.5);
  // opening: mark scales through the frame, intro copy lifts away
  const z=ease(map(p,.15,1));
  mk.style.transform=`translate(-45.9%,-50%) scale(${1+z*17}) rotate(${-4+z*10}deg)`;
  mk.style.opacity=1-map(p,.8,1.05);
  intro.style.opacity=1-map(p0,C.rv?.04:.08,C.center&&mob()?C.rv?.22:.25:C.rv?.28:.4);if(!C.rv)ctas.style.opacity=intro.style.opacity;
  intro.style.transform=`translateY(${-map(p0,0,.4)*(C.rv&&mob()?0:40)}px)`;
  // desktop with the logo: the opening block slides off to the left at the giant words' speed instead of fading
  // B and C: the logo opening sits alone in the middle, slides off left with the giant words' speed, and the centred laptop comes in behind it
  // A: the opening text sits left of the laptop; on scroll the text fades and lifts like the captions while the laptop glides from the right into the middle
  if(C.center&&C.side){const sh=SW&&SW.m==='short',on=!(SW&&SW.was)&&!sh,e=ease(map(p0,C.rv?.08:.1,C.rv?.58:.75)),dy=C.rv&&on&&!C.brand?(1-e)*(parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--capD'))/2+18):0;
    dev.style.left=on?`calc(50% + ${((1-e)*SH).toFixed(1)}px)`:'';if(C.rv)dev.style.marginTop=(dy+(SW&&SW.my||0)).toFixed(4)+'px';if(C.brand&&on)intro.style.transform=`translateY(${(map(p0,0,.4)*24).toFixed(1)}px)`;else if(on||sh)intro.style.transform=`translateY(calc(-50% + ${(dy-map(p0,0,.4)*40).toFixed(1)}px))`}
  else if(C.center){const on=!(SW&&SW.was);dev.style.opacity=on?map(p,.42,.72):'';if(on){intro.style.opacity=1-map(p,.28,.44);intro.style.transform=`translate(calc(-50% - ${Math.min(p,.7)*86}vw),-50%)`}}
  else if(C.intro.logo&&!(SW&&SW.was)){intro.style.opacity=1-map(p,.5,.6);intro.style.transform=`translateX(${-Math.min(p,.7)*86}vw)`}
  // backgrounds and ink
  let ink=C.intro.ink;
  bgs.forEach((b,i)=>{if(!i)return;const o=map(p,i-.12,i+.02);b.style.opacity=o;if(o>.5)ink=C.chapters[i-1].ink});
  let hb=C.intro.bg;bgs.forEach((b,i)=>{if(i&&+b.style.opacity>.5)hb=C.chapters[i-1].bg});document.documentElement.style.setProperty('--hdbg',hb);document.documentElement.toggleAttribute('data-lightbg',parseInt(ink.slice(1,3),16)<100);st.style.setProperty('--ink',ink);st.style.color=ink;document.documentElement.style.setProperty('--ink',ink);
  // names travel right to left across their chapter
  // each word glides in, rests centred (fully inside the window) while its step is read, then glides out
  nms.forEach((n,i)=>{const t=p-(i+1),x=1-ease(map(t,-.14,.02))-ease(map(t,.55,.86));n.style.transform=`translate(calc(-50% + ${(x*(mob()?60:50)).toFixed(2)}vw),-50%)`;n.style.opacity=t>-.12&&t<.86?Math.min(map(t,-.12,.02),1-map(t,.72,.86)):0});
  // screens slide up inside the device, the old one dims under it
  const step=(arr,extra)=>arr.forEach((s,i)=>{if(!i)return;const t=p-i;const y=1-ease(map(t,-.22,0));s.style.transform=`translateY(${y*100}%)`});
  const dimmer=arr=>arr.forEach((s,i)=>{const nt=p-(i+1);s.querySelector('.dim').style.opacity=.55*ease(map(nt,-.22,0))});
  if(SW){
    // a = the device on show; during a turn a goes out edge-on while b comes in, cross-fading over the few degrees around edge-on
    let a=SW.devs[0],b=null,s=0;
    for(let k=1;k<SW.devs.length;k++){if(SW.devs[k]===SW.devs[k-1])continue;const t=ease(map(p,k-.32,k+.04));if(t<=0)break;if(t>=1){a=SW.devs[k];continue}a=SW.devs[k-1];b=SW.devs[k];s=t;break}
    // the idle sway turns the device itself here (gentler on the laptop, whose deep deck swings out), and the fit below allows for it
    // the sway eases out on every screen drawn live from the sample app (not just the last one), for the whole time it is on screen (it fades or slides in from k-.22 and is covered by k+1): a turned device resamples its text and blurs it, even on 4K stills and videos
    const FL=(C.side&&C.live?1-ease(map(p,N+.5,N+.75)):1)*SW.items.reduce((f,it)=>!it.live&&it.el.querySelector('iframe,img,video')?f*ease(map(Math.abs(p-(it.k+.39)),.61,1.1)):f,1),g=SW.g,solo=SW.was,ry=Math.sin(p*1.7)*6*FL,rx=(2-Math.cos(p*1.1)*2)*FL;
    // where a device's corners land on screen: its own turn about pz and scale, then the tilt's lean, then the perspective
    const ext=(lap,ang,sc,lean)=>{const hx=lap?g.lw/2:g.pw/2,pz=lap?g.D/2:solo?-g.T/2:-g.D/2,cy=lap?0:g.pt,h2=(lap?g.lh:g.ph)/2,Pp=g.P;
      const pts=lap?[[1,-h2,0],[1,h2-10,0],[1,h2,g.D]]:[[1,-h2,0],[1,h2,0],[1,-h2,-g.T],[1,h2,-g.T]];
      const r=ang*Math.PI/180,sn=Math.sin(r),cs=Math.cos(r),qs=Math.sin(lean*Math.PI/180),qc=Math.cos(lean*Math.PI/180);let X=0,T=1e9,B=-1e9,mn=1e9,mx=-1e9;
      for(const[,y,z]of pts)for(const x of[-hx,hx]){const x1=sc*(x*cs+(z-pz)*sn),zr=sc*(-x*sn+(z-pz)*cs),y1=sc*y,y2=cy+y1*qc-zr*qs,z2=pz+y1*qs+zr*qc,f=Pp/(Pp-z2),yp=g.oy+(y2-g.oy)*f;
        X=Math.max(X,Math.abs(x1)*f);mn=Math.min(mn,x1*f);mx=Math.max(mx,x1*f);T=Math.min(T,yp);B=Math.max(B,yp)}return[X,T,B,mn,mx]};
    // tr is the turn alone (no sway). The laptop leans forward only while it turns, so the keyboard is seen from above;
    // head-on it is level, the deck is edge-on and it looks exactly like the approved Laptop C
    const pose=(d,ang,fo,tr)=>{const lap=d==='lap',el=lap?SW.L:SW.P;el.style.visibility=fo>0?'visible':'hidden';if(fo<=0)return null;
      // the laptop turns about the middle of its footprint; in the laptop story the phone turns about a point half a deck behind it,
      // so the phone's edge appears where the lid's edge was when they swap edge-on
      const pz=lap?g.D/2:solo?-g.T/2:-g.D/2,own=ext(lap,0,1,0),wx=lap||solo?own[0]:ext(true,0,1,0)[0];
      // largest scale that keeps it inside the laptop's resting width and its own resting top and bottom
      const lean=lap?-12*Math.abs(Math.sin(tr*Math.PI/180)):rx,ok=sc=>{const[X,T,B]=ext(lap,ang,sc,lean);return X<=wx+.5&&T>=own[1]-.5&&B<=own[2]+.5};
      let sc=1;if(!ok(1)){let lo=.3,hi=1;for(let i=0;i<11;i++){const m=(lo+hi)/2;if(ok(m))lo=m;else hi=m}sc=lo}
      // at rest it is a plain whole-pixel shift, so the screen is drawn at full sharpness instead of as a 3D texture
      const flat=Math.abs(ang)<1e-3&&Math.abs(lean)<1e-3&&sc===1;el.classList.toggle('flat',flat);(el._dv||(el._dv=el.closest('.dev'))).style.perspective=flat?'none':g.P+'px';
      // flat: no perspective (on a GPU it redraws the whole device resampled), the screen sits on whole device pixels, so the live sample screens draw 1:1 instead of resampled soft
      if(flat){const bx=-(lap?g.W:g.pw)/2,by=-(lap?g.lh:g.ph)/2;if(el._sp!==p||el._sf!==SW.fs){el._sp=p;el._sf=SW.fs;requestAnimationFrame(frame)}if(el._fl){const r=el.querySelector('.scr').getBoundingClientRect(),o=el._dv.getBoundingClientRect(),d=devicePixelRatio||1,S=SW.fs||1,sn=v=>Math.round(v*d)/d-v,nx=r.left-S*el._tx+sn(o.left),ny=r.top-S*el._ty+sn(o.top);el._tx=(Math.round((nx+S*bx)*d)/d-nx)/S;el._ty=(Math.round((ny+S*by)*d)/d-ny)/S}else{el._tx=Math.round(bx);el._ty=Math.round(by);requestAnimationFrame(frame)}el.style.transform=`translate(${el._tx}px,${el._ty}px)`;
        // with no lens the base would draw at its 3D size; shift it to where the lens put it so the approved base looks the same
        if(lap){const B=el._b||(el._b=el.querySelector('.base')),br=B.getBoundingClientRect(),dr=el._dv.getBoundingClientRect(),q=g.D/(g.P-g.D),cx=br.left+br.width/2-(el._bx||0),cy=br.top+br.height/2-(el._by||0);const nbx=(cx-dr.left)*q,nby=(cy-dr.top-g.oy)*q;if(el._pp!==p||Math.abs(nbx-(el._bx||0))+Math.abs(nby-(el._by||0))>.05){el._pp=p;requestAnimationFrame(frame)}el._bx=nbx;el._by=nby;el.style.setProperty('--bx',el._bx.toFixed(2)+'px');el.style.setProperty('--by',el._by.toFixed(2)+'px')}}
      else el.style.transform=`translate(-50%,-50%) translateZ(${pz}px) rotateX(${lean.toFixed(2)}deg) rotateY(${ang}deg) scale3d(${sc},${sc},${sc}) translateZ(${-pz}px)`;el._fl=flat;
      // light from the upper left front: the side facing it brightens, the screen darkens and catches a glare as it turns away
      const r=ang*Math.PI/180,sn=Math.sin(r),cs=Math.cos(r),sa=Math.abs(sn),sd=ang>0?.45*Math.abs(cs)+.82*sa:-.45*Math.abs(cs)+.82*sa,fr=.82*cs-.45*sn;
      // only write what changed: a changed variable restyles the whole model
      const v=el.__v||(el.__v={gl:el.querySelector('.glare')}),set=(k,x)=>{if(v[k]!==x){v[k]=x;el.style.setProperty(k,x)}};
      set('--fo',fo.toFixed(2));set('--el',(.55+.8*Math.max(0,sd)).toFixed(2));
      v.gl.firstChild.style.opacity=(Math.max(0,1-fr/.82)*.4).toFixed(3);v.gl.lastChild.style.opacity=sa.toFixed(3);v.gl.lastChild.style.transform=`translateX(${(ang/90*110).toFixed(1)}%)`;
      const e=ext(lap,ang,sc,lean);if(lap)set('--ds',Math.min(1,Math.abs(Math.sin(tr*Math.PI/180))*5).toFixed(2));
      return {w:e[4]-e[3],x:(e[3]+e[4])/2,top:(lap?g.lh/2:g.pt+g.ph/2)+6,o:.5*sa*fo}};
    let sh;
    const sw=d=>d==='lap'?ry*.42:ry;
    if(!b){pose(a==='lap'?'ph':'lap',0,0,0);sh=pose(a,sw(a),1,0)}
    else{const fa=1-map(s,.49,.51),fb=map(s,.49,.51),ra=pose(a,s*180+sw(a),fa,s*180),rb=pose(b,-180+s*180+sw(b),fb,s*180-180);sh=fa>=fb?ra:rb}
    SW.gs.style.cssText=`left:${sh.x.toFixed(1)}px;width:${sh.w}px;top:${sh.top}px;opacity:${sh.o.toFixed(3)}`;
    const zs={lap:[0],ph:[0]},xpd=C.fx==='explode';
    SW.items.forEach(it=>{const t=p-it.k;let y=it.first?0:it.jump?(t>-.32?0:1):xpd&&!it.live?(t>=-.125?0:1):C.rv?0:1-ease(map(t,-.22,0)),tr=`translateY(${y*100}%)`;if(C.rv)it.el.style.opacity=Math.min(it.first||it.jump?1:map(t,-.07,-.04),it.next!=null?1-map(p-it.next,-.1,-.07):it.after!=null&&p-it.after>-.32?0:1).toFixed(3);   // the old screen is gone before the new one appears: never two at once
      // B: the view pushes in on the step's detail inside the screen, then pulls back out; the spotlight dims the rest
      if(C.fx==='zoom'&&it.f){const e=ease(map(t,.12,.38))*(1-ease(map(t,.62,.82)));if(e>0){const W=it.el.offsetWidth,H=it.el.offsetHeight,[fx,fy,fw,fh]=it.f,Z=Math.min(2.2,Math.max(1,Math.min(.96/fw,.5/fh))),s=1+(Z-1)*e,cx=fx+fw/2,cy=fy+fh/2;
        const tx=Math.min(0,Math.max(W*(1-s),cx*W+(W/2-cx*W)*e-s*cx*W)),ty=Math.min(0,Math.max(H*(1-s),cy*H+(H/2-cy*H)*e-s*cy*H));
        tr+=` translate(${tx.toFixed(1)}px,${ty.toFixed(1)}px) scale(${s.toFixed(4)})`;if(e>zs[it.d][0])zs[it.d]=[e,tx+s*fx*W,ty+s*fy*H,s*fw*W,s*fh*H]}}
      it.el.style.transform=tr;
      it.el.querySelector('.dim').style.opacity=it.next==null||xpd||C.rv?0:.55*ease(map(p-it.next,-.22,0));
      if(it.live){it.el.querySelector('iframe').tabIndex=t>0?0:-1;
        // the still hands over to the live app once the device has stopped moving, so the first tap already lands in the app
        if(it.el._lp)it.el.classList.toggle('on',!!it.el._on||t>.12&&!!it.el.closest('.flat'));it.el.style.pointerEvents=t>0?'auto':'none';hint.style.opacity=map(t,0,.12);if(lcap){const o=t>=-.045?1:0;lcap.style.opacity=o;lcap.classList.toggle('capon',!!o);if(C.rv)ctas.style.opacity=o}}});
    // the dim is four panels round the detail, moved by transform only, so nothing repaints as it zooms
    if(SW.spots)['lap','ph'].forEach(d=>{const z=zs[d],sp=SW.spots[d];sp.style.opacity=z[0].toFixed(3);if(!(z[0]>0))return;
      const x=z[1]-6,y=z[2]-6,w=z[3]+12,h=z[4]+12,W=sp.W,H=sp.H,k=(h/H).toFixed(4),[a,b,c,e]=sp.children,r=sp.lastChild;
      a.style.transform=`translateY(${(y-H).toFixed(1)}px)`;b.style.transform=`translateY(${(y+h).toFixed(1)}px)`;
      c.style.transform=`translate(${(x-W).toFixed(1)}px,${y.toFixed(1)}px) scaleY(${k})`;e.style.transform=`translate(${(x+w).toFixed(1)}px,${y.toFixed(1)}px) scaleY(${k})`;
      Object.assign(r.style,{transform:`translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`,width:w+'px',height:h+'px'})});
    // C: between steps the screen comes apart into its layers, they swap to the next screen mid-flight and close back up
    if(SW.xp){const x=SW.xp[SW.was?'ph':'lap'],o=SW.xp[SW.was?'lap':'ph'];o.style.opacity=0;o.scr.style.opacity='';let k=0,u=0;for(let j=1;j<=N;j++){const v=(p-(j-.35))/.45;if(v>0&&v<1){k=j;u=v;break}}
      if(!k){x.style.opacity=0;x.scr.style.opacity=''}else{const e=Math.sin(Math.PI*u),cf=map(u,.47,.53);x.scr.style.opacity=(1-.85*Math.min(1,e*2.5)).toFixed(3);x.style.opacity=Math.min(map(u,0,.05),1-map(u,.95,1));const zf=1+(x.W/2*.276+x.H/2*.105+6)*e;x.style.transform=`translateZ(${zf.toFixed(1)}px) scale(${((SW.g.P-zf)/SW.g.P*(1-.04*e)).toFixed(4)}) rotateY(${(-16*e).toFixed(2)}deg) rotateX(${(-6*e).toFixed(2)}deg)`;
        x.sets.forEach((set,j)=>{const src=SW.items[k-1+j].src;set.forEach(el=>{const r=el.r;if(el.__s!==src){el.__s=src;el.style.backgroundImage=`url(${src})`}el.style.opacity=(j?cf:1-cf).toFixed(3);el.style.transform=`translate3d(${(r[4]*x.W*e).toFixed(1)}px,${(r[5]*x.H*e).toFixed(1)}px,${(r[6]*e).toFixed(1)}px)`})})}}
  }else{step(lapS);step(phS);dimmer(lapS);dimmer(phS)}
  // live app at the end (phone concept)
  if(C.live&&!SW){const t=p-(N+1)+.25;const live=phS[phS.length-1];live.classList.add('live');live.style.transform=`translateY(${(1-ease(map(t,-.22,0)))*100}%)`;live.querySelector('iframe').tabIndex=t>0?0:-1;live.style.pointerEvents=t>0?'auto':'none';hint.style.opacity=map(t,0,.12)}
  // captions
  // they change on a clock, together with the picture and the step name on the line, so stopping between two steps never leaves one half faded
  caps.forEach((c,i)=>{const t=p-(i+1);const o=t>=-.1&&t<(i===N-1&&lcap?.705:.9)?1:0;c.style.opacity=o;c.classList.toggle('capon',!!o);if(gos[i]){gos[i].style.opacity=o;gos[i].style.pointerEvents=o>.5?'auto':'none'}});
  // device life: a slow turn and a lift at the start
  const ry=Math.sin(p*1.7)*6,rx=2-Math.cos(p*1.1)*2;let fy=0,fs=1;if(FI){const e1=ease(map(p0,.24,.55)),eL=FV?ease(map(p-(N+.75),-.05,.12)):0;let cy=FC[0].y;for(let i=1;i<FC.length;i++)cy+=(FC[i].y-FC[i-1].y)*ease(map(p,i+.78,i+1));fs=FI.s+(1-FI.s)*e1;fy=FI.y+(cy-FI.y)*e1;if(eL>0){fs=1+(FV.s-1)*eL;fy=cy+(FV.y-cy)*eL}}
  if(SW)SW.fs=+fs.toFixed(4);
  tilt.style.transform=`rotateY(${SW?0:ry}deg) rotateX(${SW?0:rx}deg) translateY(${Math.round((FI?0:1-map(p0,0,.6))*.02*innerHeight*devicePixelRatio)/devicePixelRatio}px)${C.center&&SW&&!SW.was&&SW.m!=='short'?` scale(${(C.side?S0+(1-S0)*ease(map(p0,C.rv?.08:.1,C.rv?.58:.75)):.94+.06*map(p,.3,.75)).toFixed(4)})`:''}${FI?` translateY(${Math.round(fy*devicePixelRatio)/devicePixelRatio}px) scale(${fs.toFixed(4)})`:''}`;
  const prog=Math.min(1,p/(N+1));pg.firstChild.style.width=prog*100+'%';ph.style.left=`calc(32px + (100% - 154px)*${prog})`;if(mob())ph.style.left=`calc(18px + (100% - 106px)*${prog})`;
  if(segs){const a=C.chapters.findIndex((c,i)=>{const t=p-(i+1);return t>=-.1&&t<(i===N-1&&lcap?.705:.9)}),W=segs.clientWidth;
    segL.forEach((s,i)=>{s.classList.toggle('on',i===a);let x=(i+1.5)/(N+1)*W;if(mob()&&i===a){const hw=s.offsetWidth/2;x=Math.min(W-hw,Math.max(hw,x))}s.style.left=x+'px'})}
  // B: only the step on show plays its recording, from the start, and stops on its last frame; the next ones load a screen ahead
  if(C.rv&&SW){const a=C.chapters.findIndex((c,i)=>{const t=p-(i+1);return t>=-.1&&t<.9})+1;SW.items.forEach(it=>{const v=it.el.querySelector('video');if(!v)return;
    if(it.k-p<1.3&&it.k-p>-1&&v.preload!=='auto')v.preload='auto';
    if(it.k===a&&!window.STILL){if(!v.__on){v.__on=1;try{v.currentTime=0}catch(_){}}if(v.paused&&!v.ended)v.play().catch(()=>{})}else{v.__on=0;if(!v.paused)v.pause()}})}
  // faded text never catches clicks meant for the app under it
  if(C.rv||C.clickfix)[intro,ctas,...caps,lcap].forEach(e=>{if(e)e.style.pointerEvents=+e.style.opacity>.05?'':'none'});
  if(BR)BR(p0);
  // play only the video on screen
  if(!C.rv)st.querySelectorAll('video').forEach(v=>{const s=v.closest('.sc');const on=getComputedStyle(s).transform==='none'||s.style.transform==='translateY(0%)';if(on&&v.paused&&!window.STILL)v.play().catch(()=>{});if(!on&&!v.paused)v.pause()});
}
addEventListener('scroll',()=>requestAnimationFrame(frame),{passive:true});addEventListener('resize',frame);
fitFrames();frame();window.heroFrame=()=>{fitFrames();frame()};
})();
