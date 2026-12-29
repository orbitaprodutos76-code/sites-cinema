/* Cenas 4 a 8. Duas telas de desenho se revezam entre as cenas, para o celular não carregar cinco de uma vez. */
{
const{lim,mix,sua,PAL,rgb,BASE,CASA,ROLO,img,abre,roda,calmo,teste}=M,D=document,$=(s,e=D)=>e.querySelector(s),$$=(s,e=D)=>[...e.querySelectorAll(s)];
const TINTAS=[...PAL,'#cbbfa8','#f4efe2'],NOMES=['Cobalt','Pine','Clay','Ochre','Sand','White'],atual=()=>window.corIdx||0,apoio=()=>atual()==3?0:3;
const pedido=window.pedido={partes:new Set,cor:null};
// ---- telas compartilhadas
const tela=[];function pega(k){return tela[k]||(tela[k]=(async()=>{const cv=D.createElement('canvas');cv.setAttribute('aria-hidden','true');const G=abre(cv);if(!G)throw 0;const b=window.LEVE?'leve/':'',[c,m,p,l]=await Promise.all([b+'casa.webp',b+'masc.webp',b+'partes.webp','folhas.webp'].map(img));return{cv,G,gl:G.gl,t:{C:G.tex(c,1),K:G.tex(m,1),P:G.tex(p,1),L:G.tex(l,1)}}})())}
const cenas=[];
function cena(id,k,fs,o){const sec=D.getElementById(id),pal=$('.palco',sec);o.sec=sec;o.pal=pal;o.T=0;o.p=0;
  const desiste=()=>{if(sec.classList.contains('sem'))return;sec.classList.add('sem','on');const f=D.createElement('img');f.alt='';f.src=`leve/e${id}${innerWidth/innerHeight<.8?'m':'d'}.webp`;f.className='pinta';pal.prepend(f);o.morta=1;o.reserva?.()};
  let foi=0;const comeca=async()=>{if(foi)return;foi=1;if(window.SEMVIDEO)return desiste();let S;try{S=await pega(k)}catch(e){return desiste()}const{cv,G,gl}=S,pg=G.prog(BASE+CASA+fs);let q=1;o.S=S;o.pg=pg;
    o.mede=()=>{o.W=pal.clientWidth;o.H=pal.clientHeight;o.vert=o.W/o.H<.8;o.E=o.vert?.72:lim(o.W/1200,.7,1.4);const d=Math.min(devicePixelRatio||1,o.vert?2.4:2,Math.sqrt(3.4e6/(o.W*o.H)))*q;o.cw=Math.round(o.W*d);o.ch=Math.round(o.H*d);o.arruma?.()};
    const prende=()=>{if(cv.parentNode!=pal){pal.prepend(cv);cv.className='pinta'}if(cv.width!=o.cw||cv.height!=o.ch){cv.width=o.cw;cv.height=o.ch}};
    o.casa=(s,cx,by)=>[cx-1358*s,by-1300*s,s];
    o.passa=dt=>{o.T+=dt;const r=sec.getBoundingClientRect(),h=innerHeight,a=calmo?(o.fixo??1):lim(-r.top/Math.max(1,r.height-h-M.sobra(sec)),0,1);o.cru=a;o.ent=lim((h-r.top)/h,0,1);o.pq=mix(o.pq||0,a,1-Math.exp(-dt*13));o.p=mix(o.p,o.pq,1-Math.exp(-dt*13));sec.classList.toggle('on',calmo||o.ent>.55);o.passo?.(dt)};
    o.pinta=()=>{prende();G.liga(pg,{...S.t,...(o.tex?.()||{})});const u=pg.u;gl.viewport(0,0,o.cw,o.ch);gl.uniform2f(u.W,o.W,o.H);gl.uniform1f(u.dpr,o.cw/o.W);gl.uniform1f(u.tm,o.T);gl.uniform1f(u.E,o.E);gl.uniform1f(u.fl,1);gl.uniform2f(u.m,.1+Math.sin(o.T*.5)*.5,Math.cos(o.T*.4)*.35);o.uni(gl,u);G.tri()};
    await G.espera(pg);o.mede();o.pronto?.();addEventListener('resize',()=>{clearTimeout(o.z);o.z=setTimeout(()=>{if(pal.clientWidth!=o.W||Math.abs(pal.clientHeight-o.H)>90)o.mede()},160)});
    if(calmo){new IntersectionObserver(e=>{if(e[0].isIntersecting){o.passa(.016);o.pinta()}}).observe(sec);return}
    if(!teste){o.passa(.016);o.pinta();gl.finish();const a=roda(sec,cv,dt=>{let t=dt;while(t>1e-4){const s=Math.min(t,1/60);o.passa(s);t-=s}o.pinta()},{lento:()=>{cv.remove();desiste()}});a.mede=()=>{q=a.q;o.mede()}}
  };
  o.reveja=()=>{if(calmo&&o.pg&&!o.morta){o.passa(.016);o.pinta()}};
  if(!teste)M.depois(comeca);if(teste)comeca();else new IntersectionObserver((e,b)=>{if(e[0].isIntersecting){b.disconnect();comeca()}},{rootMargin:'70%'}).observe(sec);cenas.push(o);return o}
const pos=(e,el)=>{const r=el.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};

// ============ 4. partes da casa
{const FIM=`uniform vec4 A[4],B[4];uniform float f[4];uniform int sel;uniform float ab,br;uniform vec3 sala;
void main(){vec2 p=vec2(gl_FragCoord.x,0.)/dpr;p.y=W.y-gl_FragCoord.y/dpr;vec3 col=piso(lisa(p),p);float fo=folha(p)*(1.-br);col*=1.-fo*vec3(.085,.08,.06);
vec2 hp=(p-H.xy)/H.z,hu=huv(hp);if(dentro(hu)){vec3 k=texture(K,hu).rgb;if(k.g>.01){vec2 h2=hp,u2=hu;float ex=0.;vec3 c;
// porta que abre girando na dobradiça
bool vao=hp.x>1272.&&hp.x<1448.&&hp.y>884.&&hp.y<1216.;float so=1.;if(vao&&ab>.001){float w=176.*(1.-ab*.9);float x=(1448.-hp.x);if(x>w)ex=1.;else{float t=x/w;float per=1.+ab*.22*t;float y=(hp.y-1050.)/per+1050.;h2=vec2(1448.-t*176.,y);u2=h2/vec2(2720,1536);so=1.-.5*ab*t;}}
c=texture(C,u2).rgb;vec3 pr=texture(P,u2).rgb;float Y=dot(c,vec3(.3333));
float ms[4];ms[0]=k.r;ms[1]=pr.g;ms[2]=pr.r;ms[3]=pr.b;if(vao){ms[0]=0.;ms[1]*=step(.01,1.-step(1274.,hp.x)*step(hp.x,1446.));}
for(int i=0;i<4;i++){float mm=ms[i];if(mm<.01)continue;float d=f[i]+fr(hp.x,i==0?58.:30.,float(i)+2.)*(i==1||i==3?.35:1.)-hp.y;float t=smoothstep(-2.,2.,d);vec4 q=mix(A[i],B[i],t);vec3 r=i==2?clamp(q.rgb*(.55+.62*clamp(Y/.42,0.,1.3)),0.,1.):lambri(c,q.rgb);float e=exp(-pow((d-7.)/6.,2.)),sb=exp(-pow((d+8.)/9.,2.));c=mix(c,r*(1.-.2*sb)+e*.12,mm*q.a);if(i==sel)c+=mm*(.035+.035*sin(tm*4.));}
c*=so;c+=k.b*vidro(hp);if(ex>.5){float y=(hp.y-884.)/332.,x=(hp.x-1272.)/176.;c=sala*(1.02-.10*y)*(.97+.05*x);}
c*=1.-fo*vec3(.12,.11,.08);col=mix(col,c,k.g);}}
o=vec4(mix(col,sala*(.97+.03*ns(p*.006)),br)+(h1(gl_FragCoord.xy)-.5)/255.,1);}`;
const bt=$$('#partes [data-parte]'),est=Array.from({length:4},()=>({a:[1,1,1,0],b:[1,1,1,0],f:-200,v:0,i:-1}));let sel=-1,uso=0,ab=0;const faixa=[[40,1250],[40,1230],[860,1240],[740,1240]];
const pinta=(i,c)=>{const e=est[i];if(e.v&&e.f<faixa[i][1])return;e.a=e.b;e.b=[...rgb(TINTAS[c]),1];e.f=faixa[i][0]-90;e.v=i==0?900:i==1?820:i==2?420:480;e.i=c;sel=i;bt.forEach((b,k)=>{b.setAttribute('aria-pressed',k==i);if(k==i){b.style.setProperty('--t',TINTAS[c]);b.classList.add('feita')}});pedido.partes.add(i);window.pedidoMuda?.()};
const proxima=i=>{const e=est[i],o=i==1?[5,4,0,1]:[atual(),apoio(),1,2,0,3].filter((v,k,a)=>a.indexOf(v)==k),k=o.indexOf(e.i);return o[(k+1)%o.length]};
const c4=cena('partes',1,FIM,{passo(dt){const p=this.p;for(const e of est)if(e.v)e.f+=e.v*dt;
    if(!uso&&p>.02)[[.06,0,()=>atual()],[.24,2,()=>apoio()],[.40,3,()=>4],[.55,1,()=>5]].forEach(([l,i,c])=>{if(p>l&&est[i].i<0)pinta(i,c())});ab=sua((p-.70)/.14);if(p<.002&&!uso)est.forEach(e=>{e.i=-1;e.v=0;e.f=-200;e.a=e.b=[1,1,1,0]})},
  arruma(){this.s0=this.vert?Math.min(this.W/2010,this.H*.00026):Math.min(this.H*.72/1258,this.W*.60/1756);this.cx=this.vert?this.W/2:this.W*.66;this.by=this.H*(this.vert?.80:.955)},
  uni(gl,u){const z=sua((this.p-.76)/.22)**1.6,s1=Math.max(this.W/150,this.H/290),s=this.s0*(s1/this.s0)**z,fx=1354,fy=1050,k=(s/this.s0-1)/(s1/this.s0-1)||0,x0=this.cx+(fx-1358)*this.s0,y0=this.by+(fy-1300)*this.s0,r=1-(1-k)*(this.s0/s),X=mix(x0,this.W/2,Math.min(1,r)),Y=mix(y0,this.H/2,Math.min(1,r));gl.uniform3f(u.H,X-fx*s,Y-fy*s,s);const A=new Float32Array(16),B=new Float32Array(16),F=new Float32Array(4);est.forEach((e,i)=>{A.set(e.a,i*4);B.set(e.b,i*4);F[i]=e.v?e.f:-1e4});gl.uniform4fv(u.A,A);gl.uniform4fv(u.B,B);gl.uniform1fv(u.f,F);gl.uniform1i(u.sel,z>.02?-1:sel);gl.uniform1f(u.ab,ab);gl.uniform1f(u.br,sua((this.p-.955)/.045));gl.uniform3f(u.sala,.888,.880,.850);this.sec.classList.toggle('sai',this.p>.72);this.h=[X-fx*s,Y-fy*s,s]},
  reserva(){bt.forEach((b,i)=>b.onclick=()=>{b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!='true');pedido.partes.add(i);window.pedidoMuda?.()})}});
bt.forEach((b,i)=>b.onclick=()=>{uso=1;pinta(i,proxima(i));c4.reveja()});
let mp=null;const mapa=async()=>{if(mp||c4.morta||!c4.pg)return;mp=1;const b=window.LEVE?'leve/':'',ims=await Promise.all([img(b+'masc.webp'),img(b+'partes.webp')]).catch(()=>null);if(!ims)return;const c=D.createElement('canvas');c.width=320;c.height=181;const x=c.getContext('2d',{willReadFrequently:true});try{mp=ims.map(i=>{x.drawImage(i,0,0,320,181);return x.getImageData(0,0,320,181).data})}catch(e){}};
const parte=e=>{if(!Array.isArray(mp)||!c4.h)return-1;const[x,y]=pos(e,c4.pal),u=(x-c4.h[0])/c4.h[2]/8.5|0,v=(y-c4.h[1])/c4.h[2]/8.486|0;let r=-1;for(let d=0;d<3&&r<0;d++)for(let j=-d;j<=d&&r<0;j++)for(let i=-d;i<=d&&r<0;i++){const a=u+i,b=v+j;if(a<0||b<0||a>319||b>180)continue;const q=(b*320+a)*4;r=mp[1][q]>110?2:mp[1][q+2]>110?3:mp[1][q+1]>110?1:mp[0][q]>110?0:-1}return r};
c4.pal.addEventListener('pointerenter',mapa);c4.pal.addEventListener('pointermove',e=>{if(e.pointerType!='mouse'||e.target.closest('button'))return;const i=parte(e);c4.pal.style.cursor=i>=0?'pointer':'';if(i>=0&&i!=sel){sel=i;bt.forEach((b,k)=>b.classList.toggle('perto',k==i))}});
c4.pal.addEventListener('pointerdown',e=>{mapa();const a=[e.clientX,e.clientY];addEventListener('pointerup',async v=>{if(Math.hypot(v.clientX-a[0],v.clientY-a[1])>9||e.target.closest('button'))return;const i=parte(e);if(i>=0&&c4.p<.72){uso=1;pinta(i,proxima(i));c4.reveja()}},{once:true})});
window.__c4=c4}

