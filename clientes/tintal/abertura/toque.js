/* Abertura no celular: relevo das letras já pronto; ao vivo só brilho, gelatina e a tinta do dedo. Uma passada por quadro. */
window.Toque=async function(box,w,h,cv){
const{lim,mix,sua,PAL,rgb,BASE,img,abre,roda,teste}=M,AW=390,AH=680,H0=[-39.2478,418.7467,.1737];
const G=abre(cv);if(!G)throw 0;cv.addEventListener('webglcontextlost',e=>{e.preventDefault();r.mata();r.fim?.()});const gl=G.gl,[iR,iP,iC,iK]=await Promise.all(['leve/relevo.webp','leve/parede.webp','leve/casa.webp','leve/masc.webp'].map(img));
const p=G.prog(BASE+`uniform sampler2D N,F,C,K,T,J;uniform vec3 A,B,H;uniform vec2 m;uniform float vs;
vec2 des(vec2 p){return (texture(J,p/W).rg-.50196)*40.;}
void main(){vec2 p=vec2(gl_FragCoord.x,0.)/dpr;p.y=W.y-gl_FragCoord.y/dpr;vec2 u=p/W,d=des(p);vec3 col=texture(F,u).rgb;
vec2 q=(p-d)/W;vec4 n=texture(N,q);float cn=smoothstep(.35,.65,texture(T,q).g);
if(n.b>.01){vec2 s=(n.rg-.50196)*2.,j=vec2(length(des(p+vec2(5,0)))-length(des(p-vec2(5,0))),length(des(p+vec2(0,5)))-length(des(p-vec2(0,5))))*.11;s-=j;s+=vec2(sin(p.y*.05+tm*.9+sin(p.x*.03)),cos(p.x*.045-tm*.7))*.028;float l=min(length(s),.985);s=normalize(s+1e-5)*l;
col=mix(col,tinta(mix(A,B,cn),vec3(s,sqrt(1.-l*l)),m),n.b);}
// tinta do dedo: volume de verdade na parede e nas letras
vec4 t=texture(T,u);vec2 e=vec2(1.6,0);float r=t.r*vs;vec2 g=vs*vec2(texture(T,(p+e)/W).r-texture(T,(p-e)/W).r,texture(T,(p+e.yx)/W).r-texture(T,(p-e.yx)/W).r)/3.2*15.;float cu=smoothstep(.35,.65,t.g),vi=1.;
float so=vs*max(texture(T,(p-vec2(4,6))/W).r,texture(T,(p-vec2(7,10))/W).r*.8);col*=1.-.26*smoothstep(.12,.5,so)*(1.-smoothstep(.1,.3,r))*vi;
if(r>.05){vec3 nn=normalize(vec3(-g*1.7+vec2(ns(p*.05+tm*.3)-.5,ns(p*.05+7.)-.5)*.10,1.));col=mix(col,tinta(B,nn,m),smoothstep(.14,.30,r)*vi);}
// casa
vec2 hp=(p-H.xy)/H.z,hu=hp/vec2(2720,1536);if(hu.x>0.&&hu.x<1.&&hu.y>0.&&hu.y<1.){float se=smoothstep(1188.,1215.,hp.y)*(step(hp.x,1100.)+step(1615.,hp.x));hu.x+=se*(ns(hp*.022+vec2(tm*.9,0))-.5)*9./2720.;vec3 k=texture(K,hu).rgb;if(k.g>.01){vec3 c=texture(C,hu).rgb;
float ra=(ns(p*.55)-.5)*.16+(ns(p*vec2(.12,.9))-.5)*.10,cv=max(cu,smoothstep(.22,.30,r+ra)*vi);float lb=clamp(-g.y,0.,1.)*vi*step(.05,r);
c=mix(c,lambri(c,mix(A,B,cv))*(1.-.20*clamp(g.y,0.,1.)*vi*(1.-cv))+lb*.10*cv+cv*vi*smoothstep(.7,1.,r)*.05,k.r);
c+=k.b*smoothstep(.45,.8,ns(hp*vec2(.0042,.007)+vec2(tm*.09,-tm*.02)))*vec3(.26,.31,.36);col=mix(col,c,k.g);}}
o=vec4(col+(h1(gl_FragCoord.xy)-.5)/255.,1);}`);
await G.espera(p);const tN=G.tex(iR,1),tF=G.tex(iP),tC=G.tex(iC,1),tK=G.tex(iK,1),GX=20,GY=35,gd=new Float32Array(GX*GY*4),gb=new Uint8Array(GX*GY*4),tJ=G.cru(GX,GY,gb.fill(128));
const mk=document.createElement('canvas');mk.width=AW;mk.height=AH;const x=mk.getContext('2d',{willReadFrequently:false});const limpa=()=>{x.globalCompositeOperation='source-over';x.fillStyle='#000';x.fillRect(0,0,AW,AH)};limpa();const tT=G.tex(mk);
const bola=document.createElement('canvas');bola.width=bola.height=64;{const b=bola.getContext('2d'),g=b.createRadialGradient(32,32,0,32,32,32);for(let i=0;i<=10;i++){const t=i/10;g.addColorStop(t,`rgba(${Math.round(255*Math.sqrt(1-t*t))},0,0,1)`)}b.fillStyle=g;b.beginPath();b.arc(32,32,32,0,7);b.fill()}
const carimbo=(X,Y,r)=>{x.globalCompositeOperation='lighten';x.drawImage(bola,X-r,Y-r,r*2,r*2)},risco=(a,b,r)=>{const d=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.max(1,Math.ceil(d/(r*.22)));for(let i=1;i<=n;i++)carimbo(mix(a[0],b[0],i/n),mix(a[1],b[1],i/n),r*(1+.05*Math.sin(i*.7)))};
let A=[...rgb(PAL[0])],cur=0,prox=0,B=[...rgb(PAL[0])],corr=null,seca=0,pts=[],sujo=1,T=0,ult=-9,gasto=0,d=1,soc=2,api,fan=null,espera=5,aoMudar=()=>{};
const dedo={x:0,y:0,vx:0,vy:0,on:0},empurra=(X,Y,vx,vy,r)=>{for(let j=0;j<GY;j++)for(let i=0;i<GX;i++){const a=(i+.5)/GX*AW-X,b=(j+.5)/GY*AH-Y,f=Math.exp(-(a*a+b*b)/(r*r)),k=(j*GX+i)*4;gd[k+2]+=vx*f;gd[k+3]+=vy*f}};
function gel(dt){const v=Math.hypot(dedo.vx,dedo.vy);if(v>5){const k=v>700?700/v:1;empurra(dedo.x,dedo.y,dedo.vx*k*.24,dedo.vy*k*.24,48)}dedo.vx*=.7;dedo.vy*=.7;
  for(let j=0;j<GY;j++)for(let i=0;i<GX;i++){const k=(j*GX+i)*4;for(let c=0;c<2;c++){const s=gd[k+c],l=(i?gd[k-4+c]:s)+(i<GX-1?gd[k+4+c]:s)+(j?gd[k-GX*4+c]:s)+(j<GY-1?gd[k+GX*4+c]:s)-4*s;gd[k+2+c]=lim(gd[k+2+c]+dt*(-95*s-4.4*gd[k+2+c]+95*l),-420,420)}}
  for(let k=0;k<gd.length;k+=4){gd[k]=lim(gd[k]+gd[k+2]*dt,-17,17);gd[k+1]=lim(gd[k+1]+gd[k+3]*dt,-17,17);gb[k]=lim(Math.round(gd[k]*6.375+128),0,255);gb[k+1]=lim(Math.round(gd[k+1]*6.375+128),0,255)}
  gl.bindTexture(gl.TEXTURE_2D,tJ);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,GX,GY,gl.RGBA,gl.UNSIGNED_BYTE,gb)}
