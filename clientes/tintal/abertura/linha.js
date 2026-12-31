/* Cena 2: a letra L desce, vira linha de tinta e o rolo anda com a rolagem. */
{
const sec=document.getElementById('linha'),cv=sec.querySelector('canvas'),calmo=window.CALMO;
window.Linha=1;let caiu=0;const camadas=()=>window.LEVE&&window.Camadas?.serve(),desiste=()=>{if(caiu)return;caiu=1;if(camadas()){window.fraqueja();Camadas.linha()}else if(window.LEVE)window.linhaSimples?.();else window.levar?.()};addEventListener('fraco',()=>{if(camadas())desiste()});let foi=0;const inicia=()=>{if(foi||caiu)return;foi=1;if(window.FRACO)return desiste();if(camadas()&&!/#(teste|vivo)/.test(location.hash)){caiu=1;return Camadas.linha()}cv.addEventListener('webglcontextlost',e=>{e.preventDefault();window.Linha=0;desiste()});const gl=cv.getContext('webgl2',{alpha:false,antialias:false});
if(!gl||!(gl.getExtension('EXT_color_buffer_float')||gl.getExtension('EXT_color_buffer_half_float')))desiste();else{
const lim=(v,a,b)=>v<a?a:v>b?b:v,mix=(a,b,t)=>a+(b-a)*t,sua=t=>(t=lim(t,0,1))*t*(3-2*t);
const V=`#version 300 es
void main(){gl_Position=vec4(vec2(gl_VertexID==1?3:-1,gl_VertexID==2?3:-1),0,1);}`;
const C=`#version 300 es
precision highp float;out vec4 o;uniform vec2 W;uniform float tm;
float h1(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*37.);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
`;
const GEL=C+`uniform sampler2D G;uniform vec2 px;uniform float dt,mr;uniform vec4 M;
void main(){vec2 u=gl_FragCoord.xy*px,p=u*W;vec4 s=texture(G,u);vec2 l=texture(G,u+vec2(px.x,0)).xy+texture(G,u-vec2(px.x,0)).xy+texture(G,u+vec2(0,px.y)).xy+texture(G,u-vec2(0,px.y)).xy-4.*s.xy;
vec2 v=s.zw+dt*(-60.*s.xy-3.6*s.zw+230.*l),e=p-M.xy;v+=(M.zw*.5-v)*(1.-exp(-dt*20.))*exp(-dot(e,e)/(mr*mr))*step(.5,length(M.zw));v=clamp(v,-700.,700.);o=vec4(clamp(s.xy+v*dt,-26.,26.),v);}`;
const CAM=`uniform vec4 A[12];uniform vec4 B[12];uniform int n;
// caminho: A=(x,y,dx,dy) ou (cx,cy,raio,ang0); B=(tipo,compr,inicio,sentido)
vec3 cam(vec2 p){vec3 m=vec3(1e5,0,0);for(int i=0;i<n;i++){float L=B[i].y;if(B[i].x<.5){vec2 q=p-A[i].xy,d=A[i].zw;float s=dot(q,d),u=dot(q,vec2(-d.y,d.x)),c=clamp(s,0.,L);float e=length(vec2(s-c,u));if(e<m.x)m=vec3(e,abs(s-c)<1.2?u:lw*2.,B[i].z+c);}
else{vec2 q=p-A[i].xy;float r=length(q),a=(atan(q.y,q.x)-A[i].w)*B[i].w;a=mod(a+.6,6.28318)-.6;float s=a*A[i].z;if(s>=-1.2&&s<=L+1.2){float u=(A[i].z-r)*B[i].w;if(abs(u)<m.x)m=vec3(abs(u),u,B[i].z+s);}}}return m;}
`;
const ASSA=C+CAM.replace('uniform vec4 A','uniform float dpr,lw,tot,vira;uniform vec4 A')+`void main(){vec2 p=vec2(gl_FragCoord.x,W.y*dpr-gl_FragCoord.y)/dpr;p=gl_FragCoord.xy/dpr;vec3 c=cam(p);if(c.x>lw){o=vec4(0);return;}float u=c.y/(lw*.5),S=c.z;
float fio=ns(vec2(S*.020,u*17.))*.55+ns(vec2(S*.050,u*44.))*.45,casca=ns(p*.21)*.45+ns(p*.43+7.)*.35+ns(p*.85+3.)*.20,mancha=ns(vec2(S*.008,u*2.3+5.)),suj=ns(p*.16)*.6+ns(p*.36)*.4;
float alt=clamp(fio*.44+casca*.42+mancha*.22-.04,0.,1.);
float a=clamp((1.+.07*(ns(vec2(S*.075,u>0.?3.:9.))-.5)+.04*(ns(vec2(S*.3,u>0.?5.:2.))-.5)-abs(u))*lw*.5/1.2+.5,0.,1.);float falta=suj*.50+fio*.32+casca*.18-(.205+.20*smoothstep(.80,1.,abs(u))+.05*smoothstep(.85,1.,S/tot)-.05*mancha);a*=smoothstep(0.,.05,falta);
// respingos miúdos ao lado da faixa
if(abs(u)>1.05&&abs(u)<1.75&&(S<vira?u<0.:u>0.)){vec2 g=p/(lw*.17),id=floor(g),f=fract(g)-.5;float h=h1(id+3.);if(h>.90){vec2 k=(vec2(h1(id+11.),h1(id+23.))-.5)*.5;float r=.05+.17*h1(id+31.)*(1.75-abs(u));a=max(a,smoothstep(.05,-.05,length(f-k)-r));alt=.75;}}
o=vec4(u,S,alt,a);}`;
const FIM=C+M.ROLO+`uniform sampler2D G,L,Z;uniform float dpr,cab,tot,poca,pe,off,folha;uniform vec4 EL;uniform float P[3];
float cx(vec2 r,vec2 c,vec2 s,float k){vec2 d=abs(r-c)/s;return 1./(1.+exp((max(d.x,d.y)-1.)*k));}
float caixa(vec2 p,vec2 a,vec2 b){vec2 c=(a+b)*.5,h=(b-a)*.5,d=abs(p-c)-h;return length(max(d,0.))+min(max(d.x,d.y),0.);}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
// tinta que desce e vira faixa: letra L quando o nome tem L; sem L, uma curva
float ele(vec2 p){float r=lw*.09,cv=EL.z,d=caixa(p,vec2(EL.x,-400.)+r,vec2(EL.x+lw*.98,poca)-r)-r;if(pe>1.)d=smin(d,caixa(p,vec2(EL.x,EL.y-lw*.5)+r,vec2(EL.x+pe,EL.y+lw*.5)-r)-r,lw*mix(.10,.62,cv));
if(cv>.5){d=max(d,max(EL.x-p.x,p.y-EL.y-lw*.5));float R=lw*.98;vec2 c=vec2(EL.x+R,EL.y+lw*.5-R);if(p.x<c.x&&p.y>c.y)d=max(d,length(p-c)-R);}
float y0=EL.y+lw*.42;for(int i=0;i<3;i++){float L=P[i];if(L>1.){float x=EL.x+lw*(i==0?mix(.20,.95,cv):i==1?mix(.62,1.32,cv):mix(1.42,1.86,cv)),s=clamp((p.y-y0)/L,0.,1.);float w=lw*mix(.075,.045,s)+lw*.05*smoothstep(.8,1.,s)+lw*.10*exp(-(p.y-y0)/(lw*.10));w=min(w,lw*.2);d=smin(d,cap(p,vec2(x,y0),vec2(x,y0+L))-w,lw*.10);}}return d;}
float alt(vec2 p){float x=clamp(-ele(p)/(lw*.30),0.,1.);return sqrt(1.-(1.-x)*(1.-x))*lw*.30;}
vec3 brilho(vec3 c,vec2 g,vec2 p){g+=vec2(ns(p*.013+tm*.2)-ns(p*.013+vec2(.7,0)+tm*.2),ns(p*.013+tm*.2)-ns(p*.013+vec2(0,.7)+tm*.2))*.16;vec3 n=normalize(vec3(-g*1.9,1.));float df=max(dot(n,normalize(vec3(-.5,-.68,.54))),0.);vec2 r=2.*n.z*n.xy;
float e=cx(r,vec2(-.42,-.62),vec2(.25,.19),16.)+cx(r,vec2(.52,-.38),vec2(.07,.34),12.)*.42+pow(max(-r.y,0.),2.)*.17;return c*(.56+.60*df)+pow(c,vec3(.75))*.17*(1.-n.z)+e*(.36+.9*pow(1.-n.z,3.));}
void main(){vec2 p=vec2(gl_FragCoord.x,cv_y())/dpr;}`.replace('void main(){vec2 p=vec2(gl_FragCoord.x,cv_y())/dpr;}',`void main(){vec2 p=vec2(gl_FragCoord.x/dpr,W.y-gl_FragCoord.y/dpr);vec2 j=texture(G,p/W).xy;
vec3 col=vec3(.973,.961,.922)*(1.012-.035*p.x/W.x)*(1.008-.02*p.y/W.y)*(.988+.022*ns(p*.006+3.))+(ns(p*.7)-.5)*.012;col=mix(vec3(.915,.898,.86),col,smoothstep(-40.,W.y*.30,p.y+off));
float ts=max(W.x*.55,W.y*.8);vec2 lu=vec2(p.x/ts,1.-(W.y-p.y)/ts);lu.x=1.-(W.x-p.x)/ts;lu.y=(W.y-p.y)/ts;lu+=vec2(sin(tm*.7+lu.y*4.)+.5*sin(tm*1.53+lu.x*7.),cos(tm*.61+lu.x*5.))*.0065;float fo=folha*step(0.,lu.x)*step(0.,lu.y)*step(lu.y,1.)*texture(L,lu).r;col*=1.-fo*vec3(.075,.07,.055);
// faixa
vec2 pj=p-j;vec4 K=texture(Z,pj/W);float u=K.r,S=K.g;
if(K.a<.99||S<cab+4.){float sm=texture(Z,(pj-vec2(2,3))/W).a*step(texture(Z,(pj-vec2(2,3))/W).g,cab);col*=1.-.13*sm;}
if(K.a>0.&&S<cab+2.){float vivo=smoothstep(cab+1.,cab-3.,S),fio=K.b,a=K.a*vivo;
float molh=exp(-max(cab-S,0.)/(lw*7.));vec2 gf=vec2(texture(Z,(pj+vec2(1.6,0))/W).b-fio,texture(Z,(pj+vec2(0,1.6))/W).b-fio);float f2=fio+gf.x+gf.y;vec2 gj=vec2(length(texture(G,(p+vec2(6,0))/W).xy)-length(texture(G,(p-vec2(6,0))/W).xy),length(texture(G,(p+vec2(0,6))/W).xy)-length(texture(G,(p-vec2(0,6))/W).xy))/12.;
vec3 t=cor*(.90+.46*(fio-.5))+exp(-pow((abs(u)-.94)/.045,2.))*.11*(u>0.?-1.:1.);t+=(f2-fio)*mix(vec3(1),cor,.35)*.40*(.55+molh);vec3 nn=normalize(vec3(-gj*2.2+gf*.7,1.));t+=pow(max(dot(nn,normalize(vec3(-.35,-.55,.62))),0.),26.)*(.12+.40*molh+.45*exp(-max(cab-S,0.)/(lw*.8)))+clamp(-gj.x-gj.y,-.4,.6)*.35;col=mix(col,t,a);}
// letra L
if(p.x<EL.x+pe+lw&&p.y<EL.y+lw*4.&&poca>0.){float d=ele(pj);float ds=min(ele(pj-vec2(9,13)*lw/98.),ele(pj-vec2(3,4)));float some=pe>lw*1.2?1.-smoothstep(EL.x+lw*1.7,EL.x+lw*3.1,p.x):1.;if(cab>0.)some*=smoothstep(2.,-2.,p.x-EL.x-lw*1.3-cab);col*=1.-.26*smoothstep(lw*.13,-lw*.08,ds)*smoothstep(-1.,2.,d)*some*step(EL.y-lw*9.,p.y);
if(d<1.5){float h=1.3;vec2 g=vec2(alt(pj+vec2(h,0))-alt(pj-vec2(h,0)),alt(pj+vec2(0,h))-alt(pj-vec2(0,h)))/(2.*h);col=mix(col,brilho(cor,g+(j-texture(G,(p+vec2(5,5))/W).xy)*.12,p),smoothstep(1.,-1.,d)*some);}}
if(cab>0.)col=rolo(col,p);
o=vec4(col+(h1(gl_FragCoord.xy)-.5)/255.,1);}`);
const prog=f=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,V],[gl.FRAGMENT_SHADER,f]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);gl.attachShader(p,h)}gl.linkProgram(p);let u;return{p,get u(){if(u)return u;if(!gl.getProgramParameter(p,gl.LINK_STATUS))console.error(gl.getProgramInfoLog(p));u={};for(let i=0,n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i<n;i++){const a=gl.getActiveUniform(p,i);u[a.name.replace('[0]','')]=gl.getUniformLocation(p,a.name)}return u}}};
const pg=prog(GEL),pf=prog(FIM),pa=prog(ASSA);gl.bindVertexArray(gl.createVertexArray());
const novo=(w,h,i,t,d)=>{const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,i,w,h,0,gl.RGBA,t,d);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);return x};
const alvo=(w,h)=>{const x=novo(w,h,gl.RGBA16F,gl.HALF_FLOAT,null),b=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,b);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,x,0);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);return{x,b,w,h}};
let W=0,H=0,vert=0,lw=98,seg=[],tot=1,GA,GB,ZZ,runs=[],qual=1,T=0,pv=0,pq=0,cab=0,cabA=0,folhas=null;const vz=novo(1,1,gl.RGBA8,gl.UNSIGNED_BYTE,new Uint8Array(4)),el={x:0,y:0};
const t1=sec.querySelector('.l1'),t2=sec.querySelector('.l2'),t3=sec.querySelector('.l3');
function mede(){const w=cv.clientWidth,h=cv.clientHeight;if(!w)return;W=w;H=h;vert=W/H<.8;const d=Math.min(devicePixelRatio||1,2,Math.sqrt(3.2e6/(W*H)))*qual;cv.width=Math.round(W*d);cv.height=Math.round(H*d);for(const a of[GA,GB])if(a){gl.deleteTexture(a.x);gl.deleteFramebuffer(a.b)}const gw=vert?72:140,gh=Math.round(gw*H/W);GA=alvo(gw,gh);GB=alvo(gw,gh);
  seg=[];tot=0;const reta=(x,y,x2,y2)=>{const L=Math.hypot(x2-x,y2-y);seg.push({a:[x,y,(x2-x)/L,(y2-y)/L],b:[0,L,tot,1]});tot+=L},arco=(cx,cy,r,a,ang)=>{const L=Math.abs(ang)*r;seg.push({a:[cx,cy,r,a],b:[1,L,tot,Math.sign(ang)]});tot+=L};
  const PI=Math.PI;const poe=(t,y,x,f,px=0)=>{t.style.left=x+'px';t.style.top=y-lw/2+'px';t.firstElementChild.style.cssText=`height:${lw}px;font-size:${f}px`;};
  if(vert){lw=Math.min(W*.238,H*.122);const r=lw*.66,x0=8+lw/2,x1=W-x0,y1=H*.165,y2=H*.435,y3=H*.705,f=Math.min(34,W*.082),tx=x0+r-lw*.55;el.x=-999;el.y=-999;reta(x0,-lw,x0,y1-r);arco(x0+r,y1-r,r,PI,-PI/2);reta(x0+r,y1,x1-r,y1);arco(x1-r,y1+r,r,-PI/2,PI/2);reta(x1,y1+r,x1,y2-r);arco(x1-r,y2-r,r,0,PI/2);reta(x1-r,y2,x0+r,y2);arco(x0+r,y2+r,r,-PI/2,-PI/2);reta(x0,y2+r,x0,y3-r);arco(x0+r,y3-r,r,PI,-PI/2);reta(x0+r,y3,W+lw*3.4,y3);
    runs=[[t1,2,1],[t2,6,-1],[t3,10,1]];for(const[t,y]of[[t1,y1],[t2,y2],[t3,y3]])poe(t,y,tx,f);const p1=t1.querySelector('p'),p2=t2.querySelector('p'),xx=lw+20;p1.style.marginLeft=22-tx+'px';p1.style.width=W-lw-44+'px';p2.style.marginLeft=xx-tx+'px';p2.style.width=W-xx-16+'px'}
  else{lw=Math.min(W*.094,H*.172);const y1=H*.222,y2=H*.594,R=(y2-y1)/2,xe=W*.05,x2=W-R-lw/2-W*.008,r=lw*.98,xf=W*.145;el.x=xe;el.y=y1;reta(xe+lw*1.3,y1,x2,y1);arco(x2,y1+R,R,-PI/2,PI);reta(x2,y2,xf+r,y2);arco(xf+r,y2+r,r,-PI/2,-PI/2);reta(xf,y2+r,xf,H+lw*3.2);
    const f=Math.min(56,W*.044,H*.086);runs=[[t1,0,1],[t2,2,-1]];poe(t1,y1,W*.342,f);poe(t2,y2,W*.342,f);t3.style.left=W*.342+'px';t3.style.top=H*.835+'px';t3.firstElementChild.style.fontSize=f+'px'}
  if(ZZ){gl.deleteTexture(ZZ.x);gl.deleteFramebuffer(ZZ.b)}ZZ=alvo(cv.width,cv.height);const A=new Float32Array(48),B=new Float32Array(48),u=pa.u;seg.forEach((g,i)=>{A.set(g.a,i*4);B.set(g.b,i*4)});gl.useProgram(pa.p);gl.bindFramebuffer(gl.FRAMEBUFFER,ZZ.b);gl.viewport(0,0,ZZ.w,ZZ.h);gl.uniform2f(u.W,W,H);gl.uniform1f(u.dpr,cv.width/W);gl.uniform1f(u.lw,lw);gl.uniform1f(u.tot,tot);gl.uniform1f(u.vira,seg[runs[1][1]].b[2]-lw*.3);gl.uniform4fv(u.A,A);gl.uniform4fv(u.B,B);gl.uniform1i(u.n,seg.length);gl.drawArrays(gl.TRIANGLES,0,3)}
