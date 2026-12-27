/* ---------- efeitos vindos do vídeo (desenho 2D) ---------- */
const eo=x=>1-(1-cl(x))**4, ei=x=>cl(x)**3, eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-(-2*x+2)**3/2}, seg=(p,a,b)=>cl((p-a)/(b-a));
const mola=x=>{x=cl(x);return x>=1?1:1-Math.exp(-6.5*x)*Math.cos(13*x)};
const FO={g:'"Anton",Impact,sans-serif',l:'"Unbounded","Arial Black",sans-serif',h:'"Hanken Grotesk",Arial,sans-serif',s:'"Instrument Serif",Georgia,serif'};
const fontes=()=>Promise.all(['400 40px Anton','800 40px Unbounded','800 40px "Hanken Grotesk"','italic 400 40px "Instrument Serif"'].map(f=>document.fonts.load(f,'AÇãO').catch(()=>0)));
const dois=async(c,f)=>{await fontes();const g=c.getContext('2d');return(p,t,m)=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.filter='none';f(g,c.width,c.height,p,t,m)}};
const capa=(g,im,x,y,w,h,z=1,fx=.5,fy=.5)=>{const s=Math.max(w/im.width,h/im.height)*z,a=w/s,b=h/s;g.drawImage(im,(im.width-a)*fx,(im.height-b)*fy,a,b,x,y,w,h)};
const rr=(g,x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,Math.max(0,Math.min(r,Math.abs(w)/2,Math.abs(h)/2)))};
/* paisagens desenhadas em código: dunas de dia e de noite, e um olho */
const guarda={};
function dunas(noite,w=1600,h=900){const ch='d'+noite;if(guarda[ch])return guarda[ch];const x=tela(w,h),g=x.getContext('2d'),r=rnd(17);let q=g.createLinearGradient(0,0,0,h*.62);(noite?[['#060a24',0],['#152566',.6],['#4059b8',1]]:[['#2a6fe0',0],['#ff9a6b',.62],['#ffdf9e',1]]).forEach(a=>q.addColorStop(a[1],a[0]));g.fillStyle=q;g.fillRect(0,0,w,h);
  if(noite)for(let i=0;i<420;i++){const y=r()*h*.5;g.fillStyle=`rgba(255,255,255,${r()*.9*(1-y/(h*.55))})`;const s=r()<.08?2.6:1.3;g.fillRect(r()*w,y,s,s)}
  const sx=w*.68,sy=h*.25,R=h*.085;q=g.createRadialGradient(sx,sy,R*.8,sx,sy,h*.6);q.addColorStop(0,noite?'rgba(170,190,255,.55)':'rgba(255,244,200,.95)');q.addColorStop(.18,noite?'rgba(120,150,255,.20)':'rgba(255,205,130,.45)');q.addColorStop(1,'rgba(255,180,90,0)');g.fillStyle=q;g.fillRect(0,0,w,h);g.fillStyle=noite?'#f2f5ff':'#fff8de';g.beginPath();g.arc(sx,sy,R,0,7);g.fill();
  if(noite){g.fillStyle='rgba(140,160,220,.35)';for(const[a,b,c]of[[-.3,-.2,.2],[.25,.1,.28],[-.1,.4,.14]]){g.beginPath();g.arc(sx+a*R,sy+b*R,c*R,0,7);g.fill()}}
  const C=noite?[['#2b3c8e','#1d2a6e'],['#22307c','#131d55'],['#18235f','#0c133e'],['#0f1746','#070b28']]:[['#f7b27c','#e98b5c'],['#f0894f','#cf5a34'],['#de5c33','#a83722'],['#b83b23','#6d1c16']];
  C.forEach((c,i)=>{const b=h*(.50+i*.115),f=x=>b+Math.sin(x*(3.1-i*.35)+i*2.1)*h*(.045+i*.012)+Math.sin(x*(6.7+i)+i*1.3)*h*.016,cr=x=>f(x)+h*(.05+.05*Math.sin(x*4+i*3))+h*.09*Math.abs(Math.sin(x*2.2+i*1.7));
    g.beginPath();g.moveTo(0,h);for(let X=0;X<=w;X+=4)g.lineTo(X,f(X/w));g.lineTo(w,h);g.closePath();q=g.createLinearGradient(0,b-h*.06,0,b+h*.30);q.addColorStop(0,c[0]);q.addColorStop(1,c[1]);g.fillStyle=q;g.fill();
    g.save();g.clip();g.beginPath();g.moveTo(0,f(0));for(let X=0;X<=w;X+=4)g.lineTo(X,f(X/w));for(let X=w;X>=0;X-=4)g.lineTo(X,cr(X/w));g.closePath();q=g.createLinearGradient(0,0,w,0);q.addColorStop(0,noite?'rgba(120,150,255,.05)':'rgba(255,236,190,.08)');q.addColorStop(.68,noite?'rgba(170,190,255,.34)':'rgba(255,240,196,.55)');q.addColorStop(1,noite?'rgba(120,150,255,.10)':'rgba(255,220,170,.15)');g.fillStyle=q;g.fill();
    g.globalAlpha=.10;g.strokeStyle=noite?'#aabaff':'#5a1408';for(let k=1;k<26;k++){g.lineWidth=1.2;g.beginPath();for(let X=0;X<=w;X+=10){const u=X/w;g.lineTo(X,cr(u)+k*h*.011*(1+k*.05)+Math.sin(u*40+k*.9)*h*.0022)}g.stroke()}g.globalAlpha=1;g.restore()});
  return guarda[ch]=x}
