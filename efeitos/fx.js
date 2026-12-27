/* Dez efeitos isolados. Cada um devolve draw(p, t, m): p = andamento de 0 a 1, t = segundos, m = ponteiro ou null */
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

/* 1 · rodo ------------------------------------------------------------- */
FX.rodo=async c=>{
  const g=c.getContext('2d'),im=await foto('campo');let W=0,H=0,sujo,trab,bol;
  const cobre=(x,w,h,z=1)=>{const s=Math.max(w/im.width,h/im.height)*z,a=im.width*s,b=im.height*s;x.drawImage(im,(w-a)*.62,(h-b)*.5,a,b)};
  function prep(){W=c.width;H=c.height;const r=rnd(11);trab=tela(W,H);sujo=tela(W,H);const x=sujo.getContext('2d'),p=tela(28,Math.round(28*H/W));
    cobre(p.getContext('2d'),p.width,p.height,1.06);x.imageSmoothingQuality='high';x.drawImage(p,0,0,W,H);x.fillStyle='rgba(206,214,216,.46)';x.fillRect(0,0,W,H);
    const U=Math.min(W,H)/620;
    for(let i=0;i<60;i++){const X=r()*W,h=(60+r()*330)*U,Y=r()*H*.8;const q=x.createLinearGradient(0,Y,0,Y+h);q.addColorStop(0,'rgba(255,255,255,0)');q.addColorStop(.8,`rgba(255,255,255,${.1+r()*.16})`);q.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=q;x.fillRect(X,Y,(1.5+r()*6)*U,h)}
    bol=(x,X,Y,R,a)=>{const q=x.createRadialGradient(X-R*.32,Y-R*.36,R*.06,X,Y,R);q.addColorStop(0,`rgba(255,255,255,${a})`);q.addColorStop(.22,`rgba(250,253,255,${a*.34})`);q.addColorStop(.74,`rgba(226,236,240,${a*.24})`);q.addColorStop(.93,`rgba(255,255,255,${a*.85})`);q.addColorStop(1,'rgba(120,136,146,0)');x.fillStyle=q;x.beginPath();x.arc(X,Y,R,0,7);x.fill()};
    for(let k=0;k<46;k++){const X=r()*W,Y=r()*H,S=(30+r()*120)*U;for(let i=0;i<70;i++){const a=r()*7,d=Math.sqrt(-Math.log(1-r()*.95))*S*.6;bol(x,X+Math.cos(a)*d*1.5,Y+Math.sin(a)*d,(1.6+r()**3*17)*U,.5+r()*.4)}}
    for(let i=0;i<620;i++)bol(x,r()*W,r()*H,(1.2+r()**4*15)*U,.35+r()*.45)}
  const lin=[.165,.5,.835];
  function pos(s){ // caminho em S, sempre com a lâmina atravessada
    const seg=[[-.2,1.02,0,0],[1.02,-.02,0,1],[-.02,1.24,1,2]],L=[.33,.33,.34];let a=0;
    for(let i=0;i<3;i++){if(s<=a+L[i]||i==2){const k=cl((s-a)/L[i]),e=k*k*(3-2*k)*.55+k*.45,[x0,x1,,]=seg[i];let y=lin[i]+Math.sin(k*Math.PI*2)*.012;
        const vira=i<2&&k>.9?ss(.9,1,k):0;if(vira)y=lerp(y,lin[i+1],vira*.5);const ent=i>0&&k<.1?1-ss(0,.1,k):0;if(ent)y=lerp(y,lin[i-1],ent*.5);
        return{x:lerp(x0,x1,e),y,d:i==1?-1:1,i,k}}a+=L[i]}}
  return p=>{if(W!=c.width||H!=c.height)prep();const x=trab.getContext('2d'),lam=H*.37,s=cl(p/.94);
    g.globalAlpha=1;cobre(g,W,H,1.06-.06*ss(0,1,p));
    x.globalCompositeOperation='copy';x.drawImage(sujo,0,0);x.globalCompositeOperation='destination-out';x.lineWidth=lam;x.lineJoin='round';x.lineCap='butt';x.strokeStyle='#000';
    const pts=[];for(let i=0;i<=90;i++){const u=s*i/90;pts.push(pos(u))}
    for(let i=0;i<3;i++){const q=pts.filter(a=>a.i==i);if(q.length>1){x.beginPath();q.forEach((a,j)=>x[j?'lineTo':'moveTo'](a.x*W,a.y*H));x.stroke()}}
    if(s>=1){x.globalCompositeOperation='copy';x.clearRect(0,0,W,H)}
    x.globalCompositeOperation='source-over';g.drawImage(trab,0,0);
    const P=pos(s),U=Math.min(W,H)/620,r=rnd(5);
    // gotas que ficam na beira da passada
    for(let i=0;i<26;i++){const a=pts[Math.floor(r()*pts.length)],idade=ss(0,1,(s-r()*.9)*3),X=a.x*W+(r()-.5)*40*U,Y=a.y*H+lam*.5*(r()<.75?1:-1)+idade*r()*70*U,R=(1.6+r()*4)*U*(1-ss(.93,1,p));if(R>.2&&Math.abs(X-P.x*W)>30*U){const q=g.createRadialGradient(X-R*.3,Y-R*.5,0,X,Y,R*1.2);q.addColorStop(0,'rgba(255,255,255,.95)');q.addColorStop(.5,'rgba(255,255,255,.25)');q.addColorStop(1,'rgba(40,20,0,.28)');g.fillStyle=q;g.beginPath();g.ellipse(X,Y,R,R*1.45,0,0,7);g.fill()}}
    // o rodo
    const inc=Math.sin(P.k*Math.PI)*.09*P.d+(P.k<.12||P.k>.88?.05*P.d:0);g.save();g.translate(P.x*W,P.y*H);g.rotate(inc);
    for(let i=0;i<120;i++)bol(g,P.d*(4+r()**2*34)*U,(r()-.5)*lam*1.03,(2+r()**2*11)*U,.6);
    g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=26*U;g.shadowOffsetX=-P.d*14*U;g.shadowOffsetY=16*U;
    g.fillStyle='#15181b';g.fillRect(-5*U,-lam*.5,10*U,lam);g.shadowColor='transparent';
    let m=g.createLinearGradient(-22*U*P.d,0,2*U*P.d,0);['#6d757b','#f4f7f8','#aab2b7','#e2e7e9','#5b6369'].forEach((q,i)=>m.addColorStop(i/4,q));g.fillStyle=m;g.beginPath();g.roundRect(P.d>0?-24*U:2*U,-lam*.49,22*U,lam*.98,4*U);g.fill();
    m=g.createLinearGradient(0,-17*U,0,17*U);['#3a3f43','#8a9298','#2a2e31','#0f1113'].forEach((q,i)=>m.addColorStop(i/3,q));g.fillStyle=m;g.beginPath();g.roundRect(P.d>0?-250*U:20*U,-15*U,230*U,30*U,14*U);g.fill();
    g.restore()}};