function ponto(s){s=lim(s,0,tot-.01);const g=seg.find(g=>s<=g.b[1]+g.b[2])||seg.at(-1),k=s-g.b[2];if(!g.b[0])return[g.a[0]+g.a[2]*k,g.a[1]+g.a[3]*k,g.a[2],g.a[3]];const a=g.a[3]+k/g.a[2]*g.b[3];return[g.a[0]+Math.cos(a)*g.a[2],g.a[1]+Math.sin(a)*g.a[2],-Math.sin(a)*g.b[3],Math.cos(a)*g.b[3]]}
const m={x:-999,y:-999,vx:0,vy:0,t:0};cv.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top,n=performance.now(),d=Math.max(8,n-m.t)/1000;if(d<.12){m.vx=lim((x-m.x)/d,-900,900);m.vy=lim((y-m.y)/d,-900,900)}m.x=x;m.y=y;m.t=n});
const cor=[.102,.231,.816];let giro=0,vg=0,ant=0,vis=false,sm=0,qn=0;
const passoOn=()=>document.documentElement.classList.contains('passo');function alvoP(){const r=sec.getBoundingClientRect(),h=innerHeight;return lim((-r.top+h*.12)/(r.height-M.sobra(sec)-h*.88),0,1)}
function quadro(dt,so){if(!seg.length)return;T+=dt;const pa=calmo?1:alvoP();if(passoOn()&&location.hash!='#teste'){const q=sec.getBoundingClientRect(),h=innerHeight;if(q.top>h*.9)pq=pv=0;else if(q.top<h*.45){pq=Math.min(1,pq+dt*.25);pv=mix(pv,pq,1-Math.exp(-dt*9))}}else{pq=calmo?1:mix(pq,pa,1-Math.exp(-dt*10));pv=calmo?1:mix(pv,pq,1-Math.exp(-dt*9))};const c=window.corViva||cor;for(let i=0;i<3;i++)cor[i]=mix(cor[i],c[i],1-Math.exp(-dt*3));
  const pI=vert?0:.10,k=lim((pv-pI)/(.985-pI),0,1);cabA=cab;cab=k*(tot-(calmo&&!vert?lw*3.4+H*.18:0));const vel=(cab-cabA)/dt;
  {const c=Math.sin(Math.atan2(ponto(cab+lw*.5)[3],ponto(cab+lw*.5)[2])-Math.atan2(ponto(cab-lw*.4)[3],ponto(cab-lw*.4)[2]));vg+=(-62*giro-7.5*vg+lim(vel*.012,-7,7)*Math.sin(T*2.3+cab*.006)-lim(vel*.09,-30,30)*c)*dt};giro+=vg*dt;const h=ponto(cab),a=Math.atan2(h[3],h[2])+lim(giro,-.5,.5),poca=vert?0:mix(-lw,el.y+lw*.5,sua(pv/.055)),pe=vert?0:mix(0,lw*3.2,sua((pv-.05)/.055));
  gl.useProgram(pg.p);gl.bindFramebuffer(gl.FRAMEBUFFER,GB.b);gl.viewport(0,0,GB.w,GB.h);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,GA.x);gl.uniform1i(pg.u.G,0);gl.uniform2f(pg.u.W,W,H);gl.uniform2f(pg.u.px,1/GB.w,1/GB.h);gl.uniform1f(pg.u.dt,Math.min(dt,1/50));gl.uniform1f(pg.u.mr,lw*.45);gl.uniform4f(pg.u.M,m.x,m.y,m.vx,m.vy);gl.drawArrays(gl.TRIANGLES,0,3);[GA,GB]=[GB,GA];m.vx*=.8;m.vy*=.8;
  // textos: aparecem quando o rolo passa
  for(const[t,q,dir]of runs){const g=seg[q],a=g.b[2]-lw*.7,b=a+g.b[1]+lw*1.4,L=t.offsetLeft,e=t.firstElementChild,w=e.offsetWidth;let f=cab<a?0:cab>b?1:dir>0?lim((h[0]-lw*.2-L)/w,0,1):lim((L+w-h[0]-lw*.2)/w,0,1);e.style.clipPath=dir>0?`inset(-10px ${(1-f)*(w+12)-12}px -10px -10px)`:`inset(-10px -10px -10px ${(1-f)*(w+12)-12}px)`;t.classList.toggle('on',f>.6)}
  if(!vert)t3.classList.toggle('on',cab>seg[4].b[2]-lw);
  if(so)return;const u=pf.u;gl.useProgram(pf.p);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,cv.width,cv.height);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,GA.x);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,folhas||vz);gl.uniform1i(u.G,0);gl.uniform1i(u.L,1);gl.uniform2f(u.W,W,H);
  gl.uniform1f(u.tm,T);gl.uniform1f(u.dpr,cv.width/W);gl.uniform1f(u.lw,lw);gl.uniform1f(u.cab,k>0?cab:-9);gl.uniform1f(u.tot,tot);gl.uniform1f(u.poca,poca);gl.uniform1f(u.pe,pe);gl.uniform1f(u.off,Math.max(0,-sec.getBoundingClientRect().top));gl.uniform1f(u.folha,folhas?1:0);gl.uniform1f(u.rol,cab);gl.uniform3fv(u.cor,cor);
  gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,ZZ.x);gl.uniform1i(u.Z,2);gl.uniform4f(u.Hd,h[0],h[1],Math.cos(a),Math.sin(a));gl.uniform4f(u.EL,el.x,el.y,CLIENTE.curto.includes('L')?0:1,0);const g=sua((pv-.07)/.25);gl.uniform1fv(u.P,[lw*(1.45*g+.05*Math.sin(T*.6)*g),lw*.52*sua((pv-.10)/.3),lw*(.62*sua((pv-.12)/.4)+.04*Math.sin(T*.8+1)*g)]);gl.drawArrays(gl.TRIANGLES,0,3)}