const pinga=(X,Y,r,L)=>pts.length<26&&(L=Math.min(L,612-Y))>4&&pts.push({X,Y,r,L,v:0,vm:40+Math.random()*110,s:Math.random()*9});
function passaDedo(a,b){if(seca)pronta();const l=Math.hypot(b[0]-a[0],b[1]-a[1]);risco(a,b,14);gasto+=l;if(Math.random()<l/75)pinga(b[0]+(Math.random()-.5)*14,b[1]+8,3.4+Math.random()*2.6,24+Math.random()*95);sujo=1}
function borra(X,Y){if(seca)pronta();carimbo(X,Y,27);for(let i=0;i<9;i++){const a=Math.random()*6.3,q=26+Math.random()*30;carimbo(X+Math.cos(a)*q,Y+Math.sin(a)*q*.85,2.5+Math.random()*6.5)}for(let i=0;i<4;i++)pinga(X+(Math.random()-.5)*32,Y+12,4+Math.random()*2.5,40+Math.random()*120);empurra(X,Y,(Math.random()-.5)*120,170,70);gasto+=110;sujo=1}
function muda(i){if(corr)return;pronta();ciclo=0;prox=i;B=[...rgb(PAL[i])];const g=[];for(let q=0;q<11;q++)g.push([(q+.5+(Math.random()-.5)*.7)/11*AW,5+Math.random()*7,20+Math.random()**1.5*170,.7+Math.random()*.6]);corr={t:0,g,s:Math.random()*9};aoMudar(i);empurra(AW/2,150,0,200,190);soc=2}
function cortina(dt){const c=corr;c.t+=dt;const u=c.t/1.55,y=AH*(u*u*(3-2*u)*1.35-.30),E=q=>y+Math.sin(q*.018+c.s)*12+Math.sin(q*.045+c.s*2)*5;x.globalCompositeOperation='lighten';x.fillStyle='#0f0';x.beginPath();x.moveTo(0,-9);x.lineTo(AW,-9);x.lineTo(AW,E(AW));for(let q=c.g.length;q--;){const[X,r,L,v]=c.g[q],yy=E(X),l=L*Math.min(1,u*1.7)*v;x.lineTo(X+r*2.2,E(X+r*2.2));x.quadraticCurveTo(X+r,yy,X+r,yy+r);x.lineTo(X+r,yy+l);x.arc(X,yy+l,r,0,Math.PI);x.lineTo(X-r,yy+r);x.quadraticCurveTo(X-r,yy,X-r*2.2,E(X-r*2.2))}x.lineTo(0,E(0));x.fill();sujo=1;if(u>=1){corr=null;cur=prox;A=B;seca=.55;pts=[];gasto=0}}
function pronta(){seca=0;prox=cur;B=[...rgb(PAL[cur])];limpa();pts=[];sujo=1}
// ninguém mexendo: um dedo fantasma mostra que dá para pintar
const PES=[[82,299],[98,299],[180,299],[242,299],[332,299],[68,447],[152,447],[231,447],[290,447],[318,447],[352,447]];let prox_p=3,ciclo=0;
function escorre(dt){if(corr||seca)return;ciclo+=dt;if(ciclo>15){ciclo=0;prox_p=1.2;seca=.9;return}if(ciclo<10&&(prox_p-=dt)<0){prox_p=.9+Math.random()*1.5;const q=PES[Math.random()*PES.length|0];if(pts.length<5)pts.push({X:q[0]+(Math.random()-.5)*8,Y:q[1]-6,r:3+Math.random()*1.5,L:(q[1]<400?18:26)+Math.random()*(q[1]<400?16:70),v:0,vm:26+Math.random()*46,s:Math.random()*9})}}
function sozinho(dt){return;if(T-ult<espera||corr||seca)return;if(!fan){fan={t:0,a:null};return}fan.t+=dt;const u=fan.t/3.4;if(u<1){const b=[195+Math.sin(fan.t*3.3-1.5)*128,mix(478,610,u)+Math.cos(fan.t*6)*7];if(fan.a){dedo.x=b[0];dedo.y=b[1];passaDedo(fan.a,b)}fan.a=b}else if(u>1.35){fan=null;ult=T+2;muda(prox)}}
function passo(dt){T+=dt;if((soc-=dt)<0&&!dedo.on){soc=.9+Math.random()*1.3;empurra(50+Math.random()*290,210+Math.random()*220,(Math.random()-.5)*150,(Math.random()-.3)*150,60)}escorre(dt);
  for(let q=pts.length;q--;){const g=pts[q],y=g.Y;g.v=mix(g.v,g.vm*(Math.random()<.04?.2:1),1-Math.exp(-dt*6));g.Y+=g.v*dt;g.L-=g.Y-y;risco([g.X+Math.sin(y*.05+g.s),y],[g.X+Math.sin(g.Y*.05+g.s),g.Y],g.r*(g.L<8?1.35:1));sujo=1;if(g.L<0)pts.splice(q,1)}
  if(corr)cortina(dt);else if(seca&&(seca-=dt)<=0)pronta();gel(dt)}