/* 2 · desenho vira foto ------------------------------------------------ */
FX.desenho=c=>shader(c,`uniform sampler2D A,B;void main(){
  vec2 u=cobre(v,1.5,vec2(.45,.7)),x=v*vec2(R.x/R.y,1.);vec3 f=texture(A,u).rgb;float s=texture(B,u).r;
  float risco=n(vec2(dot(x,vec2(.6,.8))*260.,dot(x,vec2(-.8,.6))*9.));
  float d1=x.x*.22/(R.x/R.y)*1.6+v.y*.65+(nuv(x*.45)-.5)*.5+(risco-.5)*.16;
  float s1=smoothstep(0.,.05,mix(-.2,1.45,clamp(p/.5,0.,1.))-d1);
  float gr=n(gl_FragCoord.xy*.7)*.5+n(gl_FragCoord.xy*.23)*.5;vec3 pap=vec3(.965,.953,.925)*(.955+.06*gr);
  vec3 c=pap*mix(1.,mix(.16,1.,s),s1);
  float k=mix(-.35,1.55,clamp((p-.44)/.5,0.,1.))-(v.x*.85+(nuv(x*.33+.4)-.5)*.95+(nuv(x*1.3)-.5)*.16);
  float m=smoothstep(0.,.018,k),seca=smoothstep(.0,.42,k);
  vec3 agu=pow(f,vec3(.86))*mix(.55,1.,s)*(.9+.2*gr)*1.08;agu*=1.-.34*exp(-pow(max(k,0.)/.022,2.));
  c=mix(c,mix(agu,f,seca),m);o=vec4(c+grao()*.012,1.);}`,{A:'casa',B:'lapis'});

