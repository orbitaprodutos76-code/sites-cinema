/* Versão leve: nada de cálculo ao vivo. Vídeo para a queda da tinta, imagens prontas para cor e pintura. */
{
window.LEVE=1;const D=document,R=D.documentElement;R.classList.add('leve');
const hero=D.getElementById('h'),fala=hero.querySelector('.fala'),calmo=matchMedia('(prefers-reduced-motion:reduce)').matches,PAL=['#1a3bd0','#1c5a47','#b9563a','#dfa32a'],bts=[...D.querySelectorAll('[data-c]')];
hero.querySelectorAll('#t,.foto').forEach(e=>e.remove());
const em=innerWidth/innerHeight<.8||matchMedia('(max-width:700px)').matches,t=em?'m':'d',AW=em?390:1200,AH=em?680:675;
const box=D.createElement('div');box.className=em?'arte':'arte larga';box.innerHTML=(em&&!calmo&&!window.SEMVIDEO?'<video muted playsinline preload="auto" poster="leve/capa.webp"><source src="leve/abertura.mp4" type="video/mp4"><source src="leve/abertura.webm" type="video/webm"></video>':'')+'<canvas aria-hidden="true"></canvas>';hero.prepend(box);
const som=D.createElement('div');som.className='som';hero.insertBefore(som,box.nextSibling);
const cv=box.querySelector('canvas'),x=cv.getContext('2d'),vd=box.querySelector('video');let w=0,h=0,k=1,cur=0,prox=0,ani=null,pts=[],gasto=0,roda=0;const im=[],cap=[];
let tq=null;const img=i=>im[i]||(im[i]=new Promise((s,n)=>{const q=new Image;q.onload=()=>s(q);q.onerror=n;q.src=`leve/${t}${i}.webp`}));
// cada cor vira uma folha do tamanho do quadro
const folha=async i=>{const q=await img(i);if(!cap[i]||cap[i].width!=cv.width){const c=D.createElement('canvas');c.width=cv.width;c.height=cv.height;c.getContext('2d').drawImage(q,0,0,c.width,c.height);cap[i]=c}return cap[i]};
function mede(){const W=hero.clientWidth,H=hero.clientHeight;if(em){const alt=fala.offsetTop+8;w=Math.min(W,alt/510*AW,560);h=w*AH/AW;box.style.cssText=`width:${w}px;height:${h}px;left:${(W-w)/2}px;top:${alt-h}px`}else{const e=Math.max(W/AW,H/AH);w=AW*e;h=AH*e;box.style.cssText=`width:${w}px;height:${h}px;left:${(W-w)*.35}px;top:${H-h}px`}
  const d=Math.min(devicePixelRatio||1,2,1400/w);cv.width=Math.round(w*d);cv.height=Math.round(h*d);k=cv.width/w}
async function inteiro(){if(tq)return;if(em&&!calmo&&!window.SEMVIDEO&&window.Toque&&!cv.dn){cv.dn=1;const g=D.createElement('canvas');g.className='vivo';g.setAttribute('aria-hidden','true');box.append(g);try{tq=await Toque(box,w,h,g);window.__tq=tq;tq.aoMudar=i=>{cur=i;acento(i)};if(cur)tq.muda(cur);g.classList.add('ok');cv.classList.add('ok');cv.style.visibility='hidden';tq.fim=()=>{tq=null;g.remove();cv.style.visibility='';inteiro()};return}catch(e){console.warn(e);g.remove();tq=null}}const f=await folha(cur);x.drawImage(f,0,0);cv.classList.add('ok')}
function acento(i){window.corIdx=i;dispatchEvent(new Event('cores'));window.corViva=[1,3,5].map(q=>parseInt(PAL[i].substr(q,2),16)/255);R.style.setProperty('--c',PAL[i]);R.style.setProperty('--on',i==3?'#10131c':'#fff');bts.forEach((b,q)=>b.setAttribute('aria-pressed',q==i));D.querySelectorAll('[data-tinta]').forEach(e=>{e.src?e.src=`leve/${e.dataset.tinta}${i}.webp`:e.style.backgroundImage=`url(leve/${e.dataset.tinta}${i}.webp)`})}
// cortina de tinta: borda com gotas que desce e deixa a cor nova
async function muda(i){if(tq){fimVideo();if(!tq.ocupado&&i!=tq.cur)tq.muda(i);return}if(ani)return;acento(i);const f=await folha(i);if(!cv.classList.contains('ok'))await inteiro();fimVideo();if(calmo){cur=i;prox=(i+1)%4;inteiro();return}
  const n=em?9:20,g=[];for(let q=0;q<n;q++)g.push([(q+.5+(Math.random()-.5)*.7)/n,.010+Math.random()*.012,.03+Math.random()**1.5*.26,.7+Math.random()*.6]);ani={i,f,g,t:0,s:Math.random()*9};liga()}
function cortina(dt){const a=ani,W=cv.width,H=cv.height;a.t+=dt;const u=a.t/1.7,y=H*(u*u*(3-2*u)*1.35-.3);x.save();x.beginPath();x.moveTo(0,-1);x.lineTo(W,-1);const E=q=>y+Math.sin(q*7+a.s)*H*.018+Math.sin(q*17+a.s*2)*H*.007;x.lineTo(W,E(1));
  for(let q=a.g.length;q--;){const[p,l,c,v]=a.g[q],r=l*W*(em?1.7:.8),X=p*W,L=c*H*Math.min(1,u*1.7)*v,yy=E(p);x.lineTo(X+r*2,E(p+r*2/W));x.quadraticCurveTo(X+r,yy,X+r,yy+r);x.lineTo(X+r,yy+L);x.arc(X,yy+L,r,0,Math.PI);x.lineTo(X-r,yy+r);x.quadraticCurveTo(X-r,yy,X-r*2,E(p-r*2/W))}
  x.lineTo(0,E(0));x.closePath();x.clip();x.drawImage(a.f,0,0);x.restore();if(u>=1){cur=a.i;prox=(cur+1)%4;gasto=0;ani=null;x.drawImage(a.f,0,0);folha(prox)}}
// dedo: pinta com a próxima cor; pingos escorrem sozinhos
const traco=(c,ax,ay,bx,by,l)=>{x.strokeStyle=c;x.lineCap='round';x.lineWidth=l;x.beginPath();x.moveTo(ax,ay);x.lineTo(bx+.01,by);x.stroke()};
const padrao=()=>{const f=cap[prox];return f?f.p||(f.p=x.createPattern(f,'no-repeat')):null};
function pingo(X,Y,r,L){if(pts.length<24)pts.push({X,Y,r,L,v:(40+Math.random()*90)*k})}
function borra(X,Y,f=1){const c=padrao();if(!c)return;const r=26*k*f;for(let q=0;q<9;q++){const a=q*.7+Math.random(),d=r*(.2+Math.random()*.75);traco(c,X+Math.cos(a)*d,Y+Math.sin(a)*d,X+Math.cos(a)*d,Y+Math.sin(a)*d,r*(.7+Math.random()*.5))}for(let q=0;q<8;q++){const a=Math.random()*6.3,d=r*(1.3+Math.random()*1.1);traco(c,X+Math.cos(a)*d,Y+Math.sin(a)*d,X+Math.cos(a)*d,Y+Math.sin(a)*d,k*(3+Math.random()*8))}for(let q=0;q<4;q++)pingo(X+(Math.random()-.5)*r*1.6,Y+r*.6,k*(6+Math.random()*5),k*(30+Math.random()*110));gasto+=120*k;liga()}
let ant=null,mexeu=0;const pos=e=>{const b=cv.getBoundingClientRect();return[(e.clientX-b.left)*k,(e.clientY-b.top)*k]};
cv.addEventListener('pointerdown',e=>{if(!cv.classList.contains('ok')||ani)return;ant=pos(e);mexeu=0;folha(prox)});
cv.addEventListener('pointermove',e=>{if(ani||!cv.classList.contains('ok'))return;const p=pos(e);if(!ant){if(e.pointerType=='mouse')ant=p;return}const c=padrao(),d=Math.hypot(p[0]-ant[0],p[1]-ant[1]);if(!c||d<2)return;mexeu+=d;traco(c,...ant,...p,(em?30:44)*k);gasto+=d;if(Math.random()<d/(120*k))pingo(p[0],p[1]+10*k,k*(5+Math.random()*5),k*(24+Math.random()*90));ant=p;liga();if(gasto>w*k*4.2){ant=null;muda(prox)}});
addEventListener('pointerup',()=>{if(ant&&mexeu<10*k&&!ani)borra(...ant);ant=null});addEventListener('pointercancel',()=>ant=null);cv.addEventListener('pointerleave',()=>ant=null);
bts.forEach((b,i)=>b.onclick=()=>{if(tq||i!=cur||gasto)muda(i)});addEventListener('cor',e=>{const i=e.detail;cur=i;prox=(i+1)%4;acento(i);if(tq)tq.salta(i);else if(cv.classList.contains('ok'))inteiro()});
let t0=0;function liga(){if(!roda){roda=1;t0=0;requestAnimationFrame(passo)}}
function passo(n){const dt=t0?Math.min((n-t0)/1000,.05):1/60;t0=n;if(ani)cortina(dt);else{const c=padrao();for(let q=pts.length;q--;){const p=pts[q],y=p.Y+p.v*dt;if(c)traco(c,p.X,p.Y,p.X,y,p.r*2);p.L-=y-p.Y;p.Y=y;if(p.L<0||!c)pts.splice(q,1)}}if(ani||pts.length)requestAnimationFrame(passo);else roda=0}
function fimVideo(){if(vd&&!vd.fim){vd.fim=1;vd.pause();setTimeout(()=>vd.remove(),500)}}
const entra=()=>hero.classList.add('vai');
mede();prox=1;acento(0);
if(vd){vd.addEventListener('ended',()=>inteiro().then(fimVideo));vd.addEventListener('timeupdate',()=>vd.currentTime>1.6&&entra());let ok=0;vd.addEventListener('playing',()=>ok=1);const cai=()=>{if(!ok){entra();inteiro().then(fimVideo)}};vd.play().catch(cai);setTimeout(cai,3500);vd.lastElementChild.onerror=cai}else{entra();inteiro()}
setTimeout(()=>folha(1),2500);let z;addEventListener('resize',()=>{clearTimeout(z);z=setTimeout(()=>{const a=w,b=box.offsetTop;if(hero.clientWidth!=Math.round(innerWidth)&&0)return;mede();if(tq)tq.tam(w,h);else if(cv.classList.contains('ok'))inteiro()},200)});
// cena 2: a faixa abre e o rolo desce com a rolagem, só movendo imagens prontas
const simples=()=>{const sec=D.getElementById('linha');R.classList.add('simples');sec.querySelectorAll('.et,.et h3').forEach(e=>e.style.cssText='');const pal=sec.querySelector('.palco');pal.querySelector('canvas')?.remove();pal.insertAdjacentHTML('afterbegin','<div class="som s2"></div><div class="faixa" data-tinta="f"></div><img class="rolo" data-tinta="r" src="leve/r0.webp" alt="" width="130" height="225">');acento(cur);
  const fx=pal.querySelector('.faixa'),ro=pal.querySelector('.rolo'),et=[...pal.querySelectorAll('.et')];let vis=0,pv=0,uy=0,g=0,lig=0;const alvo=()=>{const r=sec.getBoundingClientRect(),H=pal.clientHeight;return Math.max(0,Math.min(1,(-r.top+H*.12)/(r.height-H*.88)))};
  const q=()=>{const H=pal.clientHeight,a=calmo?1:alvo();pv+=(a-pv)*(calmo?1:.16);const y=pv*(H+260)-30;fx.style.clipPath=`inset(0 0 ${Math.max(0,H-y)}px 0)`;g+=((y-uy)*.35-g)*.2;ro.style.transform=`translate3d(0,${y-18}px,0) rotate(${Math.max(-7,Math.min(7,g))}deg)`;uy=y;et.forEach(e=>e.classList.toggle('on',calmo||y>e.offsetTop+20));if(vis&&(Math.abs(a-pv)>.0005||Math.abs(g)>.05))requestAnimationFrame(q);else lig=0};
  const vai=()=>{if(!lig&&vis){lig=1;requestAnimationFrame(q)}};addEventListener('scroll',vai,{passive:true});new IntersectionObserver(e=>{vis=e[0].isIntersecting;vai()}).observe(sec)};window.linhaSimples=simples;if(!window.Linha||window.SEMVIDEO||calmo)simples()
}
