/* Abertura viva: o nome é tinta de verdade (volume, brilho, gelatina) numa cor só por vez: nome, casa e botão andam juntos.
   Tudo roda num canvas só. Trocar o cliente = trocar NOME e PALETA. */
{
const NOME=/^#[A-Za-z]{2,9}$/.test(location.hash)&&!/exterior|interior|colors|estimate|whatsapp|teste/i.test(location.hash)?location.hash.slice(1).toUpperCase():'TINTAL';
const PALETA=['#1a3bd0','#1c5a47','#b9563a','#dfa32a'];let cur=0;
const hex=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)/255),COR=PALETA.map(hex);
const $=i=>document.getElementById(i),hero=$('h'),cv=$('t'),calmo=matchMedia('(prefers-reduced-motion:reduce)').matches,teste=location.hash=='#teste';
const gl=cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance'});
const semGL=()=>{const i=new Image;i.src='parada.jpg';i.alt='';i.className='foto';cv.replaceWith(i);hero.classList.add('vai')};
if(!gl||!(gl.getExtension('EXT_color_buffer_float')||gl.getExtension('EXT_color_buffer_half_float')))semGL();else{
const lim=(v,a,b)=>v<a?a:v>b?b:v,mix=(a,b,t)=>a+(b-a)*t,sua=t=>(t=lim(t,0,1))*t*(3-2*t),expo=t=>t>=1?1:1-2**(-10*t),R=(a,b)=>a+Math.random()*(b-a);
// ---------- shaders
const V=`#version 300 es
void main(){gl_Position=vec4(vec2(gl_VertexID==1?3:-1,gl_VertexID==2?3:-1),0,1);}`;
const C=`#version 300 es
precision highp float;precision highp int;out vec4 o;uniform vec2 W;uniform float tm;
float h1(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*37.);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
`;
const GEL=C+`uniform sampler2D G;uniform vec2 px;uniform float dt;uniform vec4 M;uniform float mr;uniform vec4 I[4];uniform float ky;
void main(){vec2 u=gl_FragCoord.xy*px,p=u*W;vec4 s=texture(G,u);vec2 l=texture(G,u+vec2(px.x,0)).xy+texture(G,u-vec2(px.x,0)).xy+texture(G,u+vec2(0,px.y)).xy+texture(G,u-vec2(0,px.y)).xy-4.*s.xy;
vec2 v=s.zw+dt*(-95.*s.xy-4.6*s.zw+230.*l);vec2 e=p-M.xy;v+=(M.zw*.55-v)*(1.-exp(-dt*22.))*exp(-dot(e,e)/(mr*mr))*step(.5,length(M.zw));
for(int i=0;i<4;i++){vec2 q=p-I[i].xy;float r=I[i].w+1.;v+=q/(length(q)+12.)*I[i].z*exp(-dot(q,q)/(r*r));}v.y+=ky;
v=clamp(v,-900.,900.);o=vec4(clamp(s.xy+v*dt,-60.,60.),v);}`;
const TXT=C+`uniform sampler2D G,T;uniform vec4 TR;uniform float base,cap,E,enche[12],tro[12];uniform vec3 P[12],P2;
void main(){vec2 p=gl_FragCoord.xy*E;vec2 q=p-texture(G,p/W).xy;vec2 t=(q-TR.xy)/TR.zw;if(t.x<0.||t.y<0.||t.x>1.||t.y>1.){o=vec4(0);return;}
float h=texture(T,t).r;int i=int(texelFetch(T,ivec2(t*vec2(textureSize(T,0))),0).g+.5);float f=enche[i];
float lv=base+18.-f*(cap+60.)+sin(q.x*.045+tm*9.+float(i))*7.*(1.-f)+sin(q.x*.11-tm*6.)*3.*(1.-f);float x=clamp((q.y-lv)/24.,0.,1.);h=min(h,sqrt(1.-(1.-x)*(1.-x))*32.);
float w=pow(max(h,0.)/32.,3.);float tl=base-cap-16.+tro[i]*(cap+46.)+sin(q.x*.05+tm*5.)*6.+sin(q.x*.13)*4.;o=vec4(mix(P[i],P2,smoothstep(3.,-3.,q.y-tl)*step(.001,tro[i]))*w,w);}`;
const VC=`#version 300 es
layout(location=0)in vec4 a;layout(location=1)in vec4 b;layout(location=2)in vec4 c;uniform vec2 W;out vec2 p;flat out vec4 A,B,K;
void main(){vec2 q=vec2(gl_VertexID&1,gl_VertexID>>1);float m=max(b.x+b.y,b.z)+34.;p=vec2(a.x+(q.x*2.-1.)*m,mix(a.y-m,a.y+a.z+m,q.y));A=a;B=b;K=c;gl_Position=vec4(p/W*2.-1.,0,1);}`;
const CAP=C+`uniform sampler2D G;in vec2 p;flat in vec4 A,B,K;
void main(){vec2 q=p-texture(G,p/W).xy*K.a;float s=q.y-A.y,L=A.z,x=q.x-A.x-(ns(vec2(s*.018,A.w))-.5)*A.w*smoothstep(0.,60.,s)*.0-sin(s*.03+A.w)*smoothstep(0.,80.,s)*1.6;float r,d;
if(s>L){d=length(vec2(x,s-L));r=B.z;}else if(s<0.){d=length(vec2(x,s));r=B.x+B.y;}else{d=abs(x);r=B.y+B.x*exp(-s/(B.x*1.5+.5));float e=(L-s)/(B.z*1.7+.1);r=max(r,mix(B.y,B.z,exp(-e*e)));}
float h=r>d?sqrt(r*r-d*d):0.;float w=pow(h/32.,3.);o=vec4(K.rgb*w,w);}`;
const BOR=C+`uniform sampler2D F;uniform vec2 px;void main(){vec2 u=gl_FragCoord.xy*px;vec4 s=vec4(0);for(int i=-1;i<2;i++)for(int j=-1;j<2;j++)s+=texture(F,u+vec2(i,j)*px*1.35)*(i==0?2.:1.)*(j==0?2.:1.);o=s/16.;}`;
const CASA=`uniform vec3 H;uniform vec2 par;vec2 hsrc(vec2 p){return (p-H.xy)/H.z;}`;
const SOM=C+CASA+`uniform sampler2D F,X;uniform vec2 px;float cv(vec2 p){return smoothstep(2.,6.,32.*pow(texture(F,p/W).a,.3333));}
void main(){vec2 p=gl_FragCoord.xy*px*W;float a=0.,b=0.,n=0.;for(int i=0;i<14;i++){float r=sqrt((float(i)+.5)/14.),t=float(i)*2.4;vec2 d=vec2(cos(t),sin(t))*r;a+=cv(p+d*13.);vec2 q=hsrc(p+d*17.);b+=q.y<1240.?texture(X,q/vec2(2720,1536)).g*step(0.,q.x)*step(q.x,2720.):0.;n+=1.;}o=vec4(a/n,b/n,0,1);}`;
const FAI=C+`uniform sampler2D N;uniform vec3 cor;uniform vec4 z;void main(){vec2 p=gl_FragCoord.xy*1.7;float u=(p.x-z.x)/(z.y-z.x);if(u<0.||u>1.)discard;vec2 f=texture(N,vec2(u,.5)).rg;if(p.y<f.g-5.)discard;float a=clamp((f.r-p.y)/2.+.5,0.,1.);if(a<=0.)discard;o=vec4(cor*a,a);}`;
const VS=`#version 300 es
layout(location=0)in vec4 a;layout(location=1)in vec4 b;out vec2 q;flat out vec4 K;void main(){q=vec2(gl_VertexID&1,gl_VertexID>>1)*2.-1.;K=b;gl_Position=vec4((a.xy+q*a.z*1.25)/vec2(2720,1536.8)*2.-1.,0,1);}`;
const CAR=C+`in vec2 q;flat in vec4 K;void main(){float n=ns(gl_FragCoord.xy*.09)*.6+ns(gl_FragCoord.xy*.3)*.4;float d=length(q)*1.25+(n-.5)*.34*K.a;float a=clamp((1.-d)*14.,0.,1.);if(a<=0.)discard;o=vec4(K.rgb*a,a);}`;
const FIM=C+CASA+`uniform sampler2D F,S,X,Q,Z,L;uniform float dpr,casaOk,folha;uniform int modo;uniform vec2 m,TB;uniform vec3 cg[18];uniform vec3 mao;uniform vec4 luz;
float hf(vec2 p){return 32.*pow(texture(F,p/W).a,.33333);}
float cx(vec2 r,vec2 c,vec2 s,float k){vec2 d=abs(r-c)/s;return 1./(1.+exp((max(d.x,d.y)-1.)*k));}
vec3 tinta(vec3 c,vec2 g,vec2 p){g+=vec2(ns(p*.013+tm*.21)-ns(p*.013+vec2(.7,0)+tm*.21),ns(p*.013+tm*.21)-ns(p*.013+vec2(0,.7)+tm*.21))*.55;
vec3 n=normalize(vec3(-g*1.9,1.));vec3 l=normalize(vec3(-.5+m.x*.3,-.68+m.y*.15,.54));float df=max(dot(n,l),0.);vec2 r=2.*n.z*n.xy;vec2 k=m*vec2(.20,.14);
float e=cx(r,vec2(-.42,-.62)+k,vec2(.25,.19),16.)+cx(r,vec2(.52,-.38)+k,vec2(.07,.34),12.)*.42+pow(max(-r.y,0.),2.)*.17+cx(r,vec2(.1,.8)+k,vec2(.5,.10),9.)*.17;
float fr=.10+.9*pow(1.-n.z,3.);return c*(.56+.60*df)+pow(c,vec3(.75))*.17*(1.-n.z)+e*(.36+fr*.95);}
void main(){vec2 p=vec2(gl_FragCoord.x,0.)/dpr;p.y=W.y-gl_FragCoord.y/dpr;
vec3 parede=vec3(.973,.961,.922)*(1.012-.035*p.x/W.x)*(1.008-.02*p.y/W.y)*(.988+.022*ns(p*.006))+(ns(p*.7)-.5)*.012;
vec2 cl=vec2(W.x-(W.x-p.x),p.y)-m*3.;float ts=max(W.x*.62,W.y*.72);vec2 lu=vec2(1.-(W.x-cl.x)/ts,cl.y/ts);lu+=vec2(sin(tm*.7+lu.y*4.)+.5*sin(tm*1.53+lu.x*7.),cos(tm*.61+lu.x*5.)+.4*sin(tm*1.9+lu.y*9.))*.0065*(1.4-lu.x);
float fo=folha*step(0.,lu.x)*step(lu.y,1.)*smoothstep(0.,.12,lu.x)*texture(L,lu).r;
vec3 col=parede*(1.-fo*vec3(.115,.105,.085));
// chão e luz da foto
vec2 hp=hsrc(p),hu=hp/vec2(2720,1536);float yg=1235.;
float k=smoothstep(-4.,66.,hp.y-yg),lat=smoothstep(0.,1.,max(330.-hp.x,hp.x-2390.)/330.),fb=clamp((1528.-hp.y)/170.,0.,1.);
vec3 hs=min(texture(Z,clamp(hu,.002,.998)).rgb/vec3(.973,.957,.922),vec3(1));
vec2 so=texture(S,(p-vec2(11,15))/W).rg,so2=texture(S,(p-vec2(3,5))/W).rg;float sb=max(so.r*.30,so2.r*.20);sb=max(sb,texture(S,(p-vec2(15,8))/W).g*.20*casaOk*(1.-k));
col*=1.-sb*vec3(.86,.90,1.);col*=mix(vec3(1),hs,k*(1.-lat)*fb*casaOk);if(hp.y>yg)col*=1.-casaOk*(.045*clamp((hp.y-yg)/300.,0.,1.)+.05*exp(-(hp.y-yg)/40.)*clamp(1.-abs(hp.x-1358.)/1500.,0.,1.));
// nome
float h=hf(p);if(modo==1){float e=1.2;vec2 g=vec2(hf(p+vec2(e,0))-hf(p-vec2(e,0)),hf(p+vec2(0,e))-hf(p-vec2(0,e)))/(2.*e)*smoothstep(1.,9.,h+3.);vec3 n=normalize(vec3(-g*1.9,1.));float a=smoothstep(2.6,4.9,h);o=vec4(mix(vec2(.5),n.xy*.5+.5,smoothstep(.6,2.6,h)),a,1);return;}if(h>2.&&modo!=2){float a=smoothstep(2.6,4.9,h);float e=1.4;vec2 g=vec2(hf(p+vec2(e,0))-hf(p-vec2(e,0)),hf(p+vec2(0,e))-hf(p-vec2(0,e)))/(2.*e);vec4 f=texture(F,p/W);vec3 c=f.rgb/max(f.a,1e-6);
col=mix(col,tinta(c,g*smoothstep(1.,9.,h+3.),p)*(1.-fo*.10),a);}
// casa
if(hu.x>0.&&hu.x<1.&&hu.y>0.&&hu.y<1.&&casaOk>.5&&modo!=2){vec2 w=vec2(0);float sebe=smoothstep(1188.,1215.,hp.y)*step(hp.y,1372.)*(step(hp.x,1100.)+step(1615.,hp.x));w.x=sebe*((ns(hp*.022+vec2(tm*.9,0))-.5)*11.+(ns(hp*.07-vec2(tm*1.7,0))-.5)*5.);
vec2 u=(hp+w)/vec2(2720,1536);vec3 M=texture(X,u).rgb,c=texture(Z,u).rgb;float Y=dot(c,vec3(.3333));
if(M.r>.01){vec2 ru=u+vec2(ns(hp*.09)-.5,ns(hp*.09+9.)-.5)*.0016;vec4 t=texture(Q,ru);if(t.a>.004){vec3 q=t.rgb/t.a;float kk=clamp(Y/.90,0.,1.15);vec3 r=q*pow(kk,1.25)+clamp(kk-.93,0.,1.)*.22;r=r*.94+.06*kk*vec3(1,.97,.9);
vec4 b=texture(Q,ru+vec2(0,7./1536.)),d=texture(Q,ru-vec2(0,6./1536.));float lb=clamp(length(b.rgb-t.rgb)*1.6,0.,1.),sh=clamp(length(d.rgb-t.rgb)*1.4,0.,1.);r+=lb*vec3(.10,.105,.11);r*=1.-.20*sh;c=mix(c,r,M.r*t.a);}
else{float sh=texture(Q,ru-vec2(0,8./1536.)).a;c*=1.-.24*sh*M.r;}}
c+=M.b*(smoothstep(.45,.8,ns(hp*vec2(.0042,.007)+vec2(tm*.09,-tm*.02)))*vec3(.30,.36,.42)+smoothstep(.93,1.,sin(hp.x*.006+hp.y*.004-m.x*1.8-1.))*.22);
vec2 l2=lu+vec2(.05,-.04);float f2=folha*step(0.,l2.x)*step(0.,l2.y)*step(l2.y,1.)*step(l2.x,1.)*texture(L,l2).r;c*=1.-f2*vec3(.17,.15,.11);
col=mix(col,c,M.g);
// gota do cursor por cima da casa
float w3=0.;for(int i=0;i<18;i++){vec2 d=p-cg[i].xy;float r=cg[i].z,q=r*r-dot(d,d);if(q>0.)w3+=pow(q,1.5)/32768.;}
float hc=32.*pow(w3,.33333);if(hc>1.){vec2 g=vec2(0);for(int i=0;i<18;i++){vec2 d=p-cg[i].xy;float r=cg[i].z,q=r*r-dot(d,d);if(q>0.)g+=-d*sqrt(q)*3./32768.;}g*=32.*.33333*pow(w3,-.66667);col=mix(col,tinta(mao,clamp(g,-3.,3.),p),smoothstep(2.5,5.,hc)*M.g);}}
o=vec4(col+(h1(gl_FragCoord.xy)-.5)/255.,1);}`;
function prog(v,f){const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))console.error(gl.getShaderInfoLog(h));gl.attachShader(p,h)}gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))console.error(gl.getProgramInfoLog(p));const u={};for(let i=0,n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i<n;i++){const a=gl.getActiveUniform(p,i);u[a.name.replace('[0]','')]=gl.getUniformLocation(p,a.name)}return{p,u}}
const pg={gel:prog(V,GEL),txt:prog(V,TXT),cap:prog(VC,CAP),bor:prog(V,BOR),som:prog(V,SOM),fai:prog(V,FAI),car:prog(VS,CAR),fim:prog(V,FIM)};
const tex=(w,h,i,f,t,d=null,fl=gl.LINEAR)=>{const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,i,w,h,0,f,t,d);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,fl],[gl.TEXTURE_MAG_FILTER,fl],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);return x};
const alvo=(w,h,half)=>{const x=half?tex(w,h,gl.RGBA16F,gl.RGBA,gl.HALF_FLOAT):tex(w,h,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE),b=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,b);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,x,0);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);return{x,b,w,h}};
const solta=a=>{if(a){gl.deleteTexture(a.x);gl.deleteFramebuffer(a.b)}};
const usa=(g,t,ts={})=>{gl.useProgram(g.p);gl.bindFramebuffer(gl.FRAMEBUFFER,t?t.b:null);gl.viewport(0,0,t?t.w:cv.width,t?t.h:cv.height);let i=0;for(const k in ts){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,ts[k]);gl.uniform1i(g.u[k],i++)}gl.uniform2f(g.u.W,W,Hh);gl.uniform1f(g.u.tm,T)};
const tri=()=>{gl.bindVertexArray(vaz);gl.drawArrays(gl.TRIANGLES,0,3)};
const vaz=gl.createVertexArray();
const lote=(n,at)=>{const v=gl.createVertexArray(),b=gl.createBuffer(),d=new Float32Array(n*at*4);gl.bindVertexArray(v);gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,d.byteLength,gl.DYNAMIC_DRAW);for(let i=0;i<at;i++){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,4,gl.FLOAT,false,at*16,i*16);gl.vertexAttribDivisor(i,1)}return{d,n:0,max:n,at,put(...a){if(this.n<n)d.set(a,this.n++*at*4)},go(){if(!this.n)return;gl.bindVertexArray(v);gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferSubData(gl.ARRAY_BUFFER,0,d,0,this.n*at*4);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,this.n);this.n=0}}};
const cap=lote(160,3),car=lote(400,2);
// ---------- medidas
let W=0,Hh=0,dpr=1,T=0,vert=false,e1=1,cam={x:0,y:0,s:1},F0,F1,S0,GA,GB,tx,nome={},qual=1;
const PC=alvo(1600,904),NF=512,fdados=new Float32Array(NF*4),ftex=tex(NF,1,gl.RGBA16F,gl.RGBA,gl.FLOAT,fdados);
function letras(){ // desenha o nome, mede a distância até a borda e vira volume
  const linhas=vert&&NOME.length>4?[NOME.slice(0,Math.ceil(NOME.length/2)),NOME.slice(Math.ceil(NOME.length/2))]:[NOME],c=document.createElement('canvas'),x=c.getContext('2d',{willReadFrequently:true});
  let px=100;const f=p=>x.font=`900 ${p}px Nome, Archivo, Arial Black, sans-serif`;f(100);const lg=Math.max(...linhas.map(l=>x.measureText(l).width));px=100*W*(vert?.93:.925)/lg;px=Math.min(px,(vert?(linhas.length>1?(casa.y-1258*casa.s-(window.__arte?Hh-502:Math.max(58,Hh*.085)))/1.78:Hh*.2):Hh*.34)/.7);const e=Math.min(1,1100/W);
  f(px);const mt=x.measureText('H'),alt=mt.actualBoundingBoxAscent,topo=vert?(window.__arte?Hh-502:Math.max(58,Hh*.085)):Math.max(72,Hh*.121),ent=alt*1.23,pad=26,w=Math.ceil(W*e),h=Math.ceil((alt+(linhas.length-1)*ent+pad*2)*e);
  c.width=w;c.height=h;x.scale(e,e);f(px);const dono=new Float32Array(w*h).fill(-1),mas=new Uint8Array(w*h),L=[];let k=0;
  linhas.forEach((l,li)=>{const tw=x.measureText(l).width,x0=(W-tw)/2,y=pad+alt+li*ent;[...l].forEach((ch,i)=>{const a=x0+x.measureText(l.slice(0,i+1)).width-x.measureText(ch).width;x.clearRect(0,0,W,h/e);x.fillText(ch,a,y);const d=x.getImageData(0,0,w,h).data;let mi=w,ma=0;for(let q=0;q<w*h;q++)if(d[q*4+3]>127){mas[q]=1;dono[q]=k;const u=q%w;if(u<mi)mi=u;if(u>ma)ma=u}
    const by=Math.round((y-3)*e),pt=[];const mg=Math.round(px*.045*e);for(let u=mi+mg;u<ma-mg;u++)if(mas[by*w+u]&&dono[by*w+u]==k&&mas[by*w+u-mg]&&mas[by*w+u+mg])pt.push(u/e);const cen=(mi+ma)/2/e;pt.sort((p,q)=>p-q);L.push({x0:mi/e,x1:ma/e,cx:cen,base:topo-pad+y,linha:li,pt,cor:cur,tr:0,ench:0,jx:pt.length?pt.reduce((p,q)=>Math.abs(q-cen)<Math.abs(p-cen)?q:p):cen});k++})});
  // distância euclidiana (duas passadas de parábolas)
  const INF=1e9,d=new Float32Array(w*h);for(let q=0;q<w*h;q++)d[q]=mas[q]?INF:0;const n=Math.max(w,h),fv=new Float32Array(n),vv=new Int32Array(n),zz=new Float32Array(n+1);
  const pas=(of,st,m)=>{for(let i=0;i<m;i++)fv[i]=d[of+i*st];let j=0;vv[0]=0;zz[0]=-INF;zz[1]=INF;for(let i=1;i<m;i++){let s;do{const r=vv[j];s=(fv[i]+i*i-fv[r]-r*r)/(2*i-2*r)}while(s<=zz[j]&&--j>-1);j++;vv[j]=i;zz[j]=s;zz[j+1]=INF}j=0;for(let i=0;i<m;i++){while(zz[j+1]<i)j++;d[of+i*st]=(i-vv[j])**2+fv[vv[j]]}};
  for(let u=0;u<w;u++)pas(u,w,h);for(let v=0;v<h;v++)pas(v*w,1,w);
  const RR=Math.min(32,px*.117),o=new Float32Array(w*h);for(let q=0;q<w*h;q++){const t=lim(Math.sqrt(d[q])/e/RR,0,1);o[q]=Math.sqrt(1-(1-t)**2)*RR}
  const bl=Math.max(1,Math.round(RR*.09*e)),tmp=new Float32Array(w*h);for(let r=0;r<3;r++){for(let v=0;v<h;v++){let s=0;for(let u=-bl;u<w;u++){if(u+bl<w)s+=o[v*w+u+bl];if(u-bl-1>=0)s-=o[v*w+u-bl-1];if(u>=0)tmp[v*w+u]=s/(2*bl+1)}}for(let u=0;u<w;u++){let s=0;for(let v=-bl;v<h;v++){if(v+bl<h)s+=tmp[(v+bl)*w+u];if(v-bl-1>=0)s-=tmp[(v-bl-1)*w+u];if(v>=0)o[v*w+u]=s/(2*bl+1)}}}
  const D=new Float32Array(w*h*4),at=(u,v)=>{const y=v/e+topo-pad;let b=0,m=1e9;L.forEach((l,i)=>{const ly=l.base-alt/2,dd=Math.max(l.x0-u/e,u/e-l.x1,0)+Math.abs(y-ly)*(linhas.length>1?2:0);if(dd<m){m=dd;b=i}});return b};
  for(let v=0;v<h;v++){let b=-1,m=99;for(let u=0;u<w;u++){const q=v*w+u;if(mas[q]){b=dono[q];m=0}else m++;D[q*4]=o[q];D[q*4+1]=m<14?b:-1;D[q*4+2]=m}b=-1;m=99;for(let u=w-1;u>=0;u--){const q=v*w+u;if(mas[q]){b=dono[q];m=0}else m++;if(m<14&&m<D[q*4+2]){D[q*4+1]=b}if(D[q*4+1]<0)D[q*4+1]=v&&o[q]>.01&&o[q-w]>.01?D[(q-w)*4+1]:o[q]>.01||u%6==0?at(u,v):D[q*4+5]>=0?D[q*4+5]:0}}
  if(tx)gl.deleteTexture(tx);tx=tex(w,h,gl.RGBA16F,gl.RGBA,gl.FLOAT,D);const velho=nome.L;nome={L,TR:[0,topo-pad,W,h/e],alt,topo,px,o,w,h,e,base:L[0].base,f:lim(px/273,vert?.66:.6,1.5)};if(velho)L.forEach(l=>l.ench=1)
}
function mede(){
  const w=hero.clientWidth,h=hero.clientHeight;if(!w)return;W=w;Hh=h;vert=W/Hh<.8;dpr=Math.min(devicePixelRatio||1,vert?2:1.5)*qual;cv.width=Math.round(W*dpr);cv.height=Math.round(Hh*dpr);
  const e=Math.min(1,1300/W,vert?1.5:1);e1=1/e;for(const a of[F0,F1,S0,GA,GB])solta(a);const fw=Math.ceil(W*e),fh=Math.ceil(Hh*e);e1=W/fw;F0=alvo(fw,fh,1);F1=alvo(fw,fh,1);S0=alvo(Math.ceil(W/4),Math.ceil(Hh/4));const gw=vert?72:140,gh=Math.round(gw*Hh/W);GA=alvo(gw,gh,1);GB=alvo(gw,gh,1);got.length=0;{const b=hero.querySelector('h1'),n=b.parentNode;fala=[vert?W:n.offsetLeft+b.offsetWidth+14,n.offsetTop+b.offsetTop]}
  if(vert){casa.s=Math.min(W/1773,Hh*.0003);casa.cx=W/2;casa.y=fala[1]-12;if(window.__arte){casa.s=W*.1737/390;casa.y=Hh-W*.09;fala=[W,Hh-104]}}else{casa.s=Math.min(.685*Hh/1258,.60*W/1756);casa.cx=W*.594;casa.y=Hh*.935}letras()
}
const RB=[14,12,10,8,6.5,5];let fala=[0,0];const casa={s:1,cx:0,y:0,sobe:0,ok:0},got=[],derr=[],desp=[],car2=[];
// ---------- tinta que escorre (parede)
const F=()=>nome.f||1;
function gota(x,y,cor,o={}){if(got.length>110)return;const f=F();got.push({x,y,c:[...cor],L:0,al:o.al??R(40,Hh*.3),r0:(o.r0??R(5,8))*f,rn:o.rn==null?Math.max(4.3,R(4.6,6.2)*f):o.rn*f,rb:o.rb==null?Math.max(6.6,R(7.5,10)*f):o.rb*f,t:0,cr:o.cr??R(.5,1),v:0,fim:o.fim??R(5,11),s:R(0,99),gel:o.gel??1,j:0})}
const teto=(x,l)=>x<fala[0]?Math.max(16,fala[1]-l.base-26):1e3;
function pingo(l){if(!l.pt.length)return;for(let k=0;k<8;k++){const x=l.pt[Math.random()*l.pt.length|0];if(got.some(g=>g.l===l&&Math.abs(g.x-x)<24*F()&&g.t<g.fim))continue;const f=F();gota(x,l.base-19*f,COR[l.cor],{al:Math.min(teto(x,l),18+Math.random()**1.7*(vert&&!l.linha&&nome.L.at(-1).linha?40:Hh*.36))+19*f});got.at(-1).l=l;return}}
function espirro(x,y,c,n=7,f=1){gota(x,y,c,{r0:0,rn:R(13,18)*f,rb:R(14,19)*f,al:R(20,90),cr:.12,fim:R(4,7),gel:.7});for(let i=0;i<n;i++){const a=R(0,6.28),d=R(24,74)*f,r=R(2.6,8)*f*(1-d/130);gota(x+Math.cos(a)*d,y+Math.sin(a)*d*.8,c,{r0:0,rn:r*.7,rb:r,al:Math.random()<.4?R(20,110):0,cr:.1+d*.001,fim:R(3,6),gel:.7})}chute(x,y,420,120)}
// ---------- impulsos na gelatina
const imp=[];let ky=0;const chute=(x,y,f,r)=>imp.push([x,y,f,r]);
// ---------- pintura da casa
function derrama(cor,x0=560,x1=2160,o={}){const d=[],n=Math.round((x1-x0)/52);for(let i=0;i<n;i++)d.push({x:R(x0,x1),w:R(10,23),l:Math.random()**1.4*330,v:R(.6,1.6)});const on=new Float32Array(NF);for(let i=0;i<NF;i++){const u=i/NF*(x1-x0)/170+R(0,.001);on[i]=(Math.sin(u*1.3+n)+Math.sin(u*2.9+n*2)*.5+Math.sin(u*5.1)*.22)*26}
  derr.push({cor,x0,x1,y:o.y??30,v:o.v??R(430,540),d,on,f:new Float32Array(NF).fill(0),esp:o.esp||0,ate:o.ate||1e4,cheia:!o.ate})}
