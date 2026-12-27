/* Efeitos isolados. Cada um devolve draw(p, t, m): p = andamento de 0 a 1, t = segundos, m = ponteiro ou null */
const lerp=(a,b,k)=>a+(b-a)*k, cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
const rnd=s=>()=>((s=Math.imul(s^s>>>15,2246822519)+0x9e3779b9|0),(s>>>0)/4294967296);
const foto=n=>new Promise((ok,no)=>{const i=new Image;i.onload=()=>ok(i);i.onerror=no;i.src=FOTOS[n]});
const tela=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};

/* ---------- base WebGL: um retângulo na tela inteira e um desenho por ponto ---------- */
let ruido;
function fazRuido(){ // R: ruído fino, G: nuvem que se repete sem emenda
  if(ruido)return ruido;const N=256,r=rnd(7),a=new Float32Array(N*N).map(r),d=new Uint8Array(N*N*4);
  const v=(x,y,s)=>{x/=s;y/=s;const m=N/s,i=Math.floor(x),j=Math.floor(y);let f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);const q=(i,j)=>a[(j%m)*N+(i%m)+s];
    return lerp(lerp(q(i,j),q(i+1,j),f),lerp(q(i,j+1),q(i+1,j+1),f),g)};
  for(let y=0;y<N;y++)for(let x=0;x<N;x++){const k=(y*N+x)*4;d[k]=a[y*N+x]*255;d[k+1]=(v(x,y,64)*.5+v(x,y,32)*.26+v(x,y,16)*.14+v(x,y,8)*.07+v(x,y,4)*.03)*255;d[k+3]=255}
  return ruido=d}
const CAB=`#version 300 es
precision highp float;in vec2 v;out vec4 o;uniform vec2 R;uniform float p,t;uniform vec3 M;uniform sampler2D N;
float n(vec2 x){vec2 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return texture(N,(i+f+.5)/256.).r;}
float nuv(vec2 x){return texture(N,x).g*.62+texture(N,x*2.7+.31).g*.27+texture(N,x*6.3+.7).g*.11;}
float fbm(vec2 x){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n(x);x=mat2(1.6,1.2,-1.2,1.6)*x;a*=.5;}return s/.94;}
vec2 cobre(vec2 u,float ia,vec2 f){float a=R.x/R.y;vec2 s=a>ia?vec2(1.,ia/a):vec2(a/ia,1.);return f*(1.-s)+u*s;}
float grao(){return fract(sin(dot(gl_FragCoord.xy+t,vec2(12.9898,78.233)))*43758.5453)-.5;}
`;
function programa(gl,vs,fs){const P=gl.createProgram();for(const[T,s]of[[gl.VERTEX_SHADER,vs],[gl.FRAGMENT_SHADER,fs]]){const h=gl.createShader(T);gl.shaderSource(h,s);gl.compileShader(h);
    if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(h));gl.attachShader(P,h)}
  gl.linkProgram(P);if(!gl.getProgramParameter(P,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(P));const L={};return{P,u:k=>k in L?L[k]:L[k]=gl.getUniformLocation(P,k)}}
function textura(gl,u,img,rep,w){gl.activeTexture(gl.TEXTURE0+u);const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);
  if(w)gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,w,w,0,gl.RGBA,gl.UNSIGNED_BYTE,img);else gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,img);
  const W=rep?gl.REPEAT:gl.CLAMP_TO_EDGE;gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,W);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,W);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR)}
