/* Cena 2: a letra L desce, vira linha de tinta e o rolo anda com a rolagem. */
{
const sec=document.getElementById('linha'),cv=sec.querySelector('canvas'),calmo=matchMedia('(prefers-reduced-motion:reduce)').matches;
window.Linha=1;const desiste=()=>window.LEVE?window.linhaSimples?.():window.levar?.();let foi=0;const inicia=()=>{if(foi)return;foi=1;const gl=cv.getContext('webgl2',{alpha:false,antialias:false});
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
const ASSA=C+CAM.replace('uniform vec4 A','uniform float dpr,lw,tot;uniform vec4 A')+`void main(){vec2 p=vec2(gl_FragCoord.x,W.y*dpr-gl_FragCoord.y)/dpr;p=gl_FragCoord.xy/dpr;vec3 c=cam(p);if(c.x>lw){o=vec4(0);return;}float u=c.y/(lw*.5),S=c.z;float fio=ns(vec2(S*.020,u*21.))*.6+ns(vec2(S*.055,u*52.))*.4,suj=ns(p*.16)*.6+ns(p*.36)*.4;float a=clamp((1.+.05*(ns(vec2(S*.09,u>0.?3.:9.))-.5)-abs(u))*lw*.5/1.2+.5,0.,1.);float falta=suj*.55+fio*.45-(.150+.21*smoothstep(.86,1.,abs(u))+.05*smoothstep(.85,1.,S/tot));o=vec4(u,S,fio,a*smoothstep(0.,.05,falta));}`;
const FIM=C+`uniform sampler2D G,L,Z;uniform float dpr,lw,cab,tot,poca,pe,off,folha,giro,rol;uniform vec3 cor;uniform vec4 Hd;uniform vec4 EL;uniform float P[3];
float cx(vec2 r,vec2 c,vec2 s,float k){vec2 d=abs(r-c)/s;return 1./(1.+exp((max(d.x,d.y)-1.)*k));}
float cap(vec2 p,vec2 a,vec2 b){vec2 q=p-a,d=b-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.));}
float caixa(vec2 p,vec2 a,vec2 b){vec2 c=(a+b)*.5,h=(b-a)*.5,d=abs(p-c)-h;return length(max(d,0.))+min(max(d.x,d.y),0.);}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
// letra L molhada: haste, pé e pingos
float ele(vec2 p){float r=lw*.09,d=caixa(p,vec2(EL.x,-400.)+r,vec2(EL.x+lw*.98,poca)-r)-r;if(pe>1.)d=smin(d,caixa(p,vec2(EL.x,EL.y-lw*.5)+r,vec2(EL.x+pe,EL.y+lw*.5)-r)-r,lw*.10);
float y0=EL.y+lw*.42;for(int i=0;i<3;i++){float L=P[i];if(L>1.){float x=EL.x+lw*(i==0?.20:i==1?.62:1.42),s=clamp((p.y-y0)/L,0.,1.);float w=lw*mix(.075,.045,s)+lw*.05*smoothstep(.8,1.,s)+lw*.10*exp(-(p.y-y0)/(lw*.10));w=min(w,lw*.2);d=smin(d,cap(p,vec2(x,y0),vec2(x,y0+L))-w,lw*.10);}}return d;}
float alt(vec2 p){float x=clamp(-ele(p)/(lw*.30),0.,1.);return sqrt(1.-(1.-x)*(1.-x))*lw*.30;}
vec3 brilho(vec3 c,vec2 g,vec2 p){g+=vec2(ns(p*.013+tm*.2)-ns(p*.013+vec2(.7,0)+tm*.2),ns(p*.013+tm*.2)-ns(p*.013+vec2(0,.7)+tm*.2))*.16;vec3 n=normalize(vec3(-g*1.9,1.));float df=max(dot(n,normalize(vec3(-.5,-.68,.54))),0.);vec2 r=2.*n.z*n.xy;
float e=cx(r,vec2(-.42,-.62),vec2(.25,.19),16.)+cx(r,vec2(.52,-.38),vec2(.07,.34),12.)*.42+pow(max(-r.y,0.),2.)*.17;return c*(.56+.60*df)+pow(c,vec3(.75))*.17*(1.-n.z)+e*(.36+.9*pow(1.-n.z,3.));}
// rolo em coordenadas próprias: x = lado, y = para frente
vec2 loc(vec2 p){vec2 q=p-Hd.xy;return vec2(dot(q,vec2(-Hd.w,Hd.z)),dot(q,Hd.zw));}
vec2 fe(vec2 q){float l=lw,a=.545*l;vec2 P0=vec2(a,0),P1=vec2(a+.22*l,.02*l),P2=vec2(a+.24*l,.46*l),P3=vec2(.04*l,.60*l),P4=vec2(0,1.0*l);float d=min(min(cap(q,P0,P1),cap(q,P1,P2)),min(cap(q,P2,P3),cap(q,P3,P4)));float y=(q.y-.88*l)/(1.6*l);float w=l*(.115+.05*smoothstep(.1,.9,y)-.03*exp(-pow((y-.22)/.12,2.)));float g=max(abs(q.x)-w,max(.88*l-q.y,q.y-2.7*l));return vec2(d-.038*l,g);}
void main(){vec2 p=vec2(gl_FragCoord.x,cv_y())/dpr;}`.replace('void main(){vec2 p=vec2(gl_FragCoord.x,cv_y())/dpr;}',`void main(){vec2 p=vec2(gl_FragCoord.x/dpr,W.y-gl_FragCoord.y/dpr);vec2 j=texture(G,p/W).xy;
vec3 col=vec3(.973,.961,.922)*(1.012-.035*p.x/W.x)*(1.008-.02*p.y/W.y)*(.988+.022*ns(p*.006+3.))+(ns(p*.7)-.5)*.012;col=mix(vec3(.915,.898,.86),col,smoothstep(-40.,W.y*.30,p.y+off));
float ts=max(W.x*.55,W.y*.8);vec2 lu=vec2(p.x/ts,1.-(W.y-p.y)/ts);lu.x=1.-(W.x-p.x)/ts;lu.y=(W.y-p.y)/ts;lu+=vec2(sin(tm*.7+lu.y*4.)+.5*sin(tm*1.53+lu.x*7.),cos(tm*.61+lu.x*5.))*.0065;float fo=folha*step(0.,lu.x)*step(0.,lu.y)*step(lu.y,1.)*texture(L,lu).r;col*=1.-fo*vec3(.075,.07,.055);
vec2 q=loc(p),qs=loc(p-vec2(10.,15.)*lw/98.);float rl=lw*.545,rr=lw*.265;
// faixa
vec2 pj=p-j;vec4 K=texture(Z,pj/W);float u=K.r,S=K.g;
if(K.a<.99||S<cab+4.){float sm=texture(Z,(pj-vec2(2,3))/W).a*step(texture(Z,(pj-vec2(2,3))/W).g,cab);col*=1.-.13*sm;}
if(K.a>0.&&S<cab+2.){float vivo=smoothstep(cab+1.,cab-3.,S),fio=K.b,a=K.a*vivo;
float molh=exp(-max(cab-S,0.)/(lw*7.));vec2 gf=vec2(texture(Z,(pj+vec2(1.6,0))/W).b-fio,texture(Z,(pj+vec2(0,1.6))/W).b-fio);float f2=fio+gf.x+gf.y;vec2 gj=vec2(length(texture(G,(p+vec2(6,0))/W).xy)-length(texture(G,(p-vec2(6,0))/W).xy),length(texture(G,(p+vec2(0,6))/W).xy)-length(texture(G,(p-vec2(0,6))/W).xy))/12.;
vec3 t=cor*(.90+.32*(fio-.5))+exp(-pow((abs(u)-.95)/.035,2.))*.07*(u>0.?-1.:1.);t+=(f2-fio)*.16*(.35+molh);vec3 nn=normalize(vec3(-gj*2.2+gf*.7,1.));t+=pow(max(dot(nn,normalize(vec3(-.35,-.55,.62))),0.),26.)*(.10+.34*molh)+clamp(-gj.x-gj.y,-.4,.6)*.35;col=mix(col,t,a);}
// letra L
if(p.x<EL.x+pe+lw&&p.y<EL.y+lw*4.&&poca>0.){float d=ele(pj);float ds=min(ele(pj-vec2(9,13)*lw/98.),ele(pj-vec2(3,4)));float some=pe>lw*1.2?1.-smoothstep(EL.x+lw*1.7,EL.x+lw*3.1,p.x):1.;col*=1.-.26*smoothstep(lw*.13,-lw*.08,ds)*smoothstep(-1.,2.,d)*some*step(EL.y-lw*9.,p.y);
if(d<1.5){float h=1.3;vec2 g=vec2(alt(pj+vec2(h,0))-alt(pj-vec2(h,0)),alt(pj+vec2(0,h))-alt(pj-vec2(0,h)))/(2.*h);col=mix(col,brilho(cor,g+(j-texture(G,(p+vec2(5,5))/W).xy)*.12,p),smoothstep(1.,-1.,d)*some);}}
// rolo
if(cab>0.&&length(p-Hd.xy)<lw*3.3){vec2 fs=fe(qs);float sr=max(abs(qs.x)-rl,abs(qs.y)-rr);float so=max(smoothstep(lw*.16,-lw*.10,sr),max(smoothstep(lw*.09,-lw*.03,fs.x),smoothstep(lw*.14,-lw*.06,fs.y)));col*=1.-.30*so;
vec2 f=fe(q);if(f.x<1.){float x=clamp(1.+f.x/(lw*.038),0.,1.);vec2 e2=vec2(fe(q+vec2(1,0)).x-fe(q-vec2(1,0)).x,fe(q+vec2(0,1)).x-fe(q-vec2(0,1)).x)*.5;vec2 gw=vec2(-Hd.w,Hd.z)*e2.x+Hd.zw*e2.y;vec3 nr=normalize(vec3(gw*x,sqrt(max(1.-x*x,.02))));float tt=max(dot(nr,normalize(vec3(-.5,-.6,.62))),0.);col=mix(col,vec3(.80,.82,.85)*(.28+.72*tt)+pow(tt,24.)*.6,smoothstep(.8,-.6,f.x));}
if(f.y<1.){float w=max(abs(q.x)-f.y,1.);w=lw*.15;float x=clamp(q.x/w,-1.,1.);vec2 gw=vec2(-Hd.w,Hd.z)*x;vec3 nr=normalize(vec3(gw,sqrt(max(1.-x*x,.03))));float tt=max(dot(nr,normalize(vec3(-.55,-.35,.76))),0.);col=mix(col,vec3(.13,.135,.15)*(.4+tt)+pow(max(dot(nr,normalize(vec3(-.62,-.2,.76))),0.),30.)*.32,smoothstep(.8,-.6,f.y));}
float y=q.y/rr,z=sqrt(max(1.-y*y,0.));float th=asin(clamp(y,-1.,1.))*rr+rol;float pl=ns(vec2(q.x*.34,th*.34)*98./lw)*.6+ns(vec2(q.x*.75,th*.75)*98./lw)*.4-.5;float b=max(abs(q.x)-rl*(1.+pl*.03),abs(q.y)-rr*(1.+pl*.13));if(b<1.){vec2 gw=Hd.zw*y;vec3 nr=vec3(gw,z);float li=max(dot(nr,normalize(vec3(-.40,-.62,.68))),0.);vec3 k=cor*(.34+.80*li+pl*.62)+pow(li,16.)*.34*clamp(pl+.6,0.,1.);col=mix(col,k,smoothstep(.7,-.7,b));}
float t2=max(abs(q.x-rl-lw*.03)-lw*.03,abs(q.y)-rr*.72);col=mix(col,vec3(.87,.88,.89)*(.72+.3*z),smoothstep(.7,-.7,t2));}
o=vec4(col+(h1(gl_FragCoord.xy)-.5)/255.,1);}`);
const prog=f=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,V],[gl.FRAGMENT_SHADER,f]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);gl.attachShader(p,h)}gl.linkProgram(p);let u;return{p,get u(){if(u)return u;if(!gl.getProgramParameter(p,gl.LINK_STATUS))console.error(gl.getProgramInfoLog(p));u={};for(let i=0,n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i<n;i++){const a=gl.getActiveUniform(p,i);u[a.name.replace('[0]','')]=gl.getUniformLocation(p,a.name)}return u}}};
const pg=prog(GEL),pf=prog(FIM),pa=prog(ASSA);gl.bindVertexArray(gl.createVertexArray());
const novo=(w,h,i,t,d)=>{const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,i,w,h,0,gl.RGBA,t,d);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);return x};
const alvo=(w,h)=>{const x=novo(w,h,gl.RGBA16F,gl.HALF_FLOAT,null),b=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,b);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,x,0);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);return{x,b,w,h}};
let W=0,H=0,vert=0,lw=98,seg=[],tot=1,GA,GB,ZZ,runs=[],qual=1,T=0,pv=0,pq=0,cab=0,cabA=0,folhas=null;const vz=novo(1,1,gl.RGBA8,gl.UNSIGNED_BYTE,new Uint8Array(4)),el={x:0,y:0};
const t1=sec.querySelector('.l1'),t2=sec.querySelector('.l2'),t3=sec.querySelector('.l3');
function mede(){const w=cv.clientWidth,h=cv.clientHeight;if(!w)return;W=w;H=h;vert=W/H<.8;const d=Math.min(devicePixelRatio||1,2,Math.sqrt(3.2e6/(W*H)))*qual;cv.width=Math.round(W*d);cv.height=Math.round(H*d);for(const a of[GA,GB])if(a){gl.deleteTexture(a.x);gl.deleteFramebuffer(a.b)}const gw=vert?72:140,gh=Math.round(gw*H/W);GA=alvo(gw,gh);GB=alvo(gw,gh);
  seg=[];tot=0;const reta=(x,y,x2,y2)=>{const L=Math.hypot(x2-x,y2-y);seg.push({a:[x,y,(x2-x)/L,(y2-y)/L],b:[0,L,tot,1]});tot+=L},arco=(cx,cy,r,a,ang)=>{const L=Math.abs(ang)*r;seg.push({a:[cx,cy,r,a],b:[1,L,tot,Math.sign(ang)]});tot+=L};
  const PI=Math.PI;const poe=(t,y,x,f,px=0)=>{t.style.left=x+'px';t.style.top=y-lw/2+'px';t.firstElementChild.style.cssText=`height:${lw}px;font-size:${f}px`;const p=t.querySelector('p');if(p&&vert){p.style.marginLeft=px+'px';p.style.width=W-lw-62+'px'}};
  if(vert){lw=Math.min(W*.178,H*.09);const r=lw*.62,x0=10+lw/2,x1=W-x0,y1=H*.165,y2=H*.435,y3=H*.705,f=Math.min(24,W*.0575);el.x=-999;el.y=-999;reta(x0,-lw,x0,y1-r);arco(x0+r,y1-r,r,PI,-PI/2);reta(x0+r,y1,x1-r,y1);arco(x1-r,y1+r,r,-PI/2,PI/2);reta(x1,y1+r,x1,y2-r);arco(x1-r,y2-r,r,0,PI/2);reta(x1-r,y2,x0+r,y2);arco(x0+r,y2+r,r,-PI/2,-PI/2);reta(x0,y2+r,x0,y3-r);arco(x0+r,y3-r,r,PI,-PI/2);reta(x0+r,y3,W+lw*3.4,y3);
    runs=[[t1,2,1],[t2,6,-1],[t3,10,1]];poe(t1,y1,30,f);poe(t2,y2,30,f*.96,lw-6);poe(t3,y3,30,f)}
  else{lw=Math.min(W*.082,H*.150);const y1=H*.222,y2=H*.594,R=(y2-y1)/2,xe=W*.05,x2=W-R-lw/2-W*.008,r=lw*.98,xf=W*.145;el.x=xe;el.y=y1;reta(xe+lw*1.3,y1,x2,y1);arco(x2,y1+R,R,-PI/2,PI);reta(x2,y2,xf+r,y2);arco(xf+r,y2+r,r,-PI/2,-PI/2);reta(xf,y2+r,xf,H+lw*3.2);
    const f=Math.min(46,W*.0383,H*.075);runs=[[t1,0,1],[t2,2,-1]];poe(t1,y1,W*.342,f);poe(t2,y2,W*.342,f);t3.style.left=W*.342+'px';t3.style.top=H*.835+'px';t3.firstElementChild.style.fontSize=f+'px'}
  if(ZZ){gl.deleteTexture(ZZ.x);gl.deleteFramebuffer(ZZ.b)}ZZ=alvo(cv.width,cv.height);const A=new Float32Array(48),B=new Float32Array(48),u=pa.u;seg.forEach((g,i)=>{A.set(g.a,i*4);B.set(g.b,i*4)});gl.useProgram(pa.p);gl.bindFramebuffer(gl.FRAMEBUFFER,ZZ.b);gl.viewport(0,0,ZZ.w,ZZ.h);gl.uniform2f(u.W,W,H);gl.uniform1f(u.dpr,cv.width/W);gl.uniform1f(u.lw,lw);gl.uniform1f(u.tot,tot);gl.uniform4fv(u.A,A);gl.uniform4fv(u.B,B);gl.uniform1i(u.n,seg.length);gl.drawArrays(gl.TRIANGLES,0,3)}