const im=new Image;im.onload=()=>{folhas=novo(1,1,gl.RGBA8,gl.UNSIGNED_BYTE,new Uint8Array(4));gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,im);if(calmo)quadro(.016)};im.src=(window.ATIVOS||{})['folhas.webp']||'folhas.webp';
let baixa=0;function laco(t){if(window.SEMVIDEO||caiu)return;if(window.FRACO&&camadas()){desiste();return}const rc=sec.getBoundingClientRect();if(!vis||document.hidden||(rc.top>innerHeight*.35&&pv<.002)||(rc.bottom<innerHeight*.97&&pv>.997)||(passoOn()&&rc.bottom<innerHeight*.6)){ant=0;sm=qn=0;requestAnimationFrame(laco);return}if(baixa&&M.parada()){baixa=0;qual*=.8;mede()}const dt=ant?lim((t-ant)/1000,.004,.05):1/60;if(ant){sm+=t-ant;if(++qn==30){if(sm/30>(window.LEVE?42:75)&&qual<=.55){gl.getExtension('WEBGL_lose_context')?.loseContext();desiste();window.Linha=0;return}if(sm/30>22&&qual>.8||sm/30>37&&qual>.5)baixa=1;sm=qn=0}}ant=t;quadro(dt);requestAnimationFrame(laco)}
new IntersectionObserver(e=>{vis=e.at(-1).isIntersecting;if(vis&&calmo)quadro(.016)}).observe(sec);let z;addEventListener('resize',()=>{clearTimeout(z);z=setTimeout(()=>{if(cv.clientWidth!=W||Math.abs(cv.clientHeight-H)>90){mede();if(calmo)quadro(.016)}},160)});
const kx=gl.getExtension('KHR_parallel_shader_compile'),pronto=async()=>{if(kx)for(const g of[pg,pa,pf])for(let i=0;i<200&&!gl.getProgramParameter(g.p,kx.COMPLETION_STATUS_KHR);i++)await new Promise(r=>setTimeout(r,25))};
document.fonts.ready.then(pronto).then(()=>{mede();window.__linha=(n,so)=>{for(let i=0;i<n;i++)quadro(1/60,i<n-1)};if(calmo)quadro(.016);else if(location.hash!='#teste'){quadro(.016);gl.finish();requestAnimationFrame(laco)}});
}};
new IntersectionObserver((e,ob)=>{if(e.at(-1).isIntersecting){ob.disconnect();if(location.hash!='#teste'&&!window.SEMVIDEO&&!(window.LEVE&&calmo))inicia()}},{rootMargin:'90%'}).observe(sec);if(location.hash=='#teste')inicia();else M.depois(()=>{if(!window.SEMVIDEO&&!(window.LEVE&&calmo))inicia()});
}
