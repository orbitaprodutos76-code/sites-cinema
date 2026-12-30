/* Palco único: cor, partes, dentro, antes e perguntas acontecem na mesma tela, em plano-sequência.
   A casa não sai do lugar; quem muda é a tinta, a luz e a câmera. Só uma tela desenha por vez. */
{
const{lim,mix,sua,PAL,rgb,BASE,CASA,ROLO,img,abre,roda,calmo,teste}=M,D=document,$=(s,e=D)=>e.querySelector(s),$$=(s,e=D)=>[...e.querySelectorAll(s)];
const sec=D.getElementById('palco'),pal=$('.palco',sec),ato={};for(const i of['cor','partes','dentro','antes','reviews'])ato[i]=D.getElementById(i);
const TINTAS=[...PAL,'#cbbfa8','#f4efe2'],atual=()=>window.corIdx||0,apoio=()=>atual()==3?0:3,pedido=window.pedido=window.pedido||{partes:new Set};
// marcos da rolagem, em alturas de tela
const K=window.innerWidth/innerHeight<.8?.86:.94,FIM=10.5;sec.style.setProperty('--alt',(FIM*K+1)*100+'vh');sec.style.setProperty('--alts',(FIM*K+1)*100+'svh');
// no celular cada passada de dedo para numa cena e a animação roda sozinha, no tempo dela
const passoOn=()=>D.documentElement.classList.contains('passo'),SX=[-1,-.55,0,.6,1.2,1.8,2.4,3.4],SY=[-1,-.45,1.3,3.58,6.07,8.17,9.5,FIM],ponte=s=>{if(s<=-1)return-1;for(let i=1;i<8;i++)if(s<=SX[i])return mix(SY[i-1],SY[i],(s-SX[i-1])/(SX[i]-SX[i-1]));return FIM};
const RIT=[[1.28,.72],[1.72,2.4],[2.42,.85],[3.56,.60],[3.72,2],[4.72,.85],[6.08,.50],[7.4,.85],[8.16,.48],[8.5,1.4],[9.44,.85],[99,3.2]],ritmo=t=>RIT.find(q=>t<q[0])[1];
const et=(t,a,b)=>sua((t-a)/(b-a)),re=(t,a,b)=>lim((t-a)/(b-a),0,1);

// ---- folha de tinta: cai de cima com gotas, cobre tudo e escorre para fora
const FOLHA=`uniform vec3 A,B;uniform vec3 g[12];uniform int n;uniform float yb,yt,onda,dd;uniform vec4 J;
float bo(float x){return yb+sin(x*.011+2.)*9.*E+sin(x*.027+.7)*4.*E;}
float sm(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float co(vec2 p){float y0=bo(p.x),d=(p.y-y0)*.96;if(p.y<y0-70.*E)return d;for(int i=0;i<n;i++){float dx=abs(p.x-g[i].x);if(dx>60.*E)continue;float L=g[i].y,w=g[i].z,t=clamp((p.y-y0)/max(L,1.),0.,1.);float r=w*(.80+.20*smoothstep(.70,1.,t));float b=clamp(p.y,y0-2.*E,y0+L);d=sm(d,length(vec2(p.x-g[i].x,p.y-b))-r,26.*E);}return d;}
// borda de cima: ondas largas e uns pingos que ficam para trás, escorrendo
float ra(vec2 p){float y0=yt+sin(p.x*.0062/E+1.+yt*.0012)*26.*E+sin(p.x*.0145/E+4.-yt*.0017)*13.*E,d=(y0-p.y)*.97;if(p.y>y0+70.*E)return d;for(int i=0;i<n;i++){if(i%2>0)continue;float X=g[i].x+19.*E,dx=abs(p.x-X);if(dx>60.*E)continue;float h=fract(g[i].x*.137),Y=y0-(26.+h*130.)*E,r=g[i].z*(.34+.30*h);d=sm(d,length(vec2(p.x-X,p.y-clamp(p.y,Y-r*(1.+3.*h),Y)))-r*(1.-.45*clamp((Y-p.y)/(r*4.),0.,1.)),30.*E);}return d;}
float fd(vec2 p){float a=co(p);if(yt<-900.)return a;return -sm(-a,-ra(p),34.*E);}
float dS=99.;
// a tinta tapou este ponto? então nem calcula o que está atrás
bool tapa(vec2 p){if(p.y>yb+dd+60.*E||p.y<yt-330.*E)return false;dS=fd(p);return dS<-1.5;}
vec3 cobre(vec3 col,vec2 p){float d=dS;if(d>60.*E)return col;
if(d>-2.){float s=min(fd(p-vec2(12,18)*E),fd(p-vec2(3,5)*E)+3.*E);col*=1.-.26*smoothstep(9.*E,-9.*E,s);}
if(d<1.5){vec3 tc=mix(A,B,smoothstep(3.,-3.,p.y-onda-(onda<W.y*1.5?fr(p.x,34.*E,5.):0.)));float R=42.*E,e=1.5,x=clamp(-d/R,0.,1.);vec3 nn=vec3(0,0,1);if(d>-R){vec2 q=vec2(fd(p+vec2(e,0))-d,fd(p+vec2(0,e))-d)/e;vec2 qn=q*(1.-x)/sqrt(max(1.-(1.-x)*(1.-x),.05))*1.35;qn.y*=qn.y>0.?.62:1.;nn=normalize(vec3(qn,1.));}
nn=normalize(nn+vec3((nf(p*.0062/E+tm*.05)-.5)*.34,(nf(p*.0062/E-tm*.045+5.)-.5)*.34,0.));if(J.z<2.5){vec2 v=p-J.xy;float rr=length(v),on=sin(rr*.10/E-J.z*13.)*exp(-J.z*2.4)*exp(-pow((rr-J.z*230.*E)/(70.*E),2.))*J.w;nn=normalize(nn+vec3(v/(rr+1.)*on*.7,0.));}
vec3 k=tinta(tc*1.12,nn,m);float br=nf(vec2(p.x*.0016+p.y*.0011,p.y*.0042)/E+tm*.025);k+=smoothstep(.56,.80,br)*vec3(.085,.09,.10)*(.4+x);k*=1.-.10*smoothstep(0.,W.y*.4,W.y*.4-p.y);col=mix(col,k,smoothstep(1.,-1.,d));}return col;}
`,PONTO=`vec2 p=vec2(gl_FragCoord.x,0.)/dpr;p.y=W.y-gl_FragCoord.y/dpr;`,GRAO=`+(h1(gl_FragCoord.xy)-.5)/255.`;

// cor: a cortina desce atrás da casa e a casa muda junto
const F_COR=CASA+FOLHA+`uniform vec3 D;uniform float casa,topo;
void main(){${PONTO}bool tp=tapa(p);vec3 col=vec3(0);float fo=folha(p);if(!tp){col=lisa(p)*chao(p)*mix(1.,.980+.020*smoothstep(0.,W.y*.35,p.y),topo);col*=1.-fo*vec3(.085,.08,.06);}col=cobre(col,p)*somb(p);
vec2 hp=(p-H.xy)/H.z,hu=huv(hp);if(dentro(hu)){vec3 k=texture(K,hu).rgb;if(k.g>.01){vec3 c=texture(C,hu).rgb;float f=casa*1540.-90.+fr(hp.x,62.,1.)-hp.y,f2=(onda-H.y)/H.z-hp.y;f2=f2<2000.?f2+fr(hp.x,62.,8.):f2;vec3 tb=mix(A,B,smoothstep(-2.,2.,f2));vec3 q=mix(D,tb,smoothstep(-2.,2.,f));float tr=step(.02,length(A-B)),ed=exp(-pow((f-7.)/6.,2.))+exp(-pow((f2-7.)/6.,2.))*tr,sb=exp(-pow((f+8.)/9.,2.))+exp(-pow((f2+8.)/9.,2.))*tr;c=mix(c,lambri(c,q)*(1.-.2*sb)+ed*.12,k.r);
c+=k.b*vidro(hp);c*=1.-fo*vec3(.12,.11,.08);col=mix(col,c,k.g);}}
o=vec4(col${GRAO},1);}`;

// partes: porta, varanda e molduras; no fim a porta abre e a câmera entra
const F_PAR=CASA+`uniform vec4 A[4],B[4];uniform float f[4];uniform int sel;uniform float ab,br;uniform vec3 sala;
void main(){${PONTO}vec3 col=piso(lisa(p),p);float fo=folha(p)*(1.-br);col*=1.-fo*vec3(.085,.08,.06);
vec2 hp=(p-H.xy)/H.z,hu=huv(hp);if(dentro(hu)){vec3 k=texture(K,hu).rgb;if(k.g>.01){vec2 h2=hp,u2=hu;float ex=0.;vec3 c;
bool vao=hp.x>1272.&&hp.x<1448.&&hp.y>884.&&hp.y<1216.;float so=1.;if(vao&&ab>.001){float w=176.*(1.-ab*.9);float x=(1448.-hp.x);if(x>w)ex=1.;else{float t=x/w;float per=1.+ab*.22*t;float y=(hp.y-1050.)/per+1050.;h2=vec2(1448.-t*176.,y);u2=h2/vec2(2720,1536);so=1.-.5*ab*t;}}
c=texture(C,u2).rgb;vec3 pr=texture(P,u2).rgb;float Y=dot(c,vec3(.3333));
float ms[4];ms[0]=k.r;ms[1]=pr.g;ms[2]=pr.r;ms[3]=pr.b;if(vao){ms[0]=0.;ms[1]*=step(.01,1.-step(1274.,hp.x)*step(hp.x,1446.));}
for(int i=0;i<4;i++){float mm=ms[i];if(mm<.01||(A[i].a<.01&&f[i]<-900.))continue;float d=f[i]>3000.?1e3:f[i]+fr(hp.x,i==0?58.:30.,float(i)+2.)*(i==1||i==3?.35:1.)-hp.y;float t=smoothstep(-2.,2.,d);vec4 q=mix(A[i],B[i],t);vec3 r=i==2?clamp(q.rgb*(.55+.62*clamp(Y/.42,0.,1.3)),0.,1.):lambri(c,q.rgb);float e=exp(-pow((d-7.)/6.,2.)),sb=exp(-pow((d+8.)/9.,2.));c=mix(c,r*(1.-.2*sb)+e*.12,mm*q.a);if(i==sel)c+=mm*(.035+.035*sin(tm*4.));}
c*=so;c+=k.b*vidro(hp);if(ex>.5){float y=(hp.y-884.)/332.,x=(hp.x-1272.)/176.;c=sala*(1.02-.10*y)*(.97+.05*x);}
c*=1.-fo*vec3(.12,.11,.08);col=mix(col,c,k.g);}}
o=vec4(mix(col,sala*(.97+.03*ns(p*.006)),br)${GRAO},1);}`;

// dentro: a sala aparece sem corte, o rolo pinta, a tinta cobre a parede e o piso
const F_DEN=CASA+ROLO+FOLHA+`uniform sampler2D Q;uniform vec4 G;uniform vec3 pa,sala;uniform float br,zo;uniform vec3 po8[8];
void main(){${PONTO}if(tapa(p)){o=vec4(cobre(vec3(0),p)+(h1(gl_FragCoord.xy)-.5)/255.,1);return;}vec2 po=p;p=(p-W*.5)/zo+W*.5;float yr=G.x,yp=G.y;vec3 par=vec3(.925,.910,.872)*(.985+.03*nf(p*.004))+(ns(p*.7)-.5)*.008;
vec3 q=texture(Q,p/W).rgb,col=par;if(q.r>.02){float fio=ns(vec2(p.x*.23,p.y*.022))*.6+ns(vec2(p.x*.55,p.y*.06))*.4,suj=ns(p*.17)*.6+ns(p*.38)*.4;float perto=exp(-length((p-Hd.xy)*vec2(1.,.62))/(lw*1.7));float cb=smoothstep(.34,.50,q.r+(suj-.5)*.30)*mix(1.,smoothstep(0.,.05,suj*.55+fio*.45-.24),smoothstep(.10,.55,perto));vec3 t=pa*(.97+.075*(fio-.5)+.05*(nf(p*.0035)-.5))+pow(ns(vec2(p.x*.23,p.y*.022)+3.),3.)*.22*perto;col=mix(par,t,cb);}
float sk=.34;vec2 j=(p-vec2(G.z+sin(tm*.07)*22.*E,G.w))/(vec2(330,250)*E);j.x-=sk*j.y*.76;j.y-=j.x*.16;vec2 id=floor(j),fj=fract(j);float d=min(min(fj.x,1.-fj.x)*330.,min(fj.y,1.-fj.y)*250.);float luz=smoothstep(4.,17.,d)*step(0.,id.x)*step(id.x,1.)*step(0.,id.y)*step(id.y,2.);if(luz>0.){vec2 lu=(p-vec2(G.z-60.*E,G.w-120.*E))/(900.*E)+vec2(sin(tm*.7+p.y*.006),cos(tm*.6+p.x*.006))*.008;float fo=step(0.,lu.x)*step(lu.x,1.)*step(0.,lu.y)*step(lu.y,1.)*texture(L,lu).r;luz*=1.-.62*fo;}
col*=(.885+.05*(1.-p.x/W.x))*mix(1.,.93,smoothstep(W.y*.45,0.,p.y));col=col*(1.+luz*vec3(.34,.30,.20))+luz*vec3(.030,.024,.012);
float r=p.y-yr;if(r>0.){float a=r/E;vec3 rd=vec3(.955,.95,.93)*(.88+.10*exp(-pow((a-7.)/3.5,2.))-.10*exp(-pow((a-1.)/1.5,2.))-.16*exp(-pow((a-19.)/1.6,2.))-.10*clamp((a-30.)/30.,0.,1.));col=rd*(.95+.08*luz);}
float y=p.y-yp;if(y>0.){float v=y/(W.y-yp+1.),z=1./(.30+v),tb=floor(z*5.2),jn=exp(-pow((z*5.2-tb)/.05,2.));float ln=floor((p.x-W.x*.5)*z/(150.*E)+tb*1.7);vec3 w=vec3(.66,.47,.30)*(.88+.10*h1(vec2(tb,ln))+.16*(ns(vec2((p.x-W.x*.5)*z*.012,tb*9.+y*.05))-.5));w*=(1.-.35*jn)*(.74+.28*v);
vec3 rf=texture(Q,vec2(p.x/W.x,(yr-y*1.4)/W.y)).r>.4?pa:par;w=mix(w,rf*.8,.16*(1.-v));vec2 jl=(vec2(p.x-y*.5,y)-vec2(G.z+60.*E,8.*E))/(vec2(420,70)*E);w*=1.+.5*smoothstep(0.,.08,min(jl.x,1.-jl.x))*smoothstep(0.,.2,min(jl.y,1.-jl.y));col=w*(1.-.35*exp(-y/(8.*E)));}
if(p.y<yr)for(int i=0;i<8;i++){vec2 e=p-po8[i].xy;float dd=dot(e,e);if(dd<30.)col+=vec3(1,.95,.8)*.30*exp(-dd/po8[i].z);}
if(lw>1.)col=rolo(col,p);col=mix(col,sala*(.97+.03*ns(po*.006)),br);col=cobre(col,po);o=vec4(col${GRAO},1);}`;

// antes e depois, perguntas e a última cortina
const F_ANT=CASA+FOLHA+`uniform float dv,chapa;uniform vec3 cor;
void main(){${PONTO}vec3 col;if(chapa>.999){o=vec4(cor,1);return;}if(tapa(p)){o=vec4(mix(cobre(vec3(0),p)+(h1(gl_FragCoord.xy)-.5)/255.,cor,chapa),1);return;}float bd=dv+(ns(vec2(p.y*.045,3.))-.5)*9.*E+(ns(vec2(p.y*.17,8.))-.5)*4.*E,nv=smoothstep(1.,-1.,p.x-bd);
col=piso(lisa(p),p);float fo=folha(p)*nv;col*=1.-fo*vec3(.085,.08,.06);if(nv<1.){vec3 cz=vec3(dot(col,vec3(.333)))*vec3(.80,.81,.80)*(.97+.05*nf(p*.0030));col=mix(cz,col,nv);}
vec2 hp=(p-H.xy)/H.z,hu=huv(hp);if(dentro(hu)){vec3 k=texture(K,hu).rgb;if(k.g>.01){vec3 c=texture(C,hu).rgb,a=c,n=mix(c,lambri(c,cor),k.r);n+=k.b*vidro(hp);n*=1.-fo*vec3(.12,.11,.08);
if(nv<1.){vec3 pr=texture(P,hu).rgb;float g=nf(hp*.006),l=nf(vec2(hp.x*.011,hp.y*.055)),fi=nf(vec2(hp.x*.05,hp.y*.22)),ta=fract((hp.y-6.)/32.);float ds=smoothstep(.0,.030,l*.52+fi*.48-.590+.06*smoothstep(420.,1200.,hp.y)+.085*smoothstep(.62,1.,ta));float es=smoothstep(.52,.74,nf(vec2(hp.x*.045,hp.y*.0045)))*.5;vec3 v=lambri(c,vec3(.800,.765,.675))*(1.-.13*smoothstep(.45,.7,g)-.13*es);vec3 md=vec3(.60,.545,.465)*clamp(dot(c,vec3(.36)),0.,1.08)*(.82+.32*fi);v=mix(v,md,ds*.62);v*=1.-.16*ds*smoothstep(.035,.0,l*.52+fi*.48-.590);a=mix(a,v,k.r);
float wt=max(pr.g,pr.b);a=mix(a,a*vec3(.90,.865,.775)*(1.-.10*smoothstep(.45,.75,g)-.10*es),wt);a=mix(a,a*vec3(.8,.72,.62),pr.r);float ve=smoothstep(.04,.14,c.g-max(c.r,c.b)+.03)*step(1150.,hp.y);a=mix(a,vec3(dot(c,vec3(.36,.5,.14)))*vec3(1.25,1.02,.62),ve);a=mix(vec3(dot(a,vec3(.333))),a,.72)*.93;}
c=mix(a,n,nv);float e=exp(-pow((p.x-bd+5.*E)/(4.*E),2.));c+=e*.16*k.r;c*=1.-.25*exp(-pow((p.x-bd-6.*E)/(6.*E),2.))*k.r;col=mix(col,c,k.g);}}
col=cobre(col,p);o=vec4(mix(col${GRAO},cor,chapa),1);}`;

// ---- reserva sem placa de vídeo: cada ato vira uma tela parada
let morto=0,filme=0,pede=()=>{},api=null;const cv=$('canvas',pal);
const cts=$$('[data-cor]',ato.cor),bt=$$('[data-parte]',ato.partes),rg=$('input',ato.antes),pg=$('.pega',ato.antes),avs=$$('.aval',ato.reviews).map((e,i)=>({e,i,x:0,y:-1200,g:(i-1)*30,vx:0,vy:0,vg:0}));
let cur=1;const avisa=i=>dispatchEvent(new CustomEvent('cor',{detail:i})),marca=i=>{const s=ato.cor.style;s.setProperty('--k',PAL[i]);s.setProperty('--kon',i==3?'#10131c':'#fff');cts.forEach((b,k)=>b.setAttribute('aria-pressed',k==i))};marca(cur);
const desiste=()=>{if(morto)return;morto=1;if(window.LEVE&&window.Camadas?.serve()){filme=1;api?.mata();window.fraqueja();return Camadas.palco()}D.documentElement.classList.remove('passo');window.PARADO=1;api?.mata();const v=innerWidth/innerHeight<.8?'m':'d';sec.classList.add('sem');cv.remove();for(const[i,u]of[['cor','c'+v+cur],['partes','epartes'+v],['dentro','edentro'+v],['antes','eantes'+v]]){const f=D.createElement('img');f.alt='';f.loading='lazy';f.className='pinta';f.src=`leve/${u}.webp`;ato[i].prepend(f)}for(const i in ato){ato[i].classList.remove('saiu');ato[i].classList.add('on')}avs.forEach(c=>c.e.style.transform='');
  pede=i=>{cur=i;marca(i);$('img',ato.cor).src=`leve/c${v}${i}.webp`;avisa(i)};bt.forEach((b,i)=>b.onclick=()=>{b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!='true');pedido.partes.add(i);window.pedidoMuda?.()})};