/* 3 · uma luz acende a outra ------------------------------------------- */
FX.chama=c=>{const L=[[.755,.225,.5],[.69,.18,.6],[.735,.39,1.1],[.595,.265,.55],[.25,.165,.5],[.32,.185,.5],[.37,.105,.5],[.435,.2,1.7]],A=1024/576;
  return shader(c,`uniform sampler2D A;uniform vec4 L[8];uniform vec3 S;uniform float amb;void main(){
  vec2 u=cobre(v,1.7778,vec2(.5,.35));vec3 f=texture(A,u).rgb;float lu=dot(f,vec3(.3,.6,.1));vec2 q=u*vec2(1.7778,1.);
  vec3 c=f*vec3(.030,.052,.085)+vec3(.002,.004,.008);float luz=0.;vec3 gl=vec3(0.);
  for(int i=0;i<8;i++){vec2 e=q-L[i].xy;float d=dot(e,e),I=L[i].z*(1.+.05*sin(t*(7.+float(i))+float(i)*2.));luz+=I*L[i].w/(1.+d*13.);gl+=vec3(1.,.56,.2)*I*L[i].w*(.0016/(d+.0016)*.9+.11/(1.+d*46.));}
  vec2 e=q-S.xy;float d=dot(e,e),fl=1.+.18*sin(t*17.)+.1*sin(t*29.);luz+=S.z*.55/(1.+d*30.);
  c+=f*vec3(1.42,.90,.47)*luz*.62;c+=gl*(.35+.65*smoothstep(.1,.8,lu));
  vec2 z=e*vec2(1.,e.y>0.?1.5:.62);c+=S.z*fl*(vec3(1.,.82,.45)*exp(-dot(z,z)*9000.)*1.6+vec3(1.,.42,.1)*(.0011/(d+.0011))*.7);
  c=mix(c,f*vec3(1.08,.98,.86)+gl*.35,amb);c=c/(1.+max(c-.72,0.)*.55);o=vec4(c+grao()*.016,1.);}`,{A:'salao'},(gl,u,p)=>{
    const s=p/.84*(L.length+.6)-.6,f=new Float32Array(32);let i=cl(Math.floor(s),-1,7),k=s-i;const a=i<0?[1.04,.62]:L[i],b=L[Math.min(7,i+1)];if(i<0)k=s+1;
    const e=ss(.12,1,k),X=lerp(a[0],b[0],e),Y=lerp(a[1],b[1],e)+Math.sin(e*Math.PI)*.07;
    L.forEach((l,j)=>{f.set([l[0]*A,l[1],ss(0,.55,s-j)*(1+.5*Math.exp(-((s-j-.25)**2)*18)),l[2]],j*4)});gl.uniform4fv(u('L'),f);
    gl.uniform3f(u('S'),X*A,Y,i>=7?0:i<0?ss(0,.3,s+.6):1);gl.uniform1f(u('amb'),ss(.86,1,p)*.8)})};

/* 4 · voo sem corte ---------------------------------------------------- */
FX.voo=async c=>{const g=c.getContext('2d'),[a,b,d]=await Promise.all(['noite','sol','rosto'].map(foto));
  function cena(im,fx,fy,z,al,foco=1){const W=c.width,H=c.height,b0=Math.max(W/im.width,H/im.height),s=b0*z,w=im.width*s,h=im.height*s,w0=im.width*b0,h0=im.height*b0;
    const nx=cl(W/2-fx*w0,W-w0,0)+fx*w0,ny=cl(H/2-fy*h0,H-h0,0)+fy*h0,k=foco*(1-1/z);let X=lerp(nx,W/2,k)-fx*w,Y=lerp(ny,H/2,k)-fy*h;
    g.globalAlpha=al;g.drawImage(im,cl(X,W-w,0),cl(Y,H-h,0),w,h);g.globalAlpha=1}
  function luz(k,cor,r0){if(k<=0)return;const W=c.width,H=c.height,R=Math.hypot(W,H)*lerp(r0,1.25,k),q=g.createRadialGradient(W/2,H/2,0,W/2,H/2,R);
    q.addColorStop(0,`rgba(255,255,250,${cl(k*2.2)})`);q.addColorStop(cl(k*.8,.02,.9),`rgba(${cor},${cl(k*1.7)})`);q.addColorStop(1,`rgba(${cor},${cl((k-.45)*2.4)})`);g.globalCompositeOperation='lighter';g.fillStyle=q;g.fillRect(0,0,W,H);g.globalCompositeOperation='source-over'}
  const borrao=(im,x,y,z,v,f)=>{cena(im,x,y,z,1,f);for(let i=1;i<6;i++)cena(im,x,y,z*(1+v*i*.022),1/(i+1),f)};
  return p=>{g.imageSmoothingQuality='high';
    if(p<.43){const k=p/.43,e=k*k*(.55+.45*k),z=Math.exp(e*2.65);borrao(a,.6785,.5665,z,k*1.6);luz(ss(.70,1,k)*.80,'255,206,130',.04)}
    else if(p<.82){const k=(p-.43)/.39,e=.16*k+.84*k*k*k,z=1.04*Math.exp(e*2.9);borrao(b,.9135,.4565,z,.9*(1-ss(0,.3,k))+k*1.5);luz((1-ss(0,.34,k))*.80,'255,190,110',.2);luz(ss(.68,1,k)*.74,'255,170,84',.05)}
    else{const k=(p-.82)/.18;cena(d,.46,.30,1.0+.12*(1-(1-k)**3),1);luz((1-ss(0,.6,k))*.74,'255,176,100',.2)}}};