function pinta(){if(sujo){G.sobe(tT,mk);sujo=0}G.liga(p,{N:tN,F:tF,C:tC,K:tK,T:tT,J:tJ});const u=p.u;gl.viewport(0,0,cv.width,cv.height);gl.uniform2f(u.W,AW,AH);gl.uniform1f(u.tm,T);gl.uniform1f(u.dpr,cv.width/AW);gl.uniform3fv(u.A,A);gl.uniform3fv(u.B,B);gl.uniform3fv(u.H,H0);gl.uniform1f(u.vs,seca?sua(seca/.55):1);gl.uniform2f(u.m,.18+Math.sin(T*.55)*.55,-.08+Math.cos(T*.43)*.4);G.tri()}
function mede(){d=Math.min(devicePixelRatio||1,2.2)*(api?.q||1);cv.width=Math.round(w*d);cv.height=Math.round(h*d)}mede();
const pos=e=>{const b=cv.getBoundingClientRect();return[(e.clientX-b.left)/b.width*AW,(e.clientY-b.top)/b.height*AH]};let an=null,mx=0;
cv.addEventListener('pointerdown',e=>{an=pos(e);mx=0;ult=T;fan=null;espera=9;dedo.on=1});
cv.addEventListener('pointermove',e=>{const q=pos(e);if(!an){if(e.pointerType!='mouse')return;an=q}ult=T;const l=Math.hypot(q[0]-an[0],q[1]-an[1]);if(l<1.5||corr)return;mx+=l;dedo.vx=lim((q[0]-an[0])*60,-700,700);dedo.vy=lim((q[1]-an[1])*60,-700,700);dedo.x=q[0];dedo.y=q[1];an=q});
const solta=e=>{if(an&&mx<8&&e?.type=='pointerup')empurra(an[0],an[1],0,150,60);an=null;dedo.on=0};cv.addEventListener('pointerup',solta);cv.addEventListener('pointercancel',solta);cv.addEventListener('pointerleave',()=>an=null);
passo(1/60);pinta();
const r={muda(i){ult=T;fan=null;espera=9;muda(i)},salta(i){corr=null;seca=0;fan=null;cur=i;A=rgb(PAL[i]);prox=i;B=[...rgb(PAL[i])];limpa();pts=[];gasto=0;sujo=1},get cur(){return cur},get ocupado(){return!!corr},set aoMudar(f){aoMudar=f},tam(a,b){w=a;h=b;mede();pinta()},anda(n){for(let i=0;i<n;i++)passo(1/60);pinta()},toca:borra,arrasta(a,b){dedo.x=b[0];dedo.y=b[1];dedo.vx=(b[0]-a[0])*20;passaDedo(a,b)},fim:null};
api=roda(box,cv,dt=>{let t=dt;while(t>1e-4){const s=Math.min(t,1/60);passo(s);t-=s}pinta()},{piso:.8,lento:()=>r.fim?.(),dorme:()=>scrollY>innerHeight*.12});api.mede=mede;r.mata=()=>api.mata();return r};