// ============ 5. dentro de casa
{const FIM=ROLO+`uniform sampler2D Q;uniform vec4 G;uniform vec3 pa;uniform float nasce;
void main(){vec2 p=vec2(gl_FragCoord.x,0.)/dpr;p.y=W.y-gl_FragCoord.y/dpr;float yr=G.x,yp=G.y;vec3 par=vec3(.925,.910,.872)*(.985+.03*nf(p*.004))+(ns(p*.7)-.5)*.008;
vec3 q=texture(Q,p/W).rgb;float fio=ns(vec2(p.x*.23,p.y*.022))*.6+ns(vec2(p.x*.55,p.y*.06))*.4,suj=ns(p*.17)*.6+ns(p*.38)*.4;float perto=exp(-length((p-Hd.xy)*vec2(1.,.62))/(lw*1.7));float cb=smoothstep(.34,.50,q.r+(suj-.5)*.30)*mix(1.,smoothstep(0.,.05,suj*.55+fio*.45-.24),smoothstep(.10,.55,perto));vec3 t=pa*(.97+.075*(fio-.5)+.05*(nf(p*.0035)-.5))+pow(ns(vec2(p.x*.23,p.y*.022)+3.),3.)*.22*perto;vec3 col=mix(par,t,cb);
// luz da janela andando devagar, com folhas balançando dentro dela
float sk=.34;vec2 j=(p-vec2(G.z+sin(tm*.07)*22.*E,G.w))/(vec2(330,250)*E);j.x-=sk*j.y*.76;j.y-=j.x*.16;vec2 id=floor(j),fj=fract(j);float d=min(min(fj.x,1.-fj.x)*330.,min(fj.y,1.-fj.y)*250.);float luz=smoothstep(4.,17.,d)*step(0.,id.x)*step(id.x,1.)*step(0.,id.y)*step(id.y,2.);vec2 lu=(p-vec2(G.z-60.*E,G.w-120.*E))/(900.*E)+vec2(sin(tm*.7+p.y*.006),cos(tm*.6+p.x*.006))*.008;float fo=step(0.,lu.x)*step(lu.x,1.)*step(0.,lu.y)*step(lu.y,1.)*texture(L,lu).r;luz*=1.-.62*fo;
col*=(.885+.05*(1.-p.x/W.x))*mix(1.,.93,smoothstep(W.y*.45,0.,p.y));col=col*(1.+luz*vec3(.34,.30,.20))+luz*vec3(.030,.024,.012);
// rodapé e piso
float r=p.y-yr;if(r>0.){float a=r/E;vec3 rd=vec3(.955,.95,.93)*(.88+.10*exp(-pow((a-7.)/3.5,2.))-.10*exp(-pow((a-1.)/1.5,2.))-.16*exp(-pow((a-19.)/1.6,2.))-.10*clamp((a-30.)/30.,0.,1.));col=rd*(.95+.08*luz);}
float y=p.y-yp;if(y>0.){float v=y/(W.y-yp+1.),z=1./(.30+v),tb=floor(z*5.2+.0),jn=exp(-pow((z*5.2-tb)/.05,2.));float ln=floor((p.x-W.x*.5)*z/(150.*E)+tb*1.7);vec3 w=vec3(.66,.47,.30)*(.88+.10*h1(vec2(tb,ln))+.16*(ns(vec2((p.x-W.x*.5)*z*.012,tb*9.+y*.05))-.5));w*=(1.-.35*jn)*(.74+.28*v);
vec3 rf=texture(Q,vec2(p.x/W.x,(yr-y*1.4)/W.y)).r>.4?pa:par;w=mix(w,rf*.8,.16*(1.-v));vec2 jl=(vec2(p.x-y*.5,y)-vec2(G.z+60.*E,8.*E))/(vec2(420,70)*E);w*=1.+.5*smoothstep(0.,.08,min(jl.x,1.-jl.x))*smoothstep(0.,.2,min(jl.y,1.-jl.y));col=w*(1.-.35*exp(-y/(8.*E)));}
// poeira no sol
for(int i=0;i<12;i++){float fi=float(i);vec2 c=vec2(G.z+(h1(vec2(fi,1.))*700.+sin(tm*.2+fi)*40.)*E,G.w+mod(h1(vec2(fi,2.))*640.-tm*(5.+4.*h1(vec2(fi,3.))),640.)*E);float dd=length(p-c);col+=vec3(1,.95,.8)*.30*exp(-dd*dd/(2.4+3.*h1(vec2(fi,4.))))*step(p.y,yr);}
col=rolo(col,p);col=mix(col,vec3(.873,.865,.836),nasce*smoothstep(W.y*.55,0.,p.y));o=vec4(col+(h1(gl_FragCoord.xy)-.5)/255.,1);}`;
const mk=D.createElement('canvas'),x=mk.getContext('2d');let tq=null,sujo=1,s=0,ra={x:0,y:0,g:0,vg:0,rol:0,vx:0},mao=null,ult=-9,ca=null;
const c5=cena('dentro',0,FIM,{fixo:1,pronto(){tq=this.S.G.tex(mk);},tex(){return{Q:tq}},
  arruma(){const{W,H,E,vert}=this;mk.width=Math.round(W/2.5);mk.height=Math.round(H/2.5);x.fillStyle='#000';x.fillRect(0,0,mk.width,mk.height);sujo=1;this.yr=H*(vert?.80:.835);this.yp=this.yr+62*E;this.lw=vert?Math.min(W*.19,76):Math.min(W*.076,H*.14);this.x0=vert?W*.05+this.lw/2:W*.44;this.x1=vert?W*.95-this.lw/2:W*.93;this.y0=H*(vert?.40:.13);this.y1=this.yr-this.lw*.30;this.n=Math.max(2,Math.round((this.x1-this.x0)/(this.lw*.88))+1);if(s>0){const f=s;s=0;ca=null;this.anda(f)}else{ra.x=this.x0;ra.y=this.y0}},
  em(v){const L=this.y1-this.y0,st=(this.x1-this.x0)/(this.n-1),i=Math.min(this.n-1,Math.floor(v)),f=Math.min(1,(v-i)*1.12),dn=i%2==0;let X=this.x0+i*st,Y=dn?this.y0+L*f:this.y1-L*f;if(v-i>.893&&i<this.n-1)X+=st*(v-i-.893)/.107;return[X,Y]},
  marca(a,b){const k=1/2.5,l=this.lw*1.02*k,h=this.lw*.34*k,n=Math.max(1,Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1])*k/3));x.globalCompositeOperation='lighten';for(let i=0;i<=n;i++){const X=mix(a[0],b[0],i/n)*k,Y=mix(a[1],b[1],i/n)*k,g=x.createLinearGradient(X-l/2,0,X+l/2,0);g.addColorStop(0,'#500');g.addColorStop(.09,'#f00');g.addColorStop(.91,'#f00');g.addColorStop(1,'#500');x.fillStyle=g;x.fillRect(X-l/2,Y-h/2,l,h)}sujo=1},
  anda(v){while(s<v){const n=Math.min(v,s+.02);const b=this.em(n);if(ca)this.marca(ca,b);ca=b;s=n}ra.x=ca?ca[0]:ra.x;ra.y=ca?ca[1]:ra.y},
  passo(dt){const a=[ra.x,ra.y],al=lim((this.p-.05)/.72,0,1)*this.n;if(mao&&this.T-ult<1.5){const k=1-Math.exp(-dt*16),b=[mix(ra.x,mao[0],k),lim(mix(ra.y,mao[1],k),this.H*.06,this.y1)];this.marca(a,b);ra.x=b[0];ra.y=b[1];ca=null}else{mao=null;const v=calmo?this.n:Math.min(al,s+dt*2.6);if(!ca&&s>0){const b=this.em(s),k=1-Math.exp(-dt*7);ra.x=mix(ra.x,b[0],k);ra.y=mix(ra.y,b[1],k);if(Math.hypot(b[0]-ra.x,b[1]-ra.y)<4)ca=b}else if(v>s)this.anda(v);else if(ca){ra.y=ca[1]+Math.sin(this.T*1.1)*2}}
    const vy=(ra.y-a[1])/dt,vx=(ra.x-a[0])/dt;ra.rol+=ra.y-a[1];ra.vg+=(-70*ra.g-10*ra.vg-lim(vx*.02,-7,7))*dt*1.0;ra.g+=ra.vg*dt},
  uni(gl,u){if(sujo){this.S.G.sobe(tq,mk);sujo=0;this.S.G.liga(this.pg,{...this.S.t,Q:tq})}gl.uniform3f(u.H,0,0,1);gl.uniform1f(u.lw,this.lw);gl.uniform1f(u.rol,ra.rol);this.nz=mix(this.nz??1,this.cru>0?0:1,.05);gl.uniform1f(u.nasce,this.nz);gl.uniform4f(u.Hd,ra.x,ra.y,Math.sin(ra.g*.5),Math.cos(ra.g*.5));const c=rgb(PAL[atual()]);this.cor=(this.cor||c).map((v,i)=>mix(v,c[i],.06));gl.uniform3fv(u.cor,this.cor);gl.uniform3fv(u.pa,this.cor);gl.uniform4f(u.G,this.yr,this.yp,this.vert?this.W*.14:this.W*.49,this.H*(this.vert?.43:.17))}});
