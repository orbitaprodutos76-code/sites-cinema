/* ---------- mais efeitos do vídeo: luz, corte e detalhe ---------- */
/* mergulho: do espaço ao centro da arena */
FX.mergulho=c=>shader(c,`
vec3 cidade(vec2 q,float z){float r=length(q);vec3 c=vec3(.012,.016,.035);vec2 g=q*7.;float a=.35;g=mat2(cos(a),-sin(a),sin(a),cos(a))*g;vec2 id=floor(g),f=fract(g);float h=n(id+3.);vec2 b=abs(f-.5);float rua=smoothstep(.40,.44,max(b.x,b.y));
  vec3 pr=vec3(.05,.07,.13)*(.5+h);vec2 jf=fract(f*vec2(6.,6.)),ji=floor(f*6.)+id*7.;float jan=step(.25,jf.x)*step(.25,jf.y)*step(.72,n(ji));pr+=jan*mix(vec3(1.,.62,.25),vec3(.5,.7,1.),step(.8,h))*.55;vec3 tr=vec3(1.,.55,.18)*(.18+.8*smoothstep(.62,.9,n(g*vec2(9.,9.)+t*1.5)))*.9;c+=mix(pr,tr,rua);
  float av=smoothstep(.018,.0,abs(abs(q.x*.8+q.y*.6)-.02))+smoothstep(.018,.0,abs(abs(q.y*.8-q.x*.6)-.02));c+=vec3(1.,.72,.34)*av*.8*smoothstep(.2,.3,r);return c*smoothstep(3.2,.4,r*.8);}
vec3 arena(vec2 q){float r=length(q),a=atan(q.y,q.x);vec3 c=vec3(.03,.06,.30);float an=fract(r*26.);c=mix(vec3(.05,.09,.55),vec3(.10,.16,.95),step(.5,an));float se=smoothstep(.47,.49,abs(fract(a*16./6.2832)-.5));c=mix(c,vec3(.02,.03,.12),se);
  float lu=0.;for(int i=0;i<3;i++){float R=.10+.072*float(i);lu+=.0016/(abs(r-R)+.0016);}c+=vec3(.6,.8,1.)*lu*.8;float pt=step(.86,n(vec2(a*60.,r*300.)));c+=pt*vec3(1.,.9,.7)*.55*step(.1,r);float ce=smoothstep(.098,.094,r);vec3 pi=mix(vec3(1.,.30,.10),vec3(1.,.82,.20),step(.5,fract(r*42.)));pi=mix(pi,vec3(1.),smoothstep(.0035,.0,abs(q.x))+smoothstep(.003,.0,abs(r-.055)));c=mix(c,pi*1.1,ce);return c;}
void main(){float ar=R.x/R.y;vec2 q=(v-.5)*vec2(ar,1.);vec3 c=vec3(0.);
  float a=smoothstep(0.,.40,p);if(p<.46){float z=exp(a*a*2.7);vec2 C=vec2(.0,.98)-vec2(0.,.98)*smoothstep(.15,1.,a);float RR=.72*z;vec2 d=(q-C)/RR;float r=length(d);
    float es=step(.9972,n(floor(q*R.y/2.4)+7.));c+=es*n(floor(q*90.))*1.1*step(1.,r);float at=exp(-max(r-1.,0.)*(16.))*step(1.,r)+smoothstep(.86,1.,r)*step(r,1.);vec2 sl=normalize(vec2(-.5,-.8));float ld=max(dot(normalize(d+1e-4),sl),0.);c+=vec3(.25,.52,1.)*at*(.18+1.5*ld*ld);
    if(r<1.){float zz=sqrt(1.-r*r);vec3 S=vec3(d,zz);vec2 m=vec2(atan(S.x,S.z),S.y)*1.6;float te=smoothstep(.40,.50,nuv(m*.16+.21));vec3 ch=mix(vec3(.004,.014,.045),vec3(.012,.024,.035),te);float lz=pow(smoothstep(.42,.80,nuv(m*.75+.4)),1.6)*te*smoothstep(.30,.75,n(m*70.));c=ch*1.8+vec3(1.,.60,.22)*lz*6.5;float nv=smoothstep(.52,.80,nuv(m*.22+vec2(t*.002,0.)));c=mix(c,vec3(.10,.17,.34),nv*.65);c+=vec3(.22,.5,1.)*pow(1.-zz,3.)*(.35+1.3*ld);}
    vec2 su=q-(C+sl*RR*1.02);float ds=length(su);c+=vec3(1.,.93,.78)*(.0035/(ds*ds+.0012)*.55+.012/(abs(su.y)*28.+.05+ds*1.2)*.35)*(1.-smoothstep(.45,.9,a));}
  float nu=smoothstep(.22,.38,p)*(1.-smoothstep(.46,.60,p));if(p>.42){float b=clamp((p-.42)/.58,0.,1.),e=1.-pow(1.-b,3.);float z=mix(3.4,.30,e);float gi=(1.-e)*1.6;mat2 M=mat2(cos(gi),-sin(gi),sin(gi),cos(gi));float bl=(1.-e)*.20;vec3 s=vec3(0.);float j=n(gl_FragCoord.xy);for(int i=0;i<7;i++){float k=1.-bl*(float(i)+j)/7.;vec2 x=M*q*z*k;float r=length(x);vec3 w=r<.262?arena(x):cidade(x,z);w=mix(w,vec3(.7,.85,1.)*1.2,smoothstep(.012,.0,abs(r-.268)));s+=w;}c=s/7.;}
  float bb=clamp((p-.30)/.30,0.,1.);float N2=nuv(q*(.9-.6*bb)*.55+vec2(.3,t*.004))*.7+nuv(q*(2.2-1.7*bb)*.5)*.3;vec3 cn=mix(vec3(.10,.16,.42),vec3(.96,.62,.52),smoothstep(.30,.72,N2+.25*(1.-length(q))));c=mix(c,cn,nu*smoothstep(.02,.42,N2+nu*.65-.32));
  c=c/(1.+max(c-.8,0.)*.6);o=vec4(c+grao()*.016,1.);}`);