function passoCasa(dt){
  gl.enable(gl.BLEND);gl.blendEquation(gl.FUNC_ADD);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
  for(let k=derr.length;k--;){const p=derr[k];if((p.esp-=dt)>0)continue;p.y+=p.v*dt*lim((p.ate-p.y)/170,.03,1);const n=NF,du=(p.x1-p.x0)/n;let min=1e9;const g=new Float32Array(n);
    for(const d of p.d){const L=d.l*sua((p.y-40)/900*d.v+.12)*(1-sua((p.y-1000)/400)),a=Math.max(0,(d.x-d.w*2.6-p.x0)/du|0),b=Math.min(n-1,(d.x+d.w*2.6-p.x0)/du|0);for(let i=a;i<=b;i++){const t=Math.abs(p.x0+i*du-d.x)/d.w;let h=0;if(t<1)h=L+d.w*Math.sqrt(1-t*t);else{const q=(t-1)/1.6;if(q<1)h=d.w*.9*(1-Math.sqrt(1-(1-q)**2))}if(h>g[i])g[i]=h}}
    for(let i=0;i<n;i++){const a=p.f[i],f=Math.max(a,p.y+p.on[i]+g[i]);fdados[i*4+1]=a;fdados[i*4]=f;p.f[i]=f;if(f<min)min=f}
    usa(pg.fai,PC,{N:ftex});gl.bindTexture(gl.TEXTURE_2D,ftex);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,n,1,gl.RGBA,gl.FLOAT,fdados);gl.uniform3fv(pg.fai.u.cor,p.cor);gl.uniform4f(pg.fai.u.z,p.x0,p.x1,0,0);tri();if(min>1260||p.y>p.ate-8){if(p.cheia){casa.toda=T;if(p.cor===COR[cur]||p.cor===COR[prox])mao.c=COR[(COR.indexOf(p.cor)+1)%COR.length];feito=0}derr.splice(k,1)}}
  for(let k=desp.length;k--;){const d=desp[k];d.v=mix(d.v,d.vm,1-Math.exp(-dt*3));const a=d.y;d.y+=d.v*dt;d.L-=d.y-a;for(let y=a;y<d.y;y+=5)car.put(d.x+Math.sin(y*.03+d.s)*1.5,y,d.r,0,...d.c,.15);car.put(d.x,d.y,d.r*1.12,0,...d.c,.1);if(d.L<0)desp.splice(k,1)}
  for(const s of car2)car.put(...s);car2.length=0;if(car.n){usa(pg.car,PC);car.go()}gl.disable(gl.BLEND)}