function ponto(s){s=lim(s,0,tot-.01);const g=seg.find(g=>s<=g.b[1]+g.b[2])||seg.at(-1),k=s-g.b[2];if(!g.b[0])return[g.a[0]+g.a[2]*k,g.a[1]+g.a[3]*k,g.a[2],g.a[3]];const a=g.a[3]+k/g.a[2]*g.b[3];return[g.a[0]+Math.cos(a)*g.a[2],g.a[1]+Math.sin(a)*g.a[2],-Math.sin(a)*g.b[3],Math.cos(a)*g.b[3]]}
const m={x:-999,y:-999,vx:0,vy:0,t:0};cv.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top,n=performance.now(),d=Math.max(8,n-m.t)/1000;if(d<.12){m.vx=lim((x-m.x)/d,-900,900);m.vy=lim((y-m.y)/d,-900,900)}m.x=x;m.y=y;m.t=n});
const cor=[.102,.231,.816];let giro=0,vg=0,ant=0,vis=false,sm=0,qn=0;
function alvoP(){const r=sec.getBoundingClientRect(),h=innerHeight;return lim((-r.top+h*.12)/(r.height-M.sobra(sec)-h*.88),0,1)}
function quadro(dt,so){T+=dt;const pa=calmo?1:alvoP();pq=calmo?1:mix(pq,pa,1-Math.exp(-dt*13));pv=calmo?1:mix(pv,pq,1-Math.exp(-dt*13));const c=window.corViva||cor;for(let i=0;i<3;i++)cor[i]=mix(cor[i],c[i],1-Math.exp(-dt*3));
  const pI=vert?0:.10,k=lim((pv-pI)/(.985-pI),0,1);cabA=cab;cab=k*(tot-(calmo&&!vert?lw*3.4+H*.18:0));const vel=(cab-cabA)/dt;
  vg+=(-90*giro-11*vg+lim(vel*.02,-9,9))*dt;giro+=vg*dt;const h=ponto(cab),a=Math.atan2(h[3],h[2])+giro*.5,poca=vert?0:mix(-lw,el.y+lw*.5,sua(pv/.055)),pe=vert?0:mix(0,lw*3.2,sua((pv-.05)/.055));
  gl.useProgram(pg.p);gl.bindFramebuffer(gl.FRAMEBUFFER,GB.b);gl.viewport(0,0,GB.w,GB.h);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,GA.x);gl.uniform1i(pg.u.G,0);gl.uniform2f(pg.u.W,W,H);gl.uniform2f(pg.u.px,1/GB.w,1/GB.h);gl.uniform1f(pg.u.dt,Math.min(dt,1/50));gl.uniform1f(pg.u.mr,lw*.45);gl.uniform4f(pg.u.M,m.x,m.y,m.vx,m.vy);gl.drawArrays(gl.TRIANGLES,0,3);[GA,GB]=[GB,GA];m.vx*=.8;m.vy*=.8;
  // textos: aparecem quando o rolo passa
  for(const[t,q,dir]of runs){const g=seg[q],a=g.b[2],b=a+g.b[1],L=t.offsetLeft,e=t.firstElementChild,w=e.offsetWidth;let f=cab<a?0:cab>b?1:dir>0?lim((h[0]-lw*.2-L)/w,0,1):lim((L+w-h[0]-lw*.2)/w,0,1);e.style.clipPath=dir>0?`inset(-10px ${(1-f)*(w+12)-12}px -10px -10px)`:`inset(-10px -10px -10px ${(1-f)*(w+12)-12}px)`;t.classList.toggle('on',f>.6)}
  if(!vert)t3.classList.toggle('on',cab>seg[4].b[2]-lw);
  if(so)return;const u=pf.u;gl.useProgram(pf.p);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,cv.width,cv.height);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,GA.x);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,folhas||vz);gl.uniform1i(u.G,0);gl.uniform1i(u.L,1);gl.uniform2f(u.W,W,H);
  gl.uniform1f(u.tm,T);gl.uniform1f(u.dpr,cv.width/W);gl.uniform1f(u.lw,lw);gl.uniform1f(u.cab,k>0?cab:-9);gl.uniform1f(u.tot,tot);gl.uniform1f(u.poca,poca);gl.uniform1f(u.pe,pe);gl.uniform1f(u.off,Math.max(0,-sec.getBoundingClientRect().top));gl.uniform1f(u.folha,folhas?1:0);gl.uniform1f(u.rol,cab);gl.uniform3fv(u.cor,cor);
  gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,ZZ.x);gl.uniform1i(u.Z,2);gl.uniform4f(u.Hd,h[0],h[1],Math.cos(a),Math.sin(a));gl.uniform4f(u.EL,el.x,el.y,0,0);const g=sua((pv-.07)/.25);gl.uniform1fv(u.P,[lw*(1.45*g+.05*Math.sin(T*.6)*g),lw*.52*sua((pv-.10)/.3),lw*(.62*sua((pv-.12)/.4)+.04*Math.sin(T*.8+1)*g)]);gl.drawArrays(gl.TRIANGLES,0,3)}