/* túnel de luz */
FX.tunel=async c=>{await fontes();const w=tela(1024,256),g=w.getContext('2d');g.fillStyle='#000';g.fillRect(0,0,1024,256);g.fillStyle='#fff';const f=n=>`400 ${n}px ${FO.g}`,n=cabe(g,'VELOCIDADE',f,960,236);g.font=f(n);g.textAlign='center';g.fillText('VELOCIDADE',512,128+n*.37);
 return shader(c,`uniform sampler2D A;float oc(vec2 q){q=abs(q);return max(max(q.x*.82,q.y),(q.x+q.y)*.66);}
void main(){float ar=R.x/R.y;vec2 q=(v-.5)*vec2(ar,1.);q.y-=.02;float an=smoothstep(.0,1.,p),pe=p*p*(3.-2.*p);q.x+=.05*sin(p*7.);float gi=.10*sin(p*5.);q=mat2(cos(gi),-sin(gi),sin(gi),cos(gi))*q;
  float chao=step(.0,q.y-.0);float r=oc(q);float z=.42/max(r,.004);float via=pe*26.+t*.6;float vel=.10+.9*sin(p*3.1416);
  vec3 c=vec3(.010,.012,.018);float k=z+via;float id=floor(k),f=fract(k);float la=mix(.10,.42,vel);float lu=smoothstep(.5-la*.5-.03,.5-la*.5,f)*smoothstep(.5+la*.5+.03,.5+la*.5,f);float pi=smoothstep(.75,1.,p);
  vec3 cl=mix(vec3(.93,.96,1.),mix(vec3(1.,.36,.10),vec3(.15,.30,1.),step(.5,fract(id*.5))),smoothstep(.30,.62,p)*step(.6,fract(id*.334)+.34));
  float fo=exp(-z*.075);c+=cl*lu*fo*1.25;c+=cl*.10*fo*(.4+.6*exp(-abs(f-.5)*6.));
  // chão espelhado
  float fl=smoothstep(.70,.74,q.y/max(r,.001));vec2 qr=vec2(q.x,q.y);if(fl>0.){float o1=n(vec2(q.x*60.,z*30.+via*30.))*.5;c*=mix(1.,.38+.25*o1,fl);float lin=smoothstep(.012,.0,abs(q.x/max(q.y,.01)))*step(.45,fract(k*.5));c+=vec3(1.,.42,.12)*lin*fl*fo*1.4;}
  float tr=smoothstep(.02,.0,abs(q.y/max(abs(q.x),.001)-.62))*step(0.,q.y);c+=vec3(1.,.40,.10)*tr*fo*1.2;
  // rastros
  float A0=atan(q.y,q.x);float rs=pow(n(vec2(A0*46.,id*.0+floor(via*.0))),14.)*smoothstep(.0,.5,vel);c+=cl*rs*smoothstep(.05,.7,r)*.8*(.5+.5*sin(z*3.+t*30.));
  float sa=smoothstep(.55,1.,p);float R0=mix(.012,1.5,pow(sa,3.));vec3 lc=vec3(1.,.95,.86);c+=lc*(.010+.05*sa)/(r*r*6.+.02)*(.35+sa);c=mix(c,vec3(1.,.96,.88),smoothstep(R0,R0*.72,r)*smoothstep(.55,.62,p));
  float s=mix(.12,1.,pow(smoothstep(.70,.96,p),1.));float es=mix(.05,min(ar*.46,.80),pow(smoothstep(.62,.98,p),2.));vec2 u=q/vec2(es*2.,es*.5)+.5;u.y+=.04;float te=(u.x>0.&&u.x<1.&&u.y>0.&&u.y<1.)?texture(A,u).r:0.;c=mix(c,vec3(.95,.20,.06),te*smoothstep(.70,.80,p));
  c=c/(1.+max(c-.8,0.)*.5);o=vec4(c+grao()*.02,1.);}`,{A:w})};