window.__c5=c5}

// ============ 6. antes e depois
{const FIM=`uniform float dv;uniform vec3 cor;
void main(){vec2 p=vec2(gl_FragCoord.x,0.)/dpr;p.y=W.y-gl_FragCoord.y/dpr;float bd=dv+(ns(vec2(p.y*.045,3.))-.5)*9.*E+(ns(vec2(p.y*.17,8.))-.5)*4.*E,nv=smoothstep(1.,-1.,p.x-bd);
vec3 col=piso(lisa(p),p);float fo=folha(p)*nv;col*=1.-fo*vec3(.085,.08,.06);vec3 cz=vec3(dot(col,vec3(.333)))*vec3(.80,.81,.80)*(.97+.05*nf(p*.0030));col=mix(cz,col,nv);
vec2 hp=(p-H.xy)/H.z,hu=huv(hp);if(dentro(hu)){vec3 k=texture(K,hu).rgb;if(k.g>.01){vec3 c=texture(C,hu).rgb,pr=texture(P,hu).rgb;vec3 a=c,n=mix(c,lambri(c,cor),k.r);n+=k.b*vidro(hp);n*=1.-fo*vec3(.12,.11,.08);
// casa velha: tinta descascada, moldura encardida, planta seca
float g=nf(hp*.006),l=nf(vec2(hp.x*.011,hp.y*.055)),fi=nf(vec2(hp.x*.05,hp.y*.22)),ta=fract((hp.y-6.)/32.);float ds=smoothstep(.0,.030,l*.52+fi*.48-.590+.06*smoothstep(420.,1200.,hp.y)+.085*smoothstep(.62,1.,ta));float es=smoothstep(.52,.74,nf(vec2(hp.x*.045,hp.y*.0045)))*.5;vec3 v=lambri(c,vec3(.800,.765,.675))*(1.-.13*smoothstep(.45,.7,g)-.13*es);vec3 md=vec3(.60,.545,.465)*clamp(dot(c,vec3(.36)),0.,1.08)*(.82+.32*fi);v=mix(v,md,ds*.62);v*=1.-.16*ds*smoothstep(.035,.0,l*.52+fi*.48-.590);a=mix(a,v,k.r);
float wt=max(pr.g,pr.b);a=mix(a,a*vec3(.90,.865,.775)*(1.-.10*smoothstep(.45,.75,g)-.10*es),wt);a=mix(a,a*vec3(.8,.72,.62),pr.r);float ve=smoothstep(.04,.14,c.g-max(c.r,c.b)+.03)*step(1150.,hp.y);a=mix(a,vec3(dot(c,vec3(.36,.5,.14)))*vec3(1.25,1.02,.62),ve);a=mix(vec3(dot(a,vec3(.333))),a,.72)*.93;
c=mix(a,n,nv);float e=exp(-pow((p.x-bd+5.*E)/(4.*E),2.));c+=e*.16*k.r;c*=1.-.25*exp(-pow((p.x-bd-6.*E)/(6.*E),2.))*k.r;col=mix(col,c,k.g);}}
o=vec4(col+(h1(gl_FragCoord.xy)-.5)/255.,1);}`;
const pg=$('#antes .pega'),rg=$('#antes input');let v=.18,al=.18,uso=0,arr=0,vv=0;
const c6=cena('antes',1,FIM,{fixo:.6,arruma(){this.s=this.vert?Math.min(this.W/2010,this.H*.00026):Math.min(this.H*.72/1258,this.W*.60/1756);this.cx=this.vert?this.W/2:this.W*.64;this.by=this.H*(this.vert?.80:.955)},
  passo(dt){if(!uso)al=mix(this.vert?.12:.34,this.vert?.70:.78,sua((this.p-.08)/.7))+Math.sin(this.T*1.1)*.012;vv+=((al-v)*140-vv*(uso?22:16))*dt;v=lim(v+vv*dt,-.02,1.02);if(!arr)rg.value=Math.round(v*100)},
  uni(gl,u){gl.uniform3f(u.H,...this.casa(this.s,this.cx,this.by));const c=rgb(PAL[atual()]);this.cor=(this.cor||c).map((q,i)=>mix(q,c[i],.06));gl.uniform3fv(u.cor,this.cor);gl.uniform1f(u.dv,v*this.W);pg.style.transform=`translate3d(${v*this.W}px,0,0)`}});
const vai=e=>{al=lim(pos(e,c6.pal)[0]/c6.pal.clientWidth,.01,.99);uso=1};c6.pal.addEventListener('pointerdown',e=>{if(e.target.closest('a'))return;arr=1;vai(e);if(e.pointerType=='mouse')e.preventDefault()});c6.pal.addEventListener('pointermove',e=>{if(arr)vai(e)});for(const n of['pointerup','pointercancel'])addEventListener(n,()=>arr=0);rg.oninput=()=>{al=rg.value/100;uso=1;if(calmo){v=al;c6.reveja()}};window.__c6=c6}