/* 5 · porta ------------------------------------------------------------ */
FX.porta=c=>shader(c,`uniform sampler2D A;const float D=.44,T=-.80,F=.92;
vec3 mad(vec2 q,float luz){ // q: 0..1 na folha
  float ve=n(vec2(q.x*70.+n(q*vec2(6.,3.))*5.,q.y*5.));float g=n(vec2(q.x*260.,q.y*22.));vec3 c=mix(vec3(.17,.082,.045),vec3(.33,.17,.09),ve*.75+g*.3);
  vec2 k=vec2(q.x*2.,q.y<.56?q.y/.56:(q.y-.56)/.44);k.x=fract(k.x);vec2 b=min(k-vec2(.15,q.y<.56?.10:.12),vec2(.85,q.y<.56?.93:.88)-k)*vec2(.44,q.y<.56?.96:.76);float e=min(b.x,b.y);
  float ch=smoothstep(0.,.006,e)*(1.-smoothstep(.022,.034,e));float lado=b.x<b.y?(k.x<.5?-1.:1.):(k.y<.5?1.:-1.);c*=1.+ch*lado*.55;c*=1.-.5*smoothstep(.006,0.,abs(e));c*=e>.034?1.12:1.;
  float m=length((q-vec2(.90,.53))*vec2(.88,1.72));c=mix(c,vec3(.75,.55,.28)*(1.2-m*26.),smoothstep(.034,.030,m));return c*luz;}
void main(){float ar=R.x/R.y;vec2 q=(v-.5)*vec2(ar,1.);if(ar<1.2)q*=1.12;
  float ab=smoothstep(.16,.62,p),an=ab*1.82,an1=smoothstep(.02,.18,p),and=smoothstep(.40,1.,p);and=and*and*(3.-2.*and);
  float zc=mix(1.92,-.32,and);vec3 d=normalize(vec3(q*1.16,1.));d/=d.z;vec3 col;
  vec2 dir=d.xy*mix(vec2(.60,.90),vec2(.482,.857),and)/(ar<1.2?1.13:1.)+vec2(mix(.47,.5,and),.5);vec3 f=texture(A,clamp(dir,.002,.998)).rgb;f=pow(f,vec3(.92))*mix(1.5,1.08,and);
  vec2 w=d.xy*zc;bool vao=zc<=0.||(abs(w.x)<D&&w.y>T&&w.y<F);float s=sin(an),cs=cos(an);
  if(vao){col=f;float k=(D*s+zc*cs)/(cs-d.x*s);vec3 h=vec3(d.xy*k,k-zc);float u=(h.x+D)*cs+h.z*s;
    if(k>0.&&u>0.&&u<2.*D&&h.y>T&&h.y<F){vec2 m=vec2(u/(2.*D),(h.y-T)/(F-T));float rim=smoothstep(.965,1.,m.x)*an1;col=mad(m,.62+ab*.5)*mix(vec3(.55,.68,.9),vec3(1.25,.95,.7),ab*.75);col+=vec3(1.,.72,.38)*rim*(.4+ab*1.4);
      float fr=max(smoothstep(.988,1.,m.x),max(smoothstep(.992,1.,m.y),max(smoothstep(.010,0.,m.x),smoothstep(.006,0.,m.y))));col+=vec3(1.,.78,.45)*fr*an1*2.2*(1.-ab);}}
  else{float kf=F/max(d.y,1e-4),zf=kf-zc;
    if(d.y>0.&&zf<0.){vec3 P=vec3(d.x*kf,F,zf);float tb=fract(P.z*2.6+.2);float id=floor(P.z*2.6+.2);col=mix(vec3(.050,.046,.046),vec3(.085,.070,.062),n(vec2(P.x*5.+id*7.,P.z*70.)))*(1.-.6*smoothstep(.03,0.,min(tb,1.-tb)));
      vec3 S=vec3(.16,-1.5,3.1);float a=-P.z/(S.z-P.z);vec2 h=mix(P.xy,S.xy,a);float b=.012+(-P.z)*.055;float ini=-D+2.*D*max(cs,0.)*step(0.,1.);
      float L=smoothstep(ini-b,ini+b,h.x)*smoothstep(D+b,D-b,h.x)*smoothstep(T-b,T+b,h.y);L*=smoothstep(.03,.30,ab);
      col+=vec3(1.,.66,.32)*L*(.85/(1.+P.z*P.z*.35))*(.6+.9*col.r*9.);col+=vec3(1.,.70,.36)*an1*(1.-ab*.5)*smoothstep(D+.02,D-.05,abs(P.x))*exp(P.z*14.)*1.3;}
    else{float r=nuv(w*.23);col=mix(vec3(.060,.082,.092),vec3(.105,.130,.138),r)*(.9+.2*n(w*90.));float mx=max(abs(w.x)-D,T-w.y);
      if(mx<.085&&w.y<F){float z=mx/.085;col=vec3(.17,.19,.195)*(.75+.5*smoothstep(.1,.25,z)-.35*smoothstep(.75,.95,z));col+=vec3(1.,.7,.38)*(.25*an1+ab*.9)*smoothstep(.16,0.,z);}
      else col*=1.-.45*smoothstep(.14,.085,mx);col*=1.1-.32*length(w*vec2(.45,.6));col+=vec3(1.,.62,.3)*ab*.10*exp(-max(mx,0.)*2.4);}
  }
  vec2 e=max(abs(w-vec2(0.,(T+F)*.5))-vec2(D,(F-T)*.5),0.);if(zc>0.)col+=vec3(1.,.72,.42)*ab*.20*exp(-length(e)*3.2/max(zc,.4))*(1.-and);
  col=mix(col,vec3(1.,.93,.8),.22*exp(-pow((and-.72)/.14,2.)));o=vec4(col+grao()*.018,1.);}`,{A:'praia'});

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

