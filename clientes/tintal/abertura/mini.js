/* Peças comuns das cenas: ajuda de WebGL, cores e o ciclo que só roda quando a cena está na tela. */
{
const lim=(v,a,b)=>v<a?a:v>b?b:v,mix=(a,b,t)=>a+(b-a)*t,sua=t=>(t=lim(t,0,1))*t*(3-2*t),PAL=['#1a3bd0','#1c5a47','#b9563a','#dfa32a'],rgb=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)/255);
const V=`#version 300 es
void main(){gl_Position=vec4(vec2(gl_VertexID==1?3:-1,gl_VertexID==2?3:-1),0,1);}`;
// pedaços de GLSL usados em mais de uma cena
const BASE=`#version 300 es
precision highp float;out vec4 o;uniform vec2 W;uniform float tm,dpr;uniform sampler2D Nz;
float h1(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*37.);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return textureLod(Nz,(i+f+.5)/256.,0.).r;}
float nf(vec2 p){return (ns(p)+.5*ns(mat2(.8,.6,-.6,.8)*p*2.03+7.)+.25*ns(mat2(.6,-.8,.8,.6)*p*4.1+3.))/1.75;}
float cx(vec2 r,vec2 c,vec2 s,float k){vec2 d=abs(r-c)/s;return 1./(1.+exp((max(d.x,d.y)-1.)*k));}
vec3 tinta(vec3 c,vec3 n,vec2 m){float df=max(dot(n,normalize(vec3(-.5+m.x*.3,-.68+m.y*.15,.54))),0.);vec2 r=2.*n.z*n.xy,k=m*vec2(.20,.14);
float e=cx(r,vec2(-.42,-.62)+k,vec2(.25,.19),16.)+cx(r,vec2(.52,-.38)+k,vec2(.07,.34),12.)*.42+pow(max(-r.y,0.),2.)*.17+cx(r,vec2(.1,.8)+k,vec2(.5,.10),9.)*.17;
return c*(.56+.60*df)+pow(c,vec3(.75))*.17*(1.-n.z)+e*(.36+.9*pow(1.-n.z,3.));}
vec3 lambri(vec3 c,vec3 q){float k=clamp(dot(c,vec3(.3333))/.90,0.,1.15);return (q*pow(k,1.25)+clamp(k-.93,0.,1.)*.22)*.94+.06*k*vec3(1,.97,.9);}
`;
const img=async u=>{const i=new Image;i.src=(window.ATIVOS||{})[u]||u;await i.decode();return i};
const sobra=()=>0;let rolou=0;addEventListener('scroll',()=>rolou=performance.now(),{passive:true});const parada=()=>performance.now()-rolou>280;
// prepara as próximas cenas uma por vez, com a página parada, para não engasgar na chegada
const fila=[];let abriu=0;const depois=f=>{fila.push(f);if(abriu)anda()};let ocup=0;const anda=async()=>{if(ocup)return;ocup=1;while(fila.length){try{await fila.shift()()}catch(e){}await new Promise(r=>setTimeout(r,120))}ocup=0};const comeca=()=>{if(!abriu){abriu=1;anda()}};setTimeout(comeca,matchMedia('(pointer:coarse),(max-width:760px)').matches?1200:6500);addEventListener('scroll',comeca,{once:true,passive:true});
function abre(cv){const gl=cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'default'});if(!gl)return null;gl.bindVertexArray(gl.createVertexArray());gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);
  const par=(x,f)=>{for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,f],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);return x};
  // ruído pronto numa textura: a mesma cara, uma leitura em vez de quatro contas
  const Nz=gl.createTexture(),rd=new Uint8Array(65536);{let z=7;for(let i=0;i<65536;i++){z=z*16807%2147483647;rd[i]=z>>12&255}}gl.bindTexture(gl.TEXTURE_2D,Nz);gl.texImage2D(gl.TEXTURE_2D,0,gl.R8,256,256,0,gl.RED,gl.UNSIGNED_BYTE,rd);for(const k of[gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,k,gl.LINEAR);
  return{gl,prog(fs){const p=gl.createProgram(),hs=[[gl.VERTEX_SHADER,V],[gl.FRAGMENT_SHADER,fs]].map(([t,s])=>{const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);gl.attachShader(p,h);return h});gl.linkProgram(p);let u;return{p,hs,get u(){if(u)return u;if(!gl.getProgramParameter(p,gl.LINK_STATUS))console.error(gl.getProgramInfoLog(p),...hs.map(h=>gl.getShaderInfoLog(h)));u={};for(let i=0,n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i<n;i++){const a=gl.getActiveUniform(p,i);u[a.name.replace('[0]','')]=gl.getUniformLocation(p,a.name)}return u}}},
  async espera(g){const x=gl.getExtension('KHR_parallel_shader_compile');if(x)for(let i=0;i<200&&!gl.getProgramParameter(g.p,x.COMPLETION_STATUS_KHR);i++)await new Promise(r=>setTimeout(r,25));return g},
  tex(src,mip){const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,src);if(mip)gl.generateMipmap(gl.TEXTURE_2D);return par(x,mip?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR)},
  cru(w,h,d){const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,d);return par(x,gl.LINEAR)},
  sobe(x,src){gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,src)},
  liga(g,ts){gl.useProgram(g.p);let i=0;for(const k in ts){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,ts[k]);gl.uniform1i(g.u[k],i++)}gl.activeTexture(gl.TEXTURE15);gl.bindTexture(gl.TEXTURE_2D,Nz);gl.uniform1i(g.u.Nz,15);gl.activeTexture(gl.TEXTURE0)},tri(){gl.drawArrays(gl.TRIANGLES,0,3)}}}