/* entrar pela lente */
FX.lente=c=>shader(c,`uniform sampler2D A,B;
vec3 anel(vec2 q,float r0,float r1,vec3 b,float gi){float r=length(q),a=atan(q.y,q.x);float m=smoothstep(r0-.003,r0,r)*smoothstep(r1+.003,r1,r);float k=(r-r0)/(r1-r0);float br=pow(.5+.5*cos(a*2.+gi+k*2.2),6.)+.7*pow(.5+.5*cos(a*3.-gi*1.6+1.),14.);vec3 c=b*(.35+.35*sin(k*3.1416))+vec3(1.)*br*.75*(.4+.6*sin(k*3.1416));c*=.62+.38*smoothstep(0.,.10,k)*smoothstep(1.,.90,k);return c*m;}
float an(vec2 q,float r0,float r1){float r=length(q);return smoothstep(r0-.003,r0,r)*smoothstep(r1+.003,r1,r);}
void main(){float ar=R.x/R.y;vec2 q=(v-.5)*vec2(ar,1.);float e=smoothstep(.10,.92,p);float ab=smoothstep(.0,.34,p),z=exp(pow(smoothstep(.34,1.,p),1.6)*2.35);vec2 f=vec2(.5,.45);
  vec3 c=texture(A,cobre((v-f)/mix(1.,1.35,e)+f,1.7778,vec2(.5))).rgb*mix(1.,.55,ab);float RL=.205*mix(.72,1.,ab)*z;float r=length(q);
  // sombra do corpo
  c*=1.-.65*smoothstep(RL*2.05,RL*1.1,r);
  float g0=t*.35+p*5.;vec3 cc[4];cc[0]=vec3(.055,.06,.07);cc[1]=vec3(1.,.30,.10);cc[2]=vec3(.72,.75,.80);cc[3]=vec3(.09,.10,.12);
  // peças: chegam em profundidades diferentes e se encaixam
  for(int i=3;i>=0;i--){float k=float(i);float at=smoothstep(.04+k*.05,.24+k*.05,p);float s=mix(2.6+k*.9,1.,1.-pow(1.-at,3.));float par=pow(z,1.+k*.10)/z;float r0=RL*(1.0+k*.13)*s*par,r1=RL*(1.12+k*.15)*s*par;vec2 d=q-vec2(.10*sin(k*2.+1.),.06*cos(k*3.))*(1.-at);float m=an(d,r0,r1)*smoothstep(0.,.15,at);vec3 a=anel(d,r0,r1,cc[i],g0*(1.+k*.4)*(mod(k,2.)*2.-1.));if(i==3){float dn=step(.5,fract(atan(d.y,d.x)*24./6.2832+t*.05));a*=.72+.28*dn;}c=mix(c,a,m);}
  // vidro: o outro mundo, curvado
  float m=smoothstep(RL,RL-.004,r)*smoothstep(.02,.14,p);vec2 d=q/RL;float cu=dot(d,d);float ca=mix(.05,.0,smoothstep(.75,1.,p));vec2 w0=d*(1.-.42*(1.-cu)*(1.-smoothstep(.6,1.,p)));float esc=mix(.62,1.,smoothstep(.4,1.,p));
  vec2 ub=.5+w0*RL/vec2(ar,1.)/mix(RL*2.1,1.,smoothstep(.45,1.,p));vec3 b;b.r=texture(B,cobre(clamp(.5+(ub-.5)*(1.+ca*cu),.002,.998),1.7778,vec2(.5))).r;b.g=texture(B,cobre(clamp(ub,.002,.998),1.7778,vec2(.5))).g;b.b=texture(B,cobre(clamp(.5+(ub-.5)*(1.-ca*cu),.002,.998),1.7778,vec2(.5))).b;
  float so=1.-smoothstep(.62,.9,p);b*=1.-so*.75*smoothstep(.55,1.,cu);float rf=smoothstep(.10,.0,abs(length(d-vec2(-.12,-.16))-.70))*smoothstep(.0,-.8,d.x+d.y*.9);b+=vec3(.8,.9,1.)*rf*.55*so;b+=vec3(.55,.35,1.)*pow(cu,6.)*.35*so;c=mix(c,b,m);o=vec4(c+grao()*.012,1.);}`,{A:dunas(0),B:dunas(1)});

