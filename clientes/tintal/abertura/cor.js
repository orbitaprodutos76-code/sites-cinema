/* Cena 3: a tinta nova desce do topo com a rolagem e cobre a casa. Tocar num cartão derrama outra cor. */
{
const sec=document.getElementById('cor'),cv=sec.querySelector('canvas'),cts=[...sec.querySelectorAll('[data-cor]')];
const{lim,mix,sua,PAL,rgb,BASE,img,abre,roda,calmo,teste}=M;
let cur=1,ant=0,tr=1,ini=0;// cur: cor da cortina; ant: cor que estava antes
function marca(i){const s=sec.style;s.setProperty('--k',PAL[i]);s.setProperty('--kon',i==3?'#10131c':'#fff');cts.forEach((b,k)=>b.setAttribute('aria-pressed',k==i))}
const avisa=i=>dispatchEvent(new CustomEvent('cor',{detail:i}));let pede=()=>{};
cts.forEach((b,i)=>{b.onclick=()=>pede(i);
  b.addEventListener('pointermove',e=>{if(e.pointerType!='mouse')return;const r=b.getBoundingClientRect();b.style.setProperty('--rx',((e.clientY-r.top)/r.height-.5)*-16+'deg');b.style.setProperty('--ry',((e.clientX-r.left)/r.width-.5)*20+'deg')});b.addEventListener('pointerleave',()=>{b.style.setProperty('--rx','0deg');b.style.setProperty('--ry','0deg')})});
marca(cur);
const reserva=()=>{sec.classList.add('sem');const f=document.createElement('img');f.alt='';const p=i=>f.src=`leve/c${innerWidth/innerHeight<.8?'m':'d'}${i}.webp`;p(cur);cv.replaceWith(f);pede=i=>{cur=i;marca(i);p(i);avisa(i)}};
let foi=0;async function inicia(){if(foi)return;foi=1;
  if(window.SEMVIDEO)return reserva();const G=abre(cv);if(!G)return reserva();const gl=G.gl,cel=!!window.LEVE;let iC,iK,iL;try{[iC,iK,iL]=await Promise.all([img(cel?'leve/casa.webp':'casa.webp'),img(cel?'leve/masc.webp':'masc.webp'),img('folhas.webp').catch(()=>null)])}catch(e){return reserva()}
  const pg=G.prog(BASE+`uniform sampler2D C,K,L;uniform vec3 A,B,D,H;uniform vec2 m;uniform vec3 g[12];uniform int n;uniform float yb,onda,casa,E,fl,dd;uniform vec4 J;
// D: cor da casa antes da cortina; A->B: troca entre duas cores de cortina
float bo(float x){return yb+sin(x*.011+2.)*9.*E+sin(x*.027+.7)*4.*E;}
float sm(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float co(vec2 p){float y0=bo(p.x),d=(p.y-y0)*.96;for(int i=0;i<n;i++){float dx=abs(p.x-g[i].x);if(dx>60.*E)continue;float L=g[i].y,w=g[i].z,t=clamp((p.y-y0)/max(L,1.),0.,1.);float r=w*(.80+.20*smoothstep(.70,1.,t));float b=clamp(p.y,y0-2.*E,y0+L);d=sm(d,length(vec2(p.x-g[i].x,p.y-b))-r,26.*E);}return d;}
// frente de tinta com gotas, barata, por colunas
float fr(float x,float c,float s){float r=0.;for(int k=-1;k<2;k++){float i=floor(x/c)+float(k),a=h1(vec2(i,s)),b=h1(vec2(i,s+3.)),e=h1(vec2(i,s+7.)),w=c*(.15+.15*b),L=c*(.15+pow(e,2.2)*4.6),t=abs(x-(i+.5+(a-.5)*.7)*c)/w;float h=0.;if(t<1.)h=L+w*sqrt(1.-t*t);else if(t<2.6){float q=1.-(t-1.)/1.6;h=w*1.05*(1.-sqrt(max(0.,1.-q*q)));}r=max(r,h);}return r+sin(x*.011+s)*c*.42+sin(x*.029+s*2.)*c*.16;}
void main(){vec2 p=vec2(gl_FragCoord.x,0.)/dpr;p.y=W.y-gl_FragCoord.y/dpr;
vec3 col=vec3(.973,.961,.922)*(1.012-.035*p.x/W.x)*(1.008-.02*p.y/W.y)*(.988+.022*ns(p*.006+9.));
float yg=H.y+1235.*H.z,xm=H.x+1358.*H.z;col*=1.-casa*.085*smoothstep(yg-20.*E,yg+90.*E,p.y);
float ts=max(W.x*.55,W.y*.7);vec2 lu=vec2(1.-(W.x-p.x)/ts,p.y/ts-.25);lu+=vec2(sin(tm*.7+lu.y*4.),cos(tm*.61+lu.x*5.))*.0065;float fo=fl*step(0.,lu.x)*step(0.,lu.y)*step(lu.y,1.)*texture(L,lu).r;col*=1.-fo*vec3(.085,.08,.06);
vec3 tc=mix(A,B,smoothstep(3.,-3.,p.y-onda-fr(p.x,34.*E,5.)));
float d=p.y<yb+dd?co(p):99.;if(p.y<yb+dd+60.*E&&d>-2.){float s=min(co(p-vec2(12,18)*E),co(p-vec2(3,5)*E)+3.*E);col*=1.-.26*smoothstep(9.*E,-9.*E,s);}
// sombra da casa na parede
vec2 hp=(p-H.xy)/H.z;float hs=texture(K,(hp-vec2(-26,34))/vec2(2720,1536),4.).g*step(hp.y,1240.)*step(0.,hp.x)*step(hp.x,2720.);col*=1.-.16*hs*casa;
if(d<1.5){float R=42.*E,e=1.5,x=clamp(-d/R,0.,1.);vec3 nn=vec3(0,0,1);if(d>-R){vec2 q=vec2(co(p+vec2(e,0))-d,co(p+vec2(0,e))-d)/e;vec2 qn=q*(1.-x)/sqrt(max(1.-(1.-x)*(1.-x),.05))*1.35;qn.y*=qn.y>0.?.62:1.;nn=normalize(vec3(qn,1.));}nn=normalize(nn+vec3((nf(p*.0062/E+tm*.05)-.5)*.34,(nf(p*.0062/E-tm*.045+5.)-.5)*.34,0.));vec2 v=p-J.xy;float rr=length(v),on=sin(rr*.10/E-J.z*13.)*exp(-J.z*2.4)*exp(-pow((rr-J.z*230.*E)/(70.*E),2.))*J.w;nn=normalize(nn+vec3(v/(rr+1.)*on*.7,0.));vec3 k=tinta(tc*1.12,nn,m);float br=nf(vec2(p.x*.0016+p.y*.0011,p.y*.0042)/E+tm*.025);k+=smoothstep(.56,.80,br)*vec3(.085,.09,.10)*(.4+x);k*=1.-.10*smoothstep(0.,W.y*.4,W.y*.4-p.y);col=mix(col,k,smoothstep(1.,-1.,d));}
vec2 hu=hp/vec2(2720,1536);if(hu.x>0.&&hu.x<1.&&hu.y>0.&&hu.y<1.){float se=smoothstep(1188.,1215.,hp.y)*(step(hp.x,1100.)+step(1615.,hp.x));hu.x+=se*(ns(hp*.022+vec2(tm*.9,0))-.5)*9./2720.;vec3 k=texture(K,hu).rgb;
if(k.g>.01){vec3 c=texture(C,hu).rgb;float f=casa*(1540.)-90.+fr(hp.x,62.,1.)-hp.y,f2=(onda-H.y)/H.z+fr(hp.x,62.,8.)-hp.y;vec3 tb=mix(A,B,smoothstep(-2.,2.,f2));vec3 q=mix(D,tb,smoothstep(-2.,2.,f));float ed=exp(-pow((f-7.)/6.,2.))+exp(-pow((f2-7.)/6.,2.))*step(.02,length(A-B)),sb=exp(-pow((f+8.)/9.,2.))+exp(-pow((f2+8.)/9.,2.))*step(.02,length(A-B));c=mix(c,lambri(c,q)*(1.-.2*sb)+ed*.12,k.r);
c+=k.b*smoothstep(.45,.8,ns(hp*vec2(.0042,.007)+vec2(tm*.09,-tm*.02)))*vec3(.26,.31,.36);c*=1.-fo*vec3(.12,.11,.08);col=mix(col,c,k.g);}}
o=vec4(col+(h1(gl_FragCoord.xy)-.5)/255.,1);}`);
  await G.espera(pg);const tC=G.tex(iC,1),tK=G.tex(iK,1),tL=iL?G.tex(iL,1):G.cru(1,1,new Uint8Array(4));let W=0,H=0,vert=0,E=1,g=[],T=0,pv=0,pq=0,api,A=rgb(PAL[cur]),B=A,D=rgb(PAL[window.corIdx||0]),J=[0,0,9,0],s=1,cx=0,by=0,uy=0,bal=0,vb=0;const m=[.1,-.1];
  function mede(){W=cv.clientWidth;H=cv.clientHeight;if(!W)return;vert=W/H<.8;const d=Math.min(devicePixelRatio||1,vert?2.4:2,Math.sqrt(3.4e6/(W*H)))*(api?.q||1);cv.width=Math.round(W*d);cv.height=Math.round(H*d);E=vert?.72:lim(W/1200,.7,1.4);
    if(vert){s=Math.min(W/2000,H*.00024);cx=W/2;by=H*.70}else{s=Math.min(H*.715/1258,W*.62/1756);cx=W*.645;by=H*.95}
    let z=3;const r=()=>(z=z*16807%2147483647)/2147483647;for(let i=0;i<9;i++)r();const n=vert?7:12;g=Array.from({length:n},(_,i)=>({x:(i+.5+(r()-.5)*.55)/n*W,L:(.24+r()**1.4*.76)*(vert?H*.15:H*.29),w:(12+r()*9)*E,f:r()*6}));const f=sec.querySelector('.frase');if(!vert)g.forEach(q=>{if(q.x<f.offsetLeft+f.offsetWidth)q.L=Math.min(q.L,H*.23)})}
  pede=i=>{if(tr<1||i==cur)return;const r=cts[i].getBoundingClientRect(),c=cv.getBoundingClientRect();A=rgb(PAL[cur]);ant=cur;cur=i;B=rgb(PAL[i]);tr=0;vb=1;marca(i);J=[W/2,0,0,.7]};
  const alvo=()=>{const r=sec.getBoundingClientRect(),h=innerHeight;return lim((-r.top+h*.30)/((r.height-h-M.sobra(sec))*.70+h*.30),0,1)};
  function passo(dt){T+=dt;const a=alvo();if(!ini&&a>.02){ini=1;const c=window.corIdx||0;D=rgb(PAL[c]);if(cur==c){cur=(c+3)%4==0?1:(c+3)%4;A=B=rgb(PAL[cur]);marca(cur)}}if(ini==1&&pv>.86){ini=2;avisa(cur)}if(ini&&a<=0&&pv<.02)ini=0;pq=mix(pq,a,1-Math.exp(-dt*13));pv=mix(pv,pq,1-Math.exp(-dt*13));if(tr<1){tr=Math.min(1,tr+dt/1.5);if(tr>=1){A=B;avisa(cur)}}J[2]+=dt;const v=(pv-uy)/dt;uy=pv;vb*=Math.exp(-dt*1.6);bal=mix(bal,lim(v*2.2,-1,1),1-Math.exp(-dt*4));m[0]=mix(m[0],.1+Math.sin(T*.5)*.5,.04);m[1]=mix(m[1],Math.cos(T*.4)*.35,.04)}
  function pinta(){const q=sua(pv/.72),yb=mix(-H*.42,vert?H*.335:H*.345,q);sec.style.setProperty('--q',lim((pv-.42)/.3,0,1));sec.classList.toggle('on',pv>.5);G.liga(pg,{C:tC,K:tK,L:tL});const u=pg.u;gl.viewport(0,0,cv.width,cv.height);gl.uniform2f(u.W,W,H);gl.uniform1f(u.dpr,cv.width/W);gl.uniform1f(u.tm,T);gl.uniform3fv(u.A,A);gl.uniform3fv(u.B,B);gl.uniform3fv(u.D,D);const k=s*(1+.012*Math.sin(T*.3));gl.uniform3f(u.H,cx-1358*k,by-1300*k,k);gl.uniform2fv(u.m,m);gl.uniform1f(u.E,E);gl.uniform1f(u.yb,yb);gl.uniform1f(u.casa,sua((pv-.22)/.78));gl.uniform1f(u.fl,iL?1:0);gl.uniform4fv(u.J,J);
    const t=tr<1?tr*tr*(3-2*tr):1;gl.uniform1f(u.onda,tr<1?mix(-H*.25,H*1.08,t):H*2);const a=new Float32Array(36);let mxL=0;g.forEach((d,i)=>{const L=d.L*(sua((pv-.12)/.7)*(1+.10*Math.sin(T*.55+d.f)+Math.max(0,bal)*.35)+vb*.16*sua(1-Math.abs(tr-.6)*2));mxL=Math.max(mxL,L);a.set([d.x,L,d.w],i*3)});gl.uniform3fv(u.g,a);gl.uniform1i(u.n,g.length);gl.uniform1f(u.dd,mxL+50*E);G.tri()}
  mede();cv.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;m[0]=mix(m[0],x/W*2-1,.12);m[1]=mix(m[1],y/H*2-1,.12);if(J[2]>.22&&y<H*.5)J=[x,y,0,.8]});cv.addEventListener('pointerdown',e=>{const r=cv.getBoundingClientRect();J=[e.clientX-r.left,e.clientY-r.top,0,1.6];if(e.clientY-r.top>by-1258*s&&tr>=1){const p=[e.clientX,e.clientY];const up=v=>{if(Math.hypot(v.clientX-p[0],v.clientY-p[1])<9)pede((cur+1)%4)};addEventListener('pointerup',up,{once:true})}});
  addEventListener('cor',e=>{});let z;addEventListener('resize',()=>{clearTimeout(z);z=setTimeout(()=>{if(cv.clientWidth!=W||Math.abs(cv.clientHeight-H)>90)mede()},160)});
  window.__cor={anda(n){for(let i=0;i<n;i++)passo(1/60);pinta()},pede:i=>pede(i)};
  if(calmo){pv=1;ini=1;pinta();const f=pede;pede=i=>{f(i);tr=1;A=B;avisa(cur);pinta()};return}
  if(!teste){passo(1/60);pinta();gl.finish();api=roda(sec,cv,dt=>{let t=dt;while(t>1e-4){const q=Math.min(t,1/60);passo(q);t-=q}pinta()},{lento:reserva});api.mede=mede}
}
if(!teste)M.depois(inicia);if(teste)inicia();else new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){o.disconnect();inicia()}},{rootMargin:'80%'}).observe(sec);
}
