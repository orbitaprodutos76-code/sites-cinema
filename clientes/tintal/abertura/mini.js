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
window.fraqueja=()=>{if(window.FRACO)return;window.FRACO=1;dispatchEvent(new Event('fraco'))};
const fila=[];let abriu=0;const depois=f=>{fila.push(f);if(abriu)anda()};let ocup=0;const anda=async()=>{if(ocup)return;ocup=1;while(fila.length){try{await fila.shift()()}catch(e){}await new Promise(r=>setTimeout(r,120))}ocup=0};const comeca=()=>{if(!abriu){abriu=1;anda()}};setTimeout(comeca,matchMedia('(pointer:coarse),(max-width:760px)').matches?1200:6500);addEventListener('scroll',comeca,{once:true,passive:true});
function abre(cv){const gl=cv.getContext('webgl2',{alpha:true,antialias:false,powerPreference:'default'});if(!gl)return null;gl.bindVertexArray(gl.createVertexArray());gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);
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
function roda(el,cv,quadro,{lento,dorme,piso=.55}={}){let vis=false,ant=0,morto=false,s=0,n=0,muda=0,lig=0;const ob=new IntersectionObserver(e=>{vis=e.at(-1).isIntersecting;if(vis&&!lig&&!morto){lig=1;requestAnimationFrame(f)}});ob.observe(el);
  function f(t){if(morto)return;if(!vis||document.hidden){ant=0;lig=0;if(vis){lig=1;setTimeout(()=>requestAnimationFrame(f),400)}return}requestAnimationFrame(f);if(dorme?.()){ant=0;s=n=0;return}
    if(muda&&parada()){api.q=muda;muda=0;s=n=0;api.mede?.();ant=0;return}
    const dt=ant?lim((t-ant)/1000,.004,.05):1/60;if(ant){s+=t-ant;if(++n==40){const m=s/n;s=n=0;if(m>(window.LEVE?42:75)&&api.q<=.56){morto=true;ob.disconnect();lento?.();return}if((m>21&&api.q>piso||m>37&&api.q>.55)&&!muda)muda=api.q*.82}}ant=t;quadro(dt)}
  const api={q:1,mata(){morto=true;ob.disconnect()}};return api}