function pegaGL(c){const gl=c.getContext('webgl2',{antialias:false,alpha:false,powerPreference:'low-power'});if(!gl)throw Error('sem-webgl');return gl}
async function shader(c,frag,fotos={},extra){
  const gl=pegaGL(c),q=programa(gl,`#version 300 es
in vec2 a;out vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}`,CAB+frag);
  gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
  const l=gl.getAttribLocation(q.P,'a');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);gl.useProgram(q.P);
  textura(gl,0,fazRuido(),1,256);gl.uniform1i(q.u('N'),0);let k=1;
  for(const n in fotos){textura(gl,k,typeof fotos[n]=='string'?await foto(fotos[n]):fotos[n]);gl.uniform1i(q.u(n),k++)}
  return(p,t,m)=>{gl.viewport(0,0,c.width,c.height);gl.uniform2f(q.u('R'),c.width,c.height);gl.uniform1f(q.u('p'),p);gl.uniform1f(q.u('t'),t%600);
    gl.uniform3f(q.u('M'),m?m.x:0,m?m.y:0,m?1:0);extra&&extra(gl,q.u,p,t);gl.drawArrays(gl.TRIANGLES,0,3)}}

const FX={};

/* 6 · relevo ----------------------------------------------------------- */
FX.relevo=c=>shader(c,`uniform sampler2D A,B;void main(){float ar=R.x/R.y;vec2 u=cobre(v,1.7778,vec2(.5));u=clamp(u,.001,.999);
  vec3 nn=texture(A,u).rgb*2.-1.,h=texture(B,u).rgb;float ouro=smoothstep(.25,.75,h.g);nn.xy*=mix(.62,1.,ouro);nn=normalize(nn);
  float a=smoothstep(0.,.72,p),z2=smoothstep(.66,1.,p);vec3 S=vec3(mix(mix(-.05,1.02,a),.60,z2)*1.7778,mix(.70-.42*sin(a*3.1416),.40,z2),mix(.20,.80,z2));if(M.z>.5)S=vec3(M.x*1.7778,M.y,.20);
  vec3 P=vec3(u*vec2(1.7778,1.),0.),l=S-P;float d2=dot(l,l);vec3 L=normalize(l);
  float som=1.;vec2 passo=(l.xy/vec2(1.7778,1.))*.010/max(length(l.xy),.08);float zz=h.r,j=n(gl_FragCoord.xy);for(int i=1;i<=16;i++){float k=float(i)-.5+j;float hh=texture(B,u+passo*k).r;som=min(som,1.-smoothstep(0.,.10,hh-zz-k*.017*L.z/.4));}
  float dif=max(dot(nn,L),0.);vec3 V=vec3(0.,0.,1.),H=normalize(L+V);float e1=pow(max(dot(nn,H),0.),38.),e2=pow(max(dot(nn,H),0.),7.);float I=.30*(1.+z2*2.6)/(d2+.10);
  vec3 ped=mix(vec3(.17,.165,.17),vec3(.44,.41,.385),h.b),q=vec3(1.,.83,.60);
  vec3 c=ped*(vec3(.018,.022,.032)+q*dif*som*I*1.15)+q*e2*som*I*.035;
  vec3 g=vec3(1.,.72,.24);vec3 co=g*(.034+.85*dif*som*I)+vec3(1.,.86,.52)*(e1*2.4+e2*.62)*mix(.35,1.,som)*I;co+=g*pow(max(nn.z,0.),2.)*z2*.10+g*z2*.10*(.5+.5*nn.x);c=mix(c,co,ouro);
  c+=q*.010/(d2+.028)*.55;c=c/(1.+max(c-.75,0.)*.6);o=vec4(pow(c,vec3(.86))+grao()*.016,1.);}`,{A:'normal',B:'altura'});

