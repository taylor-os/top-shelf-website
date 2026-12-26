/* The Google review link maker: a Place ID or a link goes in, a review link, a code to scan and a card to print come out.
   Everything happens on this page. Nothing typed here is sent anywhere. */
(()=>{
// QR code, text as bytes, medium error correction, versions 1 to 10 (up to 213 characters).
const EC=[[10,1,16],[16,1,28],[26,1,44],[18,2,32],[24,2,43],[16,4,27],[18,4,31],[22,2,38,2],[22,3,36,2],[26,4,43,1]],AL=[[],[6,18],[6,22],[6,26],[6,30],[6,34],[6,22,38],[6,24,42],[6,26,46],[6,28,50]];
const X=[],LG=[];for(let i=0,v=1;i<255;i++){X[i]=v;LG[v]=i;v<<=1;if(v>255)v^=285}const mul=(a,b)=>a&&b?X[(LG[a]+LG[b])%255]:0;
const rs=(d,n)=>{let g=[1];for(let i=0;i<n;i++){const r=Array(g.length+1).fill(0);g.forEach((c,j)=>{r[j]^=c;r[j+1]^=mul(c,X[i])});g=r}
 const m=[...d,...Array(n).fill(0)];d.forEach((_,i)=>{const c=m[i];if(c)g.forEach((q,j)=>m[i+j]^=mul(q,c))});return m.slice(d.length)};
function qr(text){const by=[...new TextEncoder().encode(text)];let v=0,cap;
 for(;v<10;v++){const[,a,k,b=0]=EC[v];cap=a*k+b*(k+1);if(by.length+(v>8?3:2)<=cap)break}if(v>9)throw Error('too long');
 const[n,b1,k1,b2=0]=EC[v],V=v+1,S=17+4*V,bits=[],put=(x,l)=>{for(let i=l-1;i>=0;i--)bits.push(x>>i&1)};
 put(4,4);put(by.length,V>9?16:8);by.forEach(x=>put(x,8));put(0,Math.min(4,cap*8-bits.length));while(bits.length%8)bits.push(0);
 const dat=[];for(let i=0;i<bits.length;i+=8)dat.push(parseInt(bits.slice(i,i+8).join(''),2));for(let i=0;dat.length<cap;i++)dat.push(i%2?17:236);
 const bl=[];let at=0;for(let i=0;i<b1+b2;i++){const k=k1+(i>=b1?1:0);bl.push(dat.slice(at,at+=k))}const ec=bl.map(d=>rs(d,n)),out=[];
 for(let i=0;i<k1+1;i++)bl.forEach(d=>i<d.length&&out.push(d[i]));for(let i=0;i<n;i++)ec.forEach(d=>out.push(d[i]));
 const M=Array.from({length:S},()=>Array(S).fill(0)),F=Array.from({length:S},()=>Array(S).fill(0)),set=(r,c,x)=>{if(r>=0&&c>=0&&r<S&&c<S){M[r][c]=x?1:0;F[r][c]=1}};
 for(const[r,c]of[[3,3],[3,S-4],[S-4,3]])for(let y=-4;y<=4;y++)for(let x=-4;x<=4;x++){const d=Math.max(Math.abs(x),Math.abs(y));set(r+y,c+x,d!==2&&d!==4)}
 for(let i=8;i<S-8;i++){set(6,i,i%2===0);set(i,6,i%2===0)}
 const A=AL[v];A.forEach(r=>A.forEach(c=>{if(F[r][c]&&!(r===6||c===6)||r===6&&(c===6||c===S-7)||c===6&&r===S-7)return;for(let y=-2;y<=2;y++)for(let x=-2;x<=2;x++)set(r+y,c+x,Math.max(Math.abs(x),Math.abs(y))!==1)}));
 const fmt=m=>{let d=m,r=d;for(let i=0;i<10;i++)r=r<<1^(r>>9)*1335;const f=(d<<10|r)^21522,g=i=>f>>i&1;
  for(let i=0;i<=5;i++)set(i,8,g(i));set(7,8,g(6));set(8,8,g(7));set(8,7,g(8));for(let i=9;i<15;i++)set(8,14-i,g(i));for(let i=0;i<8;i++)set(8,S-1-i,g(i));for(let i=8;i<15;i++)set(S-15+i,8,g(i));set(S-8,8,1)};
 fmt(0);if(V>6){let r=V;for(let i=0;i<12;i++)r=r<<1^(r>>11)*7973;const f=V<<12|r;for(let i=0;i<18;i++){const x=S-11+i%3,y=i/3|0;set(y,x,f>>i&1);set(x,y,f>>i&1)}}
 let i=0;for(let c=S-1;c>0;c-=2){if(c===6)c=5;for(let k=0;k<S;k++)for(let j=0;j<2;j++){const x=c-j,y=(c+1&2)===0?S-1-k:k;if(!F[y][x]){M[y][x]=i<out.length*8?out[i>>3]>>7-(i&7)&1:0;i++}}}
 const mk=[(y,x)=>(x+y)%2,(y)=>y%2,(y,x)=>x%3,(y,x)=>(x+y)%3,(y,x)=>((x/3|0)+(y/2|0))%2,(y,x)=>x*y%2+x*y%3,(y,x)=>(x*y%2+x*y%3)%2,(y,x)=>((x+y)%2+x*y%3)%2],base=M.map(r=>[...r]);
 let best=1e9,pick=0;const lay=m=>{for(let y=0;y<S;y++)for(let x=0;x<S;x++)M[y][x]=F[y][x]?M[y][x]:base[y][x]^(mk[m](y,x)===0?1:0);fmt(m)};
 for(let m=0;m<8;m++){lay(m);let p=0,dk=0;for(let y=0;y<S;y++){let a=1,b=1;for(let x=0;x<S;x++){dk+=M[y][x];if(x){a=M[y][x]===M[y][x-1]?a+1:1;b=M[x][y]===M[x-1][y]?b+1:1;p+=(a===5)*3+(a>5)+(b===5)*3+(b>5);if(y&&M[y][x]===M[y-1][x]&&M[y][x]===M[y][x-1]&&M[y][x]===M[y-1][x-1])p+=3}}}
  p+=Math.floor(Math.abs(dk*20-S*S*10)/(S*S))*10;if(p<best)best=p,pick=m}lay(pick);return M}
const svg=M=>{const n=M.length+8;let d='';M.forEach((r,y)=>r.forEach((c,x)=>{if(c)d+=`M${x+4} ${y+4}h1v1h-1z`}));return`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${n} ${n}" shape-rendering="crispEdges" role="img" aria-label="Code that opens the review link"><path fill="#fff" d="M0 0h${n}v${n}H0z"/><path fill="#0d1722" d="${d}"/></svg>`};
// a Place ID, or one of the links Google gives an owner
function link(v){v=v.trim();if(/^[A-Za-z0-9_-]{20,}$/.test(v))return'https://search.google.com/local/writereview?placeid='+v;
 try{const u=new URL(/^https?:/i.test(v)?v:'https://'+v),h=u.hostname.replace(/^www\./,'');if(u.protocol==='https:'&&(h==='g.page'||h==='g.co'||h==='maps.app.goo.gl'||h==='search.google.com'||h==='google.com'&&/^\/(maps|search)/.test(u.pathname)))return u.href}catch{}return''}
document.querySelectorAll('.s-rev').forEach(E=>{const q=s=>E.querySelector(s),I=q('.id'),B=q('.bz'),L=q('.ln'),Q=q('.qr'),er=q('.er');
 const go=()=>{const u=link(I.value),n=B.value.trim()||'us';E.querySelectorAll('.nm').forEach(x=>x.textContent=n);let bad='';
  if(I.value.trim()&&!u)bad='That doesn’t look like a Place ID or a Google link. A Place ID is a long mix of letters and numbers, usually starting with ChIJ.';
  let M;if(u)try{M=qr(u)}catch{bad='That link is too long to make a clean code. Use the short one from your Business Profile, or the Place ID.'}
  er.textContent=bad;E.classList.toggle('on',!!M);if(!M)return;L.textContent=u;L.href=u;Q.innerHTML=svg(M);q('.ms').textContent=`Thanks for choosing ${n}. If you have a minute, a Google review helps the next person find us: ${u}`};
 I.addEventListener('input',go);B.addEventListener('input',go);
 E.addEventListener('click',e=>{const b=e.target.closest('[data-do]');if(!b)return;const d=b.dataset.do;
  if(d==='print')return print();
  if(d==='save'){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([Q.innerHTML],{type:'image/svg+xml'}));a.download='google-review-code.svg';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1e3);return}
  navigator.clipboard?.writeText(q(d==='link'?'.ln':'.ms').textContent).then(()=>{const o=b.textContent;b.textContent='Copied';setTimeout(()=>b.textContent=o,1500)},()=>{})});
 go()});
})();