// ============ 7. avaliações: cartões que caem, balançam e podem ser jogados
{const sec=D.getElementById('reviews'),pal=$('.palco',sec),cs=$$('.aval',sec).map((e,i)=>({e,i,x:0,y:-900,g:(i-1)*30,vx:0,vy:0,vg:0,t:0,sol:0}));let vis=0,ant=0,lig=0,T=0,z=3,peg=null;
  const alvo=()=>{const r=sec.getBoundingClientRect(),h=innerHeight;return lim(-r.top/Math.max(1,r.height-h-M.sobra(sec)),-1,1)};
  function f(t){if(!vis){lig=0;return}const dt=ant?Math.min((t-ant)/1000,.033):.016;ant=t;T+=dt;const p=alvo(),W=pal.clientWidth,vt=W/pal.clientHeight<.8;sec.classList.toggle('on',p>-.5);cs.forEach(c=>{const en=p>-.42+c.i*.14;const lx=vt?(c.i-1)*W*.035:(c.i-1)*Math.min(W*.285,390),ly=en?(vt?(c.i-1)*pal.clientHeight*.205:Math.abs(c.i-1)*22):-pal.clientHeight*1.1,lg=(vt?[-5,3,-3]:[-5,1,5])[c.i]+Math.sin(T*.9+c.i*2)*.8;if(peg&&peg.c==c){c.vx=(peg.x-c.x)/dt*.35;c.vy=(peg.y-c.y)/dt*.35;c.x=peg.x;c.y=peg.y;c.vg+=(lim(c.vx*.012,-16,16)-c.g)*90*dt-c.vg*9*dt}else{c.vx+=((lx-c.x)*46-c.vx*6.2)*dt;c.vy+=((ly-c.y)*46-c.vy*6.2)*dt;c.vg+=((lg-c.g)*60-c.vg*5.4)*dt;c.x+=c.vx*dt;c.y+=c.vy*dt}c.g+=c.vg*dt;c.e.style.transform=`translate(-50%,-50%) translate3d(${c.x}px,${c.y}px,0) rotate(${c.g}deg)`});requestAnimationFrame(f)}
  const solta=()=>{if(peg){peg.c.e.classList.remove('mao');peg=null}};
  if(calmo||teste){sec.classList.add('parada','on')}else{cs.forEach(c=>{c.e.addEventListener('pointerdown',e=>{peg={c,x:c.x,y:c.y,ox:e.clientX-c.x,oy:e.clientY-c.y};c.e.style.zIndex=++z;c.e.classList.add('mao');c.e.setPointerCapture(e.pointerId)});c.e.addEventListener('pointermove',e=>{if(peg&&peg.c==c){peg.x=e.clientX-peg.ox;peg.y=e.clientY-peg.oy}});c.e.addEventListener('pointerup',solta);c.e.addEventListener('pointercancel',solta)});new IntersectionObserver(e=>{vis=e[0].isIntersecting;ant=0;if(vis&&!lig){lig=1;requestAnimationFrame(f)}}).observe(sec)}}