/* vidro líquido sobre cor viva */
FX.vidro=c=>shader(c,`
vec3 fundo(vec2 x){vec3 c=vec3(.040,.030,.085);float T=t*.25+p*4.;vec2 a=vec2(.55+.5*sin(T),.35+.3*cos(T*1.2)),b=vec2(1.25+.35*cos(T*.8),.65+.3*sin(T*.9)),d=vec2(.95+.5*sin(T*.7+2.),.9+.2*cos(T));c+=vec3(1.,.25,.08)*exp(-dot(x-a,x-a)*7.)*1.15;c+=vec3(.10,.25,1.)*exp(-dot(x-b,x-b)*6.)*1.2;c+=vec3(1.,.72,.12)*exp(-dot(x-d,x-d)*11.)*.9;
  vec2 g=x*15.;g.y+=T*1.5;vec2 id=floor(g),f=fract(g)-.5;float h=n(id*3.1+1.);vec2 o1=vec2(sin(T*2.+h*40.),cos(T*1.7+h*30.))*.22;float s=.05+.22*h*h;c+=mix(vec3(1.),vec3(1.,.8,.5),h)*smoothstep(s,s*.7,length(f-o1))*step(.45,h)*.85;float li=smoothstep(.02,.0,abs(fract(x.x*4.+x.y*1.6)-.5)-.006);c+=li*.10;return c;}
float caixa(vec2 q,vec2 b,float r){q=abs(q)-b+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}
float sm(float a,float b,float k){float h=clamp(.5+.5*(b-a)/k,0.,1.);return mix(b,a,h)-k*h*(1.-h);}
float D(vec2 x,float ar){float T=t*.5;float e=smoothstep(0.,.22,p),jn=smoothstep(.36,.54,p)*(1.-smoothstep(.76,.94,p));vec2 C=vec2(ar*.5,.5);float w=min(ar*.17,.30);
  float a=caixa(x-C-vec2(-w*1.32*(1.-jn)*e,.02*sin(T)),vec2(w*.52,.24)*(.4+.6*e),.09);float b=caixa(x-C-vec2(0.,-.03*sin(T*1.1+1.)-(1.-e)*.0),vec2(w*mix(.52,1.55,jn),mix(.24,.20,jn))*(.4+.6*e),mix(.09,.20,jn));float d=caixa(x-C-vec2(w*1.32*(1.-jn)*e,.02*cos(T*.9)),vec2(w*.52,.24)*(.4+.6*e),.09);float r=sm(sm(a,b,.05+.06*jn),d,.05+.06*jn);
  if(M.z>.5)r=sm(r,length(x-vec2(M.x*ar,M.y))-.075,.10);else r=sm(r,length(x-vec2(ar*(.5+.36*cos(p*9.)),.5+.34*sin(p*11.)))-.060*e,.10);return r;}
void main(){float ar=R.x/R.y;vec2 x=vec2(v.x*ar,v.y);float d=D(x,ar);vec2 e=vec2(.002,0.);vec2 g=vec2(D(x+e,ar)-D(x-e,ar),D(x+e.yx,ar)-D(x-e.yx,ar))/.004;vec3 c=fundo(x);c*=1.-.35*smoothstep(.06,.0,D(x-vec2(.0,.02),ar))*step(0.,d);
  if(d<0.){float b=smoothstep(-.055,0.,d);vec2 of=-g*b*b*.085;vec3 s=vec3(0.);float B=.010;for(int i=0;i<9;i++){float a=float(i)*2.4,r=sqrt(float(i)/9.)*B;vec2 k=vec2(cos(a),sin(a))*r;s.r+=fundo(x+of*1.18+k).r;s.g+=fundo(x+of+k).g;s.b+=fundo(x+of*.82+k).b;}s/=9.;s=s*.92+.055;float lu=pow(max(dot(normalize(g+1e-5),normalize(vec2(-.6,-.8))),0.),3.)*smoothstep(-.012,-.001,d);float l2=pow(max(dot(normalize(g+1e-5),normalize(vec2(.6,.8))),0.),4.)*smoothstep(-.010,-.001,d);s+=vec3(1.)*(lu*.95+l2*.45);s+=.10*smoothstep(.35,.0,length(x-vec2(ar*.5,.1)));c=s;}
  c=c/(1.+max(c-.85,0.)*.6);float aa=smoothstep(1.5/R.y,0.,abs(d));c+=aa*.10;o=vec4(c+grao()*.014,1.);}`);