/* 10 · janelas --------------------------------------------------------- */
FX.janelas=async c=>{const g=c.getContext('2d'),C=9,A=7,cw=150,ch=170,mx=90,my=110,W=C*cw+mx*2,H=A*ch+my+230;let pred,jan=[],W0=0;
  const r=rnd(29);
  function monta(){pred=tela(W,H);const x=pred.getContext('2d');let q=x.createLinearGradient(0,0,W,0);q.addColorStop(0,'#2c2f3c');q.addColorStop(.6,'#383a47');q.addColorStop(1,'#22242f');x.fillStyle=q;x.fillRect(0,40,W,H);
    for(let i=0;i<16000;i++){x.fillStyle=r()<.5?'rgba(0,0,0,.05)':'rgba(190,200,230,.03)';x.fillRect(r()*W,40+r()*H,14+r()*22,5)}
    x.fillStyle='#454858';x.fillRect(-10,26,W+20,26);x.fillStyle='#1b1d27';x.fillRect(0,52,W,9);
    for(let a=0;a<A;a++){const Y=my+a*ch;x.fillStyle='rgba(0,0,0,.28)';x.fillRect(0,Y+ch-26,W,5);x.fillStyle='rgba(210,215,240,.07)';x.fillRect(0,Y+ch-30,W,4);
      for(let k=0;k<C;k++){const X=mx+k*cw+27,w=cw-54,h=ch-62;x.fillStyle='#14161f';x.fillRect(X-7,Y-7,w+14,h+14);x.fillStyle='#565a6c';x.fillRect(X-13,Y+h+6,w+26,8);x.fillStyle='rgba(0,0,0,.35)';x.fillRect(X-13,Y+h+14,w+26,5);
        q=x.createLinearGradient(X,Y,X+w,Y+h);q.addColorStop(0,'#20273a');q.addColorStop(.5,'#131824');q.addColorStop(1,'#0d1019');x.fillStyle=q;x.fillRect(X,Y,w,h);x.fillStyle='rgba(150,175,220,.07)';x.beginPath();x.moveTo(X+w*.15,Y);x.lineTo(X+w*.45,Y);x.lineTo(X+w*.2,Y+h);x.lineTo(X,Y+h);x.lineTo(X,Y+h*.6);x.fill();
        jan.push({X,Y,w,h,a,k,s:luz(w,h,r)})}}
    // térreo
    const T=my+A*ch;x.fillStyle='#1a1c25';x.fillRect(0,T,W,230);for(let k=0;k<C;k++){x.fillStyle='#10121a';x.fillRect(mx+k*cw+10,T+30,cw-20,200)}
    jan.forEach(j=>{j.o=Math.hypot((j.k-3)*1.0,(j.a-4)*1.25)*.09+r()*.24});const u=jan.filter(j=>!(j.k==6&&j.a==2)).sort((a,b)=>a.o-b.o);u.forEach((j,i)=>j.q=.03+.70*Math.pow(i/u.length,.72));jan.find(j=>j.k==6&&j.a==2).q=.86;jan.find(j=>j.k==4&&j.a==4).q=.0}
  function luz(w,h,r){const s=tela(w,h),x=s.getContext('2d'),fr=r()<.16,co=fr?['#cfe0ff','#7f9fd8','#2c3f6b']:r()<.5?['#ffe3a6','#f6ad4f','#a8551c']:['#ffd58a','#e8923a','#7e3c14'];const lx=w*(.25+r()*.5),ly=h*(.12+r()*.2);
    let q=x.createRadialGradient(lx,ly,2,lx,ly,h*1.05);co.forEach((k,i)=>q.addColorStop(i/2,k));x.fillStyle=q;x.fillRect(0,0,w,h);x.fillStyle='rgba(70,30,8,.45)';const m=r();
    if(m<.35){x.fillRect(w*.08,h*.62,w*.5,h*.38);x.fillRect(w*.66,h*.4,w*.2,h*.6);x.fillRect(w*.72,h*.22,w*.03,h*.2)}else if(m<.52){x.fillStyle='rgba(40,18,8,.8)';const px=w*(.3+r()*.4);const a=w*.092,b=h*.50;x.beginPath();x.ellipse(px,b,a*.86,a*1.12,0,0,7);x.fill();x.beginPath();x.moveTo(px-a*.42,b+a*.8);x.lineTo(px-a*.42,b+a*1.55);x.bezierCurveTo(px-a*1.2,b+a*1.8,px-a*2.3,b+a*1.8,px-a*2.45,b+a*3.1);x.lineTo(px-a*2.6,h);x.lineTo(px+a*2.6,h);x.lineTo(px+a*2.45,b+a*3.1);x.bezierCurveTo(px+a*2.3,b+a*1.8,px+a*1.2,b+a*1.8,px+a*.42,b+a*1.55);x.lineTo(px+a*.42,b+a*.8);x.fill()}else{x.fillRect(0,h*.7,w,h*.3);x.fillRect(w*.15,h*.5,w*.24,h*.22)}
    x.fillStyle='rgba(255,236,196,.9)';x.beginPath();x.moveTo(lx-9,ly+7);x.lineTo(lx-5,ly-7);x.lineTo(lx+5,ly-7);x.lineTo(lx+9,ly+7);x.fill();
    if(r()<.7){for(const l of[0,1])for(let i=0;i<5;i++){x.fillStyle=`rgba(${fr?'190,205,235':'222,150,84'},${.62-i%2*.2})`;const cwid=w*.05;x.fillRect(l?w-cwid*(i+1):cwid*i,0,cwid+.5,h)}}
    x.fillStyle='#1a1410';x.fillRect(w/2-2.5,0,5,h);x.fillRect(0,h*.33,w,4);const b=x.createLinearGradient(0,0,0,h);b.addColorStop(0,'rgba(0,0,0,.25)');b.addColorStop(.2,'rgba(0,0,0,0)');x.fillStyle=b;x.fillRect(0,0,w,h);s.cor=fr?'150,185,255':'255,160,70';return s}
  monta();const est=Array.from({length:150},()=>[r(),r()*.7,r()]);const sky=(seed,n,h0,h1)=>{const q=rnd(seed),o=[];let x=-.05;while(x<1.05){const w=.03+q()*.07;o.push([x,w,h0+q()*(h1-h0),q()]);x+=w*.98}return o},S1=sky(3,0,.16,.36),S2=sky(8,0,.10,.24);
  const mix=(a,b,k)=>`rgb(${a.map((v,i)=>Math.round(lerp(v,b[i],k))).join()})`;
  return(p,t)=>{const w=c.width,h=c.height,man=ss(.80,1,p),e=ss(.0,.74,p),J=jan.find(j=>j.k==4&&j.a==4);
    let q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,mix([7,10,24],[92,132,190],man));q.addColorStop(.55,mix([16,22,46],[238,178,142],man));q.addColorStop(1,mix([32,34,60],[255,214,150],man));g.fillStyle=q;g.fillRect(0,0,w,h);
    est.forEach(s=>{g.fillStyle=`rgba(255,255,255,${(1-man)*(.25+.6*s[2])*(.8+.2*Math.sin(t*2+s[2]*40))})`;g.fillRect(s[0]*w,s[1]*h,s[2]>.8?2:1.2,s[2]>.8?2:1.2)});
    const zf=Math.min(w/(W*1.18),h/(H*.86)),zi=h/(J.h*1.7),z=Math.exp(lerp(Math.log(zi),Math.log(w/h<1.2?w/(W*1.04):zf),e));const cx=lerp(J.X+J.w/2,W/2,e),cy=lerp(J.Y+J.h/2,H*.415,e);
    const par=(S,cor,dia,k,al)=>{g.fillStyle=mix(cor,dia,man);for(const b of S){const X=(b[0]-.5)*w*(1+k*(1-e))+w/2;g.fillRect(X,h*(1-b[2]-.05),b[1]*w*(1+k*(1-e))+1,h);if(al)for(let i=0;i<9;i++)if((b[3]*97*(i+3))%1<.35){g.save();g.fillStyle=`rgba(255,190,110,${.55*(1-man)})`;g.fillRect(X+(.15+(i%3)*.28)*b[1]*w,h*(1-b[2]-.02)+Math.floor(i/3)*h*.035,w*.004,h*.010);g.restore()}}};
    par(S1,[17,21,40],[150,130,150],.3,1);par(S2,[12,15,29],[112,98,120],.6,1);
    g.save();g.translate(w/2,h/2);g.scale(z,z);g.translate(-cx,-cy);g.drawImage(pred,0,0);if(man>0){g.globalCompositeOperation='soft-light';g.globalAlpha=man;const s=g.createLinearGradient(0,0,W,H);s.addColorStop(0,'#ffd9a8');s.addColorStop(1,'#c98f86');g.fillStyle=s;g.fillRect(0,26,W,H);g.globalAlpha=man*.35;g.globalCompositeOperation='screen';g.fillStyle='#8a5b4a';g.fillRect(0,26,W,H);g.globalAlpha=1;g.globalCompositeOperation='source-over'}
    let n=0;for(const j of jan){let k=j.q==0?1:ss(j.q,j.q+.018,p);if(k<=0)continue;if(k<1&&j.q)k*=.55+.45*Math.sin(k*18);n+=k;g.globalAlpha=k;g.drawImage(j.s,j.X,j.Y);g.globalAlpha=1;g.globalCompositeOperation='lighter';const X=j.X+j.w/2,Y=j.Y+j.h/2,R=j.w*1.35,f=g.createRadialGradient(X,Y,j.w*.3,X,Y,R);f.addColorStop(0,`rgba(${j.s.cor},${.26*k*(1-man*.75)})`);f.addColorStop(1,`rgba(${j.s.cor},0)`);g.fillStyle=f;g.fillRect(X-R,Y-R,R*2,R*2);g.globalCompositeOperation='source-over'}
    g.restore();if(man>0){const X=w*.86,Y=h*lerp(.95,.62,man),f=g.createRadialGradient(X,Y,0,X,Y,w*.55);f.addColorStop(0,`rgba(255,226,170,${.75*man})`);f.addColorStop(.12,`rgba(255,196,120,${.35*man})`);f.addColorStop(1,'rgba(255,170,90,0)');g.globalCompositeOperation='screen';g.fillStyle=f;g.fillRect(0,0,w,h);g.globalCompositeOperation='source-over'}}};