function olho(w=1600,h=900){if(guarda.o)return guarda.o;const x=tela(w,h),g=x.getContext('2d'),r=rnd(4);g.fillStyle='#ff4a1c';g.fillRect(0,0,w,h);const cx=w/2,cy=h/2,am=()=>{g.beginPath();g.moveTo(w*.12,cy);g.bezierCurveTo(w*.30,h*.06,w*.70,h*.06,w*.88,cy);g.bezierCurveTo(w*.70,h*.94,w*.30,h*.94,w*.12,cy);g.closePath()};
  g.strokeStyle='#14130f';for(let k=0;k<5;k++){g.save();g.translate(cx,cy);g.scale(1.10+k*.11,1.12+k*.16);g.translate(-cx,-cy);am();g.lineWidth=h*.012;g.stroke();g.restore()}am();g.fillStyle='#fbf5e6';g.fill();g.save();g.clip();const R=h*.33;let q=g.createRadialGradient(cx,cy,R*.3,cx,cy,R);q.addColorStop(0,'#ffcf24');q.addColorStop(.42,'#19b0a0');q.addColorStop(1,'#1420a8');g.fillStyle=q;g.beginPath();g.arc(cx,cy,R,0,7);g.fill();
  for(let i=0;i<220;i++){const a=i/220*6.283+r()*.02,b=R*(.42+r()*.1),e=R*(.7+r()*.28);g.strokeStyle=r()<.5?'rgba(255,255,255,.35)':'rgba(5,10,60,.45)';g.lineWidth=1+r()*4;g.beginPath();g.moveTo(cx+Math.cos(a)*b,cy+Math.sin(a)*b);g.lineTo(cx+Math.cos(a)*e,cy+Math.sin(a)*e);g.stroke()}g.lineWidth=R*.07;g.strokeStyle='#14130f';g.beginPath();g.arc(cx,cy,R,0,7);g.stroke();g.fillStyle='#0a0a0c';g.beginPath();g.arc(cx,cy,R*.42,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(cx+R*.30,cy-R*.34,R*.17,0,7);g.fill();g.beginPath();g.arc(cx-R*.28,cy+R*.32,R*.07,0,7);g.fill();q=g.createLinearGradient(0,h*.1,0,h*.5);q.addColorStop(0,'rgba(40,10,0,.55)');q.addColorStop(1,'rgba(40,10,0,0)');g.fillStyle=q;g.fillRect(0,0,w,h);g.restore();am();g.lineWidth=h*.03;g.strokeStyle='#14130f';g.stroke();return guarda.o=x}

const cabe=(g,s,f,w,h)=>{g.font=f(100);const m=g.measureText(s);return Math.min(100*w/m.width,h/.74)};
const cor=(a,b,k)=>{const f=x=>[1,3,5].map(i=>parseInt(x.slice(i,i+2),16)),p=f(a),q=f(b);return`rgb(${p.map((v,i)=>Math.round(lerp(v,q[i],k)))})`};

/* texto vira página, página vira texto: mistura de contornos ------------ */
function campo(cv,W,H){ // distância até a borda, com sinal
  const d=cv.getContext('2d').getImageData(0,0,W,H).data,I=1e9,o=new Float32Array(W*H);
  const edt=inv=>{const f=new Float32Array(W*H);for(let i=0;i<W*H;i++){const a=d[i*4]/255,v=inv?1-a:a;f[i]=v>=.99?0:v<=.01?I:Math.max(0,.5-v+.0)**2+(v<.5?.25:0)}
    const lin=(n,get,set)=>{const v=new Int32Array(n),z=new Float32Array(n+1),q=new Float32Array(n);for(let i=0;i<n;i++)q[i]=get(i);let k=0;v[0]=0;z[0]=-I;z[1]=I;for(let i=1;i<n;i++){let s;do{const r=v[k];s=(q[i]-q[r]+i*i-r*r)/(i-r)/2}while(s<=z[k]&&--k>-1);k++;v[k]=i;z[k]=s;z[k+1]=I}k=0;for(let i=0;i<n;i++){while(z[k+1]<i)k++;const r=v[k];set(i,q[r]+(i-r)*(i-r))}};
    for(let x=0;x<W;x++)lin(H,i=>f[i*W+x],(i,v)=>f[i*W+x]=v);for(let y=0;y<H;y++)lin(W,i=>f[y*W+i],(i,v)=>f[y*W+i]=v);return f};
  const a=edt(0),b=edt(1);for(let i=0;i<W*H;i++)o[i]=Math.sqrt(b[i])-Math.sqrt(a[i]);return o}
FX.massa=async c=>{await fontes();const gl=pegaGL(c),ar=c.width/c.height,q0=ar>1.2,W=q0?384:288,H=q0?216:Math.round(288/ar),im=dunas(0);
  const f=(fn)=>{const x=tela(W,H),g=x.getContext('2d',{willReadFrequently:true});g.fillStyle='#000';g.fillRect(0,0,W,H);g.fillStyle='#fff';fn(g);return campo(x,W,H)};
  const pal=s=>g=>{const fn=n=>`800 ${n}px ${FO.l}`,n=cabe(g,s,fn,W*.88,H*.6);g.font=fn(n);g.textAlign='center';g.textBaseline='alphabetic';g.fillText(s,W/2,H/2+n*.36)};
  const B=q0?[[.05,.17,.53,.66],[.61,.17,.34,.30],[.61,.53,.16,.30],[.79,.53,.16,.30]]:[[.06,.13,.88,.40],[.06,.57,.42,.19],[.52,.57,.42,.19],[.06,.80,.88,.09]];
  const blo=g=>B.forEach(b=>{rr(g,b[0]*W,b[1]*H,b[2]*W,b[3]*H,H*.045);g.fill()});
  const A=[f(pal('TEXTO')),f(blo),f(pal('PÁGINA'))],D=new Float32Array(W*H*4);for(let i=0;i<W*H;i++){D[i*4]=A[0][i];D[i*4+1]=A[1][i];D[i*4+2]=A[2][i]}
  const pg=(()=>{const w=1280,h=Math.round(1280/ar),x=tela(w,h),g=x.getContext('2d');const C=['#ff4a1c','#1f35ff','#ffcf24','#0f1115'];B.forEach((b,i)=>{const X=b[0]*w-8,Y=b[1]*h-8,a=b[2]*w+16,e=b[3]*h+16;g.save();g.beginPath();g.rect(X,Y,a,e);g.clip();
      if(i==0){capa(g,im,X,Y,a,e,1.02,.3,.5);const s=g.createLinearGradient(0,Y,0,Y+e);s.addColorStop(.3,'rgba(10,5,0,0)');s.addColorStop(1,'rgba(10,5,0,.8)');g.fillStyle=s;g.fillRect(X,Y,a,e);g.fillStyle='#fff';const n=a*.092;g.font=`800 ${n}px ${FO.h}`;const yy=Y+e-n*1.75;g.fillText('O texto derreteu',X+a*.06,yy);g.fillText('e virou isto.',X+a*.06,yy+n*1.02)}
      else{g.fillStyle=C[i];g.fillRect(X,Y,a,e);g.fillStyle=i==2?'#111':'#fff';if(i==1){const n=e*(q0?.5:.4);g.font=`400 ${n}px ${FO.g}`;g.fillText('01',X+a*.09,Y+e*.62);g.font=`500 ${Math.min(24,a*.06)}px ${FO.h}`;g.fillText('forma',X+a*.09,Y+e*.82)}
        else if(i==2){g.lineWidth=h*.012;g.strokeStyle='#111';g.beginPath();g.arc(X+a/2,Y+e/2,Math.min(a,e)*.22,0,7);g.stroke();g.beginPath();g.moveTo(X+a/2,Y+e/2-Math.min(a,e)*.13);g.lineTo(X+a/2,Y+e/2);g.lineTo(X+a/2+Math.min(a,e)*.1,Y+e/2);g.stroke()}
        else{const n=Math.min(a*.17,e*.4);g.font=`800 ${n}px ${FO.h}`;g.textAlign='center';g.fillText('página',X+a/2,Y+e/2+n*.35);g.textAlign='left'}}
      g.restore()});return x})();
  const Q=programa(gl,`#version 300 es
in vec2 a;out vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}`,CAB+`uniform sampler2D S,G;uniform vec2 T;void main(){
   vec2 x=vec2(v.x*R.x/R.y,v.y);float a=smoothstep(.10,.46,p),b=smoothstep(.62,.94,p);
   float on=nuv(x*.30+vec2(0.,-t*.012))-.5;vec2 u=v;float m1=a*(1.-a)*4.,m2=b*(1.-b)*4.,m=max(m1,m2);
   u.y-=m*(on*.16+.05*sin(x.x*9.+t*1.4)*.5);u.x+=m*(nuv(x*.26+.5+t*.01)-.5)*.12;u=clamp(u,.002,.998);
   vec3 s=texture(S,u).rgb;float k1=smoothstep(0.,1.,clamp(a*1.7-.35-(v.x-.5)*.5+on*.5,0.,1.)),k2=smoothstep(0.,1.,clamp(b*1.7-.35+(v.x-.5)*.5+on*.5,0.,1.));k1=a<=0.?0.:a>=1.?1.:k1;k2=b<=0.?0.:b>=1.?1.:k2;
   float d=mix(mix(s.r,s.g,k1),s.b,k2)+m*T.y*.030;float px=T.y/R.y;float cob=smoothstep(-px*.8,px*.8,d);
   vec3 f0=mix(mix(vec3(.957,.941,.902),vec3(.925,.918,.902),a),vec3(.055,.075,.35),smoothstep(.70,.98,p));
   vec3 l=mix(vec3(1.,.29,.11),vec3(1.,.81,.14),smoothstep(.62,.9,p));vec2 e=vec2(1.5/T.x,1.5/T.y);
   #define DD(w) mix(mix(texture(S,w).r,texture(S,w).g,k1),texture(S,w).b,k2)
   vec2 g=vec2(DD(u+vec2(e.x,0.))-DD(u-vec2(e.x,0.)),DD(u+vec2(0.,e.y))-DD(u-vec2(0.,e.y)))/3.;float al=clamp(d/(T.y*.05),0.,1.);vec3 n3=normalize(vec3(-g*(1.-al),.45+al));
   float br=pow(max(dot(n3,normalize(vec3(-.45,-.7,.75))),0.),22.);vec3 q=l*(.90+.16*dot(n3,vec3(-.4,-.6,.6)))+vec3(1.,.95,.85)*br*.55*m;
   vec3 pgc=texture(G,mix(v,u,.35)).rgb;float w=smoothstep(.30,.48,p+on*.18)*(1.-smoothstep(.60,.72,p+on*.12));q=mix(q,pgc,w);
   float som=smoothstep(-T.y*.09,0.,DD(clamp(u-vec2(0.,.022),.002,.998))+m*T.y*.03)*.16;f0*=1.-som*(1.-smoothstep(.8,1.,p)*.4);;
   o=vec4(mix(f0,q,cob)+grao()*.012,1.);}`);
  gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);const l=gl.getAttribLocation(Q.P,'a');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);gl.useProgram(Q.P);
  textura(gl,0,fazRuido(),1,256);textura(gl,1,pg);gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA16F,W,H,0,gl.RGBA,gl.FLOAT,D);for(const k of[gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,k,gl.LINEAR);for(const k of[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE);
  gl.uniform1i(Q.u('N'),0);gl.uniform1i(Q.u('G'),1);gl.uniform1i(Q.u('S'),2);gl.uniform2f(Q.u('T'),W,H);
  return(p,t)=>{gl.viewport(0,0,c.width,c.height);gl.uniform2f(Q.u('R'),c.width,c.height);gl.uniform1f(Q.u('p'),p);gl.uniform1f(Q.u('t'),t%600);gl.drawArrays(gl.TRIANGLES,0,3)}};

/* carro desenhado em código: uma versão só traço, outra pintada */
function carro2D(){if(guarda.c)return guarda.c;const W=1500,H=560,mk=pint=>{const x=tela(W,H),g=x.getContext('2d');g.lineJoin=g.lineCap='round';const cor2='#17191d',corpo=()=>{g.beginPath();g.moveTo(70,405);g.bezierCurveTo(56,350,64,300,118,276);g.bezierCurveTo(240,236,360,226,452,214);g.bezierCurveTo(580,128,700,92,850,92);g.bezierCurveTo(1010,92,1120,138,1230,212);g.bezierCurveTo(1330,226,1420,250,1444,300);g.bezierCurveTo(1458,340,1452,392,1436,418);g.lineTo(1330,424);g.arc(1190,420,132,0,Math.PI,true);g.lineTo(482,430);g.arc(346,420,132,0,Math.PI,true);g.lineTo(110,424);g.bezierCurveTo(84,422,74,416,70,405);g.closePath()},
    vid=()=>{g.beginPath();g.moveTo(506,222);g.bezierCurveTo(610,146,710,118,812,116);g.lineTo(818,226);g.closePath()},vid2=()=>{g.beginPath();g.moveTo(842,116);g.bezierCurveTo(980,116,1068,150,1150,214);g.lineTo(846,226);g.closePath()};
    if(pint){g.save();g.filter='blur(12px)';g.fillStyle='rgba(20,10,10,.42)';g.beginPath();g.ellipse(765,528,650,16,0,0,7);g.fill();g.restore();corpo();let q=g.createLinearGradient(0,90,0,430);[['#ff8a6a',0],['#ff4a2a',.30],['#e3261b',.48],['#8f0f12',.72],['#4a060b',1]].forEach(a=>q.addColorStop(a[1],a[0]));g.fillStyle=q;g.fill();g.save();g.clip();q=g.createLinearGradient(0,232,0,300);q.addColorStop(0,'rgba(255,255,255,.75)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.beginPath();g.moveTo(90,300);g.bezierCurveTo(420,232,1000,236,1450,300);g.bezierCurveTo(1000,262,430,262,90,322);g.fill();q=g.createLinearGradient(0,340,0,430);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(0,0,0,.6)');g.fillStyle=q;g.fillRect(0,340,W,100);g.restore();
      for(const v of[vid,vid2]){v();q=g.createLinearGradient(500,110,1100,240);[['#0b1016',0],['#3b4c5e',.35],['#0c1117',.55],['#253240',1]].forEach(a=>q.addColorStop(a[1],a[0]));g.fillStyle=q;g.fill()}g.fillStyle='rgba(255,255,255,.18)';g.beginPath();g.moveTo(640,150);g.lineTo(700,128);g.lineTo(640,224);g.lineTo(580,224);g.fill();
      g.fillStyle='#fff6da';g.shadowColor='#ffdf9a';g.shadowBlur=40;g.beginPath();g.ellipse(1408,300,36,13,.35,0,7);g.fill();g.shadowColor='#ff2a1a';g.fillStyle='#ff5a48';rr(g,76,296,56,16,8);g.fill();g.shadowBlur=0}
    else{g.strokeStyle=cor2;g.lineWidth=6;corpo();g.stroke();g.lineWidth=3.4;vid();g.stroke();vid2();g.stroke();g.beginPath();g.ellipse(1408,300,36,13,.35,0,7);g.stroke();rr(g,76,296,56,16,8);g.stroke();g.lineWidth=2;for(let k=0;k<3;k++){g.globalAlpha=.5-.13*k;g.beginPath();g.moveTo(92,316+k*22);g.bezierCurveTo(430,250+k*24,1000,252+k*24,1446,312+k*20);g.stroke()}g.globalAlpha=1;g.setLineDash([10,9]);g.beginPath();g.moveTo(40,552-4);g.lineTo(1470,548);g.moveTo(346,240);g.lineTo(346,556);g.moveTo(1190,240);g.lineTo(1190,556);g.stroke();g.setLineDash([])}
    g.lineWidth=pint?3:3.4;g.strokeStyle=pint?'rgba(40,0,0,.6)':cor2;g.beginPath();g.moveTo(832,232);g.bezierCurveTo(826,300,828,360,842,410);g.moveTo(500,236);g.bezierCurveTo(486,300,492,330,500,372);g.stroke();rr(g,872,268,56,11,5);g.stroke();
    for(const a of[346,1190]){if(pint){let q=g.createRadialGradient(a,420,20,a,420,112);[['#5d646c',0],['#c9d0d6',.50],['#747c85',.66],['#111317',.70],['#1c1f24',1]].forEach(b=>q.addColorStop(b[1],b[0]));g.fillStyle=q;g.beginPath();g.arc(a,420,112,0,7);g.fill()}else{g.strokeStyle=cor2;g.lineWidth=5;for(const R of[112,76]){g.beginPath();g.arc(a,420,R,0,7);g.stroke()}}g.strokeStyle=pint?'#1a1d21':cor2;for(let k=0;k<10;k++){const b=k*Math.PI/5;g.lineWidth=pint?9:2.6;g.beginPath();g.moveTo(a+Math.cos(b)*16,420+Math.sin(b)*16);g.lineTo(a+Math.cos(b)*72,420+Math.sin(b)*72);g.stroke()}g.fillStyle=pint?'#e3261b':cor2;g.beginPath();g.arc(a,420,13,0,7);g.fill()}
    return x};return guarda.c=[mk(1),mk(0)]}

/* a letra estica, vira pista, o traço vira carro ------------------------ */
FX.traco=async c=>{await fontes();const[ca,cl2]=carro2D();return dois(c,(g,W,H,p)=>{
  g.fillStyle='#f3f1ec';g.fillRect(0,0,W,H);const q=W/H>1.2,f=n=>`800 ${n}px ${FO.l}`,pal='TRAÇO',n=Math.min(cabe(g,pal,f,W*.84,H*.4),H*.42);g.font=f(n);
  const larg=g.measureText(pal).width,x0=(W-larg)/2,alt=n*.73,by=H*.56,tw=g.measureText('T').width,hx=x0+tw/2,ha=n*.205,topo=by-alt,R=H*.62,
   e=eio(seg(p,.10,.42)),L1=H*1.05,L2=Math.PI/2*R,L3=W*3,tot=L1+L2+L3,s=e*(L1+L2+W*1.15);
  const pt=s=>{if(s<L1)return[0,s,Math.PI/2];if(s<L1+L2){const a=(s-L1)/R;return[R-Math.cos(a)*R,L1+Math.sin(a)*R,Math.PI/2-a]}return[R+s-L1-L2,L1+R,0]};
  // câmera: segue a ponta e assenta na reta
  const k=eio(seg(p,.14,.56)),sm=k*(L1+L2+W*.55),alvo=pt(sm),cx=alvo[0]-(W/2-hx)*eio(seg(k,0,.5)),cy=alvo[1]-(H*.70-topo)*eio(seg(k,0,.5));
  g.save();g.translate(-cx,-cy);
  g.fillStyle='#e3261b';let ax=x0;[...pal].forEach((l,i)=>{const a=eo(seg(p,.0+i*.012,.07+i*.012)),lw=g.measureText(pal.slice(0,i+1)).width-g.measureText(pal.slice(0,i)).width;if(i){g.save();g.beginPath();g.rect(ax-n*.1,topo-n*.4,lw+n*.2,n*1.6);g.clip();g.fillText(l,ax,by+(1-a)*n*1.3);g.restore()}ax+=lw});
  const a0=eo(seg(p,0,.07)),bw=tw*.93;g.fillRect(hx-bw/2*a0,topo,bw*a0,ha*.92);
  const es=lerp(ha,Math.max(3,H*.008),eio(seg(p,.14,.36)));g.translate(hx,topo);g.strokeStyle='#e3261b';g.lineWidth=es;g.lineCap='butt';g.lineJoin='round';
  const fim=Math.max(alt*eo(seg(p,.02,.09)),s);g.beginPath();g.moveTo(0,0);for(let d=0;d<=fim;d+=H*.02){const z=pt(d);g.lineTo(z[0],z[1])}const z=pt(fim);g.lineTo(z[0],z[1]);g.stroke();
  // medidas de projeto
  const me=seg(p,.26,.40)*(1-seg(p,.52,.6));if(me>0){g.globalAlpha=me;g.strokeStyle='#17191d';g.lineWidth=1;g.setLineDash([4,6]);g.beginPath();g.moveTo(R,L1);g.lineTo(R,L1+R);g.moveTo(R,L1);g.lineTo(0,L1);g.stroke();g.setLineDash([]);g.fillStyle='#17191d';g.font=`500 ${H*.028}px ${FO.h}`;g.fillText('R 620',R+H*.02,L1+R*.5);g.globalAlpha=1}
  // carro
  const cr=seg(p,.24,.56);if(cr>0){const sc=sm,v=pt(sc),w=lerp(H*.60,Math.min(W*.80,H*1.45),eio(seg(cr,.45,1))),h=w*ca.height/ca.width,fr=mola(seg(p,.58,.72))-1;
    g.save();g.translate(v[0],v[1]);g.rotate(v[2]*.92+(cr>=1?0:-.02));g.transform(1,0,-Math.sin(cr*Math.PI)*.12,1,0,0);g.translate(-w*.5,-h*.95);
    const vira=eio(seg(p,.62,.82));if(vira<1)g.drawImage(cl2,0,0,w,h);if(vira>0){g.save();g.beginPath();const bx=w*1.3*vira-w*.15;g.moveTo(-10,-10);g.lineTo(bx+w*.12,-10);g.lineTo(bx-w*.12,h+10);g.lineTo(-10,h+10);g.clip();g.drawImage(ca,0,0,w,h);g.restore();if(vira<1){g.strokeStyle='#e3261b';g.lineWidth=2;g.beginPath();g.moveTo(bx+w*.12,-10);g.lineTo(bx-w*.12,h+10);g.stroke()}}
    g.restore();
    if(cr>.1&&cr<1){g.strokeStyle='rgba(23,25,29,.35)';g.lineWidth=1.5;for(let i=0;i<7;i++){const a=pt(sc-w*(.55+i*.13)),b=pt(sc-w*(.62+i*.17));g.beginPath();const o=-h*(.12+i*.11);g.moveTo(a[0]-Math.sin(a[2])*-o*0,a[1]+o*Math.cos(a[2]));g.lineTo(b[0],b[1]+o*Math.cos(b[2]));g.stroke()}}}
  g.restore();
  // a linha engrossa e vira faixa
  const fa=eio(seg(p,.70,.86));if(fa>0){const y=H*.70,h=lerp(es,H*.31,fa);g.fillStyle='#e3261b';g.fillRect(0,y,W,h);g.save();g.beginPath();g.rect(0,y,W,h);g.clip();g.fillStyle='#fff';const m=H*.115;g.font=`400 ${m}px ${FO.g}`;const tx='DA LETRA AO TRAÇO   ·   DO TRAÇO À COISA   ·   ',l=g.measureText(tx).width;let x=-((p-.7)*W*1.5)%l;for(;x<W;x+=l)g.fillText(tx,x,y+H*.31*.5+m*.40);g.restore()}
})};

/* o nome nasce atrás do objeto e reflete no chão ------------------------ */
FX.atras=async c=>{const rd=rnd(41),cr=(n,a)=>{const o=[];for(let i=0;i<=n;i++)o.push(rd());return x=>{let v=0,m=1,f=3;for(let k=0;k<7;k++){const q=(x*f+k*7.3)%n,i=Math.floor(q),u=q-i;const e=k<2?u*u*(3-2*u):u;v+=m*(1-Math.abs(lerp(o[i],o[(i+1)%n],e)*2-1));m*=.5;f*=2.03}return v*a}};const S=[0,1,2,3].map(i=>cr(97,[.22,.20,.17,.10][i]));let W=0,H=0,L=[];
  const CO=[['#7f9fc4','#c7d3df'],['#3e6289','#8ea8bf'],['#1c3a55','#49657c'],['#0a1b29','#142c3c']];
  const prep=(w,h)=>{W=w;H=h;L=S.map((f,i)=>{const x=tela(w,h),g=x.getContext('2d'),hor=h*.66,b=[.05,-.015,-.10,-.075][i]*h;const Y=u=>hor-b-f(u*[.55,.62,.5,1.2][i]+i*.37)*h*(i==2?(.55+1.5*Math.abs(u-.5)):i==3?(.30+1.3*Math.abs(u-.48)):1);const q=g.createLinearGradient(0,h*.18,0,hor);q.addColorStop(0,CO[i][0]);q.addColorStop(1,CO[i][1]);g.fillStyle=q;g.beginPath();g.moveTo(0,hor+2);for(let X=0;X<=w;X+=2)g.lineTo(X,Math.min(hor+1,Y(X/w)));g.lineTo(w,hor+2);g.fill();
      if(i<3){g.save();g.clip();for(let X=0;X<w;X+=2){const y=Y(X/w),y2=Y((X+7)/w);const s=(y2-y);g.fillStyle=s>0?`rgba(255,238,220,${Math.min(.5,s*.035)})`:`rgba(5,18,40,${Math.min(.4,-s*.03)})`;g.beginPath();g.moveTo(X,y);g.lineTo(X+3,y);g.lineTo(X+3+(h*.10+Math.sin(X*.7)*h*.05),y+h*(.14+.07*Math.sin(X*.31)));g.lineTo(X+(h*.10+Math.sin(X*.7)*h*.05),y+h*(.14+.07*Math.sin(X*.31)));g.fill()}g.restore()}
      else{g.fillStyle='#07141e';for(let X=0;X<w;X+=3+rd()*5){const y=Y(X/w)+2,a=h*(.012+rd()*.030);if(y<hor-1){g.beginPath();g.moveTo(X-a*.22,y+2);g.lineTo(X,y-a);g.lineTo(X+a*.22,y+2);g.fill()}}}return x})};
  return dois(c,(g,w,h,p,t)=>{if(w!=W||h!=H)prep(w,h);const hor=H*.66,am=eio(p),f=n=>`800 ${n}px ${FO.l}`,s='HORIZONTE',n=Math.min(cabe(g,s,f,W*.93,H*.5),H*.36);const cena=tela(W,Math.ceil(hor)),k=cena.getContext('2d');
    let q=k.createLinearGradient(0,0,0,hor);q.addColorStop(0,cor('#0d2348','#2f7fd0',am));q.addColorStop(.6,cor('#32507e','#ffd0a0',am));q.addColorStop(1,cor('#6b7da0','#fff0d8',am));k.fillStyle=q;k.fillRect(0,0,W,hor);
    const sx=W*.70,sy=lerp(hor*.98,H*.17,eo(p));q=k.createRadialGradient(sx,sy,0,sx,sy,H*.7);q.addColorStop(0,'rgba(255,250,225,1)');q.addColorStop(.06,'rgba(255,240,200,.95)');q.addColorStop(.09,'rgba(255,205,140,.45)');q.addColorStop(1,'rgba(255,170,90,0)');k.globalAlpha=.35+.65*am;k.fillStyle=q;k.fillRect(0,0,W,hor);k.globalAlpha=1;
    const par=(i,d)=>k.drawImage(L[i],-W*.03*0+(p-.5)*-W*d-W*.03,-(H*.02),W*1.06,H*1.02);par(0,.012);par(1,.022);
    k.font=f(n);const lw=k.measureText(s).width;let x=(W-lw)/2;const base=H*.50;[...s].forEach((l,i)=>{const e=eo(seg(p,.06+Math.abs(i-4)*.022,.46+Math.abs(i-4)*.022)),m=k.measureText(l).width;q=k.createLinearGradient(0,base-n,0,base);q.addColorStop(0,'#fff');q.addColorStop(1,cor('#c9d6ea','#ffe9cf',am));k.fillStyle=q;k.fillText(l,x,base+(1-e)*n*1.5);x+=m});
    par(2,.045);q=k.createLinearGradient(0,hor-H*.13,0,hor);q.addColorStop(0,'rgba(255,240,225,0)');q.addColorStop(1,`rgba(255,236,215,${.55*am+.12})`);k.fillStyle=q;k.fillRect(0,0,W,hor);par(3,.075);
    const z=1.10-.10*eo(p);g.save();g.translate(W/2,hor);g.scale(z,z);g.translate(-W/2,-hor);g.drawImage(cena,0,0);
    // o lago devolve a cena inteira
    const hh=H-hor+4;for(let y=0;y<hh;y+=2){const u=y/hh,o=Math.sin(y*.32/(.3+u)+t*1.8)*(1+u*7)+Math.sin(y*.11-t*1.1)*(1+u*4),src=Math.max(0,hor-y*1.32-2);g.drawImage(cena,0,src,W,2,o-3,hor+y,W+6,3)}
    q=g.createLinearGradient(0,hor,0,H);q.addColorStop(0,'rgba(8,24,44,.18)');q.addColorStop(1,'rgba(6,18,36,.72)');g.fillStyle=q;g.fillRect(-W*.1,hor,W*1.2,H);g.fillStyle='rgba(255,245,230,.35)';g.fillRect(-W*.1,hor-.5,W*1.2,1.2);
    g.globalCompositeOperation='lighter';for(let i=0;i<46;i++){const u=(i*.618)%1,y=hor+u*u*(H-hor),a=(.5+.5*Math.sin(t*3+i*2.1))*am;g.fillStyle=`rgba(255,215,160,${.42*a})`;const l=W*(.006+.05*u)*(.5+.5*Math.sin(i*9));g.fillRect(sx-l/2+Math.sin(i*5.3)*W*.05*(.3+u),y,l,1+u*2)}g.globalCompositeOperation='source-over';g.restore()})};

/* o site dentro do site (mergulho sem fim) ------------------------------ */
FX.laco=async c=>{const im=dunas(1),ba=dunas(0);let W=0,H=0,P,Q;const Z=5.2;
  const reg=()=>[W*.5-W/Z/2,H*.47-H/Z/2,W/Z,H/Z];
  const pag=(w,h,b)=>{const x=tela(w,h),g=x.getContext('2d');g.scale(w/W,h/H);
    if(b){capa(g,im,0,0,W,H,1.05,.5,.3);g.fillStyle='rgba(12,8,5,.34)';g.fillRect(0,0,W,H)}else{capa(g,ba,0,0,W,H,1.05,.4,.55);g.fillStyle='rgba(30,10,0,.12)';g.fillRect(0,0,W,H)}
    const f=n=>`400 ${n}px ${FO.g}`,s=b?'DE NOVO':'OLHA AQUI',n=Math.min(cabe(g,s,f,W*.86,H*.62),H*.30);g.font=f(n);g.fillStyle=b?'#ffcf24':'#fff';g.textAlign='center';g.fillText(s,W/2,H*.47-H/Z*.72+n*.05);g.textAlign='left';
    // mesa e monitor
    const[a,e,l,k]=reg(),m=l*.028;let q=g.createLinearGradient(0,H*.72,0,H);q.addColorStop(0,b?'#3a2417':'#7a4a22');q.addColorStop(1,b?'#120a06':'#2c1708');g.fillStyle=q;g.fillRect(0,H*.735,W,H);g.fillStyle='rgba(255,220,170,.25)';g.fillRect(0,H*.735,W,2);
    g.fillStyle='rgba(0,0,0,.45)';g.beginPath();g.ellipse(W/2,H*.775,l*.52,H*.018,0,0,7);g.fill();q=g.createLinearGradient(W/2-l*.08,0,W/2+l*.08,0);q.addColorStop(0,'#77797c');q.addColorStop(.5,'#e4e5e6');q.addColorStop(1,'#6b6d70');g.fillStyle=q;g.fillRect(W/2-l*.055,e+k,l*.11,H*.765-e-k);rr(g,W/2-l*.18,H*.757,l*.36,H*.014,4);g.fill();
    g.shadowColor='rgba(0,0,0,.5)';g.shadowBlur=l*.12;g.shadowOffsetY=l*.03;g.fillStyle='#0b0c0e';rr(g,a-m,e-m,l+m*2,k+m*2.2,m*1.1);g.fill();g.shadowColor='transparent';g.shadowBlur=0;g.shadowOffsetY=0;
    // xícara e caderno
    g.fillStyle='#f2ede4';rr(g,W/2+l*.78,H*.775,l*.13,H*.05,6);g.fill();g.strokeStyle='#f2ede4';g.lineWidth=l*.018;g.beginPath();g.arc(W/2+l*.92,H*.797,l*.035,-1.3,1.5);g.stroke();g.fillStyle='#1c1c1e';g.save();g.translate(W/2-l*.95,H*.80);g.transform(1,0,-.4,.5,0,0);g.fillRect(0,0,l*.36,H*.09);g.restore();
    const hh=H*.052;g.fillStyle='rgba(255,255,255,.95)';g.font=`800 ${hh*.55}px ${FO.h}`;g.fillText('site',W*.03,H*.065);rr(g,W*.97-hh*2.9,H*.025,hh*2.9,hh,hh/2);g.fill();g.fillStyle='#111';g.font=`700 ${hh*.42}px ${FO.h}`;g.textAlign='center';g.fillText('Contato',W*.97-hh*1.45,H*.025+hh*.64);return x};
  return dois(c,(g,w,h,p)=>{if(w!=W||h!=H){W=w;H=h;const k=Math.min(2,2200/W);P=[pag(W*k|0,H*k|0,0),pag(W*k|0,H*k|0,1)]}
    const v=eio(p)*2,i=Math.floor(Math.min(v,1.9999)),u=v-i,z=Math.pow(Z,u);const[a,e,l,k]=reg(),fx=a/(1-1/Z),fy=e/(1-1/Z);
    const des=(im0,n,s)=>{g.save();g.translate(fx,fy);g.scale(s,s);g.translate(-fx,-fy);g.imageSmoothingQuality='high';g.drawImage(P[im0],0,0,W,H);g.restore()};
    for(let d=0;d<4;d++)des((i+d)%2,0,z/Math.pow(Z,d));
    const b=Math.sin(Math.min(1,u)*Math.PI)*(p>.02&&p<.98?1:0);if(b>.25)for(let r=1;r<4;r++){g.globalAlpha=.20*b;des(i%2,0,z*(1+r*.018*b));for(let d=1;d<3;d++)des((i+d)%2,0,z/Math.pow(Z,d)*(1+r*.018*b))}g.globalAlpha=1})};

/* ingresso que rasga ---------------------------------------------------- */
FX.ingresso=async c=>{const ba=dunas(0);let W=0,H=0,T;const q=()=>W/H>1.2;
  const den=(()=>{const r=rnd(12);return Array.from({length:27},(_,i)=>(i%2?1:-1)*(.35+r()*.65))})();
  const bil=()=>{const w=Math.min(W*.80,H*(q()?1.36:.98)),h=w*.42,x=tela(w+40,h+40),g=x.getContext('2d');g.translate(20,20);
    const cam=()=>{g.beginPath();const r=h*.055,m=h*.09;g.moveTo(r,0);g.lineTo(w*.74-m,0);g.arc(w*.74,0,m,Math.PI,0,true);g.lineTo(w-r,0);g.arcTo(w,0,w,r,r);g.lineTo(w,h-r);g.arcTo(w,h,w-r,h,r);g.lineTo(w*.74+m,h);g.arc(w*.74,h,m,0,Math.PI,true);g.lineTo(r,h);g.arcTo(0,h,0,h-r,r);g.lineTo(0,r);g.arcTo(0,0,r,0,r);g.closePath()};
    cam();g.save();g.clip();g.fillStyle='#f4ead6';g.fillRect(0,0,w,h);const rd=rnd(3);for(let i=0;i<5000;i++){g.fillStyle=rd()<.5?'rgba(120,90,50,.05)':'rgba(255,255,255,.10)';g.fillRect(rd()*w,rd()*h,2,1+rd()*3)}
    g.fillStyle='#ff4a1c';g.fillRect(w*.74,0,w*.3,h);g.fillStyle='#15171c';const f=n=>`400 ${n}px ${FO.g}`;let n=cabe(g,'BILHETE',f,w*.575,h*.5);g.font=f(n);g.fillText('BILHETE',w*.105,h*.24+n*.74);
    for(let i=0,y=h*.1;y<h*.9;i++){const a=2+rd()*6;g.fillRect(w*.035,y,w*.035,a*h/260);y+=(a+2+rd()*5)*h/260}
    g.fillStyle='#ff4a1c';g.fillRect(w*.105,h*.115,w*.575,h*.018);g.fillStyle='#15171c';g.font=`700 ${h*.066}px ${FO.h}`;g.fillText('vale uma passagem',w*.105,h*.88);g.textAlign='right';g.fillText('sessão única',w*.68,h*.88);g.textAlign='left';
    g.save();g.translate(w*.87,h/2);g.rotate(-Math.PI/2);g.fillStyle='#fff';g.textAlign='center';n=cabe(g,'PUXE',f,h*.62,w*.14);g.font=f(n);g.fillText('PUXE',0,n*.37);g.restore();g.textAlign='left';
    g.globalAlpha=.10;g.fillStyle='#000';g.fillRect(0,h*.497,w,1.5);g.restore();return{x,w,h}};
  return dois(c,(g,w,h,p,t)=>{if(w!=W||h!=H){W=w;H=h;T=bil()}const pu=eio(seg(p,.10,.32)),ab=ei(seg(p,.32,.62))*1.0+0,zo=eo(seg(p,.34,1)),X=W/2-T.w/2,Y=H/2-T.h/2,px=T.w*.74;
    const mund=()=>{capa(g,ba,0,0,W,H,1.9-.86*zo,.42,.62);g.fillStyle=`rgba(255,190,110,${.55*(1-zo)})`;g.fillRect(0,0,W,H)};
    // rasgo na tela inteira: o papel de fundo também abre
    const lar=pu*W*.012+ab*W*1.75,ang=pu*.05+ab*.35;
    mund();const lin=(d,s)=>{g.beginPath();const cx=X+px,am=H*.012;g.moveTo(cx+d+s*0,-H*.3);for(let i=0;i<=26;i++)g.lineTo(cx+d+den[i]*am,-H*.3+H*1.6*i/26)};
    for(const lado of[-1,1]){g.save();const pivY=lado<0?H*1.25:H*1.25;g.translate(X+px,pivY);g.rotate(lado*ang*.55);g.translate(-(X+px),-pivY);g.translate(lado*lar*.5,0);
      lin(0,lado);g.lineTo(X+px+lado*W*2,H*1.3);g.lineTo(X+px+lado*W*2,-H*.3);g.closePath();g.save();g.shadowColor='rgba(30,10,0,.55)';g.shadowBlur=40;g.shadowOffsetX=-lado*4;g.fillStyle='#15171c';g.fill();g.restore();g.save();g.clip();
      const s=g.createRadialGradient(W/2,H/2,0,W/2,H/2,W*.7);s.addColorStop(0,'#2a2e37');s.addColorStop(1,'#101216');g.fillStyle=s;g.fillRect(-W,-H,W*3,H*3);
      const en=eo(seg(p,0,.10)),fl=Math.sin(t*1.3)*H*.006*(1-pu);g.translate(W/2,H/2+fl+(1-en)*H*.7);g.rotate(-.05*(1-pu)*en+(1-en)*.25);g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=36;g.shadowOffsetY=18;g.drawImage(T.x,-T.w/2-20,-T.h/2-20);g.shadowColor='transparent';
      const co=T.w*.74-T.w/2;if(pu<=0||1){g.strokeStyle='rgba(20,20,20,.35)';g.lineWidth=2;g.setLineDash([5,7]);if(pu<.15){g.beginPath();g.moveTo(co,-T.h*.40);g.lineTo(co,T.h*.40);g.stroke()}g.setLineDash([])}g.restore();
      if(pu>.02){lin(0,lado);g.strokeStyle='#fbf6ea';g.lineWidth=Math.min(7,H*.010)*pu;g.lineJoin='round';g.stroke()}g.restore()}
    const e=eo(seg(p,.60,.82));if(e>0){const f=n=>`400 ${n}px ${FO.g}`,s='PODE ENTRAR',n=cabe(g,s,f,W*.86,H*.5);g.font=f(n);const lw=g.measureText(s).width;g.save();g.beginPath();g.rect(0,H*.40-n*.6,W,n*1.0);g.clip();g.fillStyle='#fff';let x=(W-lw)/2;[...s].forEach((l,i)=>{const a=eo(seg(p,.58+i*.010,.76+i*.010));g.fillText(l,x,H*.40+n*.36+(1-a)*n);x+=g.measureText(l).width});g.restore()}
  })};

/* letras levantam do chão e cada produto troca o mundo ------------------ */
FX.mundos=async c=>{const M=[['PESO','#ffb81c','#f0a400','#1a1206',0],['GIRO','#ff3d1f','#df2a0e','#fff0dc',1],['SALTO','#1b2cff','#101dd0','#d4ff3f',2]];
  const bola=(k,R)=>{const x=tela(R*2.2,R*2.2),g=x.getContext('2d');g.translate(R*1.1,R*1.1);return[x,g]};
  // três objetos: esfera de metal, disco de anéis, bola listrada
  const obj=(g,k,R,gi)=>{g.save();if(k==0){g.beginPath();g.arc(0,0,R,0,7);g.clip();let q=g.createLinearGradient(0,-R,0,R);[['#fdfdfc',0],['#c9ccd2',.28],['#6b6f78',.47],['#17181c',.52],['#4b3a1a',.62],['#c98d14',.80],['#ffd776',1]].forEach(a=>q.addColorStop(a[1],a[0]));g.fillStyle=q;g.fillRect(-R,-R,R*2,R*2);for(let i=0;i<4;i++){const o=((i/4+gi*.16)%1+1)%1*2-1;g.fillStyle='rgba(255,255,255,.55)';g.beginPath();g.ellipse(o*R*.9,-R*.46,R*.10*Math.sqrt(1-o*o*.9),R*.27,o*.5,0,7);g.fill();g.fillStyle='rgba(0,0,0,.30)';g.beginPath();g.ellipse(-o*R*.9,R*.10,R*.16*Math.sqrt(1-o*o*.9),R*.10,0,0,7);g.fill()}q=g.createRadialGradient(-R*.35,-R*.45,0,0,0,R);q.addColorStop(0,'rgba(255,255,255,.75)');q.addColorStop(.25,'rgba(255,255,255,0)');q.addColorStop(.8,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(0,0,0,.5)');g.fillStyle=q;g.fillRect(-R,-R,R*2,R*2)}
    else if(k==1){g.rotate(gi);for(let i=0;i<7;i++){g.fillStyle=i%2?'#fff0dc':'#15110f';g.beginPath();g.arc(Math.sin(i*1.1)*R*.045*i,0,R*(1-i*.135),0,7);g.fill()}g.rotate(-gi);const q=g.createLinearGradient(-R,-R,R,R);q.addColorStop(0,'rgba(255,255,255,.35)');q.addColorStop(.45,'rgba(255,255,255,0)');q.addColorStop(1,'rgba(0,0,0,.35)');g.fillStyle=q;g.beginPath();g.arc(0,0,R,0,7);g.fill()}
    else{g.beginPath();g.arc(0,0,R,0,7);g.clip();g.rotate(.45);g.fillStyle='#d4ff3f';g.fillRect(-R,-R,R*2,R*2);g.strokeStyle='#0d1470';for(let i=0;i<5;i++){const a=((i/5*2+gi*.32)%2+2)%2-1,x=Math.sin(a*1.57);g.lineWidth=R*.24*Math.sqrt(1-x*x)+1;g.beginPath();g.ellipse(0,0,Math.abs(x)*R,R*1.02,0,x<0?Math.PI/2:-Math.PI/2,x<0?Math.PI*1.5:Math.PI/2);g.stroke()}g.rotate(-.45);const q=g.createRadialGradient(-R*.4,-R*.5,0,-R*.1,-R*.1,R*1.15);q.addColorStop(0,'rgba(255,255,255,.85)');q.addColorStop(.22,'rgba(255,255,255,.12)');q.addColorStop(.6,'rgba(0,0,30,.05)');q.addColorStop(1,'rgba(0,0,50,.62)');g.fillStyle=q;g.fillRect(-R,-R,R*2,R*2)}g.restore()};
  return dois(c,(g,W,H,p,t)=>{const q=W/H>1.2,ch=H*.74,N=3,v=p*N*.999,i=Math.floor(v),u=v-i;
    const mundo=(k,en,sa)=>{const[s,c1,c2,ct]=M[k],f=n=>`400 ${n}px ${FO.g}`,n=Math.min(cabe(g,s,f,W*.90,H*.64),H*.80);g.fillStyle=c1;g.fillRect(0,0,W,H);let l=g.createLinearGradient(0,ch,0,H);l.addColorStop(0,c2);l.addColorStop(1,c1);g.fillStyle=l;g.fillRect(0,ch,W,H-ch);
      g.save();g.globalCompositeOperation='soft-light';g.fillStyle='rgba(255,255,255,.5)';g.beginPath();g.moveTo(W*.08,0);g.lineTo(W*.42,0);g.lineTo(W*.74,ch);g.lineTo(W*.28,ch);g.fill();g.restore();
      g.font=f(n);const lw=g.measureText(s).width;let x=(W-lw)/2;
      [...s].forEach((L,j)=>{const a=mola(seg(en,.18+j*.06,.74+j*.06))*(1-ei(seg(sa,j*.06,.6+j*.06))),m=g.measureText(L).width;if(a>.002){const alt=Math.sin(a*Math.PI/2),pro=Math.cos(a*Math.PI/2),E=n*.12;g.save();g.translate(x,ch+H*.012);for(let z=14;z>=0;z--){const d=z/14;g.save();g.translate(d*E*.34,-d*E*(.20*alt+pro));g.scale(1,Math.max(.012,alt));g.fillStyle=z?cor(ct,c1,.35+.25*d):ct;g.fillText(L,0,0);g.restore()}g.restore();
        g.save();g.globalAlpha=.20*Math.min(1,a);g.translate(x,ch+H*.016);g.scale(1,-Math.max(.01,alt)*.55);g.fillStyle=ct;g.fillText(L,0,0);g.restore()}x+=m});
      const e=eo(seg(en,0,.62)),R=Math.min(W*(q?.15:.23),H*.26),px=lerp(W+R*2,W*.5,e)-ei(sa)*(W*.5+R*2),by=ch+H*.12,pulo=k==2?Math.abs(Math.sin(seg(en,.1,1)*Math.PI*2.5))*H*.24*(1-en):0,am=k==2?1-.14*Math.exp(-((pulo/(H*.02))**2))*(1-en):1;
      g.save();g.globalAlpha=.34*(1-pulo/H*2);l=g.createRadialGradient(0,0,0,0,0,1);l.addColorStop(0,'#000');l.addColorStop(1,'rgba(0,0,0,0)');g.translate(px,by);g.scale(R*1.15,R*.16);g.fillStyle=l;g.beginPath();g.arc(0,0,1,0,7);g.fill();g.restore();
      g.save();g.translate(px,by-pulo);g.scale(2-am,am);g.translate(0,-R);obj(g,k,R,(px-W/2)/R);g.restore()};
    const tr=i<N-1?seg(u,.70,1):0,en=i==0?seg(u,0,.62):.42+.58*seg(u,0,.42);mundo(i,en,tr*.9);
    if(tr>0){const e=eio(tr),X=W*(1-e);g.save();g.beginPath();g.rect(X,0,W,H);g.clip();mundo(i+1,.42*tr,0);g.restore();const s=g.createLinearGradient(X-W*.05,0,X,0);s.addColorStop(0,'rgba(0,0,0,0)');s.addColorStop(1,'rgba(0,0,0,.28)');g.fillStyle=s;g.fillRect(X-W*.05,0,W*.05,H)}
  })};

/* papel rasgado: comum aos dois ----------------------------------------- */
const RASGO=`float fib(vec2 x){return nuv(x*.9)*.55+texture(N,x*3.7).g*.28+texture(N,x*11.).g*.17;}
vec3 papel(float d,vec2 x,vec3 cima,vec3 baixo,vec2 nr){ // d>0: papel de cima ainda inteiro
  float fr=fib(x*1.3),e2=d+(fib(x*2.1+.4)-.5)*.035;float som=smoothstep(.10,.0,-d)*.55*step(0.,-d+.001);vec3 c=baixo*(1.-smoothstep(-.07,-.0,d)*.42);
  float fibra=smoothstep(-.001,.001,d);vec3 br=vec3(.97,.955,.925)*(.80+.24*n(x*260.)*.6+.16*fr)*(1.-.18*smoothstep(.02,.0,d));br*=.92+.16*dot(nr,vec2(-.6,-.8));
  c=mix(c,br,fibra);float f2=smoothstep(.0,.003,e2-.026);c=mix(c,cima*(1.+.10*smoothstep(.06,.026,e2)*dot(nr,vec2(-.6,-.8))),f2);c*=1.-.25*smoothstep(.010,.0,abs(e2-.024))*fibra*(1.-f2);return c;}
`;
FX.rasgo=c=>{const Q=[];let ult=0;return shader(c,`uniform sampler2D A,B;uniform vec3 P[18];`+RASGO+`
float D(vec2 x){float s=0.;for(int i=0;i<18;i++){vec2 e=x-P[i].xy;s+=P[i].z*exp(-dot(e,e)*62.);}return .62-s+(fib(x*.75)-.5)*.52;}
void main(){float ar=R.x/R.y;vec2 x=vec2(v.x*ar,v.y);float d=D(x);vec2 e=vec2(.004,0.);vec2 g=normalize(vec2(D(x+e)-d,D(x+e.yx)-d)+1e-5);d*=.16;
 vec3 b=texture(A,cobre(v,1.7778,vec2(.5))).rgb;vec2 u=cobre(v,1.7778,vec2(.6,.5));vec3 c=texture(B,u).rgb;
 o=vec4(papel(d,x,c,b*1.12,-g)+grao()*.012,1.);}`,{A:olho(),B:dunas(0)},(gl,u,p,t)=>{const ar=c.width/c.height,m=c._m,a=p*Math.PI*2*1.15-.6;const X=m?m.x*ar:ar*(.5+.23*Math.cos(a)*Math.min(1,ss(0,.2,p)*1.2)),Y=m?m.y:.47+.20*Math.sin(a*1.0)*ss(0,.25,p);
    // rastro: onde a mão passou fica aberto por um tempo
    const f=new Float32Array(54);if(m){if(t-ult>.045){Q.unshift([X,Y,t]);Q.length=Math.min(18,Q.length);ult=t}Q.forEach((q,i)=>f.set([q[0],q[1],.95*Math.max(0,1-(t-q[2])/1.5)],i*3));f.set([X,Y,1.15],Math.min(17,Q.length)*3)}
    else{const en=ss(0,.12,p);for(let i=0;i<18;i++){const pp=p-i*.016;if(pp<0)continue;const b=pp*Math.PI*2*1.15-.6,r=Math.min(1,ss(0,.2,pp)*1.2);f.set([ar*(.5+.23*Math.cos(b)*r),.47+.20*Math.sin(b)*ss(0,.25,pp),en*.62*(1-i/18)+(i==0?.5*en:0)],i*3)}}
    gl.uniform3fv(u('P'),f)}).then(d=>(p,t,m)=>{c._m=m;d(p,t,m)})};
FX.dianoite=async c=>shader(c,`uniform sampler2D A,B;`+RASGO+`
float D(vec2 x,float ar){float f=mix(-.12,ar+.42,smoothstep(0.,1.,p));return x.x+(x.y-.5)*.24-f+(fib(vec2(x.x*.35,x.y*.8))-.5)*.30+(texture(N,x*1.9).g-.5)*.07;}
void main(){float ar=R.x/R.y;vec2 x=vec2(v.x*ar,v.y);float d=D(x,ar);vec2 e=vec2(.004,0.);vec2 g=normalize(vec2(D(x+e,ar)-d,D(x+e.yx,ar)-d));vec2 f=vec2(.42,.62);vec2 u=cobre(v,1.777,f);
 vec3 a=texture(A,u).rgb,b=texture(B,u).rgb;d*=.62;float le=smoothstep(.30,.03,d)*step(0.,d);vec3 cima=mix(a,texture(A,u+vec2(-.012,.006)*le).rgb,le)*(1.-.16*le*le);
 o=vec4(papel(d,x,cima,b,-g)+grao()*.012,1.);}`,{A:dunas(1),B:dunas(0)});

/* tema que escorre ------------------------------------------------------ */
FX.tema=async c=>{const im=dunas(0),in2=dunas(1);const r=rnd(8),G=Array.from({length:15},(_,i)=>[r(),.5+r()*.9,r()]);return dois(c,(g,W,H,p,t)=>{const q=W/H>1.2;
  const pg=(es)=>{const a=es?'#0e0f13':'#f6f3ec',b=es?'#f6f3ec':'#14151a',d=es?'#c8ff3d':'#2433ff';g.fillStyle=a;g.fillRect(0,0,W,H);g.fillStyle=b;const m=W*.055;g.font=`800 ${H*.045}px ${FO.h}`;g.fillText('tema',m,H*.105);g.font=`500 ${H*.032}px ${FO.h}`;
    const f=n=>`800 ${n}px ${FO.l}`,L=['Mesma','página,',es?'outro clima.':'outro dia.'],n=Math.min(cabe(g,'outro clima.',f,W*(q?.60:.88),H*.2),H*.17);g.font=f(n);L.forEach((s,i)=>g.fillText(s,m,H*.33+i*n*1.08));
    const y=H*.33+2*n*1.08+n*.75,h=Math.max(36,H*.092);rr(g,m,y,h*3.5,h,h/2);g.fillStyle=d;g.fill();g.fillStyle=es?'#111':'#fff';g.font=`800 ${h*.38}px ${FO.h}`;g.textAlign='center';g.fillText('Trocar',m+h*1.75,y+h*.635);g.textAlign='left';
    if(q){g.save();rr(g,W*.70,H*.20,W*.245,H*.68,H*.03);g.clip();capa(g,es?in2:im,W*.70,H*.20,W*.245,H*.68,1.05,.78,.5);g.restore()}else{g.save();const yy=y+h*1.5;rr(g,m,yy,W-m*2,H*.95-yy,H*.03);g.clip();capa(g,es?in2:im,m,yy,W-m*2,H*.95-yy);g.restore()}};
  // interruptor
  const vez=p<.5?0:1,u=vez?seg(p,.54,.96):seg(p,.06,.48),bx=W*.945-H*.145,by=H*.062,bw=H*.145,bh=H*.072;
  pg(vez==0?0:1);
  if(u>0){const y0=eio(u)*(H*1.62)-H*.20,cr=Math.pow(Math.sin(Math.min(1,u*1.15)*Math.PI),.7);g.save();g.beginPath();g.moveTo(-5,-9);g.lineTo(W+5,-9);const n=G.length;
      for(let x=W+5;x>=-5;x-=2){let y=0;for(let i=0;i<n;i++){const a=G[i],w=W/n*(.30+.34*a[2]),d=Math.abs(x-(i+.5)*W/n)/w;if(d<1.9){const L=H*(.05+.34*a[0]*a[1])*cr;const q=d<.62?L-w*.62*(1-Math.sqrt(Math.max(0,1-(d/.62)**2))):Math.max(0,(L-w*.62))*Math.pow(Math.max(0,1-(d-.62)/1.28),7);y=Math.max(y,q)}}g.lineTo(x,y0+y)}g.closePath();
      G.forEach((a,i)=>{const q=seg(u,.10+a[2]*.25,.62+a[2]*.2);if(q>0&&q<1&&a[0]>.35){const w=W/n*(.30+.34*a[2]),x=(i+.5)*W/n,yy=y0+H*(.05+.34*a[0]*a[1])*cr+q*q*H*.8,R=w*.42*(1-q*.3);g.moveTo(x+R,yy);g.ellipse(x,yy,R,R*(1.15+q*.6),0,0,7)}});g.save();g.shadowColor='rgba(0,0,0,.30)';g.shadowBlur=22;g.shadowOffsetY=8;g.fillStyle='#000';g.fill();g.restore();g.clip();pg(vez==0?1:0);g.restore()}
  const k=mola(vez?seg(p,.52,.62):seg(p,.03,.13)),on=vez?1-k:k;rr(g,bx,by,bw,bh,bh/2);g.fillStyle=cor('#14151a','#c8ff3d',cl(on));g.fill();const es=1+.35*Math.sin(cl(seg(p,vez?.52:.03,vez?.60:.11))*Math.PI);g.fillStyle=on>.5?'#0e0f13':'#fff';const R=bh*.38;rr(g,lerp(bx+bh*.12,bx+bw-bh*.12-R*2*es,cl(on)),by+bh*.12,R*2*es,R*2,R);g.fill()})};

/* título que deixa rastro ----------------------------------------------- */
FX.rastro=async c=>dois(c,(g,W,H,p,t)=>{const T=['ABERTURA','MOVIMENTO','RITMO','ENTREGA'],C=['#1f35ff','#ff4a1c','#0c8f5a','#ffcf24'],v=p*3.3,i=Math.min(3,Math.floor(v+.0001)),q=W/H>1.2;
  const u=cl(v-i),e=i<3?eio(seg(u,.42,1)):0;g.fillStyle=cor(C[i],C[Math.min(3,i+1)],eio(seg(u,.5,.9)));g.fillRect(0,0,W,H);const f=n=>`400 ${n}px ${FO.g}`,n=Math.min(cabe(g,'MOVIMENTO',f,W*.90,H*.6),H*.40),base=H*.5+n*.37;g.font=f(n);g.textAlign='center';g.lineJoin='round';
  for(let j=0;j<4;j++){const d=j-(i+e);if(d<-2.6||d>1.3)continue;const at=d<=0,y=base+(d>0?d*H*1.05:0),K=9,esp=n*.115;const clr=j==3?'#111':'#fff';
    if(d<0){ // vira rastro: contornos empilhados que se abrem para cima
      const a=eo(-d);for(let k=K;k>=0;k--){const yy=base-a*(n*.62+k*esp*1.25)-(-d-Math.min(1,-d))*H;g.globalAlpha=cl((1-(k/K)*.80)*(1-seg(-d,1.05,1.6)));g.lineWidth=Math.max(1,n*.007);g.strokeStyle=clr;g.save();const sy=lerp(1,.62,a*k/K);g.translate(W/2,yy);g.scale(1+.02*k*a,sy);g.strokeText(T[j],0,0);g.restore()}g.globalAlpha=1}
    else{const s=lerp(1,1.9,cl(d));g.save();g.translate(W/2,y);g.scale(1,s);g.fillStyle=clr;const le=[...T[j]],lw=g.measureText(T[j]).width;let x=-lw/2;g.textAlign='left';le.forEach((l,k)=>{const w=g.measureText(l).width;g.fillText(l,x,d*H*.10*Math.abs(k-le.length/2));x+=w});g.restore();g.textAlign='center'}}
  g.textAlign='left';g.fillStyle=i>=2&&e>.5||i==3?'#111':'#fff';g.font=`700 ${H*.036}px ${FO.h}`;g.fillText(`${i+1} de 4`,W*.05,H*.94);g.fillRect(W*.05+H*.14,H*.928,(W*.9-H*.14)*p,2)});

/* comercial em motion ---------------------------------------------------- */
FX.comercial=async c=>dois(c,(g,W,H,p,t)=>{const T=p*10,q=W/H>1.2,U=Math.min(W,H),cx=W/2,cy=H/2,f=n=>`400 ${n}px ${FO.g}`,V='#ff3d1f',N='#f6f0e2',K='#14130f',A='#2433ff',Y='#ffc21a';g.fillStyle=N;g.fillRect(0,0,W,H);
  const circ=(x,y,r,c)=>{g.fillStyle=c;g.beginPath();g.arc(x,y,Math.max(0,r),0,7);g.fill()};
  // ponto cai, amassa, vira linha, vira pílula e engole a tela
  if(T<2.1){const qd=T<.5?cy-H*.75*(1-(T/.5)**2):cy-Math.abs(Math.sin(seg(T,.5,.95)*Math.PI))*H*.14,ama=1+.6*Math.exp(-(((T-.52)/.07)**2))+.35*Math.exp(-(((T-.96)/.06)**2)),pi=eio(seg(T,1.02,1.32)),en=eio(seg(T,1.62,2.05)),r=U*.075,w=lerp(r*2*ama,U*.80,pi),h=lerp(r*2/ama,U*.22,pi)*(1-.86*Math.sin(seg(T,1.02,1.36)*Math.PI));g.fillStyle=V;rr(g,cx-lerp(w/2,W*.75,en),qd+r-lerp(h,H*.75+r,en)+(pi>0?(h/2-r)*(1-en)*pi:0)*1,lerp(w,W*1.5,en),lerp(h,H*1.6,en),lerp(h/2,10,en));g.fill();if(T>1.3){g.save();g.globalAlpha=1-seg(T,1.62,1.75);const n=U*.15;g.font=f(n);g.fillStyle=N;const s='RITMO',lw=g.measureText(s).width;let x=cx-lw/2;[...s].forEach((l,i)=>{const e=mola(seg(T,1.28+i*.03,1.62+i*.03));g.save();g.translate(x,cy+n*.37);g.scale(1,Math.max(.01,e));g.fillText(l,0,0);g.restore();x+=g.measureText(l).width});g.restore()}}
  // FORMA: letras esticam em onda e enchem a tela
  if(T>=2.05&&T<4.6){g.fillStyle=V;g.fillRect(0,0,W,H);g.font=f(100);const s='FORMA',lw=g.measureText(s).width,k=W*.95/lw,al=H*.93/74,sai=eio(seg(T,3.75,4.25));let x=W*.025;[...s].forEach((l,i)=>{const w=g.measureText(l).width*k,e=mola(seg(T,2.05+i*.06,2.75+i*.06)),on=.5+.5*Math.sin(T*5.2-i*1.05),m=lerp(1,.30+.70*on,seg(T,2.7,3.0)*(1-sai)),cima=i%2;g.save();g.translate(x,cima?H*.035:H*.965);const sy=al*e*m*(1-sai*.985);g.scale(k,sy);g.fillStyle=N;g.fillText(l,0,cima?74:0);g.restore();x+=w})
    // linhas que sobram viram grade
    }
  if(T>=4.05&&T<6.6){const e=eio(seg(T,4.05,4.5)),B=[A,Y,K,N,V],nx=q?5:3,ny=q?3:4,w=W/nx,h=H/ny,sai=seg(T,5.85,6.5);if(T>=4.3){g.fillStyle=V;g.fillRect(0,0,W,H)}for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const d=(i+j)*.05,a=eio(seg(T,4.08+d,4.5+d)),k=(i*2+j*3)%5,x=i*w,y=j*h;g.save();g.beginPath();g.rect(x,y,w+.6,h*a+.6);g.clip();g.fillStyle=B[k];g.fillRect(x,y,w+1,h+1);const c2=B[(k+2)%5],gi=eio(seg((T-4.6-d*.8)%1/.6,0,1))+Math.floor(Math.max(0,T-4.6-d*.8)),m=Math.min(w,h);g.translate(x+w/2,y+h/2);g.rotate(gi*Math.PI/2);g.fillStyle=c2;const fo=(i+j*2)%4;if(fo==0){g.beginPath();g.arc(-m/2,-m/2,m,0,Math.PI/2);g.lineTo(-m/2,-m/2);g.fill()}else if(fo==1){for(let r=3;r>0;r--){g.fillStyle=r%2?c2:B[k];g.beginPath();g.arc(0,0,m*.15*r,0,7);g.fill()}}else if(fo==2){g.beginPath();g.moveTo(-m*.5,m*.5);g.lineTo(m*.5,m*.5);g.lineTo(m*.5,-m*.5);g.fill()}else{for(let r=0;r<4;r++)g.fillRect(-m*.5+r*m*.27,-m*.5,m*.135,m)}g.restore()}
    // tudo encolhe para o centro
    if(sai>0){g.fillStyle=N;const z=eio(sai);g.beginPath();g.rect(0,0,W,H);const r=lerp(Math.hypot(W,H)*.55,U*.17,z);g.moveTo(cx+r,cy);g.arc(cx,cy,r,0,7,true);g.fill()}}
  // círculo vira olho, vira o O de MOTION e o nome se arma
  if(T>=6.5){const m=eio(seg(T,7.05,7.55)),n=Math.min(cabe(g,'MOVE',f,W*.88,H*.8),H*.92);g.font=f(n);const L=['M','O','V','E'],ws=L.map(l=>g.measureText(l).width),lw=ws.reduce((a,b)=>a+b),x0=cx-lw/2,ox=x0+ws[0]+ws[1]/2,pi=Math.exp(-(((T-6.85)/.07)**2));
    g.fillStyle=cor(N,'#2433ff',eio(seg(T,8.6,9.1)));g.fillRect(0,0,W,H);const tin=T>8.85?N:K;const X=lerp(cx,ox,m),r=U*.17,rw=lerp(r,ws[1]*.46,m),rh=lerp(r,n*.385,m)*(1-pi*.93);g.fillStyle=lerp(0,1,seg(T,8.6,8.9))>.5?Y:V;rr(g,X-rw,cy-rh,rw*2,rh*2,rw);g.fill();const ol=eio(seg(T,6.6,6.95));const mv=Math.sin(T*2.6)*.25;g.fillStyle=cor(N,'#2433ff',eio(seg(T,8.6,9.1)));rr(g,X-lerp(r*.45*ol,ws[1]*.155,m)+mv*r*.4*(1-m),cy-lerp(r*.45*ol,n*.235,m)*(1-pi),lerp(r*.9*ol,ws[1]*.31,m),lerp(r*.9*ol,n*.47,m)*(1-pi),r);g.fill();
    let x=x0;L.forEach((l,i)=>{if(i!=1){const e=mola(seg(T,7.35+i*.09,8.2+i*.09)),de=i==0?-1:1;g.save();g.beginPath();g.rect(x-2,cy-n*.40,ws[i]+4,n*.80);g.clip();g.fillStyle=tin;g.translate(x,cy+n*.37+(1-e)*n*.9*(i%2?1:-1));g.fillText(l,0,0);g.restore()}x+=ws[i]});
    if(T>8.6){const e=eo(seg(T,8.6,9.2));g.fillStyle=N;g.fillRect(cx-lw/2*e,cy+n*.46,lw*e,Math.max(3,n*.022))}}
});

/* o quadro que mostra trabalhos, cresce e vira o site ------------------- */
FX.quadro=async c=>{const im=[0,0,0,0,dunas(0)],n5=['Um','Dois','Três','Quatro','Este aqui'];return dois(c,(g,W,H,p)=>{const q=W/H>1.2;g.fillStyle='#0b0c10';g.fillRect(0,0,W,H);
  const ab=eo(seg(p,0,.10)),cr=eio(seg(p,.60,.82)),w0=q?W*.42:W*.74,h0=q?H*.50:H*.44,w=lerp(w0,W,cr),h=lerp(h0*ab,H,cr),x=(W-w)/2,y=(H-h)/2;
  g.save();g.beginPath();g.rect(x,y,w,h);g.clip();const v=seg(p,.10,.60)*4,i=Math.min(4,Math.floor(v)),u=i<4?eio(seg(v-i,.35,1)):0;
  const des=(k,dy,z)=>{if(k==4){site(lerp(.42,1,cr),x,y+dy,w,h)}else{const CC=[['#ff3d1f','#14130f'],['#2433ff','#ffc21a'],['#ffc21a','#ff3d1f'],['#14130f','#d4ff3f']][k];g.fillStyle=CC[0];g.fillRect(x,y+dy,w,h);g.save();g.beginPath();g.rect(x,y+dy,w,h);g.clip();g.translate(x+w*.62,y+dy+h*.42);g.rotate(z*3);g.fillStyle=CC[1];const m=h*.42;if(k==0){g.beginPath();g.arc(0,0,m,0,7);g.fill();g.fillStyle=CC[0];g.beginPath();g.arc(m*.2,0,m*.55,0,7);g.fill()}else if(k==1)for(let a=0;a<8;a++){g.rotate(Math.PI/4);g.beginPath();g.moveTo(0,0);g.lineTo(m*1.2,-m*.2);g.lineTo(m*1.2,m*.2);g.fill()}else if(k==2)for(let a=0;a<5;a++)g.fillRect(-m*1.1+a*m*.5,-m*1.1,m*.25,m*2.2);else{g.lineWidth=m*.13;g.strokeStyle=CC[1];for(let a=1;a<5;a++){g.beginPath();g.arc(0,0,m*.26*a,0,7);g.stroke()}}g.restore();const f=n=>`400 ${n}px ${FO.g}`,s=['UM','DOIS','TRÊS','QUATRO'][k],n=Math.min(cabe(g,s,f,w*.9,h*.5),h*.5);g.font=f(n);g.fillStyle='#fff';g.fillText(s,x+w*.05,y+dy+h*.93)}};
  function site(e,X,Y,A,B){capa(g,im[4],X,Y,A,B,1.25-.2*cr,.42,.5);const s=g.createLinearGradient(0,Y,0,Y+B);s.addColorStop(.2,'rgba(40,14,0,0)');s.addColorStop(1,'rgba(30,8,0,.72)');g.fillStyle=s;g.fillRect(X,Y,A,B);const f=n=>`800 ${n}px ${FO.l}`,n=cabe(g,'E AGORA, AQUI',f,A*.90,B*.4);g.font=f(n);g.fillStyle='#fff';const a=eo(seg(p,.50,.66));g.save();g.beginPath();g.rect(X,Y+B*.80-n*.9,A,n*1.1);g.clip();g.fillText('E AGORA, AQUI',X+A*.05,Y+B*.80+(1-a)*n);g.restore();const b=eo(seg(p,.80,.94));if(b>0){g.globalAlpha=b;const h=Math.max(36,H*.08);rr(g,X+A*.05,Y+B*.86+(1-b)*20,h*4,h,h/2);g.fillStyle='#fff';g.fill();g.fillStyle='#2a0f00';g.font=`800 ${h*.4}px ${FO.h}`;g.textAlign='center';g.fillText('continuar',X+A*.05+h*2,Y+B*.86+(1-b)*20+h*.64);g.textAlign='left';g.globalAlpha=1}}
  des(i,-u*h*.35,1.12);if(u>0){g.save();g.beginPath();g.rect(x,y+h*(1-u),w,h*u);g.clip();des(i+1,h*(1-u)*.35,1.3-.18*u);g.restore()}g.restore();
  const m=ab*(1-seg(cr,0,.35));if(m>0){g.globalAlpha=m;g.fillStyle='#f3f1ec';g.font=`700 ${H*.034}px ${FO.h}`;g.fillText(n5[u>.5?i+1:i],x,y+h+H*.058);g.textAlign='right';g.fillText(`${(u>.5?i+1:i)+1} / 5`,x+w,y+h+H*.058);g.textAlign='left';g.globalAlpha=1}})};

/* neve que vira o nome --------------------------------------------------- */
FX.neve=async c=>{const im=dunas(1);await fontes();let W=0,H=0,A=[];const r=rnd(5);const N=3400;
  const prep=(w,h)=>{W=w;H=h;const x=tela(w>>1,h>>1),g=x.getContext('2d',{willReadFrequently:true}),f=n=>`800 ${n}px ${FO.l}`,n=cabe(g,'INVERNO',f,w*.42,h*.3);g.font=f(n);g.textAlign='center';g.fillText('INVERNO',w/4,h/4+n*.36);const d=g.getImageData(0,0,w>>1,h>>1).data,P=[];for(let y=0;y<h>>1;y+=1)for(let X=0;X<w>>1;X+=1)if(d[(y*(w>>1)+X)*4+3]>120)P.push([X*2,y*2]);A=Array.from({length:N},()=>{const q=P[Math.floor(r()*P.length)]||[w/2,h/2];return{x:r()*w,y:r()*h,z:.3+r()*r()*1.7,a:r()*7,X:q[0]+r()*2,Y:q[1]+r()*2,d:r()*.25}})};
  return dois(c,(g,w,h,p,t)=>{if(w!=W||h!=H)prep(w,h);const ab=ss(.0,.2,p),som=ss(.12,.34,p)*(1-ss(.66,.92,p));capa(g,im,0,0,W,H,1.22-.16*p,.8,.5);g.fillStyle=`rgba(5,9,20,${.30+.62*som})`;g.fillRect(0,0,W,H);
    const ex=ei(seg(p,.64,.96)),U=Math.min(W,H)/560;for(const a of A){const q=t*22*a.z*U,y0=(a.y+q)%(H+20)-10,x0=a.x+Math.sin(t*.7+a.a)*18*U*a.z,e=eio(seg(p,.16+a.d,.42+a.d)),X=lerp(x0,a.X,e),Y=lerp(y0,a.Y,e),dx=a.X-W/2,dy=a.Y-H/2,k=e*ex,R=(e>.98?1.25:lerp(a.z*1.5,1.25,e))*U*(1+k*3*a.z),FX=X+dx*k*3.4*a.z+Math.sin(a.a*9)*k*W*.12,FY=Y+dy*k*3.4*a.z+Math.cos(a.a*7)*k*H*.2;g.globalAlpha=(e<.5?.35+.5*Math.min(1,a.z):.95)*(1-ex*.75);g.fillStyle='#fff';g.fillRect(FX-R,FY-R,R*2,R*2)}
    const s=ss(.44,.56,p)*(1-seg(p,.62,.68));if(s>0){g.globalAlpha=s;const f=n=>`800 ${n}px ${FO.l}`,n=cabe(g,'INVERNO',f,W*.84,H*.6);g.font=f(n);g.textAlign='center';g.fillStyle='#fff';g.shadowColor='#9fd0ff';g.shadowBlur=26*U;g.fillText('INVERNO',W/2,H/2+n*.36);g.shadowBlur=0;g.textAlign='left'}g.globalAlpha=1})};