const ROLO=`uniform float lw,rol;uniform vec4 Hd;uniform vec3 cor;
float cap(vec2 p,vec2 a,vec2 b){vec2 q=p-a,d=b-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.));}
// rolo em medidas próprias (1 = largura da faixa): x = lado, y = rumo do cabo
vec2 loc(vec2 p){vec2 q=(p-Hd.xy)/lw;return vec2(dot(q,vec2(-Hd.w,Hd.z)),dot(q,Hd.zw));}
const vec2 PT[12]=vec2[12](vec2(.50,0),vec2(.60,.0),vec2(.648,.012),vec2(.682,.045),vec2(.695,.095),vec2(.695,.27),vec2(.683,.325),vec2(.640,.362),vec2(.115,.505),vec2(.045,.540),vec2(.008,.600),vec2(0,.80));
float arame(vec2 q){if(q.y>.84)return 1.;float d=9.;for(int i=0;i<11;i++)d=min(d,cap(q,PT[i],PT[i+1]));return d-.027;}
float larg(float t){float w=.074+.046*smoothstep(0.,.34,t)-.036*smoothstep(.36,.70,t)+.040*smoothstep(.68,.92,t);float a=max(t-.915,0.)/.085,b=max(.03-t,0.)/.03;return w*sqrt(max(1.-a*a,0.))*sqrt(max(1.-b*b*.6,0.));}
float cabo(vec2 q){float t=(q.y-.80)/1.50;if(t<-.02||t>1.02)return 1.;return max(abs(q.x)-larg(clamp(t,0.,1.)),(abs(t-.5)-.5)*1.5);}
float pelo(vec2 q,float g){vec2 d=abs(q)-vec2(.545,.195)+.062;return length(max(d,0.))+min(max(d.x,d.y),0.)-.062-g;}
vec3 rolo(vec3 col,vec2 p){if(length(p-Hd.xy)<lw*2.5){vec2 q=loc(p),qs=loc(p-vec2(9.,14.)*lw/98.);float a=.75/lw;
float so=max(smoothstep(.17,-.11,pelo(qs,0.)),max(smoothstep(.075,-.03,arame(qs))*.8,smoothstep(.12,-.07,cabo(qs))));col*=1.-.32*so;
vec2 lx=vec2(-Hd.w,Hd.z),ly=Hd.zw;vec3 L=normalize(vec3(-.45,-.58,.68));
// arame de aço com as dobras redondas
float f=arame(q);if(f<a){vec2 g=vec2(arame(q+vec2(.006,0))-f,arame(q+vec2(0,.006))-f)/.006;float x=clamp(1.+f/.027,0.,1.);g*=x;vec3 n=normalize(vec3(lx*g.x+ly*g.y,sqrt(max(1.-x*x,.03))));float t=max(dot(n,L),0.);vec3 k=vec3(.70,.73,.77)*(.22+.72*t)+pow(t,30.)*.85+.10*smoothstep(.2,-.7,n.y);col=mix(col,k,smoothstep(a,-a,f));}
// cabo de madeira torneada, com anel de metal e furo para pendurar
f=cabo(q);if(f<a){float t=clamp((q.y-.80)/1.50,0.,1.),w=max(larg(t),.01),x=clamp(q.x/w,-1.,1.),dw=(larg(min(t+.01,1.))-larg(max(t-.01,0.)))/.03;vec3 n=normalize(vec3(lx*x-ly*clamp(dw,-1.2,1.2)*.55,sqrt(max(1.-x*x,.04))));float d=max(dot(n,L),0.);
float ve=ns(vec2(q.x*30.+ns(q*vec2(5.,2.))*3.,q.y*2.6))*.65+ns(vec2(q.x*85.,q.y*7.))*.35;vec3 k=mix(vec3(.80,.545,.31),vec3(.56,.335,.165),ve)*(.34+.86*d)+pow(max(dot(n,normalize(vec3(-.40,-.44,.80))),0.),42.)*.42;
float an=smoothstep(.066,.058,t);k=mix(k,vec3(.74,.76,.79)*(.25+.8*d)+pow(d,22.)*.6,an);k*=1.-.45*exp(-pow((t-.066)/.006,2.))-.22*exp(-pow((t-.11)/.005,2.));float fu=length((q-vec2(0,2.165))*vec2(1.,1.))-.026;k=mix(k,vec3(.13,.085,.05),smoothstep(a,-a,fu));k+=.16*smoothstep(.014,0.,abs(fu-.006))*step(0.,q.y-2.165);col=mix(col,k,smoothstep(a,-a,f));}
// tampa clara nas duas pontas
vec2 e=vec2(abs(q.x)-.555,q.y);f=length(e/vec2(.034,.128))-1.;if(f<.2){float t=.62+.38*clamp(.5-q.y*3.*(ly.y>0.?1.:-1.),0.,1.);col=mix(col,vec3(.90,.905,.91)*t,smoothstep(.08,-.08,f));}
// lã encharcada: gira de verdade, pontas macias
float y=clamp(q.y/.195,-1.,1.),z=sqrt(max(1.-y*y,0.)),th=asin(y)*.195+rol/lw,pl=ns(vec2(q.x*31.,th*31.))*.55+ns(vec2(q.x*70.,th*70.))*.45-.5;f=pelo(q,pl*.032);float mo=ns(vec2(q.x*6.,th*9.))+.5*ns(vec2(q.x*14.+3.,th*19.))-.75;
if(f<a){float ex=smoothstep(.455,.55,abs(q.x));vec3 n=normalize(vec3(lx*sign(q.x)*ex*.95+ly*y,z+.05));float d=max(dot(n,L),0.),br=pow(max(dot(n,normalize(vec3(-.34,-.44,.83))),0.),14.);vec3 k=cor*(.26+.88*d+pl*(.50+.25*z)+mo*.42)+br*(.20+.55*clamp(pl+.25,0.,1.))*mix(vec3(1),cor,.25);k+=cor*.14*smoothstep(.35,1.,y*(ly.y>0.?1.:-1.));k*=1.-.30*ex*(1.-d);col=mix(col,k,smoothstep(a,-a,f));}
}return col;}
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
// perguntas no celular: cada cartão abaixo do outro pela altura real, sem tapar texto
const pilha=(es,H)=>{const h=es.map(e=>e.offsetHeight||180),t=es[0].closest('.ato').querySelector('.t2'),topo=Math.max(H*.135+8,t.offsetTop+t.offsetHeight+16),cabe=H-92-topo,soma=h.reduce((a,b)=>a+b),v=Math.min(10,(cabe-soma)/2),s0=topo+Math.max(0,(cabe-soma-2*v)*.35);let y=s0;return h.map(q=>{const c=y+q/2;y+=q+v;return c-H*.485})};
// rolo largo da sala: braço parado, lã que gira. poe(x, y do centro, escala, quanto rodou)
const rolao=(p,a)=>{const e=document.createElement('div');e.className='rolao';e.setAttribute('aria-hidden','true');e.innerHTML='<img alt="" src="leve/rolo-braco.webp"><img class="la" alt=""><div><i></i></div>';p.insertBefore(e,a||null);const la=e.querySelector('.la'),fi=e.querySelector('i');let c=-1;return{e,poe(x,y,k,r,cor){if(cor!=c)la.src=`leve/rolo-la${c=cor}.webp`;e.style.transform=`translate3d(${(x-225).toFixed(1)}px,${(y-60).toFixed(1)}px,0) scale(${k.toFixed(3)})`;fi.style.transform=`translate3d(0,${((r/k%120+120)%120).toFixed(1)}px,0)`}}};
// a qualidade acende quando o rolo passa por ela
const acende=(L,y)=>L.forEach(e=>{const on=y>e.offsetTop+e.parentNode.offsetTop+e.offsetHeight*.72;if(e.on!==on)e.classList.toggle('on',e.on=on)});
window.M={rolao,acende,pilha,sobra,parada,depois,ROLO,CASA,lim,mix,sua,PAL,rgb,BASE,img,abre,roda,calmo:window.CALMO,teste:location.hash=='#teste'};
}