/* 7 · papel que queima ------------------------------------------------- */
FX.papel=async c=>shader(c,`uniform sampler2D A;float ar;
float K(vec2 u){vec2 x=(u-vec2(.5,.52))*vec2(ar,1.);float r=length(x*vec2(.86,1.));float a=nuv(u*vec2(ar,1.)*.42+.13),b=texture(N,u*vec2(ar,1.)*2.6).g;
  float lim=max(ar,1.)*.5+.42;return r+(a-.5)*.62+(b-.5)*.10-mix(-.18,lim+.30,pow(p,1.55));}
void main(){ar=R.x/R.y;vec2 x=v*vec2(ar,1.);float k=K(v);vec2 e=vec2(.004,0.);vec2 gr=vec2(K(v+e)-k,K(v+e.yx)-k)/.004;
  vec2 u=cobre(v,1.777,vec2(.42,.55));u=(u-.5)*mix(1.,.93,p)+.5;vec3 f=texture(A,u).rgb;
  float tre=.85+.15*sin(t*11.)+.1*sin(t*23.+v.x*9.);float per=exp(min(k,0.)*9.);vec3 dentro=f*mix(1.,.34,per*(1.-smoothstep(.86,1.,p)))+vec3(1.,.36,.07)*per*per*.30*tre*(1.-smoothstep(.9,1.,p));
  float fi=n(vec2(x.x*420.,x.y*38.))*.5+n(vec2(x.x*36.,x.y*380.))*.5,ma=nuv(x*.6);vec3 pap=mix(vec3(.63,.47,.31),vec3(.76,.60,.42),ma)*(.88+.22*fi);
  float curva=smoothstep(.16,.0,k);vec2 g=normalize(gr+1e-4);pap*=1.+curva*dot(g,vec2(-.55,-.75))*.55;
  float qm=smoothstep(.20,.045,k+(fi-.5)*.04);pap=mix(pap,vec3(.19,.085,.035),qm*.93);pap=mix(pap,vec3(.018,.014,.013),smoothstep(.058,.022,k+(fi-.5)*.022));
  float cz=smoothstep(.5,.8,n(x*90.))*smoothstep(.028,.010,k);pap=mix(pap,vec3(.30,.28,.27),cz*.5);
  float br=n(x*46.+vec2(0.,t*1.1))*.6+n(x*150.-t*2.)*.4;float brasa=smoothstep(.020,.0,abs(k-.008))*(.45+br*1.1);pap+=vec3(1.,.34,.05)*exp(-max(k,0.)*24.)*.45*tre;
  vec3 c=mix(dentro,pap,smoothstep(-.002,.002,k));c+=(vec3(1.,.30,.03)*brasa*1.5+vec3(1.,.78,.32)*pow(brasa,3.)*.85)*(1.-smoothstep(.94,1.,p));
  float fo=0.;for(int i=1;i<=9;i++){float h=float(i)*.0115;vec2 q=v+vec2((n(vec2(x.x*22.+float(i),v.y*13.+t*4.2))-.5)*.055*float(i)*.22,h);float z=K(q);fo+=smoothstep(.017,0.,abs(z-.004))*(1.-float(i)/10.5)*smoothstep(.30,.75,n(vec2(x.x*15.,v.y*8.+t*3.6)));}
  fo*=.42*smoothstep(0.,.06,p)*(1.-smoothstep(.88,.98,p));c+=vec3(1.,.40,.07)*fo+vec3(1.,.80,.35)*fo*fo*.55;
  for(int i=0;i<14;i++){float a=float(i)*1.7,te=fract(t*.23+a*.37);vec2 s=vec2(.5+sin(a*5.1)*(.12+.42*p)+.03*sin(t*2.+a),.86-te*.95);float d=length((v-s)*vec2(ar,1.));c+=vec3(1.,.45,.1)*exp(-d*d*90000.)*(1.-te)*1.6*smoothstep(.05,.2,p)*(1.-smoothstep(.85,.97,p));}
  o=vec4(c+grao()*.014,1.);}`,{A:dunas(0)});