/* cortes: cada seção troca de um jeito */
FX.cortes=async c=>dois(c,(g,W,H,p,t)=>{const S=[['CORTE','#f4efe2','#14130f'],['DENTE','#ff4a1c','#fff'],['DEGRAU','#14130f','#ffcf24'],['FOCO','#2433ff','#fff'],['CORTE','#f4efe2','#14130f']],v=p*4*.9999,i=Math.floor(v),u=v-i,e=eio(seg(u,.42,.98));
  const sec=(k,en,sai)=>{const[s,b,f]=S[k];g.fillStyle=b;g.fillRect(0,0,W,H);const fo=n=>`400 ${n}px ${FO.g}`,n=Math.min(cabe(g,s,fo,W*.92,H*.86),H*.98);g.font=fo(n);const lw=g.measureText(s).width;let x=(W-lw)/2;g.fillStyle=f;[...s].forEach((l,j)=>{const w=g.measureText(l).width,a=eo(seg(en,j*.06,.62+j*.06));g.save();g.beginPath();g.rect(x-3,H/2-n*.46,w+6,n*.92);g.clip();g.fillText(l,x,H/2+n*.37+(1-a)*n*(j%2?1:-1)-sai*n*.18);g.restore();x+=w})};
  sec(i,i==0?1:.55+seg(u,0,.4)*.45+ .0,e);if(e>0){const f=[()=>{ // faixa diagonal que entra, estreita e abre
      const k=e<.5?e*2:1,m=seg(e,.5,1),d=H*.5,x=lerp(W+d,-d,k);g.fillStyle=S[1][1];g.beginPath();g.moveTo(x+d*.5,0);g.lineTo(W*2,0);g.lineTo(W*2,H);g.lineTo(x-d*.5,H);g.fill();g.fillStyle='#ffcf24';const la=W*.12*Math.sin(Math.min(1,k)*Math.PI*.5)*(1-m);g.beginPath();g.moveTo(x+d*.5-la,0);g.lineTo(x+d*.5,0);g.lineTo(x-d*.5,H);g.lineTo(x-d*.5-la,H);g.fill();g.beginPath();g.moveTo(x+d*.5,0);g.lineTo(W*2,0);g.lineTo(W*2,H);g.lineTo(x-d*.5,H);g.closePath()},
      ()=>{const n=W/H>1.2?18:9,w=W/n,y=lerp(H+w,-w,e);g.beginPath();g.moveTo(0,H+9);g.lineTo(0,y);for(let k=0;k<n;k++){g.lineTo((k+.5)*w,y-w*.62*(1+.4*Math.sin(k+t*3)));g.lineTo((k+1)*w,y)}g.lineTo(W,H+9);g.closePath()},
      ()=>{const n=W/H>1.2?10:6,w=W/n;g.beginPath();for(let k=0;k<n;k++){const a=eio(seg(e,k*.055,.5+k*.055));g.rect(k*w-.5,H*(1-a),w+1,H*a+1)}},
      ()=>{const R=Math.hypot(W,H)*.52*e,L=8;g.beginPath();for(let k=0;k<=L;k++){const a=k/L*6.2832+e*2.2;g.lineTo(W/2+Math.cos(a)*R*1.08,H/2+Math.sin(a)*R*1.08)}g.closePath()}][i];
    f();if(i>0){g.save();g.shadowColor='rgba(0,0,0,.35)';g.shadowBlur=H*.05;g.fillStyle=S[i+1][1];g.fill();g.restore();f()}g.save();g.clip();sec(i+1,.55*seg(e,.35,1),0);g.restore();
    if(i==3&&e<1){const R=Math.hypot(W,H)*.52*e*1.08;g.strokeStyle='#ffcf24';g.lineWidth=H*.012;for(let k=0;k<8;k++){const a=k/8*6.2832+e*2.2,b=a+.75;g.beginPath();g.moveTo(W/2+Math.cos(a)*R,H/2+Math.sin(a)*R);g.lineTo(W/2+Math.cos(b)*(R+W*.6*(1-e)),H/2+Math.sin(b)*(R+W*.6*(1-e)));g.stroke()}}}
});