const fonte=(x,y)=>{const s=casa.s*cam.s,o=orig();return[(x-o[0])/s,(y-o[1])/s]},orig=()=>{const s=casa.s*cam.s;return[casa.cx+cam.x*9-1358*s,casa.y+cam.y*4-1300*s+casa.sobe]};
let mapa=null;const naCasa=(x,y)=>{if(!mapa||casa.sobe>Hh*.4)return 0;const[a,b]=fonte(x,y),u=a/17|0,v=b/17|0;return u<0||v<0||u>=160||v>=90?0:mapa[(v*160+u)*4+1]>120?1:0};
function pincela(x,y,x2,y2,c){const a=fonte(x,y),b=fonte(x2,y2),d=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.min(30,Math.max(1,Math.ceil(d/13))),r=(vert?17:20)*F()**.3/casa.s;for(let i=1;i<=n;i++){const t=i/n;car2.push([mix(a[0],b[0],t),mix(a[1],b[1],t),r*R(.93,1.05),0,...c,1])}pinc+=d;feito+=d;if(pinc>150){pinc=0;desp.push({x:b[0]+R(-.6,.6)*r,y:b[1]+r*.5,r:R(7,12),L:R(50,190),v:20,vm:R(60,150),c,s:R(0,9)})}}
let pinc=0;
// ---------- mão: ponteiro de verdade ou piloto automático
const mao={x:-200,y:-200,vx:0,vy:0,c:COR[0],cv:[...COR[0]],viva:0,ult:-9,r:0,an:0},rabo=Array.from({length:6},()=>({x:-200,y:-200})),pil={f:0,t:0,l:2,x:0,y:0,on:false};
const cssCor=c=>{window.corViva=c;const l=.299*c[0]+.587*c[1]+.114*c[2],s=document.documentElement.style;s.setProperty('--c','rgb('+c.map(v=>Math.round(v*255))+')');s.setProperty('--on',l>.47?'#10131c':'#fff')};
const naLetra=(x,y)=>{const n=nome;if(!n.L)return-1;const u=x*n.e|0,v=(y-n.TR[1])*n.e|0;if(u<0||v<0||u>=n.w||v>=n.h||n.o[v*n.w+u]<4)return-1;let b=-1;n.L.forEach((l,i)=>{if(x>=l.x0-2&&x<=l.x1+2&&(n.L.at(-1).linha==0||Math.abs(y-l.base+n.alt/2)<n.alt*.6))b=i});return b};
let prox=0,mudaT=0,feito=0;const bts=[...document.querySelectorAll('[data-c]')];
function marca(i){cssCor(COR[i]);bts.forEach((b,k)=>b.setAttribute('aria-pressed',k==i))}
function muda(i){if(!nome.L||mudaT)return;marca(i);if(calmo){cur=prox=i;nome.L.forEach(l=>l.cor=i);derrama(COR[i],560,2160,{y:1500});passoCasa(.1);desenha();return}
  if(i!=cur){prox=i;mudaT=T;nome.L.forEach((l,k)=>{if(k%2==0)chute(l.cx,l.base-nome.alt*.9,520,130)})}mao.c=COR[i];feito=0;derrama(COR[i],560,2160,{esp:i!=cur?.45:0})}