/* 8 · pedra que atravessa eras ----------------------------------------- */
FX.pedra=async c=>{const gl=pegaGL(c),r=rnd(3);
  const AMB=`float S;vec3 amb(vec3 d){float a=clamp(1.-S,0.,1.),b=clamp(1.-abs(S-1.),0.,1.),e=clamp(1.-abs(S-2.),0.,1.),f=clamp(S-2.,0.,1.);float y=d.y;
   vec3 A=mix(vec3(.010,.013,.022),vec3(.05,.07,.12),smoothstep(-.2,.9,y));vec3 B=mix(vec3(.62,.10,.012),vec3(.045,.012,.012),smoothstep(-.75,.35,y));
   vec3 C=mix(vec3(.02,.09,.11),vec3(.30,.55,.60),smoothstep(-.6,.95,y));vec3 D=mix(vec3(.24,.15,.09),vec3(.98,.86,.70),smoothstep(-.7,.8,y));return A*a+B*b+C*e+D*f;}`;
  const F=programa(gl,`#version 300 es
in vec2 a;out vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,.999,1.);}`,CAB+`uniform float s;${AMB}void main(){S=s;float ar=R.x/R.y;vec2 q=(v-.5)*vec2(ar,-1.);vec3 c=amb(normalize(vec3(q*1.3,.6)));
   float a=clamp(1.-S,0.,1.),b=clamp(1.-abs(S-1.),0.,1.),e=clamp(1.-abs(S-2.),0.,1.),f=clamp(S-2.,0.,1.);
   vec2 e1=floor(v*R/3.);c+=a*vec3(.7,.8,1.)*step(.9965,n(e1*1.7+.5))*n(e1+9.)*.7;
   float mg=nuv(vec2(q.x*.35+t*.006,q.y*.5-t*.020)),ve=pow(1.-abs(mg*2.-1.),7.);c+=b*(vec3(1.,.33,.04)*ve*(1.1-v.y*-.2)*smoothstep(.15,1.,v.y)*1.1+vec3(1.,.5,.12)*smoothstep(.62,.9,mg)*.4*v.y);
   for(int i=0;i<16;i++){float k=float(i),te=fract(t*(.05+.03*fract(k*.37))+k*.61);vec2 x=vec2(fract(k*.618)+.02*sin(t+k),1.05-te*1.1);float d=length((v-x)*vec2(ar,1.));c+=b*vec3(1.,.42,.1)*exp(-d*d*30000.)*1.4;}
   float ca=nuv(vec2(q.x*.5+t*.015,q.y*.12)),ra=smoothstep(.45,.8,ca)*smoothstep(1.,.0,v.y);c+=e*vec3(.32,.62,.64)*ra*.55;vec2 g=vec2(q.x*26.,q.y*5.-t*-.0);c+=e*.06*smoothstep(.7,1.,n(vec2(q.x*130.,q.y*7.+t*9.)));
   c+=f*vec3(1.,.90,.72)*.35*exp(-dot(q-vec2(-.35,.35),q-vec2(-.35,.35))*5.);float d=length(q);c+=f*vec3(1.,.95,.85)*.18*exp(-d*d*6.);c*=1.-.22*d*d;o=vec4(c+grao()*.016,1.);}`);
  // planos da lapidação
  const pl=[[0,1,0,.52]];for(let i=0;i<8;i++){const a=i*Math.PI/4,b=a+Math.PI/8;const N=(x,y,z,d)=>{const l=Math.hypot(x,y,z);pl.push([x/l,y/l,z/l,d])};N(Math.cos(a),1.02,Math.sin(a),.80);N(Math.cos(b),.62,Math.sin(b),.885);N(Math.cos(a),-1.0,Math.sin(a),.735);if(i%2==0)N(Math.cos(b),-1.28,Math.sin(b),.725);else N(Math.cos(b),-.86,Math.sin(b),.79)}
  const NP=pl.length,GEMA=`const vec4 G[${NP}]=vec4[](${pl.map(q=>`vec4(${q.map(x=>x.toFixed(4)).join()})`).join()});
   vec4 gema(vec3 d){float r=9.;vec3 m=vec3(0.);for(int i=0;i<${NP};i++){float k=dot(d,G[i].xyz);if(k>1e-3){float x=G[i].w/k;if(x<r){r=x;m=G[i].xyz;}}}return vec4(m,r);}`;
  const VS=`float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);vec2 u=i.xy+vec2(37.,17.)*i.z+f.xy;return mix(textureLod(N,(u+.5)/256.,0.).r,textureLod(N,(u+vec2(37.,17.)+.5)/256.,0.).r,f.z);}
   float bruta(vec3 d){float a=n3(d*1.7+3.)*.55+n3(d*3.6+9.)*.28+n3(d*8.)*.12+n3(d*17.)*.05;vec3 q=d;float fac=0.;for(int i=0;i<9;i++){float k=float(i);vec3 m=normalize(vec3(sin(k*2.4),cos(k*1.7+1.),sin(k*3.1+2.)));fac=max(fac,dot(d,m)-.80);}return .60+a*.46-fac*.95;}`;
  const O=programa(gl,`#version 300 es
precision highp float;in vec2 a;uniform sampler2D N;uniform float mo,gi,asp,esc;out vec3 D,P;${GEMA}${VS}
  void main(){float th=a.x*6.2831853,ph=(a.y-.5)*3.1415926;vec3 d=vec3(cos(ph)*cos(th),sin(ph),cos(ph)*sin(th));D=d;float r=mix(bruta(d),min(gema(d).w,1.4),mo);vec3 q=d*r*esc;
   float c=cos(gi),s=sin(gi);q=vec3(q.x*c+q.z*s,q.y,-q.x*s+q.z*c);float k=.42,cx=cos(k),sx=sin(k);q=vec3(q.x,q.y*cx-q.z*sx,q.y*sx+q.z*cx);P=q;float z=3.4-q.z;gl_Position=vec4(q.x*2.05/asp,q.y*2.05,(z-2.6)*.5*z-.0,z);gl_Position.z=(z-3.4)/2.*z;}`,
   `#version 300 es
precision highp float;in vec3 D,P;out vec4 o;uniform sampler2D N;uniform float mo,gi,s,t,calor;${AMB}${GEMA}${VS}
  vec3 gira(vec3 q){float c=cos(gi),s=sin(gi);q=vec3(q.x*c+q.z*s,q.y,-q.x*s+q.z*c);float k=.42,cx=cos(k),sx=sin(k);return vec3(q.x,q.y*cx-q.z*sx,q.y*sx+q.z*cx);}
  vec3 volta(vec3 q){float k=-.42,cx=cos(k),sx=sin(k);q=vec3(q.x,q.y*cx-q.z*sx,q.y*sx+q.z*cx);float c=cos(-gi),s=sin(-gi);return vec3(q.x*c+q.z*s,q.y,-q.x*s+q.z*c);}
  vec3 est(vec3 d){float a=pow(max(dot(d,normalize(vec3(-.5,.75,.45))),0.),26.)*5.5+pow(max(dot(d,normalize(vec3(.8,.35,.5))),0.),40.)*4.+pow(max(dot(d,normalize(vec3(.1,-.7,.7))),0.),30.)*1.6;float l=smoothstep(.25,.7,sin(d.x*7.+d.y*9.)*sin(d.z*8.-d.x*4.));return amb(d)*(.24+1.35*l)+vec3(1.,.97,.92)*a;}
  void main(){S=s;vec3 d=normalize(D),V=normalize(vec3(0.,0.,3.4)-P);vec3 ge=cross(dFdx(P),dFdy(P));ge=normalize(ge)*sign(ge.z+1e-6);
   float e=.02;vec3 b=vec3(n3(d*24.+e*22.)-n3(d*24.),n3(d.yzx*24.+3.2)-n3(d.yzx*24.+3.),n3(d.zxy*24.+7.2)-n3(d.zxy*24.+7.))*1.1;vec3 nr=normalize(ge+b);
   vec3 L=normalize(vec3(-.55,.75,.62));float dif=max(dot(nr,L),0.),gra=n3(d*40.)*.5+n3(d*9.)*.5;
   vec3 lz=mix(vec3(.55,.68,1.),vec3(1.,.62,.35),clamp(1.-abs(s-1.),0.,1.))*(.50+.42*smoothstep(1.,3.,s));vec3 ped=mix(vec3(.10,.095,.10),vec3(.36,.34,.33),gra);
   vec3 c=ped*(lz*dif*1.5+amb(nr)*1.0+.02)+lz*pow(max(dot(nr,normalize(L+V)),0.),30.)*.25+amb(vec3(0.,-1.,0.))*max(-nr.y,0.)*.5;
   c+=pow(1.-max(dot(nr,V),0.),3.)*amb(reflect(-V,nr))*.9;
   float fe=abs(n3(d*3.1+1.)-.5)+abs(n3(d*7.)-.5)*.35;float rac=smoothstep(.085,.0,fe);c+=(vec3(1.,.30,.03)*rac*2.2+vec3(1.,.8,.4)*smoothstep(.028,.0,fe)*1.5)*calor*(.85+.15*sin(t*3.+d.x*6.));
   vec4 G0=gema(d);vec3 ng=normalize(gira(G0.xyz));float ni=max(dot(ng,V),0.);vec3 I=refract(-V,ng,.62),pos=volta(P),di=volta(I);vec3 cg=vec3(0.);float at=1.;
   for(int k=0;k<3;k++){float tm=9.;vec3 m=vec3(0.,1.,0.);for(int i=0;i<${NP};i++){float dn=dot(di,G[i].xyz);if(dn>1e-3){float x=(G[i].w-dot(pos,G[i].xyz))/dn;if(x>1e-3&&x<tm){tm=x;m=G[i].xyz;}}}
     pos+=di*tm*.999;vec3 fora=refract(di,-m,1.7);if(dot(fora,fora)>.1){cg+=at*est(gira(fora))*.8;at*=.35;}di=reflect(di,m);}
   cg+=at*est(gira(di))*.7;cg*=vec3(1.0,.985,.96);float fr=.06+.94*pow(1.-ni,5.);cg=mix(cg,est(reflect(-V,ng)),clamp(fr+.10,0.,1.));
   float k=smoothstep(.12,.92,mo+(n3(d*5.)-.5)*.35*(1.-abs(mo*2.-1.)));c=mix(c,cg,k);c+=vec3(1.,.93,.8)*exp(-pow((mo-.45)/.16,2.))*.55*(.4+rac+.5*pow(1.-ni,2.));c=c/(1.+max(c-.8,0.)*.5);o=vec4(c,1.);}`);
  const X=220,Y=130,vv=new Float32Array((X+1)*(Y+1)*2),ix=new Uint32Array(X*Y*6);let k=0;for(let j=0;j<=Y;j++)for(let i=0;i<=X;i++){vv[k++]=i/X;vv[k++]=j/Y}k=0;
  for(let j=0;j<Y;j++)for(let i=0;i<X;i++){const a=j*(X+1)+i;ix.set([a,a+1,a+X+1,a+1,a+X+2,a+X+1],k);k+=6}
  const v1=gl.createVertexArray();gl.bindVertexArray(v1);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);let l=gl.getAttribLocation(F.P,'a');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
  const v2=gl.createVertexArray();gl.bindVertexArray(v2);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,vv,gl.STATIC_DRAW);l=gl.getAttribLocation(O.P,'a');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,ix,gl.STATIC_DRAW);
  textura(gl,0,fazRuido(),1,256);
  return(p,t)=>{const s=ss(.10,.30,p)+ss(.38,.56,p)+ss(.62,.82,p),mo=ss(.60,.86,p),calor=ss(.12,.3,p)*(1-ss(.40,.58,p))+Math.exp(-(((p-.68)/.06)**2))*.8,gi=p*5.2+t*.16;
    gl.viewport(0,0,c.width,c.height);gl.disable(gl.DEPTH_TEST);gl.useProgram(F.P);gl.bindVertexArray(v1);gl.uniform1i(F.u('N'),0);gl.uniform2f(F.u('R'),c.width,c.height);gl.uniform1f(F.u('t'),t%600);gl.uniform1f(F.u('s'),s);gl.drawArrays(gl.TRIANGLES,0,3);
    gl.enable(gl.DEPTH_TEST);gl.clear(gl.DEPTH_BUFFER_BIT);gl.useProgram(O.P);gl.bindVertexArray(v2);gl.uniform1i(O.u('N'),0);const as=c.width/c.height;
    for(const[n,x]of Object.entries({mo,gi,s,calor,t:t%600,asp:as,esc:as<1.2?.92:1.12}))gl.uniform1f(O.u(n),x);gl.drawElements(gl.TRIANGLES,ix.length,gl.UNSIGNED_INT,0)}};