/* seis detalhes que reagem ----------------------------------------------- */
FX.detalhes=async c=>{const L='ABCDEFGHJKLMNPRSTUVXZ',r0=rnd(9),R=Array.from({length:400},()=>L[Math.floor(r0()*L.length)]);return dois(c,(g,W,H,p,t)=>{const q=W/H>1.2,nx=q?3:2,ny=q?2:3,w=W/nx,h=H/ny,T=p*9;
  const B=['#ff4a1c','#f4efe2','#2433ff','#14130f','#ffcf24','#0f7a52'],K=['#fff','#14130f','#fff','#f4efe2','#14130f','#fff'];
  const fz=[(U,k)=>{ // contador que rola e freia
      const v=eo(seg(T,.3,3.2))*3905+eo(seg(T,5,7))*5190;const n=U*.44;g.font=`400 ${n}px ${FO.g}`;const lw=g.measureText('0').width;for(let d=0;d<4;d++){const base=10**(3-d),x0=v/base,dg=d==3?x0%10:Math.floor(x0)%10+Math.max(0,v%base-(base-1)),x=(d-2)*lw*1.02;g.save();g.beginPath();g.rect(x,-n*.45,lw,n*.9);g.clip();for(let j=-1;j<2;j++){const f=Math.floor(dg)+j,o=(f-dg)*n*.95;g.fillText((f+20)%10,x,n*.37+o)}g.restore()}},
    (U,k)=>{ // botão elástico
      const m=T%3,on=Math.floor(T/3)%2,a=seg(m,.6,1.05),z=eio(a),pos=on?1-z:z,es=Math.sin(a*Math.PI)*.75,w=U*.62,h=U*.30,q2=1+.12*Math.exp(-(((m-1.12)/.07)**2));g.scale(q2,2-q2);rr(g,-w/2,-h/2,w,h,h/2);g.fillStyle=cor('#c9c3b4','#ff4a1c',cl(pos));g.fill();const R=h*.40,L=R*2*(1+es);g.fillStyle='#fff';g.shadowColor='rgba(0,0,0,.35)';g.shadowBlur=U*.03;g.shadowOffsetY=U*.012;rr(g,lerp(-w/2+h*.1,w/2-h*.1-L,pos),-R,L,R*2*(1-es*.16),R);g.fill();g.shadowColor='transparent'},
    (U,k)=>{ // texto que se decifra
      const P=['TEXTO','FORMA','PONTO'],m=T%3,s=P[Math.floor(T/3)%3],n=U*.25;g.font=`800 ${n}px ${FO.h}`;const cw=n*.82;[...s].forEach((l,j)=>{const ok=m>.35+j*.16,sai=m>2.6,x=(j-2)*cw;const ch=ok&&!sai?l:R[(Math.floor(T*16)*7+j*31)%400];const f=ok&&!sai?Math.exp(-(m-.35-j*.16)*7):0;g.save();g.globalAlpha=ok&&!sai?1:.55;g.textAlign='center';g.translate(x,0);g.scale(1+f*.35,1+f*.35);g.fillStyle=f>.15?'#ffcf24':'#fff';g.fillText(ch,0,n*.36);g.restore()});g.fillStyle='#fff';g.fillRect(-2.5*cw,n*.62,5*cw*seg(m,.2,1.2),U*.012)},
    (U,k)=>{ // leque
      const m=T%4.5,a=mola(seg(m,.5,1.5))*(1-eio(seg(m,3.2,3.8))),C=['#ff4a1c','#ffcf24','#f4efe2','#2433ff','#0f7a52'];for(let j=0;j<5;j++){const k2=j-2,ab=k2*.30*a,es=1+(Math.abs(m-(1.7+j*.28))<.2?.10*(1-Math.abs(m-(1.7+j*.28))/.2):0);g.save();g.translate(0,U*.36);g.rotate(ab);g.translate(0,-U*.40-(es-1)*U*1.1);g.scale(es,es);g.shadowColor='rgba(0,0,0,.4)';g.shadowBlur=U*.04;g.fillStyle=C[j];rr(g,-U*.15,-U*.21,U*.30,U*.42,U*.035);g.fill();g.shadowColor='transparent';g.fillStyle=j==2?'#14130f':'rgba(255,255,255,.92)';g.beginPath();if(j%2)g.arc(0,0,U*.07,0,7);else{g.moveTo(-U*.07,U*.06);g.lineTo(0,-U*.07);g.lineTo(U*.07,U*.06)}g.fill();g.restore()}},
    (U,k)=>{ // confirmação que se desenha
      const m=T%3,s=1-eio(seg(m,2.6,2.95)),a=eo(seg(m,.2,1)),b=eo(seg(m,.85,1.3)),R=U*.24*(1+.12*Math.exp(-(((m-1.32)/.09)**2)))*s;g.lineCap=g.lineJoin='round';g.lineWidth=U*.045*s;g.strokeStyle='#14130f';g.beginPath();g.arc(0,0,R,-1.57,-1.57+a*6.283);g.stroke();if(a>=.98){g.globalAlpha=seg(m,.9,1.2);g.fillStyle='#14130f';g.beginPath();g.arc(0,0,R*seg(m,.85,1.2),0,7);g.fill();g.globalAlpha=1}if(b>0){g.strokeStyle='#ffcf24';const P=[[-.42,.02],[-.10,.32],[.46,-.30]],z=b*2;g.beginPath();g.moveTo(P[0][0]*R,P[0][1]*R);g.lineTo(lerp(P[0][0],P[1][0],cl(z))*R,lerp(P[0][1],P[1][1],cl(z))*R);if(z>1)g.lineTo(lerp(P[1][0],P[2][0],z-1)*R,lerp(P[1][1],P[2][1],z-1)*R);g.stroke()}const ex=seg(m,1.25,1.8);if(ex>0&&ex<1)for(let j=0;j<10;j++){const an=j*.628;g.fillStyle=j%2?'#ff4a1c':'#2433ff';g.beginPath();g.arc(Math.cos(an)*U*(.27+.16*eo(ex)),Math.sin(an)*U*(.27+.16*eo(ex)),U*.018*(1-ex),0,7);g.fill()}},
    (U,k)=>{ // lista que dobra e se junta
      const m=T%4.5,lh=U*.20,d=eio(seg(m,.9,1.5)),vo=eio(seg(m,3.5,4.1)),f=d*(1-vo),wd=U*.86;let y=-lh*2+f*lh*.5;for(let j=0;j<4;j++){const s=j==1?1-f:1;if(s>.01){g.save();g.translate(0,y+lh*s*.5);if(j==1)g.transform(1,0,f*.35,1,0,0);g.scale(1,s);g.fillStyle=j==1?cor('#ffffff','#ff4a1c',cl(f*2.2)):'#fff';rr(g,-wd/2,-lh*.44,wd,lh*.88,lh*.18);g.fill();g.fillStyle=['#ff4a1c','#14130f','#2433ff','#ffcf24'][j];g.beginPath();g.arc(-wd/2+lh*.5,0,lh*.2,0,7);g.fill();g.fillStyle='rgba(20,19,15,.75)';rr(g,-wd/2+lh*.95,-lh*.07,wd*[.5,.36,.58,.42][j],lh*.14,lh*.07);g.fill();g.restore()}y+=lh*s}}];
  for(let i=0;i<6;i++){const x=i%nx,y=Math.floor(i/nx),en=eo(seg(T,i*.07,.5+i*.07));g.save();g.beginPath();g.rect(x*w,y*h,w+1,h+1);g.clip();g.fillStyle=B[i];g.fillRect(x*w,y*h+h*(1-en),w+1,h+1);g.translate(x*w+w/2,y*h+h/2+h*(1-en));g.fillStyle=K[i];fz[i](Math.min(w,h),i);g.restore()}})};