// ciclo com freio: se pesar, baixa a nitidez, mas só com a página parada; "dorme" congela a tela que está só passando
function roda(el,cv,quadro,{lento,dorme}={}){let vis=false,ant=0,morto=false,s=0,n=0,muda=0,lig=0;const ob=new IntersectionObserver(e=>{vis=e[0].isIntersecting;if(vis&&!lig&&!morto){lig=1;requestAnimationFrame(f)}});ob.observe(el);
  function f(t){if(morto)return;if(!vis||document.hidden){ant=0;lig=0;if(vis){lig=1;setTimeout(()=>requestAnimationFrame(f),400)}return}requestAnimationFrame(f);if(dorme?.()){ant=0;s=n=0;return}
    if(muda&&parada()){api.q=muda;muda=0;s=n=0;api.mede?.();ant=0;return}
    const dt=ant?lim((t-ant)/1000,.004,.05):1/60;if(ant){s+=t-ant;if(++n==40){const m=s/n;s=n=0;if(m>48&&api.q<=.6){morto=true;ob.disconnect();lento?.();return}if(m>21&&api.q>.55&&!muda)muda=api.q*.82}}ant=t;quadro(dt)}
  const api={q:1,mata(){morto=true;ob.disconnect()}};return api}
const ROLO=`uniform float lw,rol;uniform vec4 Hd;uniform vec3 cor;
float cap(vec2 p,vec2 a,vec2 b){vec2 q=p-a,d=b-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.));}
vec2 loc(vec2 p){vec2 q=p-Hd.xy;return vec2(dot(q,vec2(-Hd.w,Hd.z)),dot(q,Hd.zw));}
vec2 fe(vec2 q){float l=lw,a=.545*l;vec2 P0=vec2(a,0),P1=vec2(a+.22*l,.02*l),P2=vec2(a+.24*l,.46*l),P3=vec2(.04*l,.60*l),P4=vec2(0,1.0*l);float d=min(min(cap(q,P0,P1),cap(q,P1,P2)),min(cap(q,P2,P3),cap(q,P3,P4)));float y=(q.y-.88*l)/(1.6*l);float w=l*(.115+.05*smoothstep(.1,.9,y)-.03*exp(-pow((y-.22)/.12,2.)));float g=max(abs(q.x)-w,max(.88*l-q.y,q.y-2.7*l));return vec2(d-.038*l,g);}
vec3 rolo(vec3 col,vec2 p){if(length(p-Hd.xy)<lw*3.3){vec2 q=loc(p),qs=loc(p-vec2(10.,15.)*lw/98.);float rl=lw*.545,rr=lw*.265;vec2 fs=fe(qs);float sr=max(abs(qs.x)-rl,abs(qs.y)-rr);float so=max(smoothstep(lw*.16,-lw*.10,sr),max(smoothstep(lw*.09,-lw*.03,fs.x),smoothstep(lw*.14,-lw*.06,fs.y)));col*=1.-.30*so;
vec2 f=fe(q);if(f.x<1.){float x=clamp(1.+f.x/(lw*.038),0.,1.);vec2 e2=vec2(fe(q+vec2(1,0)).x-fe(q-vec2(1,0)).x,fe(q+vec2(0,1)).x-fe(q-vec2(0,1)).x)*.5;vec2 gw=vec2(-Hd.w,Hd.z)*e2.x+Hd.zw*e2.y;vec3 nr=normalize(vec3(gw*x,sqrt(max(1.-x*x,.02))));float tt=max(dot(nr,normalize(vec3(-.5,-.6,.62))),0.);col=mix(col,vec3(.80,.82,.85)*(.28+.72*tt)+pow(tt,24.)*.6,smoothstep(.8,-.6,f.x));}
if(f.y<1.){float w=max(abs(q.x)-f.y,1.);w=lw*.15;float x=clamp(q.x/w,-1.,1.);vec2 gw=vec2(-Hd.w,Hd.z)*x;vec3 nr=normalize(vec3(gw,sqrt(max(1.-x*x,.03))));float tt=max(dot(nr,normalize(vec3(-.55,-.35,.76))),0.);col=mix(col,vec3(.13,.135,.15)*(.4+tt)+pow(max(dot(nr,normalize(vec3(-.62,-.2,.76))),0.),30.)*.32,smoothstep(.8,-.6,f.y));}
float y=q.y/rr,z=sqrt(max(1.-y*y,0.));float th=asin(clamp(y,-1.,1.))*rr+rol;float pl=ns(vec2(q.x*.34,th*.34)*98./lw)*.6+ns(vec2(q.x*.75,th*.75)*98./lw)*.4-.5;float b=max(abs(q.x)-rl*(1.+pl*.03),abs(q.y)-rr*(1.+pl*.13));if(b<1.){vec2 gw=Hd.zw*y;vec3 nr=vec3(gw,z);float li=max(dot(nr,normalize(vec3(-.40,-.62,.68))),0.);vec3 k=cor*(.34+.80*li+pl*.62)+pow(li,16.)*.34*clamp(pl+.6,0.,1.);col=mix(col,k,smoothstep(.7,-.7,b));}
float t2=max(abs(q.x-rl-lw*.03)-lw*.03,abs(q.y)-rr*.72);col=mix(col,vec3(.87,.88,.89)*(.72+.3*z),smoothstep(.7,-.7,t2));}
return col;}
`,CASA=`uniform sampler2D C,K,P,L;uniform vec3 H;uniform float E,fl;uniform vec2 m;
vec3 lisa(vec2 p){return vec3(.973,.961,.922)*(1.012-.035*p.x/W.x)*(1.008-.02*p.y/W.y)*(.988+.022*ns(p*.006+9.));}
float folha(vec2 p){float ts=max(W.x*.55,W.y*.7);vec2 u=vec2(1.-(W.x-p.x)/ts,p.y/ts-.12);u+=vec2(sin(tm*.7+u.y*4.),cos(tm*.61+u.x*5.))*.0065;return fl*step(0.,u.x)*step(0.,u.y)*step(u.y,1.)*texture(L,u).r;}
float fr(float x,float c,float s){float r=0.;for(int k=-1;k<2;k++){float i=floor(x/c)+float(k),a=h1(vec2(i,s)),b=h1(vec2(i,s+3.)),e=h1(vec2(i,s+7.)),w=c*(.15+.15*b),L=c*(.15+pow(e,2.2)*4.6),t=abs(x-(i+.5+(a-.5)*.7)*c)/w;float h=0.;if(t<1.)h=L+w*sqrt(1.-t*t);else if(t<2.6){float q=1.-(t-1.)/1.6;h=w*1.05*(1.-sqrt(max(0.,1.-q*q)));}r=max(r,h);}return r+sin(x*.011+s)*c*.42+sin(x*.029+s*2.)*c*.16;}
float chao(vec2 p){float yg=H.y+1235.*H.z;return 1.-.085*smoothstep(yg-20.*E,yg+90.*E,p.y);}
float somb(vec2 p){vec2 hp=(p-H.xy)/H.z;if(hp.y>1240.||hp.x<0.||hp.x>2720.)return 1.;return 1.-.16*textureLod(K,(hp-vec2(-26,34))/vec2(2720,1536),4.).g;}
vec3 piso(vec3 col,vec2 p){return col*chao(p)*somb(p);}
vec2 huv(vec2 hp){vec2 u=hp/vec2(2720,1536);float se=smoothstep(1188.,1215.,hp.y)*(step(hp.x,1100.)+step(1615.,hp.x));u.x+=se*(ns(hp*.022+vec2(tm*.9,0))-.5)*9./2720.;return u;}
vec3 vidro(vec2 hp){return smoothstep(.45,.8,ns(hp*vec2(.0042,.007)+vec2(tm*.09,-tm*.02)))*vec3(.26,.31,.36);}
bool dentro(vec2 u){return u.x>0.&&u.x<1.&&u.y>0.&&u.y<1.;}
`;
window.M={sobra,parada,depois,ROLO,CASA,lim,mix,sua,PAL,rgb,BASE,img,abre,roda,calmo:matchMedia('(prefers-reduced-motion:reduce)').matches,teste:location.hash=='#teste'};
}
