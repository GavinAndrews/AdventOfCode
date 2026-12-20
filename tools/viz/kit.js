// ---- kit: shared helpers (same in every day's page)
const $=id=>document.getElementById(id);
const fmt=n=>typeof n==='number'?n.toLocaleString('en-GB'):String(n);
const PAL=['#338ced','#e76624','#00a888','#d28e05','#e24d8b','#0aac23'];
const COL={bg:'#141110',surf:'#181412',edge:'#3a322e',ink:'#f0ebe7',mute:'#a89d95',grid:'#2b2420',teal:'#38b39b',orange:'#f0602f'};
const hex2rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const mix=(a,b,t)=>{const A=hex2rgb(a),B=hex2rgb(b);return '#'+A.map((v,i)=>Math.round(v+(B[i]-v)*t).toString(16).padStart(2,'0')).join('');};
const esc=s=>String(s).replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
// A canvas filling a .fig element, redrawn when its size changes.
function Fig(id,draw){
  const el=$(id),cv=el.querySelector('canvas')||el.appendChild(document.createElement('canvas')),ctx=cv.getContext('2d');
  const f={el,cv,ctx,w:0,h:0,dpr:1,draw,key:''};
  f.size=()=>{const k=[el.clientWidth,el.clientHeight,devicePixelRatio].join();if(k===f.key)return false;f.key=k;
    f.dpr=devicePixelRatio||1;f.w=el.clientWidth;f.h=el.clientHeight;cv.width=Math.round(f.w*f.dpr);cv.height=Math.round(f.h*f.dpr);return true;};
  f.redraw=()=>{if(!f.w)f.size();ctx.setTransform(f.dpr,0,0,f.dpr,0,0);ctx.fillStyle=COL.surf;ctx.fillRect(0,0,f.w,f.h);f.draw&&f.draw(ctx,f.w,f.h);};
  new ResizeObserver(()=>requestAnimationFrame(()=>{if(f.size())f.redraw();})).observe(el);
  f.size();return f;
}
// Segmented buttons: seg('dataSeg',[['example','Example'],...],key,onpick)
function seg(id,opts,initial,onpick){
  const el=$(id);el.innerHTML='';const bs={};
  for(const [k,label] of opts){const b=document.createElement('button');b.type='button';b.textContent=label;b.onclick=()=>{pick(k);onpick(k);};el.appendChild(b);bs[k]=b;}
  const pick=k=>{for(const j in bs)bs[j].setAttribute('aria-pressed',j===String(k));};pick(initial);return pick;
}
// Play button + range slider over frames 0..n.
function Player(onset,{play='play',step='step',delay=()=>60,stride=()=>1}={}){
  const P={n:0,k:0,on:false,t:0};
  P.set=k=>{P.k=Math.max(0,Math.min(P.n,k));$(step).value=P.k;onset(P.k);};
  P.reset=(n,k=0)=>{P.stop();P.n=n;$(step).max=n;P.set(k);};
  const tick=()=>{if(P.k>=P.n){P.stop();return;}P.set(P.k+stride(P.k));P.t=setTimeout(tick,delay(P.k));};
  P.start=()=>{if(P.k>=P.n)P.set(0);P.on=true;$(play).textContent='Pause';P.t=setTimeout(tick,200);};
  P.stop=()=>{P.on=false;clearTimeout(P.t);$(play).textContent='Play';};
  $(play).onclick=()=>P.on?P.stop():P.start();
  $(step).oninput=e=>{P.stop();P.set(+e.target.value);};
  return P;
}
// Tooltip.
const TIP=(()=>{const d=document.createElement('div');d.className='tip';document.body.appendChild(d);
  return {show(e,html){d.innerHTML=html;d.style.display='block';const r=d.getBoundingClientRect();
    let x=e.clientX+14,y=e.clientY+14;if(x+r.width>innerWidth-8)x=e.clientX-r.width-14;if(y+r.height>innerHeight-8)y=e.clientY-r.height-14;d.style.left=x+'px';d.style.top=y+'px';},
    hide(){d.style.display='none';}};})();
// Fit a W x H grid of cells into a w x h box; returns {cell,x0,y0}.
function fitGrid(w,h,W,H,pad=8,dpr=1){const cell=Math.max(.2,Math.min((w-2*pad)/W,(h-2*pad)/H));const c=cell>=2?Math.floor(cell*dpr)/dpr:cell;
  return {cell:c,x0:Math.floor((w-W*c)/2),y0:Math.floor((h-H*c)/2)};}