// ============ 8. orçamento
{const FIM=`uniform vec3 cor;uniform float f,noite;uniform vec4 J;
void main(){vec2 p=vec2(gl_FragCoord.x,0.)/dpr;p.y=W.y-gl_FragCoord.y/dpr;float yg=H.y+1235.*H.z;vec3 base=cor*(.97+.06*ns(p*.004+tm*.02));vec2 v=p-J.xy;float rr=length(v),on=sin(rr*.07/E-J.z*10.)*exp(-J.z*1.7)*exp(-pow((rr-J.z*420.*E)/(120.*E),2.))*J.w;base+=on*.10;base*=1.-.10*folha(p);
vec3 col=piso(base,p);vec2 hp=(p-H.xy)/H.z,hu=huv(hp);if(dentro(hu)){vec3 k=texture(K,hu).rgb;if(k.g>.01){vec3 c=texture(C,hu).rgb;float d=f+fr(hp.x,58.,4.)-hp.y,t=smoothstep(-2.,2.,d);float e=exp(-pow((d-7.)/6.,2.)),sb=exp(-pow((d+8.)/9.,2.));c=mix(c,mix(c*(1.-.2*sb),lambri(c,cor)+e*.14,t),k.r);c+=k.b*vidro(hp)*(1.-noite);c=mix(c,vec3(1.,.80,.42)*(.75+.35*ns(hp*.02)),k.b*noite);col=mix(col,c,k.g);}
float gl=textureLod(K,hu,5.).b*noite;col+=vec3(.5,.34,.12)*gl*.5;}
o=vec4(col+(h1(gl_FragCoord.xy)-.5)/255.,1);}`;
const sec=D.getElementById('estimate'),fm=$('form',sec),nm=$('#nome'),tl=$('#fone'),pt=$$('[name=parte]',fm),cr=$$('[name=tom]',fm),av=$('.aviso',fm);let F=-120,J=[0,0,9,0],n0=0,foi=0,luz=0;
const conta=()=>(nm.value.trim()?1:0)+(tl.value.trim()?1:0)+(pt.some(c=>c.checked)?1:0)+(cr.some(c=>c.checked)?1:0);
let c8;const onda=e=>{if(!c8?.W)return;const r=e?.getBoundingClientRect?.(),q=c8.pal.getBoundingClientRect();J=r?[r.left+r.width/2-q.left,r.top+r.height/2-q.top,0,1]:[c8.W/2,c8.H/2,0,1]};
c8=cena('estimate',0,FIM,{fixo:1,arruma(){if(this.vert){this.s=.0001;this.cx=-9e3;this.by=9e3}else{this.s=Math.min(this.H*.66/1258,this.W*.47/1756);this.cx=this.W*.305;this.by=this.H*.955}},
  passo(dt){const n=conta();if(n!=n0){n0=n;onda(D.activeElement?.closest?.('form')?D.activeElement:null)}const al=foi?1420:[-120,390,700,980,1420][n];F=calmo?al:mix(F,al,1-Math.exp(-dt*2.1));J[2]+=dt;luz=mix(luz,foi,1-Math.exp(-dt*2))},
  uni(gl,u){gl.uniform3f(u.H,...this.casa(this.s,this.cx,this.by));const c=rgb(PAL[atual()]);this.cor=(this.cor||c).map((q,i)=>mix(q,c[i],.07));gl.uniform3fv(u.cor,this.cor);gl.uniform1f(u.f,F);gl.uniform1f(u.noite,luz);gl.uniform4fv(u.J,J)}});
// o que a pessoa fez no site já chega preenchido
let mex=0;window.pedidoMuda=()=>{if(!mex)pt.forEach((c,i)=>c.checked=pedido.partes.has(i))};const poecor=()=>{cr.forEach((c,i)=>c.checked=i==atual())};poecor();addEventListener('cor',()=>setTimeout(poecor));addEventListener('cores',poecor);
pt.forEach(c=>c.onchange=()=>{mex=1;c8.reveja()});cr.forEach((c,i)=>c.onchange=()=>{dispatchEvent(new CustomEvent('cor',{detail:i}));onda(c);c8.reveja()});
fm.onsubmit=e=>{e.preventDefault();const falta=!nm.value.trim()?nm:!tl.value.trim()?tl:null;if(falta){av.textContent=falta==nm?'Tell us your name so we know who to ask for.':'Add a phone or WhatsApp number so we can reply.';falta.setAttribute('aria-invalid','true');falta.focus();return}foi=1;onda($('button[type=submit]',fm));fm.classList.add('foi');av.textContent='';$('.ok',fm).focus();c8.reveja()};[nm,tl].forEach(i=>i.oninput=()=>{i.removeAttribute('aria-invalid');av.textContent='';c8.reveja()});$('.outra',fm).onclick=()=>{fm.classList.remove('foi');foi=0;nm.focus();c8.reveja()};window.__c8=c8}
// atalhos do menu param onde a cena já está montada
const onde={cor:.85,partes:.10,dentro:.55,estimate:0};$$('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const i=a.getAttribute('href').slice(1),s=D.getElementById(i);if(!s||!(i in onde))return;e.preventDefault();const y=s.offsetTop+onde[i]*(i=='estimate'?0:s.offsetHeight-innerHeight-M.sobra(s));window.lenis?lenis.scrollTo(y,{duration:1.6}):scrollTo({top:y,behavior:calmo?'auto':'smooth'})}));
window.__cenas=cenas;
}