const im=new Image;im.onload=()=>{folhas=novo(1,1,gl.RGBA8,gl.UNSIGNED_BYTE,new Uint8Array(4));gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,im);if(calmo)quadro(.016)};im.src=(window.ATIVOS||{})['folhas.webp']||'folhas.webp';
let baixa=0;function laco(t){if(window.SEMVIDEO)return;const rc=sec.getBoundingClientRect();if(!vis||document.hidden||(rc.top>innerHeight*.35&&pv<.002)||(rc.bottom<innerHeight*.97&&pv>.997)){ant=0;sm=qn=0;requestAnimationFrame(laco);return}if(baixa&&M.parada()){baixa=0;qual*=.8;mede()}const dt=ant?lim((t-ant)/1000,.004,.05):1/60;if(ant){sm+=t-ant;if(++qn==30){if(sm/30>45&&qual<=.55){gl.getExtension('WEBGL_lose_context')?.loseContext();desiste();window.Linha=0;return}if(sm/30>22&&qual>.5)baixa=1;sm=qn=0}}ant=t;quadro(dt);requestAnimationFrame(laco)}
new IntersectionObserver(e=>{vis=e[0].isIntersecting;if(vis&&calmo)quadro(.016)}).observe(sec);let z;addEventListener('resize',()=>{clearTimeout(z);z=setTimeout(()=>{if(cv.clientWidth!=W||Math.abs(cv.clientHeight-H)>90){mede();if(calmo)quadro(.016)}},160)});
const kx=gl.getExtension('KHR_parallel_shader_compile'),pronto=async()=>{if(kx)for(const g of[pg,pa,pf])for(let i=0;i<200&&!gl.getProgramParameter(g.p,kx.COMPLETION_STATUS_KHR);i++)await new Promise(r=>setTimeout(r,25))};
document.fonts.ready.then(pronto).then(()=>{mede();window.__linha=(n,so)=>{for(let i=0;i<n;i++)quadro(1/60,i<n-1)};if(calmo)quadro(.016);else if(location.hash!='#teste'){quadro(.016);gl.finish();requestAnimationFrame(laco)}});
}};
new IntersectionObserver((e,ob)=>{if(e[0].isIntersecting){ob.disconnect();if(location.hash!='#teste'&&!window.SEMVIDEO&&!(window.LEVE&&calmo))inicia()}},{rootMargin:'90%'}).observe(sec);if(location.hash=='#teste')inicia();else M.depois(()=>{if(!window.SEMVIDEO&&!(window.LEVE&&calmo))inicia()});
}