cts.forEach((b,i)=>{b.onclick=()=>pede(i);b.addEventListener('pointermove',e=>{if(e.pointerType!='mouse')return;const r=b.getBoundingClientRect();b.style.setProperty('--rx',((e.clientY-r.top)/r.height-.5)*-16+'deg');b.style.setProperty('--ry',((e.clientX-r.left)/r.width-.5)*20+'deg')});b.addEventListener('pointerleave',()=>{b.style.setProperty('--rx','0deg');b.style.setProperty('--ry','0deg')})});

addEventListener('fraco',()=>desiste());let foi=0;async function inicia(){if(foi||morto)return;foi=1;if(window.SEMVIDEO||calmo||window.FRACO&&window.LEVE)return desiste();const Z=abre(cv);if(!Z)return desiste();const gl=Z.gl,b=window.LEVE?'leve/':'';cv.addEventListener('webglcontextlost',e=>{e.preventDefault();desiste()});
  let ims;try{ims=await Promise.all([b+'casa.webp',b+'masc.webp',b+'partes.webp','folhas.webp'].map(img))}catch(e){return desiste()}
  const pr=[F_COR,F_PAR,F_DEN,F_ANT].map(f=>Z.prog(BASE+f));for(const p of pr)await Z.espera(p);if(morto)return;
  const TX={C:Z.tex(ims[0],1),K:Z.tex(ims[1],1),P:Z.tex(ims[2],1),L:Z.tex(ims[3],1)};await new Promise(r=>setTimeout(r));
  let W=0,H=0,HS=0,vq=0,vert=0,E=1,s0=1,cx=0,by=0,nit=1,T=0,tv=-1,tq=-1,cru=-1,ut=-1,bal=0,g=[],J=[0,0,9,0];const m=[.1,-.1];
  // rolo da sala
  const mk=D.createElement('canvas'),x=mk.getContext('2d');let tQ=null,sujo=1,s=0,ca=null,sala={},ra={x:0,y:0,g:0,vg:0,rol:0};
  function mede(){W=pal.clientWidth;H=pal.clientHeight;HS=ato.cor.clientHeight||H;vert=W/H<.8;E=vert?.72:lim(W/1200,.7,1.4);const d=Math.min(devicePixelRatio||1,2,Math.sqrt(3.4e6/(W*H)))*nit*(api?.q||1),w=Math.round(W*d),h=Math.round(H*d);if(cv.width!=w||cv.height!=h){cv.width=w;cv.height=h}
    if(vert){s0=Math.min(W/2010,HS*.00026);cx=W/2;by=HS*.725}else{s0=Math.min(H*.715/1258,W*.60/1756);cx=W*.655;by=H*.952}
    let z=3;const r=()=>(z=z*16807%2147483647)/2147483647;for(let i=0;i<9;i++)r();const n=vert?7:12;g=Array.from({length:n},(_,i)=>({x:(i+.5+(r()-.5)*.55)/n*W,L:(.24+r()**1.4*.76)*(vert?H*.15:H*.29),w:(12+r()*9)*E,f:r()*6}));const f=$('.frase',ato.cor);if(!vert)g.forEach(q=>{if(q.x<f.offsetLeft+f.offsetWidth)q.L=Math.min(q.L,H*.23)});
    if(sala.W!=W||sala.H!=H){mk.width=Math.round(W/2.5);mk.height=Math.round(H/2.5);x.fillStyle='#000';x.fillRect(0,0,mk.width,mk.height);sujo=1;const yr=HS*(vert?.80:.835),lw=vert?Math.min(W*.19,76):Math.min(W*.076,H*.14);sala={W,H,yr,yp:yr+62*E,lw,x0:vert?W*.05+lw/2:W*.44,x1:vert?W*.95-lw/2:W*.93,y0:HS*(vert?.40:.13),y1:yr-lw*.30};sala.n=Math.max(2,Math.round((sala.x1-sala.x0)/(lw*.88))+1);if(s>0){const f=s;s=0;ca=null;rola(f)}else{ra.x=sala.x0;ra.y=sala.y0}}}
  const em=v=>{const{x0,x1,y0,y1,n}=sala,L=y1-y0,st=(x1-x0)/(n-1),i=Math.min(n-1,Math.floor(v)),f=Math.min(1,(v-i)*1.12),dn=i%2==0;let X=x0+i*st,Y=dn?y0+L*f:y1-L*f;if(v-i>.893&&i<n-1)X+=st*(v-i-.893)/.107;return[X,Y]};
  const passaRolo=(a,b)=>{const k=1/2.5,l=sala.lw*1.02*k,h=sala.lw*.34*k,n=Math.max(1,Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1])*k/3));x.globalCompositeOperation='lighten';for(let i=0;i<=n;i++){const X=mix(a[0],b[0],i/n)*k,Y=mix(a[1],b[1],i/n)*k,q=x.createLinearGradient(X-l/2,0,X+l/2,0);q.addColorStop(0,'#500');q.addColorStop(.09,'#f00');q.addColorStop(.91,'#f00');q.addColorStop(1,'#500');x.fillStyle=q;x.fillRect(X-l/2,Y-h/2,l,h)}sujo=1};
  function rola(v){while(s<v){const n=Math.min(v,s+.04),b=em(n);if(ca)passaRolo(ca,b);ca=b;s=n}if(ca){ra.x=ca[0];ra.y=ca[1]}}
  // cor
  let CA=rgb(PAL[cur]),CB=CA,CD=rgb(PAL[atual()]),tr=1,vb=0,ini=0,tom=rgb(PAL[atual()]);
  pede=i=>{if(tr<1||i==cur)return;CA=rgb(PAL[cur]);cur=i;CB=rgb(PAL[i]);tr=0;vb=1;marca(i);J=[W/2,0,0,.7]};
  // partes
  const est=Array.from({length:4},()=>({a:[1,1,1,0],b:[1,1,1,0],f:-1e4,v:0,i:-1,u:0})),faixa=[[40,1250],[40,1230],[860,1240],[740,1240]],HORA=[0,[3.05,3.55],[2.45,2.95],[2.75,3.25]];let sel=-1,ab=0;
  const pintaP=(i,c)=>{const e=est[i];if(e.v&&e.f<faixa[i][1])return;e.a=e.i>=0||i==0?e.b:[1,1,1,0];e.b=[...rgb(TINTAS[c]),1];e.f=faixa[i][0]-90;e.v=i==0?900:i==1?820:i==2?420:480;e.i=c;e.u=1;sel=i;pedido.partes.add(i);window.pedidoMuda?.();botoes()};
  const proxima=i=>{const e=est[i],o=i==1?[5,4,0,1]:[atual(),apoio(),1,2,0,3].filter((v,k,a)=>a.indexOf(v)==k),k=o.indexOf(e.i);return o[(k+1)%o.length]};
  const botoes=()=>bt.forEach((q,k)=>{const e=est[k],on=e.i>=0&&(e.u||e.pr>.25);if(q.on!==on+'|'+e.i+'|'+(k==sel)){q.on=on+'|'+e.i+'|'+(k==sel);q.classList.toggle('feita',on);if(e.i>=0)q.style.setProperty('--t',TINTAS[e.i]);q.setAttribute('aria-pressed',k==sel)}});
  bt.forEach((q,i)=>q.onclick=()=>pintaP(i,proxima(i)));
  // antes e depois
  let v=.18,al=.18,vv=0,uso=0,arr=0;
  const liga=(e,t,a,z)=>{const on=t>=a&&t<z,sa=t>=z;if(e.on!==on){e.on=on;e.classList.toggle('on',on)}if(e.sa!==sa){e.sa=sa;e.classList.toggle('saiu',sa)}};
  const cai=(t,a,z)=>mix(-H*.42,H*1.12,re(t,a,z)**1.25);// a borda acelera como tinta de verdade
  let peg=null,zi=3;
  function alvoT(){const q=sec.getBoundingClientRect();return passoOn()?ponte(-q.top/HS):lim(-q.top/(H*K),-1,FIM)}
  function passo(dt){T+=dt;if(!teste){cru=alvoT();if(passoOn()){if(cru>-.35&&tv<-.35)tv=-.35;const d=cru-tv,vm=ritmo(tv)*(1+Math.max(0,d-2.6)*1.3);vq=mix(vq,lim(d*6,-2.4,vm),1-Math.exp(-dt*8));tv+=vq*dt;tq=tv}else{const k=1-Math.exp(-dt*15);tq=mix(tq,cru,k);tv=mix(tv,tq,k)}}const t=tv,vel=(t-ut)/dt;ut=t;bal=mix(bal,lim(vel*.55,-1,1),1-Math.exp(-dt*4));m[0]=mix(m[0],.1+Math.sin(T*.5)*.5,.04);m[1]=mix(m[1],Math.cos(T*.4)*.35,.04);J[2]+=dt;vb*=Math.exp(-dt*1.6);
    if(!ini&&t>-.25){ini=1;const c=atual();CD=rgb(PAL[c]);if(cur==c||tr>=1){cur=(c+1)%4==3?0:(c+1)%4;CA=CB=rgb(PAL[cur]);marca(cur)}}if(ini==1&&t>1.0){ini=2;avisa(cur)}if(ini&&t<-.6)ini=0;if(tr<1){tr=Math.min(1,tr+dt/1.5);if(tr>=1){CA=CB;avisa(cur)}}
    const c=rgb(PAL[atual()]);for(let i=0;i<3;i++)tom[i]=mix(tom[i],c[i],1-Math.exp(-dt*5));if(t>1.7&&t<2.6)tom=c;
    liga(ato.cor,t,.62,1.72);liga(ato.partes,t,2.2,3.72);liga(ato.dentro,t,4.72,6.12);liga(ato.antes,t,7.28,8.5);liga(ato.reviews,t,8.75,9.62);
    if(t>1.6&&t<4.8){for(let i=0;i<4;i++){const e=est[i];if(e.v&&e.f<3e3)e.f+=e.v*dt;if(e.u)continue;if(i==0){if(!e.dito&&t>2.4){e.dito=1;pedido.partes.add(0);window.pedidoMuda?.()}e.i=atual();e.a=e.b=[...tom,1];e.f=1e4;continue}const cc=i==2?apoio():i==3?4:5;e.i=cc;e.b=[...rgb(TINTAS[cc]),1];e.pr=re(t,...HORA[i]);e.f=e.pr<=0?-1e4:mix(faixa[i][0]-120,faixa[i][1]+30,e.pr);if(e.pr>.5&&!e.dito){e.dito=1;pedido.partes.add(i);window.pedidoMuda?.()}}if(!est.some(e=>e.u)){sel=-1;for(const i of[2,3,1])if(est[i].pr>0&&est[i].pr<1)sel=i}botoes();ab=et(t,3.62,4.1)}
    if(t>4.5&&t<7){const a=[ra.x,ra.y],alv=re(t,4.85,6.02)*sala.n;if(alv>s)rola(Math.min(alv,s+dt*4.5));else if(ca)ra.y=ca[1]+Math.sin(T*1.1)*2;const vx=(ra.x-a[0])/dt;ra.rol+=ra.y-a[1];ra.vg+=(-70*ra.g-10*ra.vg-lim(vx*.02,-7,7))*dt;ra.g+=ra.vg*dt}else if(t<4.3&&s>0){s=0;ca=null;x.globalCompositeOperation='source-over';x.fillStyle='#000';x.fillRect(0,0,mk.width,mk.height);sujo=1;ra.x=sala.x0;ra.y=sala.y0}
    if(t>6.7){const f=et(t,8.2,8.75),au=mix(vert?.12:.34,vert?.70:.78,et(t,7.35,8.15))+Math.sin(T*1.1)*.012;if(!uso)al=au;if(t<7)uso=0;const q=mix(al,1.08,f);vv+=((q-v)*140-vv*(uso?22:20))*dt;v=lim(v+vv*dt,-.02,1.1);if(!arr)rg.value=Math.round(lim(v,0,1)*100);pg.style.transform=`translate3d(${(v*W).toFixed(1)}px,0,0)`}
    if(t>8.4&&vert&&!(avs.pl&&avs.h==HS)){avs.pl=M.pilha(avs.map(c=>c.e),HS).map(y=>y+(HS-H)*.485);avs.h=HS}if(t>8.4)avs.forEach(c=>{const en=t>8.82+c.i*.12,c0=H*(vert?.485:.56),bor=cai(t,9.54,10.28)-c0;let lx=vert?(c.i-1)*W*.035:(c.i-1)*Math.min(W*.285,390),ly=en?(vert?avs.pl[c.i]:Math.abs(c.i-1)*22):-H*1.15,lg=(vert?[-5,3,-3]:[-5,1,5])[c.i]+Math.sin(T*.9+c.i*2)*.8;if(bor>ly-60){ly=bor+60;lg*=3}if(peg&&peg.c==c){c.vx=(peg.x-c.x)/dt*.35;c.vy=(peg.y-c.y)/dt*.35;c.x=peg.x;c.y=peg.y;c.vg+=(lim(c.vx*.012,-16,16)-c.g)*90*dt-c.vg*9*dt}else{const f=bor>ly-90?90:46;c.vx+=((lx-c.x)*46-c.vx*6.2)*dt;c.vy+=((ly-c.y)*f-c.vy*(f>50?13:6.2))*dt;c.vg+=((lg-c.g)*60-c.vg*5.4)*dt;c.x+=c.vx*dt;c.y+=c.vy*dt}c.g+=c.vg*dt;c.e.style.transform=`translate(-50%,-50%) translate3d(${c.x.toFixed(1)}px,${c.y.toFixed(1)}px,0) rotate(${c.g.toFixed(2)}deg)`})}
  let hz=[0,0,1];const casaEm=(gl,u,s,X,Y)=>{hz=[X-1358*s,Y-1300*s,s];gl.uniform3f(u.H,...hz)};
  const ga=new Float32Array(36);function tintaU(u,yb,yt,a,b,on,go){let mx=0;g.forEach((d,i)=>{const L=d.L*(go*(1+.10*Math.sin(T*.55+d.f)+Math.max(0,bal)*.35)+vb*.16*sua(1-Math.abs(tr-.6)*2));mx=Math.max(mx,L);ga[i*3]=d.x;ga[i*3+1]=L;ga[i*3+2]=d.w});gl.uniform3fv(u.g,ga);gl.uniform1i(u.n,g.length);gl.uniform1f(u.dd,mx+50*E);gl.uniform1f(u.yb,yb);gl.uniform1f(u.yt,yt);gl.uniform1f(u.onda,on);gl.uniform3fv(u.A,a);gl.uniform3fv(u.B,b);gl.uniform4fv(u.J,J)}
  const NADA=-2e3,poe8=new Float32Array(24);
  function pinta(t=tv){const q=t<2.42?0:t<4.6?1:t<6.8?2:3,p=pr[q];if(q==2&&!tQ)tQ=Z.tex(mk);if(q==2&&sujo){Z.sobe(tQ,mk);sujo=0}Z.liga(p,q==2?{L:TX.L,Q:tQ}:q==0?{C:TX.C,K:TX.K,L:TX.L}:TX);const u=p.u;gl.viewport(0,0,cv.width,cv.height);gl.uniform2f(u.W,W,H);gl.uniform1f(u.dpr,cv.width/W);gl.uniform1f(u.tm,T);gl.uniform1f(u.E,E);gl.uniform1f(u.fl,1);gl.uniform2fv(u.m,m);
    if(q==0){const e=t>1.72?re(t,1.72,2.40):0,yb=mix(mix(-H*.42,vert?H*.335:H*.345,et(t,-.3,.85)),H*1.9,e**1.5),yt=e>0?mix(-H*.35,H*1.55,e**1.35):NADA,k=tr<1?tr*tr*(3-2*tr):1;casaEm(gl,u,s0,cx,by);gl.uniform3fv(u.D,CD);gl.uniform1f(u.casa,et(t,.02,1.02));gl.uniform1f(u.topo,1-re(t,0,.5));tintaU(u,yb,yt,CA,CB,tr<1?mix(-H*.25,H*1.08,k):H*2,et(t,-.1,.85))}
    else if(q==1){const z=et(t,3.72,4.56)**1.5,s1=Math.max(W/150,H/290),s=s0*(s1/s0)**z,k=(s/s0-1)/(s1/s0-1)||0,x0=cx+(1354-1358)*s0,y0=by+(1050-1300)*s0,r=Math.min(1,1-(1-k)*(s0/s)),X=mix(x0,W/2,r),Y=mix(y0,H/2,r);hz=[X-1354*s,Y-1050*s,s];gl.uniform3f(u.H,...hz);const a=new Float32Array(16),b=new Float32Array(16),f=new Float32Array(4);est.forEach((e,i)=>{a.set(e.a,i*4);b.set(e.b,i*4);f[i]=e.f});gl.uniform4fv(u.A,a);gl.uniform4fv(u.B,b);gl.uniform1fv(u.f,f);gl.uniform1i(u.sel,z>.02?-1:sel);gl.uniform1f(u.ab,ab);gl.uniform1f(u.br,et(t,4.42,4.58));gl.uniform3f(u.sala,.888,.880,.850)}
    else if(q==2){const S=sala;gl.uniform3f(u.H,0,0,1);gl.uniform1f(u.lw,S.lw);gl.uniform1f(u.rol,ra.rol);gl.uniform4f(u.Hd,ra.x,ra.y,Math.sin(ra.g*.5),Math.cos(ra.g*.5));gl.uniform3fv(u.cor,tom);gl.uniform3fv(u.pa,tom);gl.uniform4f(u.G,S.yr,S.yp,vert?W*.14:W*.49,H*(vert?.43:.17));gl.uniform3f(u.sala,.888,.880,.850);gl.uniform1f(u.br,1-et(t,4.58,4.86));{const gx=vert?W*.14:W*.49,gy=H*(vert?.43:.17);for(let i=0;i<8;i++){const q=n=>(Math.sin((i+1)*12.9898*n)*43758.5453%1+1)%1;poe8.set([gx+(q(1)*700+Math.sin(T*.2+i)*40)*E,gy+(((q(2)*640-T*(5+4*q(3)))%640+640)%640)*E,2.4+3*q(4)],i*3)}gl.uniform3fv(u.po8,poe8)}gl.uniform1f(u.zo,1+.22*(1-et(t,4.6,5.2)));tintaU(u,cai(t,6.1,6.78),NADA,tom,tom,H*3,re(t,6.1,6.3))}
    else{const d=t<7.45,yt=d?mix(-H*.3,H*1.55,re(t,6.82,7.44)**1.2):NADA,yb=d?H*2.4:cai(t,9.54,10.28),bx=et(t,8.5,9.15);{const z=s0*(vert?1.95:1.5),b=(vert?HS*.285:H*.085)+1258*z;casaEm(gl,u,z,vert?W*.5:W*.66,mix(b,H+1400*z,bx))};gl.uniform1f(u.dv,v*W);gl.uniform3fv(u.cor,tom);gl.uniform1f(u.chapa,et(t,10.2,FIM-.03));tintaU(u,yb,yt,tom,tom,H*3,d?0:re(t,9.54,9.75))}
    Z.tri()}
  mede();
  // o aparelho diz quanto aguenta antes de a pessoa chegar aqui: a nitidez já nasce certa e não muda no meio da rolagem
  const px=new Uint8Array(4),fecha=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px),custo=t=>{pinta(t);fecha();const a=performance.now();for(let i=0;i<5;i++)pinta(t);fecha();return(performance.now()-a)/5};
  if(!teste){let pior=0,cs=window.__custos={};for(const t of[.8,2,3,5.4,6.5,7.2,7.8,10]){const c=cs[t]=custo(t);pior=Math.max(pior,c);await new Promise(r=>setTimeout(r,16))}const d=cv.width/W,alvo=window.LEVE?6.5:8;nit=lim(Math.sqrt(alvo/pior),Math.min(1,(vert?1.2:1)/d),1);sec.dataset.peso=pior.toFixed(1);mede();window.__peso=pior;if(window.LEVE&&pior*nit*nit>22&&location.hash!='#vivo')return desiste()}
  addEventListener('resize',()=>{clearTimeout(mede.z);mede.z=setTimeout(()=>{if(!morto&&(pal.clientWidth!=W||Math.abs(pal.clientHeight-H)>90)){mede();pinta()}},160)});
  // toque
  let mp=null;const mapa=()=>{if(mp)return;const c=D.createElement('canvas');c.width=320;c.height=181;const q=c.getContext('2d',{willReadFrequently:true});try{mp=[ims[1],ims[2]].map(i=>{q.drawImage(i,0,0,320,181);return q.getImageData(0,0,320,181).data})}catch(e){mp=0}};
  const pos=e=>{const r=pal.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]},parte=e=>{if(!mp)return-1;const[X,Y]=pos(e),a0=(X-hz[0])/hz[2]/8.5|0,b0=(Y-hz[1])/hz[2]/8.486|0;for(let d=0;d<3;d++)for(let j=-d;j<=d;j++)for(let i=-d;i<=d;i++){const a=a0+i,b=b0+j;if(a<0||b<0||a>319||b>180)continue;const q=(b*320+a)*4;if(mp[1][q]>110)return 2;if(mp[1][q+2]>110)return 3;if(mp[1][q+1]>110)return 1;if(mp[0][q]>110)return 0}return-1};
  pal.addEventListener('pointerdown',e=>{if(e.target.closest('button,a,.aval'))return;const t=tv,a=[e.clientX,e.clientY],[X,Y]=pos(e);if(t>.5&&t<1.75)J=[X,Y,0,1.4];if(t>7.3&&t<8.3){arr=1;uso=1;al=lim(X/W,.01,.99);if(e.pointerType=='mouse')e.preventDefault()}if(t>2.2&&t<3.7)mapa();
    addEventListener('pointerup',q=>{if(Math.hypot(q.clientX-a[0],q.clientY-a[1])>9)return;if(t>.62&&t<1.72&&Y>by-1258*s0)pede((cur+1)%4);else if(t>2.2&&t<3.7){const i=parte(e);if(i>=0)pintaP(i,proxima(i))}},{once:true})});
  pal.addEventListener('pointermove',e=>{if(arr){al=lim(pos(e)[0]/W,.01,.99);return}if(e.pointerType!='mouse')return;const t=tv;let c='';if(t>7.3&&t<8.3)c='ew-resize';else if(t>.62&&t<1.72&&pos(e)[1]>by-1258*s0)c='pointer';else if(t>2.2&&t<3.7){mapa();const i=parte(e);if(i>=0)c='pointer';bt.forEach((b,k)=>b.classList.toggle('perto',k==i))}if(pal.style.cursor!=c)pal.style.cursor=c});
  for(const n of['pointerup','pointercancel'])addEventListener(n,()=>arr=0);rg.oninput=()=>{al=rg.value/100;uso=1};
  const solta=()=>{if(peg){peg.c.e.classList.remove('mao');peg=null}};avs.forEach(c=>{c.e.addEventListener('pointerdown',e=>{peg={c,x:c.x,y:c.y,ox:e.clientX-c.x,oy:e.clientY-c.y};c.e.style.zIndex=++zi;c.e.classList.add('mao');c.e.setPointerCapture(e.pointerId)});c.e.addEventListener('pointermove',e=>{if(peg&&peg.c==c){peg.x=e.clientX-peg.ox;peg.y=e.clientY-peg.oy}});c.e.addEventListener('pointerup',solta);c.e.addEventListener('pointercancel',solta)});
  const anda=dt=>{let t=dt;while(t>1e-4){const q=Math.min(t,1/60);passo(q);t-=q}};
  window.__palco={vai(t,n=1){for(let i=0;i<n;i++){tv=tq=t;passo(1/60)}pinta()},get t(){return tv},get d(){return cv.width/W},pede:i=>pede(i)};
  if(teste)return;cru=tq=tv=alvoT();anda(1/60);pinta();
  // dorme enquanto está só entrando ou saindo da tela: aí quem trabalha é a rolagem do próprio aparelho
  api=roda(sec,cv,dt=>{anda(dt);pinta()},{lento:desiste,piso:window.LEVE&&devicePixelRatio>1.5?.8:.55,dorme(){const a=alvoT();return Math.abs(tv-a)<.006&&(a<=-.45||a>=FIM-.001)}});api.mede=()=>{mede();pinta()}}
if(teste||calmo)inicia();else{M.depois(inicia);new IntersectionObserver((e,o)=>{if(e.at(-1).isIntersecting){o.disconnect();inicia()}},{rootMargin:'120%'}).observe(sec)}
// atalhos do menu param onde o ato já está montado
const onde={cor:1.3,partes:2.75,dentro:5.6};$$('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const i=a.getAttribute('href').slice(1),s=D.getElementById(i);if(!s)return;e.preventDefault();const y=scrollY+(i in onde&&(!morto||filme)?sec:s).getBoundingClientRect().top+(i in onde&&(!morto||filme)?(passoOn()?({cor:0,partes:.6,dentro:1.2})[i]*ato.cor.clientHeight:onde[i]*pal.clientHeight*K):0);window.lenis?lenis.scrollTo(y,{duration:1.6}):scrollTo({top:y,behavior:calmo?'auto':'smooth'})}));
}