// Paint a W x H grid with rgb(i) -> [r,g,b] (or null for background), crisp.
const _off=document.createElement('canvas');
function paintGrid(ctx,W,H,rgb,g){const o=_off;o.width=W;o.height=H;const ox=o.getContext('2d'),img=ox.createImageData(W,H),bg=hex2rgb(COL.surf);
  for(let i=0;i<W*H;i++){const c=rgb(i)||bg;img.data[i*4]=c[0];img.data[i*4+1]=c[1];img.data[i*4+2]=c[2];img.data[i*4+3]=255;}
  ox.putImageData(img,0,0);ctx.imageSmoothingEnabled=false;ctx.drawImage(o,g.x0,g.y0,W*(g.cw||g.cell),H*(g.ch||g.cell));}
// Line chart. series: [{v:[...],color,label}] ; opts {x0:1, mark:k, ylab, xlab, log, bars}
function chart(ctx,w,h,series,o={}){
  const L=o.L||56,R=12,T=12,B=28,n=Math.max(...series.map(s=>s.v.length)),x0=o.x0??0;
  let lo=o.min??0,hi=o.max??series.reduce((m,s)=>s.v.reduce((a,b)=>b>a?b:a,m),-Infinity);
  if(o.min===undefined){lo=Math.min(0,series.reduce((m,s)=>s.v.reduce((a,b)=>b<a?b:a,m),Infinity));}
  if(hi===lo)hi=lo+1;
  const tr=o.log?v=>Math.log10(Math.max(1,v)):v=>v,TL=tr(o.log?1:lo),TH=tr(hi);
  const X=k=>L+(w-L-R)*(n<=1?.5:(o.bars?(k+.5)/n:k/(n-1))),Y=v=>h-B-(h-T-B)*(tr(v)-TL)/(TH-TL);
  ctx.font='12px Barlow,sans-serif';ctx.fillStyle=COL.mute;ctx.textAlign='right';ctx.textBaseline='middle';ctx.lineWidth=1;
  const ticks=o.log?Array.from({length:Math.floor(TH/Math.ceil(TH/5))+1},(_,i)=>10**(i*Math.ceil(TH/5))):[lo,hi-lo>20?Math.round((lo+hi)/2):(lo+hi)/2,hi];
  for(const t of ticks){ctx.strokeStyle=COL.grid;ctx.beginPath();ctx.moveTo(L,Y(t));ctx.lineTo(w-R,Y(t));ctx.stroke();ctx.fillText(short(t),L-6,Y(t));}
  ctx.textAlign='center';const every=niceEvery(n);for(let k=0;k<n;k+=every)ctx.fillText(fmt(k+x0),X(k),h-B+14);
  if(o.xlab){ctx.textAlign='right';const tw=ctx.measureText(o.xlab).width;ctx.fillStyle=COL.surf;ctx.fillRect(w-R-tw-4,T-2,tw+6,16);ctx.fillStyle=COL.mute;ctx.fillText(o.xlab,w-R,T+6);}
  if(o.ylab){ctx.textAlign='left';ctx.fillText(o.ylab,L+4,T+6);}
  for(const s of series){ctx.strokeStyle=s.color;ctx.fillStyle=s.color;ctx.lineWidth=2;
    if(o.bars){const bw=Math.max(1,(w-L-R)/n-(n<80?2:0));s.v.forEach((v,k)=>{const y=Y(v),y0=Y(Math.max(lo,0));ctx.fillStyle=s.colors?s.colors[k]:s.color;ctx.fillRect(X(k)-bw/2,Math.min(y,y0),bw,Math.max(1,Math.abs(y0-y)));});}
    else{ctx.beginPath();s.v.forEach((v,k)=>k?ctx.lineTo(X(k),Y(v)):ctx.moveTo(X(k),Y(v)));ctx.stroke();}}
  if(o.mark!=null&&o.mark>=0&&o.mark<n){ctx.strokeStyle=COL.ink;ctx.setLineDash([3,3]);ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(X(o.mark),T);ctx.lineTo(X(o.mark),h-B);ctx.stroke();ctx.setLineDash([]);
    if(!o.bars)for(const s of series)if(o.mark<s.v.length){ctx.fillStyle=s.color;ctx.beginPath();ctx.arc(X(o.mark),Y(s.v[o.mark]),4.5,0,7);ctx.fill();ctx.strokeStyle=COL.surf;ctx.lineWidth=2;ctx.stroke();}}
  return {X,Y,L,R,T,B};
}
function niceEvery(n){for(const e of [1,2,5,10,20,50,100,200,500,1000,2000,5000,10000,20000,50000,1e5,2e5,5e5,1e6])if(n/e<=10)return e;return 1e7;}
function short(v){const a=Math.abs(v);if(a>=1e12)return (v/1e12).toFixed(a>=1e13?0:1)+'T';if(a>=1e9)return (v/1e9).toFixed(a>=1e10?0:1)+'B';if(a>=1e6)return (v/1e6).toFixed(a>=1e7?0:1)+'M';if(a>=1e4)return (v/1e3).toFixed(0)+'k';return fmt(Math.round(v*100)/100);}
// Which dataset to start with: #example / #input / #anything
const HASH=location.hash.slice(1);
// ---- end kit
