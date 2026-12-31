/* Esculpe o nome (ou o logo) na seda já pronta. A seda foi rendida uma vez, sem nome; aqui entram só
   o relevo, a sombra e o brilho das letras, com a mesma luz da cena. Usado pelo gerar.js. */
window.Relevo=async function({seda,normais,cena,nome,logo,grau,forca=1}){
const img=async u=>{const i=new Image;i.src=u;await i.decode();return i},[S,N,LG]=await Promise.all([img(seda),img(normais),logo?img(logo):null]);
// 1. desenho em branco e preto, dentro da caixa do letreiro
const[CW,CH]=cena.caixa,PX=230,w=Math.round(CW*PX),h=Math.round(CH*PX),c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d',{willReadFrequently:true});x.fillStyle='#fff';
if(LG){const r=LG.naturalWidth/LG.naturalHeight||1,lw=Math.min(5.3,1.75*r)*PX,lh=lw/r;x.drawImage(LG,(w-lw)/2,(h-lh)/2,lw,lh)}
else{await document.fonts.load('100px Relevo');const f=t=>{x.font=t+'px Relevo';x.letterSpacing=t*.10+'px'};f(100);const m=()=>{const q=x.measureText(nome);return q.width-parseFloat(x.letterSpacing)};let t=100*5.5*PX/m();f(t);const cap=()=>x.measureText('H').actualBoundingBoxAscent;t*=Math.min(1,1.12*PX/cap());f(t);x.textBaseline='alphabetic';x.fillText(nome,(w-m())/2,h/2+cap()/2)}
const d=x.getImageData(0,0,w,h).data,a=new Float32Array(w*h);for(let i=0;i<a.length;i++)a[i]=d[i*4+3]/255;
// 2. o pano arredonda o desenho: três amaciadas somadas
const passa=(o,r)=>{let e=o;for(let k=0;k<3;k++){const s=Math.max(1,Math.round(r*PX*.98)),t=new Float32Array(e.length),q=new Float32Array(e.length),n=2*s+1;for(let v=0;v<h;v++){let z=0;for(let u=-s;u<w;u++){if(u+s<w)z+=e[v*w+u+s];if(u-s-1>=0)z-=e[v*w+u-s-1];if(u>=0)t[v*w+u]=z/n}}for(let u=0;u<w;u++){let z=0;for(let v=-s;v<h;v++){if(v+s<h)z+=t[(v+s)*w+u];if(v-s-1>=0)z-=t[(v-s-1)*w+u];if(v>=0)q[v*w+u]=z/n}}e=q}return e};
const b1=passa(a,.024),b2=passa(a,.055),b3=passa(a,.13),H=new Float32Array(w*h);for(let i=0;i<H.length;i++)H[i]=(.55*b1[i]+.40*b2[i]+.24*b3[i])*.27*forca;
// 3. luz
const cv=document.createElement('canvas');cv.width=S.naturalWidth;cv.height=S.naturalHeight;const gl=cv.getContext('webgl2',{alpha:false,antialias:false,preserveDrawingBuffer:true});if(!gl)throw Error('sem WebGL2');gl.getExtension('OES_texture_float_linear');
const FS=`#version 300 es
precision highp float;precision highp sampler2D;out vec4 o;uniform sampler2D S,N,H;uniform vec2 R,Q;uniform mat3 M;uniform vec3 L,V;uniform vec4 G;uniform float ex;
float alt(vec2 p){vec2 u=vec2(p.x/Q.x+.5,.5-p.y/Q.y);if(u.x<0.||u.y<0.||u.x>1.||u.y>1.)return 0.;return texture(H,u).r;}
vec3 lin(vec3 c){return mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(.04045,c));}
vec3 srg(vec3 c){c=max(c,0.);return mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c));}
float esp(vec3 n,float k){return pow(max(dot(n,normalize(L+V)),0.),k);}
float h1(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*37.);}
void main(){vec2 uv=vec2(gl_FragCoord.x,R.y-gl_FragCoord.y)/R;vec3 c=lin(texture(S,uv).rgb),nb=normalize(texture(N,uv).rgb*2.-1.);nb.z=max(nb.z,.15);nb=normalize(nb);
vec3 q=M*vec3(uv,1.);vec2 p=q.xy/q.z;float e=.006,h=alt(p);vec2 g=vec2(alt(p+vec2(e,0))-alt(p-vec2(e,0)),alt(p+vec2(0,e))-alt(p-vec2(0,e)))/(2.*e);
if(length(g)>1e-4||abs(p.x)<Q.x*.6&&abs(p.y)<Q.y*.6){vec3 n=normalize(vec3(nb.xy/nb.z-g,1.));
// sombra que uma letra joga na outra e no pano, com a borda macia da luz grande
float so=0.;for(int k=0;k<7;k++){float an=float(k)*.8976;vec3 l=normalize(L+vec3(cos(an),sin(an),0.)*(k==0?0.:.11));vec2 dir=l.xy/l.z;float oc=0.;for(int i=1;i<=22;i++){float z=.018*float(i);oc=max(oc,smoothstep(.0,.055,alt(p+dir*z)-h-z));if(z>.40)break;}so+=oc;}so*=.80/7.;
float amb=.24,d0=max(dot(nb,L),0.),d1=max(dot(n,L),0.)*(1.-so);float ra=(amb+d1)/(amb+d0);vec3 tom=mix(vec3(1),vec3(1.0,.965,.95),clamp(1.-ra,0.,1.));
c=c*ra*tom+vec3(1.,.93,.88)*(.050*(esp(n,60.)*(1.-so)-esp(nb,60.))+.10*(esp(n,9.)*(1.-so)-esp(nb,9.)))*smoothstep(0.,.2,d0);}
// acabamento: preto vira café e a luz se concentra no nome
vec3 a=srg(c)*ex;a=a/(1.+max(a-.72,0.)*.55);a=pow(clamp(a,0.,1.),vec3(1.18));float dd=length((uv-G.xy)/G.zw),v=clamp(1.-pow(clamp((dd-.45)/.9,0.,1.),1.4),0.,1.);float lu=dot(a,vec3(1./3.));a=lu+(a-lu)*1.12;vec3 cf=vec3(30,23,20)/255.;a=cf+(1.-cf)*clamp(a-.035,0.,1.)*v*1.03;o=vec4(a+(h1(gl_FragCoord.xy)-.5)*.016,1);}`;
const P=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,`#version 300 es
void main(){gl_Position=vec4(vec2(gl_VertexID==1?3:-1,gl_VertexID==2?3:-1),0,1);}`],[gl.FRAGMENT_SHADER,FS]]){const s2=gl.createShader(t);gl.shaderSource(s2,s);gl.compileShader(s2);if(!gl.getShaderParameter(s2,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s2));gl.attachShader(P,s2)}gl.linkProgram(P);gl.useProgram(P);gl.bindVertexArray(gl.createVertexArray());const U=n=>gl.getUniformLocation(P,n);
const tex=(i,n,f)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());f();for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);gl.uniform1i(U(n),i)};gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);
tex(0,'S',()=>gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,S));tex(1,'N',()=>gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,N));tex(2,'H',()=>gl.texImage2D(gl.TEXTURE_2D,0,gl.R16F,w,h,0,gl.RED,gl.FLOAT,H));
// da tela para a caixa do letreiro (a câmera é levemente inclinada)
const K=cena.quad,D=[[-CW/2,CH/2],[CW/2,CH/2],[CW/2,-CH/2],[-CW/2,-CH/2]],A=[];K.forEach(([u,v],i)=>{const[X,Y]=D[i];A.push([u,v,1,0,0,0,-u*X,-v*X,X],[0,0,0,u,v,1,-u*Y,-v*Y,Y])});for(let i=0;i<8;i++){let m=i;for(let r=i;r<8;r++)if(Math.abs(A[r][i])>Math.abs(A[m][i]))m=r;[A[i],A[m]]=[A[m],A[i]];for(let r=0;r<8;r++)if(r!=i){const f=A[r][i]/A[i][i];for(let k=i;k<9;k++)A[r][k]-=f*A[i][k]}}const z=A.map((r,i)=>r[8]/r[i]);
gl.uniformMatrix3fv(U('M'),false,[z[0],z[3],z[6],z[1],z[4],z[7],z[2],z[5],1]);gl.uniform2f(U('R'),cv.width,cv.height);gl.uniform2f(U('Q'),CW,CH);gl.uniform3fv(U('L'),cena.luz);gl.uniform3fv(U('V'),cena.olho);gl.uniform4fv(U('G'),grau);gl.uniform1f(U('ex'),1.05);gl.viewport(0,0,cv.width,cv.height);gl.drawArrays(gl.TRIANGLES,0,3);return cv};