/* 9 · letras que bloqueiam a luz --------------------------------------- */
FX.letras=async c=>{const m=tela(1024,1024),x=m.getContext('2d');await document.fonts.load('800 300px "Hanken Grotesk"').catch(()=>{});x.fillStyle='#000';x.fillRect(0,0,1024,1024);x.fillStyle='#fff';x.textAlign='center';x.textBaseline='alphabetic';
  let f=400;x.font=`800 ${f}px "Hanken Grotesk",Arial,sans-serif`;f*=800/x.measureText('NOITE').width;x.font=`800 ${f}px "Hanken Grotesk",Arial,sans-serif`;x.fillText('NOITE',512,640);
  return shader(c,`uniform sampler2D A;const float CH=.70;float ar;float Z;vec2 tx(vec2 q){return vec2(.5+q.x*Z,.625+(q.y-CH)*Z);}float ma(vec2 q){vec2 u=tx(q);return texture(A,u).r;}
  vec3 cena(vec2 q,vec2 L,float j){float som=0.;vec2 d=(L-q);float l=length(d);const int K=44;for(int i=0;i<K;i++){float k=(float(i)+j)/float(K);som+=ma(q+d*k*k*.999)*k;}
    float s=exp(-som*l*.62);vec2 z=(q-L)*vec2(1.,1.25);float r=dot(z,z);float nv=nuv(vec2(q.x*.28-t*.010,q.y*.45+t*.004));
    vec3 c=vec3(.014,.022,.042)+vec3(.016,.028,.050)*(1.-q.y);vec3 luz=vec3(1.,.70,.36)*.085/(r+.036)+vec3(1.,.86,.62)*.0022/(r+.0011)+vec3(.95,.42,.14)*.10/(r+.35);c+=luz*s*(.45+nv*1.1);
    float a=smoothstep(.35,.65,ma(q));vec2 g=vec2(ma(q+vec2(.004,0.))-ma(q-vec2(.004,0.)),ma(q+vec2(0.,.004))-ma(q-vec2(0.,.004)));float bo=max(dot(-g,normalize(d)),0.)*.5;c=mix(c,vec3(.006,.008,.012),a);c+=vec3(1.,.66,.32)*bo*.55/(1.+l*l*14.);return c;}
  void main(){ar=R.x/R.y;Z=ar>1.2?.60:.86;vec2 q=vec2((v.x-.5)*ar,v.y);float mei=.5*.80/Z;vec2 L=vec2(mix(-mei-.12,mei+.12,p),.56-.07*sin(p*3.1416));if(M.z>.5)L=vec2((M.x-.5)*ar,min(M.y,CH-.02));float j=n(gl_FragCoord.xy+fract(t)*61.);vec3 c;
   if(q.y<CH)c=cena(q,L,j);else{float d=q.y-CH;vec2 o1=vec2((n(vec2(q.x*22.,q.y*110.))-.5)*.05*(.3+d*5.),(n(vec2(q.x*12.,q.y*190.+t*.4))-.5)*.03);c=cena(vec2(q.x,CH-d*1.15)+o1,L,j)*vec3(.62,.60,.62)*(1.-d*1.3)*(.55+.75*n(vec2(q.x*7.,q.y*26.)));c+=vec3(.004,.006,.010);}
   c*=1.-.25*dot(v-.5,v-.5);c=c/(1.+max(c-.7,0.)*.6);o=vec4(pow(c,vec3(.9))+grao()*.02,1.);}`,{A:m})};