bts.forEach((b,i)=>b.onclick=()=>{mao.ult=T;pil.on=false;muda(i)});
function toca(x,y){const i=naLetra(x,y);if(i>=0){const l=nome.L[i];chute(x,y,900,150);for(let k=0;k<3;k++)pingo(l);muda(COR.indexOf(mao.c));return}if(naCasa(x,y)){const[a,b]=fonte(x,y),s=1/casa.s;car2.push([a,b,46*s,0,...mao.c,1.4]);for(let k=0;k<11;k++){const t=R(0,6.28),d=R(40,88)*s;car2.push([a+Math.cos(t)*d,b+Math.sin(t)*d,R(3,11)*s,0,...mao.c,.8])}for(let k=0;k<5;k++)desp.push({x:a+R(-34,34)*s,y:b+R(8,30)*s,r:R(7,13),L:R(90,330),v:60,vm:R(90,200),c:mao.c,s:R(0,9)});return}espirro(x,y,mao.c,9,F()**.5)}
const pos=e=>{const r=cv.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};let alvoM=null,baixo=null;
cv.addEventListener('pointermove',e=>{const[x,y]=pos(e);if(!mao.viva||pil.on){if(e.pointerType=='mouse'&&!alvoM){mao.x=x;mao.y=y;rabo.forEach(r=>{r.x=x;r.y=y})}}pil.on=false;alvoM=[x,y];mao.ult=T;mao.viva=1});
cv.addEventListener('pointerdown',e=>{const p=pos(e);baixo=p;if(e.pointerType!='mouse'){mao.x=p[0];mao.y=p[1];rabo.forEach(r=>{r.x=p[0];r.y=p[1]});alvoM=p;mao.viva=1;pil.on=false}mao.ult=T;if(e.pointerType=='mouse')toca(...p)});
cv.addEventListener('pointerup',e=>{if(e.pointerType!='mouse'&&baixo){const p=pos(e);if(Math.hypot(p[0]-baixo[0],p[1]-baixo[1])<12)toca(...p)}baixo=null});
hero.addEventListener('pointerleave',()=>{alvoM=null;mao.viva=0});
function piloto(dt){ // sem ninguém mexendo, a tinta brinca sozinha
  if(T-mao.ult<4.5||T<6.5){pil.on=false;return}
  if(!pil.on){pil.on=true;pil.f=0;pil.t=0;if(!mao.viva){{const l=nome.L[(pil.l+1)%nome.L.length];mao.x=l.jx;mao.y=l.base}rabo.forEach(r=>{r.x=mao.x;r.y=mao.y})}mao.viva=1;pil.l=(pil.l+1)%nome.L.length}
  pil.t+=dt;const l=nome.L[pil.l],o=orig(),s=casa.s;
  if(pil.f==0){alvoM=[l.jx+Math.sin(pil.t*4)*14,l.base+16+Math.sin(pil.t*3)*10];if(pil.t>1.5){pil.f=1;pil.t=0}}
  else if(pil.f==1){const u=pil.t/5,yy=mix(520,1060,u);alvoM=[o[0]+s*(1358+Math.sin(pil.t*2.7+pil.l)*600),o[1]+s*(yy+Math.cos(pil.t*5.4)*40)];if(u>1){pil.f=2;pil.t=0;if(!mudaT)muda(COR.indexOf(mao.c))}}
  else{const v=pil.t*.8;alvoM=[W*(.93+.03*Math.sin(v)),Hh*(.52+.07*Math.cos(v*1.3))];if(pil.t>7){pil.f=0;pil.t=0;pil.l=(pil.l+1)%nome.L.length}}
}
// ---------- quadro
let pront=0,ligC=0,ini=0;const I4=new Float32Array(16),P12=new Float32Array(36),E12=new Float32Array(12),CG=new Float32Array(54);
function passo(dt){
  T+=dt;const L=nome.L,f=F();
  // 1. a tinta cai e enche as letras
  L.forEach((l,i)=>{const ul=L.at(-1).linha,t=T-.1-(ul&&!l.linha?.95:0)-i*(.72/L.length)*(ul?.5:1)+(ul&&l.linha?.3:0);l.jorro=null;if(t<0||calmo)return;const g=1700*Hh/675,alv=l.base+4,tq=Math.sqrt(2*(alv+40)/g),fe=.95;if(t<tq){l.jorro=[-40,.5*g*t*t-40]}else{if(!l.bateu){l.bateu=1;chute(l.jx,l.base,520,90)}const u=(t-tq)/fe;l.ench=Math.max(l.ench,sua(u)**.9);const lv=l.base+18-l.ench*(nome.alt+60),tp=t-tq-fe*.72,y0=tp>0?.5*g*tp*tp-40:-40;if(y0<lv+10&&u<1.2)l.jorro=[y0,lv+12];else if(!l.cheio&&u>1){l.cheio=1;l.ench=1;chute(l.cx,l.base-nome.alt,380,110)}}});
  // 2. a casa sobe
  const tc=T-1.75;if(ligC&&tc>0){if(!casa.t0)casa.t0=Math.max(T,1.75);const u=lim((T-casa.t0)/1.15,0,1);casa.sobe=(1-expo(u))*Hh*.95;casa.ok=1;if(u>.12&&!casa.b){casa.b=1;ky=-190}}else casa.sobe=Hh;
  if(casa.b&&!casa.p&&T-casa.t0>1){casa.p=1;derrama(COR[cur],560,2160,{y:40,v:window.__arte?430:360,ate:window.__arte?0:470});for(let k=0;k<5;k++)pingo(L[k%L.length])}
  L.forEach((l,i)=>{if(mudaT&&T>mudaT+i*.07){l.tr=Math.min(1,l.tr+dt/.75);if(l.tr>=1){l.cor=prox;l.tr=0;l.ok=mudaT}}});if(mudaT&&L.every(l=>l.ok==mudaT)){cur=prox;mudaT=0}
  // 3. pingos do nome, sempre
  if(T>1.9&&!calmo&&(casa.pg=(casa.pg||0)-dt)<0){const v=L.filter(l=>l.cheio);if(v.length)pingo(v[Math.random()*v.length|0]);casa.pg=got.length<26?R(.1,.28):R(.6,1.3)}
  for(let k=got.length;k--;){const g=got[k];g.t+=dt;if(g.l){const c=COR[g.l.cor],a=1-Math.exp(-dt*6);for(let q=0;q<3;q++)g.c[q]=mix(g.c[q],c[q],a)}const t=g.t-g.cr;if(t>0){const alvo=g.al,falta=1-g.L/alvo;g.j-=dt;if(g.j<0){g.j=R(.08,.5);g.vm=Math.random()<.2?14:R(60,300)}g.v=mix(g.v,(g.vm||60)*lim(falta*2.2,0.02,1),1-Math.exp(-dt*7));if(g.L<alvo)g.L=Math.min(alvo,g.L+g.v*dt)}if(g.t>g.fim+1.4)got.splice(k,1)}
  // 4. mão
  if(!calmo&&!window.__arte)piloto(dt);if(alvoM){const a=1-Math.exp(-dt*(pil.on?3.6:24)),x=mix(mao.x,alvoM[0],a),y=mix(mao.y,alvoM[1],a);const vx=(x-mao.x)/dt,vy=(y-mao.y)/dt;if(naCasa(x,y)&&naCasa(mao.x,mao.y)&&Math.hypot(vx,vy)>12)pincela(mao.x,mao.y,x,y,mao.c);else if(!naCasa(x,y)){mao.an+=Math.hypot(x-mao.x,y-mao.y);if(mao.an>210){mao.an=0;if(naLetra(x,y)<0)gota(x+R(-5,5),y+4,mao.c,{r0:0,rn:R(3.4,4.6),rb:R(5,7.5),al:R(24,130),cr:.05,fim:R(2.5,4.5)})}}mao.x=x;mao.y=y;mao.vx=vx;mao.vy=vy;if(feito>6200){feito=0;muda(COR.indexOf(mao.c))}}else{mao.vx*=.8;mao.vy*=.8}
  mao.r=mix(mao.r,mao.viva&&alvoM?1:0,1-Math.exp(-dt*7));mao.cv=mao.cv.map((v,i)=>mix(v,mao.c[i],1-Math.exp(-dt*9)));let ax=mao.x,ay=mao.y;rabo.forEach((r,i)=>{const a=i?1-Math.exp(-dt*(38-i*2)):1;r.x=mix(r.x,ax,a);r.y=mix(r.y,ay,a);ax=r.x;ay=r.y});
  const mx=alvoM?lim(mao.x/W*2-1,-1,1):0,my=alvoM?lim(mao.y/Hh*2-1,-1,1):0,a=1-Math.exp(-dt*3.2);cam.x=mix(cam.x,mx+Math.sin(T*.35)*.25,a);cam.y=mix(cam.y,my+Math.cos(T*.29)*.25,a);
  if(casa.p&&ligC)passoCasa(dt)
}
function gelat(dt){const g=pg.gel;usa(g,GB,{G:GA.x});gl.uniform2f(g.u.px,1/GB.w,1/GB.h);gl.uniform1f(g.u.dt,dt);const v=Math.hypot(mao.vx,mao.vy),k=v>900?900/v:1;gl.uniform4f(g.u.M,mao.x,mao.y,mao.r>.3?mao.vx*k:0,mao.r>.3?mao.vy*k:0);gl.uniform1f(g.u.mr,46*F()**.5);I4.fill(0);for(let i=0;i<4&&imp.length;i++)I4.set(imp.shift(),i*4);gl.uniform4fv(g.u.I,I4);gl.uniform1f(g.u.ky,ky);ky=0;tri();[GA,GB]=[GB,GA]}
function desenha(){
  const L=nome.L,f=F();let g=pg.txt;L.forEach((l,i)=>{P12.set(COR[l.cor],i*3);E12[i]=l.ench});
  gl.clearColor(0,0,0,0);usa(g,F0,{G:GA.x,T:tx});gl.clear(gl.COLOR_BUFFER_BIT);gl.uniform4fv(g.u.TR,nome.TR);gl.uniform1f(g.u.E,e1);gl.uniform1f(g.u.base,L[0].base);gl.uniform1f(g.u.cap,nome.alt);gl.uniform3fv(g.u.P,P12);gl.uniform1fv(g.u.enche,E12);L.forEach((l,i)=>E12[i]=l.tr);gl.uniform1fv(g.u.tro,E12);gl.uniform3fv(g.u.P2,COR[prox]);
  gl.enable(gl.BLEND);gl.blendEquation(gl.FUNC_ADD);gl.blendFunc(gl.ONE,gl.ONE);const li=L.at(-1).linha;gl.enable(gl.SCISSOR_TEST);for(let k=0;k<=li;k++){const b=L.find(l=>l.linha==k).base,y0=k?b-nome.alt*1.115:0,y1=k==li?Hh:L.find(l=>l.linha==k+1).base-nome.alt*1.115;gl.scissor(0,Math.round(y0/e1),F0.w,Math.round(y1/e1)-Math.round(y0/e1));gl.uniform1f(g.u.base,b);tri()}gl.disable(gl.SCISSOR_TEST);
  L.forEach(l=>{if(l.jorro&&l.jorro[1]>l.jorro[0])cap.put(l.jx,l.jorro[0],l.jorro[1]-l.jorro[0],l.jx,3*f,(8+Math.sin(T*13+l.jx)*1.2)*f,11*f,0,...COR[l.cor],.3)});
  for(const d of got){const n=sua(d.t/d.cr)*(1-sua((d.t-d.fim)/1.4));if(n<=.02)continue;cap.put(d.x,d.y,d.L,d.s,d.r0*n,d.rn*n,d.rb*n,0,...d.c,d.gel)}
  if(mao.r>.03)for(let i=0;i<5;i++){const a=rabo[i],b=rabo[i+1],d=Math.hypot(a.x-b.x,a.y-b.y),n=Math.min(9,Math.ceil(d/6)+1);for(let k=0;k<n;k++){const t=k/n;cap.put(mix(a.x,b.x,t),mix(a.y,b.y,t),0,0,0,0,mix(RB[i],RB[i+1],t)*mao.r*f**.5*(n>1?.86:1)/(1+d*.004),0,...mao.cv,0)}}
  usa(pg.cap,F0,{G:GA.x});cap.go();gl.disable(gl.BLEND);
  g=pg.bor;usa(g,F1,{F:F0.x});gl.uniform2f(g.u.px,1/F1.w,1/F1.h);tri();
  const o=orig(),s=casa.s*cam.s;g=pg.som;usa(g,S0,{F:F1.x,X:casa.mx||vz});gl.uniform2f(g.u.px,1/S0.w,1/S0.h);gl.uniform3f(g.u.H,o[0],o[1],s);tri();
  g=pg.fim;usa(g,null,{F:F1.x,S:S0.x,X:casa.mx||vz,Q:PC.x,Z:casa.tx||vz,L:folhas||vz});gl.uniform1f(g.u.dpr,cv.width/W);gl.uniform3f(g.u.H,o[0],o[1],s);gl.uniform1f(g.u.casaOk,casa.ok&&ligC?1:0);gl.uniform1f(g.u.folha,folhas&&!window.__arte?sua((T-.4)/2):0);gl.uniform2f(g.u.m,cam.x,cam.y);{const d=Math.hypot(rabo[0].x-rabo[5].x,rabo[0].y-rabo[5].y),e=1/(1+d*.0016);for(let i=0;i<18;i++){const u=i/17*5,a=Math.min(4,u|0),t=u-a;CG.set([mix(rabo[a].x,rabo[a+1].x,t),mix(rabo[a].y,rabo[a+1].y,t),mix(RB[a],RB[a+1],t)*mao.r*f**.5*.8*e],i*3)}}gl.uniform3fv(g.u.cg,CG);gl.uniform3fv(g.u.mao,mao.cv);tri()
}
const vz=tex(1,1,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4));let folhas=null;
const img=u=>new Promise((s,n)=>{const i=new Image;i.onload=()=>s(i);i.onerror=n;i.src=(window.ATIVOS||{})[u]||u});
const timg=(i,m)=>{const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,i);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);return x};
Promise.all([img('casa.webp'),img('masc.webp')]).then(([a,b])=>{casa.tx=timg(a);casa.mx=timg(b);const c=document.createElement('canvas');c.width=160;c.height=90;const x=c.getContext('2d');x.drawImage(b,0,0,160,90);mapa=x.getImageData(0,0,160,90).data;ligC=1;if(calmo)parado()});
img('folhas.webp').then(i=>folhas=timg(i));
let ant=0,vis=true,som=0,qn=0;
function anda(dt,so){let r=dt;while(r>1e-4){const d=Math.min(r,1/60);passo(d);gelat(d);r-=d}if(!so)desenha();if(T>2&&!pront){pront=1;hero.classList.add('vai')}}
function parado(){if(!nome.L||!ligC)return;nome.L.forEach(l=>{l.ench=1;l.cheio=1});T=9;casa.sobe=0;casa.ok=1;casa.t0=1;casa.b=casa.p=1;derrama(COR[cur],560,2160,{y:1500});passoCasa(.1);desenha();hero.classList.add('vai')}
function laco(t){if(!vis||document.hidden){ant=0;requestAnimationFrame(laco);return}const dt=ant?Math.min((t-ant)/1000,.05):1/60;if(ant&&T>1){som+=t-ant;if(++qn==50){const m=som/50;if(m>24&&qual>.5){qual*=.8;dpr=Math.min(devicePixelRatio||1,vert?2:1.5)*qual;cv.width=Math.round(W*dpr);cv.height=Math.round(Hh*dpr)}som=qn=0}}ant=t;anda(dt);requestAnimationFrame(laco)}
new IntersectionObserver(e=>vis=e[0].isIntersecting).observe(hero);
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();semGL()});
let rz;addEventListener('resize',()=>{clearTimeout(rz);rz=setTimeout(()=>{if(hero.clientWidth!=W||Math.abs(hero.clientHeight-Hh)>90){mede();if(calmo)parado()}},160)});
marca(0);document.fonts.load('900 100px Nome').catch(()=>0).then(()=>{mede();if(calmo)parado();else if(teste)window.__anda=anda,window.__e={muda,despeja:q=>{gl.useProgram(pg.fim.p);gl.uniform1i(pg.fim.u.modo,q);desenha();return[...orig(),casa.s*cam.s,cam.x,cam.y]},pinta:i=>{nome.L.forEach(l=>l.cor=i);got.forEach(g=>g.c=[...COR[i]]);cur=prox=i;gl.bindFramebuffer(gl.FRAMEBUFFER,PC.b);gl.clearColor(...COR[i],1);gl.clear(gl.COLOR_BUFFER_BIT);desenha()},mao,casa,nome:()=>nome,toca,aponta:(x,y)=>{alvoM=[x,y];mao.viva=1;mao.ult=T;pil.on=false}};else requestAnimationFrame(laco)});
}}
