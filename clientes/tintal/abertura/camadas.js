/* Celular simples: o mesmo filme feito com camadas prontas. Sem placa de vídeo e sem depender de vídeo.
   Só move, apaga e recorta imagem. Nas cenas do rolo (2 e 5) a rolagem conduz; nas outras, o tempo de cada cena. */
{
const{lim,mix,sua,PAL}=M,D=document,R=D.documentElement,$=(s,e=D)=>e.querySelector(s),$$=(s,e=D)=>[...e.querySelectorAll(s)];
const W0=412,H0=800,CASAS=[[316,41,2097,1329],[800,610,1120,760]];// medida dos quadros prontos; recortes da casa e da varanda na foto grande
const guarda={},img=n=>guarda[n]||(guarda[n]=new Promise(ok=>{const i=new Image;i.onload=()=>(i.decode?i.decode():Promise.resolve()).then(()=>ok(i),()=>ok(i));i.onerror=()=>{delete guarda[n];ok(null)};i.src=`leve/${n}.webp`}));
const atual=()=>window.corIdx||0,apoio=()=>atual()==3?0:3,nit=()=>Math.min(devicePixelRatio||1,1.75);
const faz=(t,c,p,a)=>{const e=D.createElement(t);e.className=c;e.setAttribute('aria-hidden','true');if(t=='img')e.alt='';p&&(a?p.insertBefore(e,a):p.append(e));return e};
// desenha a cada quadro até acabar; "corta" leva direto ao fim
function relogio(){const vivos=new Set;return{
  conta(ms,f){return new Promise(ok=>{const t0=performance.now();let id;const fim=()=>{cancelAnimationFrame(id);vivos.delete(fim);f?.(1);ok()};vivos.add(fim);const q=t=>{const k=(t-t0)/ms;if(k>=1)return fim();f?.(Math.max(0,k));id=requestAnimationFrame(q)};id=requestAnimationFrame(q)})},
  move(e,de,ate,ms,ease='linear'){return new Promise(ok=>{const pr=Object.keys(ate);if(!e.animate){Object.assign(e.style,ate);return ok()}Object.assign(e.style,ate);const a=e.animate([de,ate],{duration:ms,easing:ease,fill:'backwards'});const fim=()=>{vivos.delete(fim);a.onfinish=null;a.cancel();ok()};vivos.add(fim);a.onfinish=fim})},
  corta(){[...vivos].forEach(f=>f())}}}
const y3=y=>({transform:`translate3d(0,${y.toFixed(1)}px,0)`});

// ================= linha de tinta
let linhaOn=0;
function linha(){if(linhaOn)return;linhaOn=1;const sec=D.getElementById('linha'),pal=$('.palco',sec);R.classList.remove('simples');$$('canvas,.faixa,.rolo,.som',pal).forEach(e=>e.remove());
  const cv=faz('canvas','pinta',pal,pal.firstChild),x=cv.getContext('2d',{alpha:false}),ro=faz('img','rolinho',pal,cv.nextSibling);let W=0,H=0,sx=1,sy=1,cor=-1,k=0,ult=0,roda=0,t0=0,giro=0,sob=0,P=[],runs=[],base,pinta;
  // o caminho da faixa, nas medidas do quadro pronto
  const lw=Math.min(W0*.238,H0*.122),r=lw*.66,xa=8+lw/2,xb=W0-xa,Y=[.165,.435,.705].map(v=>v*H0),PI=Math.PI;let S=0;
  const reta=(a,b,c,d)=>{const L=Math.hypot(c-a,d-b),n=Math.ceil(L/3);for(let i=0;i<n;i++)P.push([mix(a,c,i/n),mix(b,d,i/n),Math.atan2(d-b,c-a)]);S+=L},arco=(cx,cy,a,g)=>{const n=Math.ceil(Math.abs(g)*r/2.5);for(let i=0;i<n;i++){const q=a+g*i/n;P.push([cx+Math.cos(q)*r,cy+Math.sin(q)*r,q+Math.sign(g)*PI/2])}};
  const marca=(t,y,d,f)=>{const a=P.length;f();runs.push([t,y,d,a,P.length])};const[t1,t2,t3]=['.l1','.l2','.l3'].map(s=>$(s,sec));
  reta(xa,-lw,xa,Y[0]-r);arco(xa+r,Y[0]-r,PI,-PI/2);marca(t1,Y[0],1,()=>reta(xa+r,Y[0],xb-r,Y[0]));arco(xb-r,Y[0]+r,-PI/2,PI/2);reta(xb,Y[0]+r,xb,Y[1]-r);arco(xb-r,Y[1]-r,0,PI/2);marca(t2,Y[1],-1,()=>reta(xb-r,Y[1],xa+r,Y[1]));arco(xa+r,Y[1]+r,-PI/2,-PI/2);reta(xa,Y[1]+r,xa,Y[2]-r);arco(xa+r,Y[2]-r,PI,-PI/2);marca(t3,Y[2],1,()=>reta(xa+r,Y[2],W0+lw*3.4,Y[2]));
  const N=P.length;
  function mede(){W=pal.clientWidth;H=D.getElementById('cor').clientHeight||pal.clientHeight;H=Math.max(H,pal.clientHeight);sx=W/W0;sy=H/H0;const d=nit();cv.width=Math.round(W*d);cv.height=Math.round(H*d);const f=Math.min(34,W*.082),tx=(xa+r-lw*.55)*sx,l=lw*sy;
    for(const[t,y]of runs){t.style.left=tx+'px';t.style.top=y*sy-l/2+'px';t.firstElementChild.style.cssText=`height:${l}px;font-size:${f}px`}
    const a=$('p',t1),b=$('p',t2),q=lw*sx+20;a.style.marginLeft=22-tx+'px';a.style.width=W-lw*sx-44+'px';b.style.marginLeft=q-tx+'px';b.style.width=W-q-16+'px'}
  const ajusta=()=>x.setTransform(cv.width/W0,0,0,cv.height/H0,0,0);
  function limpa(){ajusta();if(base)x.drawImage(base,0,0,W0,H0);else{x.fillStyle='#f8f5ec';x.fillRect(0,0,W0,H0)}}
  // abre a faixa pronta só por onde o rolo já passou
  function abre(a,b){if(b<=a||!pinta)return;ajusta();x.save();x.beginPath();const m=lw*.88;for(let i=a;i<b;i++){const[X,Y,g]=P[i],c=Math.cos(g),s=Math.sin(g),l=2.6;x.moveTo(X-c*l+s*m,Y-s*l-c*m);x.lineTo(X+c*l+s*m,Y+s*l-c*m);x.lineTo(X+c*l-s*m,Y+s*l+c*m);x.lineTo(X-c*l-s*m,Y-s*l+c*m);x.closePath()}x.clip();x.drawImage(pinta,0,0,W0,H0);x.restore()}
  function poe(i,dt){const p=P[Math.min(N-1,i)],q=P[Math.max(0,i-10)],z=P[Math.min(N-1,i+12)];let c=z[2]-q[2];while(c>PI)c-=2*PI;while(c<-PI)c+=2*PI;giro=mix(giro,-c*.28,1-Math.exp(-dt*7));const e=lw/94;ro.style.transform=`translate3d(${(p[0]*sx-80).toFixed(1)}px,${(p[1]*sy-40).toFixed(1)}px,0) rotate(${(p[2]+giro-PI/2).toFixed(3)}rad) scale(${(e*sx).toFixed(3)})`;
    for(const[t,,d,a,b]of runs){const e=t.firstElementChild,w=e.offsetWidth,L=t.offsetLeft,X=p[0]*sx,o=lw*.2*sx,f=i<a?0:i>=b-1?1:d>0?lim((X-o-L)/w,0,1):lim((L+w-X-o)/w,0,1);e.style.clipPath=d>0?`inset(-10px ${(1-f)*(w+12)-12}px -10px -10px)`:`inset(-10px -10px -10px ${(1-f)*(w+12)-12}px)`;t.classList.toggle('on',f>.6)}}
  function zera(){k=ult=0;giro=0;limpa();poe(0,1);ro.style.visibility='hidden'}
  // voltando, devolve a parede ao trecho por onde o rolo recuou
  function fecha(a,b){if(!base)return;ajusta();x.save();x.beginPath();const m=lw*.88;for(let i=a;i<b;i++){const[X,Y,g]=P[i],c=Math.cos(g),s=Math.sin(g),l=2.6;x.moveTo(X-c*l+s*m,Y-s*l-c*m);x.lineTo(X+c*l+s*m,Y+s*l-c*m);x.lineTo(X+c*l-s*m,Y+s*l+c*m);x.lineTo(X-c*l-s*m,Y-s*l+c*m);x.closePath()}x.clip();x.drawImage(base,0,0,W0,H0);x.restore()}
  let chega=0;const perto=()=>{const q=sec.getBoundingClientRect(),h=innerHeight;return q.top<h*.42&&q.bottom>h*.3},longe=()=>{const q=sec.getBoundingClientRect(),h=innerHeight;return q.top>h*.93||q.bottom<h*.04};
  // a primeira linha se pinta na chegada; daí em diante o rolo segue o dedo
  const alvo=()=>{const q=sec.getBoundingClientRect();return mix(.33,1,lim(-q.top/Math.max(1,q.height-innerHeight)/.94,0,1))};
  async function vai(){if(chega||roda)return;if(cor==atual()&&Math.abs(alvo()-k)<.0005)return;if(cor!=atual()){chega=1;const c=atual(),[b,f,s]=await Promise.all([img('faixa-base'),img('faixa'+c),img('rolo-p'+c)]);chega=0;base=b;pinta=f;cor=c;if(s)ro.src=s.src;zera();ro.style.visibility=''}ro.style.visibility='';roda=1;t0=0;requestAnimationFrame(anda)}
  function anda(t){if(!roda)return;if(longe()){roda=0;if(sec.getBoundingClientRect().top>0)zera();return}const dt=t0?Math.min((t-t0)/1000,.1):1/60;t0=t;const a=alvo(),d=a-k;k+=lim(d*(1-Math.exp(-dt*9)),-dt*.8,dt*.5);if(Math.abs(a-k)<.0006)k=a;const i=Math.round(lim(k,0,1)*(N-1));if(i>=ult)abre(ult,i+1);else{fecha(i,ult+1);abre(Math.max(0,i-40),i+1)}sob+=(lim((i-ult)*.25,-1,1)-sob)*.2;ult=i;poe(i,dt);if(k==a){roda=0;return}requestAnimationFrame(anda)}
  const olha=()=>{if(perto())vai();else if(longe()&&k&&!roda&&sec.getBoundingClientRect().top>0)zera()};mede();img('faixa-base').then(b=>{base=b;if(!k)limpa()});zera();addEventListener('scroll',olha,{passive:true});olha();
  addEventListener('cores',()=>{img('faixa'+atual());if(perto())vai()});let z;addEventListener('resize',()=>{clearTimeout(z);z=setTimeout(()=>{if(pal.clientWidth==W&&Math.abs(Math.max(D.getElementById('cor').clientHeight,pal.clientHeight)-H)<90)return;mede();limpa();if(k>0){abre(0,ult+1);poe(ult,1);olha()}},180)})}

// ================= palco: cor, partes, dentro, antes, perguntas
let palcoOn=0;
function palco(){if(palcoOn)return;palcoOn=1;const sec=D.getElementById('palco'),pal=$('.palco',sec),IDS=['cor','partes','dentro','antes','reviews'],ato=IDS.map(i=>D.getElementById(i)),pedido=window.pedido=window.pedido||{partes:new Set},RL=relogio(),RT=relogio();
  sec.classList.remove('sem');sec.classList.add('camadas');$$('.pinta',pal).forEach(e=>e.remove());const pri=pal.firstChild,cam=c=>faz('div','cam '+c,pal,pri);
  const fundo=cam('fundo');faz('div','som',fundo);const cMeia=faz('div','meia',fundo);
  const cCasa=cam('casinha'),cx=faz('canvas','',cCasa),gx=cx.getContext('2d');
  const cSala=cam('sala'),iB=faz('img','pinta',cSala),jS=faz('div','jan',cSala),iS=faz('img','pinta',jS),rl=M.rolao(cSala),ql=$('.quali',ato[2]),li=$$('li',ql);
  const cAnt=cam('antesd'),iA=faz('img','pinta',cAnt),jan=faz('div','jan',cAnt),iD=faz('img','pinta',jan),fio=faz('div','fio',cAnt);
  const folha=faz('div','folhaT',pal,ato[0]),fI=faz('img','',folha),folha2=faz('div','folhaT',pal,ato[0]),fI2=faz('img','',folha2);
  let W,H,HS,s0,X0,Y0,hF,wF,q=-1,alvo=-1,vez=0,cur=(atual()+1)%4==3?0:(atual()+1)%4,casaC=atual(),est=[{c:0,f:1},{c:-1,f:0},{c:-1,f:0},{c:-1,f:0}],usou=0;const I={};
  const cts=$$('[data-cor]',ato[0]),bt=$$('[data-parte]',ato[1]),rg=$('input',ato[3]),pg=$('.pega',ato[3]),av=$$('.aval',ato[4]);let perto=0,HP=CASAS[0];
  const marca=i=>{const s=ato[0].style;s.setProperty('--k',PAL[i]);s.setProperty('--kon',i==3?'#10131c':'#fff');cts.forEach((b,k)=>b.setAttribute('aria-pressed',k==i))},avisa=i=>dispatchEvent(new CustomEvent('cor',{detail:i}));marca(cur);
  const PT=[null,['branco','areia'],PAL.map((_,i)=>i),['areia','branco']],NM=['casa','moldura-','porta','varanda-'],TT={branco:'#f4efe2',areia:'#cbbfa8'},FX=[[0,1],[0,.98],[.34,.82],[0,.86]];
  function mede(){W=pal.clientWidth;H=pal.clientHeight;HS=ato[0].clientHeight||H;s0=Math.min(W/2010,HS*.00026);const d=nit();foco(perto);
    ql.style.top=SL.y0/H0*H+'px';ql.style.height=(SL.y1-SL.y0)/H0*H+'px';const f=Math.max(W/W0,(H+70)/985);wF=W0*f;hF=wF*1848/577;for(const e of[folha,folha2])e.style.cssText+=`;width:${wF}px;height:${hF}px;left:${(W-wF)/2}px`;
    const pl=M.pilha(av,HS);av.forEach((c,i)=>{c.style.transform=`translate(-50%,-50%) translate3d(${((i-1)*W*.035).toFixed(1)}px,${pl[i].toFixed(1)}px,0) rotate(${[-5,3,-3][i]}deg)`})}
  // a casa inteira só na troca de cor; nas partes a câmera está na varanda
  function foco(p){perto=p;HP=CASAS[p];const topo=$('.topo',ato[1]),e=p?lim(Math.min(W/824,(HS-80-topo.offsetTop-topo.offsetHeight)/755),W/1110,W/760):s0,w=HP[2]*e,h=HP[3]*e,d=nit();X0=p?W/2-560*e:W/2-1358*s0+HP[0]*s0;Y0=p?HS-80-755*e:HS*.725-1300*s0+HP[1]*s0;cCasa.style.cssText+=`;left:${X0}px;top:${Y0}px;width:${w}px;height:${h}px;transform-origin:${(1360-HP[0])/HP[2]*100}% ${(1050-HP[1])/HP[3]*100}%`;cx.width=Math.min(960,Math.round(w*d));cx.height=Math.round(cx.width*HP[3]/HP[2])}
  const Fy=yb=>yb-hF*1150/1320,FORA=()=>-hF-30,REP=()=>Fy(HS*.335),TAPA=()=>Fy(H+34);
  // borda com pingos que desce pela casa
  const dentes=Array.from({length:9},(_,i)=>[(i+.3+Math.random()*.4)/9,.012+Math.random()*.010,.05+Math.random()**1.5*.24]);
  function recorta(f){const w=cx.width,h=cx.height,y=mix(-.32,1.04,f)*h,E=a=>y+Math.sin(a*9+1)*h*.016+Math.sin(a*21)*h*.007;gx.beginPath();gx.moveTo(0,-2);gx.lineTo(w,-2);gx.lineTo(w,E(1));for(let i=dentes.length;i--;){const[p,r0,c]=dentes[i],r=r0*w,X=p*w,L=c*h,yy=E(p);gx.lineTo(X+r*2,E(p+r*2/w));gx.quadraticCurveTo(X+r,yy,X+r,yy+r);gx.lineTo(X+r,yy+L);gx.arc(X,yy+L,r,0,Math.PI);gx.lineTo(X-r,yy+r);gx.quadraticCurveTo(X-r,yy,X-r*2,E(p-r*2/w))}gx.lineTo(0,E(0));gx.closePath();gx.clip()}
  const nome=(i,c)=>(i||!perto?NM[i]:'perto')+c;
  function casa({de=casaC,ate=casaC,f=1,porta=0}={}){const w=cx.width,h=cx.height,dr=(n,k)=>I[n]&&gx.drawImage(I[n],0,0,w,h);gx.clearRect(0,0,w,h);dr(nome(0,de));if(ate!=de){gx.save();recorta(f);dr(nome(0,ate));gx.restore()}
    for(const i of[1,3,2]){const e=est[i];for(const[c,v]of[[e.a??-1,1],[e.c,e.f]]){if(c==-1||v<=0)continue;gx.save();if(v<1){gx.beginPath();const a=FX[i][0]*h,b=FX[i][1]*h;gx.rect(0,a,w,(b-a)*v);gx.clip()}dr(nome(i,c));gx.restore()}}
    if(porta>0){const a=(1272-HP[0])/HP[2]*w,b=176/HP[2]*w,t=(884-HP[1])/HP[3]*h,l=332/HP[3]*h,z=b*(1-porta*.88);const tmp=porta_;tmp.width=Math.ceil(b);tmp.height=Math.ceil(l);tmp.getContext('2d').drawImage(cx,a,t,b,l,0,0,tmp.width,tmp.height);gx.fillStyle='#e2e0d9';gx.fillRect(a,t,b,l);gx.drawImage(tmp,a+b-z,t,z,l);gx.fillStyle=`rgba(20,14,8,${.35*porta})`;gx.fillRect(a+b-z,t,z,l)}}
  const porta_=D.createElement('canvas');
  const precisa=async(...n)=>{await Promise.all([...new Set(n)].map(async k=>{I[k]=await img(k)}))};
  // sala: uma passada de rolo, de cima a baixo, conduzida pela rolagem
  const SL={y0:268,y1:626};let sv=-1,salaR=0;
  const salaA=()=>{const s=-sec.getBoundingClientRect().top/HS;return mix(.19,1,lim((s-1.2)/1.2/.96,0,1))};
  function sala(v){sv=v;const e=W/W0,y0=SL.y0/H0*H,y1=SL.y1/H0*H,f=Math.min(1,v/.88),Y=mix(y0,y1,f),q=v>=.88?H:Y,sai=lim((v-.88)/.12,0,1);jS.style.transform=`translate3d(0,${(q-H).toFixed(1)}px,0)`;iS.style.transform=`translate3d(0,${(H-q).toFixed(1)}px,0)`;rl.poe(W/2,Y+sai*sai*(H-y1+90*e),e,Y,atual());M.acende(li,Y)}
  function segue(){if(salaR)return;salaR=1;const k=vez;let t0=0;const f=t=>{if(k!=vez||q!=2){salaR=0;return}const dt=t0?Math.min((t-t0)/1000,.1):1/60,a=salaA(),d=a-sv;t0=t;let v=sv+lim(d*(1-Math.exp(-dt*9)),-dt*1,dt*.7);if(Math.abs(a-v)<.0006)v=a;sala(v);if(v==a){salaR=0;return}requestAnimationFrame(f)};requestAnimationFrame(f)}
  // antes e depois
  let dv=.12,arr=0;const corte=v=>{dv=v;const x=v*W;jan.style.transform=`translate3d(${(x-W).toFixed(1)}px,0,0)`;iD.style.transform=`translate3d(${(W-x).toFixed(1)}px,0,0)`;pg.style.transform=fio.style.transform=`translate3d(${x.toFixed(1)}px,0,0)`;if(!arr)rg.value=Math.round(v*100)};
  const textos=(n,sai)=>ato.forEach((e,i)=>{e.classList.toggle('on',i==n&&!sai);e.classList.toggle('saiu',i<n||!!sai&&i==n)});
  const mostra=n=>{foco(n==1?1:0);cCasa.style.display=n<2?'':'none';fundo.style.display=n<2||n==4?'':'none';cSala.style.display=n==2?'':'none';cAnt.style.display=n==3?'':'none';cCasa.style.opacity='';cCasa.style.transform='';cSala.style.opacity='';cSala.style.transform='';cAnt.style.transform='';cMeia.style.display=n<2?'':'none'};
  const pinta=n=>{fI.src=`leve/tinta${n}.webp`};
  const botoes=()=>bt.forEach((b,k)=>{const e=est[k],c=k==0?casaC:e.c,on=k==0||c!=-1&&e.f>.25;b.classList.toggle('feita',on);if(on)b.style.setProperty('--t',typeof c=='number'?PAL[c]:TT[c]);b.setAttribute('aria-pressed',k==sel)});let sel=-1;
  const nomes=n=>{const c=atual();return n==0?['casa'+c,'casa'+cur,'tinta'+cur]:n==1?['perto'+c,'moldura-branco','varanda-areia','porta'+apoio(),'tinta'+c]:n==2?['sala-base','sala'+c,'rolo-la'+c,'rolo-braco','rolo-fio','tinta'+c]:n==3?['antes','depois'+c,'tinta'+c]:[]};
  // a folha cai, cobre a tela, troca a cena por baixo e escorre para fora
  async function cobre(k,c,troca){await precisa('tinta'+c);if(k!=vez)return;fI.src=I['tinta'+c]?.src||'';let de=folha.pos??FORA();if(de>TAPA())de=FORA();await RL.move(folha,y3(de),y3(TAPA()),lim((TAPA()-de)/hF,.45,1)*760,'cubic-bezier(.45,.02,.75,.75)');folha.pos=TAPA();if(k!=vez)return;await troca();if(k!=vez)return;RL.move(folha,y3(TAPA()),y3(H+40),760,'cubic-bezier(.3,.25,.75,.9)').then(()=>{if(k==vez){folha.pos=FORA();Object.assign(folha.style,y3(FORA()))}})}
  const some=()=>{folha.pos=FORA();Object.assign(folha.style,y3(FORA()));Object.assign(folha2.style,y3(FORA()))};
  const ENTRA=[async(k)=>{// cor: a cortina para atrás do título e a casa muda junto
      const c=atual();casaC=c;if(cur==c)cur=(c+1)%4==3?0:(c+1)%4;marca(cur);est=est.map((e,i)=>i?{c:-1,f:0}:e);await precisa(...nomes(0));if(k!=vez)return;some();mostra(0);casa();fI.src=I['tinta'+cur]?.src||'';RL.move(folha,y3(FORA()),y3(REP()),1150,'cubic-bezier(.5,.05,.3,1)');folha.pos=REP();await RL.conta(380);if(k!=vez)return;textos(0);await RL.conta(1150,f=>casa({de:c,ate:cur,f:f*f*(3-2*f)}));if(k!=vez)return;casaC=cur;casa();avisa(cur)},
    async(k,de)=>{const c=atual();await precisa(...nomes(1));if(k!=vez)return;const arma=()=>{est=[{c:0,f:1},{c:-1,f:0},{c:-1,f:0},{c:-1,f:0}];sel=-1;casaC=c;pedido.partes.add(0);window.pedidoMuda?.();mostra(1);casa();botoes();textos(1)};
      textos(1,1);await cobre(k,c,async()=>arma());if(k!=vez)return;await RL.conta(520);for(const[i,v,ms]of[[2,apoio(),520],[3,'areia',620],[1,'branco',780]]){if(k!=vez)return;if(est[i].c!=-1)continue;sel=i;est[i]={c:v,f:0};await RL.conta(ms,f=>{if(k!=vez)return;est[i].f=f;casa();botoes()});pedido.partes.add(i);window.pedidoMuda?.()}if(k==vez){sel=-1;botoes()}},
    async(k,de)=>{const c=atual();await precisa(...nomes(2));if(k!=vez)return;const arma=()=>{iB.src=I['sala-base']?.src||'';iS.src=I['sala'+c]?.src||'';li.forEach(e=>e.classList.toggle('on',e.on=false));sala(de==3?salaA():0);cSala.style.display=''};
      if(de==1){textos(1,1);some();est.forEach((e,i)=>{if(i&&e.c!=-1)e.f=1});await RL.conta(340,f=>casa({porta:f}));if(k!=vez)return;arma();cSala.style.opacity=0;const g=RL.move(cCasa,{transform:'scale(1)'},{transform:'scale(7)'},900,'cubic-bezier(.6,0,.85,.4)');RL.move(cSala,{transform:'scale(1.16)'},{transform:'scale(1)'},1300,'cubic-bezier(.2,.6,.2,1)');await RL.conta(900,f=>{cSala.style.opacity=lim((f-.66)/.3,0,1)});await g;if(k!=vez)return;mostra(2)}else await cobre(k,c,async()=>{mostra(2);arma()});
      if(k!=vez)return;textos(2);salaR=0;segue()},
    async(k,de)=>{const c=atual();await precisa(...nomes(3));if(k!=vez)return;textos(3,1);usou=0;await cobre(k,c,async()=>{iA.src=I.antes?.src||'';iD.src=I['depois'+c]?.src||'';mostra(3);corte(.12)});if(k!=vez)return;textos(3);await RL.conta(420);if(k!=vez||usou)return;await RL.conta(1500,f=>{if(k==vez&&!usou)corte(mix(.12,.70,sua(f)))})},
    async(k,de)=>{some();if(de==3){textos(3,1);fundo.style.display='';cMeia.style.display='none';await RL.move(cAnt,y3(0),y3(H+20),620,'cubic-bezier(.55,0,.8,.45)');if(k!=vez)return}mostra(4);textos(4);av.forEach((e,i)=>{const t=e.style.transform;RL.move(e,{transform:`translate(-50%,-50%) translate3d(${(i-1)*40}px,${-H*1.1}px,0) rotate(${(i-1)*28+12}deg)`},{transform:t},620+i*170,'cubic-bezier(.2,1.12,.35,1)')})}];
  async function vai(n){if(n==alvo)return;const de=q;alvo=n;const k=++vez;RL.corta();RT.corta();if(k!=vez)return;q=n;if(n<0){textos(-1);some();return}
    // voltando, a cena reaparece pronta
    await ENTRA[n](k,de);if(k==vez)for(const m of nomes((n+1)%5))img(m)}
  function pede(i){if(q!=0||i==cur||pede.on)return;pede.on=1;const de=cur,k=vez;cur=i;marca(i);precisa('tinta'+i,'casa'+i,'casa'+de).then(async()=>{if(k!=vez){pede.on=0;return}RL.corta();casaC=de;fI2.src=I['tinta'+i]?.src||'';RT.move(folha2,y3(FORA()),y3(REP()+HS*.012),900,'cubic-bezier(.5,.05,.3,1)');await RT.conta(1150,f=>casa({de,ate:i,f:sua(lim((f-.12)/.88,0,1))}));casaC=i;avisa(i);pede.on=0;if(k!=vez)return;casa();fI.src=fI2.src;await(fI.decode?.().catch(()=>{}));if(k==vez)Object.assign(folha2.style,y3(FORA()))})}
  async function parte(i){if(q!=1||parte.on)return;parte.on=1;const k=vez;for(const j of[1,2,3])if(est[j].c!=-1&&est[j].f<1&&j!=i)est[j].f=1;sel=i;if(i==0){const de=casaC,n=(de+1)%4;await precisa(nome(0,n));if(k==vez){botoes();await RT.conta(950,f=>casa({de,ate:n,f:sua(f)}));casaC=n;avisa(n)}}else{const o=PT[i],e=est[i],n=o[(o.indexOf(e.c)+1)%o.length];await precisa(nome(i,n));if(k==vez){est[i]={a:e.c,c:n,f:0};pedido.partes.add(i);window.pedidoMuda?.();await RT.conta(620,f=>{est[i].f=f;casa();botoes()});delete est[i].a}}if(k==vez){casa();botoes()}parte.on=0}
  cts.forEach((b,i)=>b.onclick=()=>pede(i));bt.forEach((b,i)=>b.onclick=()=>parte(i));
  // toque na casa e no divisor
  let ini=null;pal.addEventListener('pointerdown',e=>{if(e.target.closest('button,a,.aval'))return;ini=[e.clientX,e.clientY];if(q==3){usou=1;arr=1;corte(lim(e.clientX/W,.01,.99))}});
  pal.addEventListener('pointermove',e=>{if(arr)corte(lim(e.clientX/W,.01,.99))});addEventListener('pointercancel',()=>{arr=0;ini=null});
  addEventListener('pointerup',e=>{arr=0;const a=ini;ini=null;if(!a||Math.hypot(e.clientX-a[0],e.clientY-a[1])>9)return;const r=cCasa.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;if(x<0||x>1||y<0||y>1)return;if(q==0)pede((cur+1)%4);else if(q==1)parte(x>.41&&x<.59&&y>.34&&y<.82?2:y<.28||Math.abs(Math.abs(x-.5)-.193)<.045?3:0)});
  rg.oninput=()=>{usou=1;corte(rg.value/100)};
  const onde=()=>{const s=-sec.getBoundingClientRect().top/HS;return s<-.45?-1:s<.3?0:s<.9?1:s<2.7?2:s<3.3?3:4};
  mede();some();mostra(0);casa();textos(-1);const olha=()=>{const n=onde();if(n!=alvo)vai(n);else if(q==2&&sv>=0&&ato[2].classList.contains('on'))segue()};precisa(nome(0,casaC)).then(()=>{if(q<1){casa()}});addEventListener('scroll',olha,{passive:true});olha();
  let z;addEventListener('resize',()=>{clearTimeout(z);z=setTimeout(()=>{if(pal.clientWidth==W&&Math.abs(pal.clientHeight-H)<90)return;const n=q;mede();alvo=q=-1;if(n>=0)vai(onde())},180)});
  window.__cam={get q(){return q},get cur(){return cur},get dv(){return dv},get sv(){return sv}}}
window.Camadas={linha,palco,serve:()=>innerWidth/innerHeight<.8&&innerHeight>=540&&!window.CALMO};
}
