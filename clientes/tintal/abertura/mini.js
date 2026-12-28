/* Peças comuns das cenas: ajuda de WebGL, cores e o ciclo que só roda quando a cena está na tela. */
{
const lim=(v,a,b)=>v<a?a:v>b?b:v,mix=(a,b,t)=>a+(b-a)*t,sua=t=>(t=lim(t,0,1))*t*(3-2*t),PAL=['#1a3bd0','#1c5a47','#b9563a','#dfa32a'],rgb=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)/255);
const V=`#version 300 es
void main(){gl_Position=vec4(vec2(gl_VertexID==1?3:-1,gl_VertexID==2?3:-1),0,1);}`;
// pedaços de GLSL usados em mais de uma cena
const BASE=`#version 300 es
precision highp float;out vec4 o;uniform vec2 W;uniform float tm,dpr;
float h1(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*37.);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float cx(vec2 r,vec2 c,vec2 s,float k){vec2 d=abs(r-c)/s;return 1./(1.+exp((max(d.x,d.y)-1.)*k));}
vec3 tinta(vec3 c,vec3 n,vec2 m){float df=max(dot(n,normalize(vec3(-.5+m.x*.3,-.68+m.y*.15,.54))),0.);vec2 r=2.*n.z*n.xy,k=m*vec2(.20,.14);
float e=cx(r,vec2(-.42,-.62)+k,vec2(.25,.19),16.)+cx(r,vec2(.52,-.38)+k,vec2(.07,.34),12.)*.42+pow(max(-r.y,0.),2.)*.17+cx(r,vec2(.1,.8)+k,vec2(.5,.10),9.)*.17;
return c*(.56+.60*df)+pow(c,vec3(.75))*.17*(1.-n.z)+e*(.36+.9*pow(1.-n.z,3.));}
vec3 lambri(vec3 c,vec3 q){float k=clamp(dot(c,vec3(.3333))/.90,0.,1.15);return (q*pow(k,1.25)+clamp(k-.93,0.,1.)*.22)*.94+.06*k*vec3(1,.97,.9);}
`;
const img=u=>new Promise((s,n)=>{const i=new Image;i.onload=()=>s(i);i.onerror=n;i.src=(window.ATIVOS||{})[u]||u});
function abre(cv){const gl=cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'default'});if(!gl)return null;gl.bindVertexArray(gl.createVertexArray());gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);
  const par=(x,f)=>{for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,f],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);return x};
  return{gl,prog(fs){const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,V],[gl.FRAGMENT_SHADER,fs]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))console.error(gl.getShaderInfoLog(h));gl.attachShader(p,h)}gl.linkProgram(p);const u={};for(let i=0,n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i<n;i++){const a=gl.getActiveUniform(p,i);u[a.name.replace('[0]','')]=gl.getUniformLocation(p,a.name)}return{p,u}},
  tex(src,mip){const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,src);if(mip)gl.generateMipmap(gl.TEXTURE_2D);return par(x,mip?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR)},
  cru(w,h,d){const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,d);return par(x,gl.LINEAR)},
  sobe(x,src){gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,src)},
  liga(g,ts){gl.useProgram(g.p);let i=0;for(const k in ts){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,ts[k]);gl.uniform1i(g.u[k],i++)}},tri(){gl.drawArrays(gl.TRIANGLES,0,3)}}}
// ciclo com freio: baixa a nitidez se pesar e desiste se nem assim der
function roda(el,cv,quadro,{lento,calma}={}){let vis=false,ant=0,morto=false,s=0,n=0,q=1,pula=0;const ob=new IntersectionObserver(e=>{vis=e[0].isIntersecting;if(vis&&!ant&&!morto)requestAnimationFrame(f)});ob.observe(el);
  function f(t){if(morto)return;if(!vis||document.hidden){ant=0;if(vis)setTimeout(()=>requestAnimationFrame(f),400);return}if(calma?.()&&(pula^=1)){requestAnimationFrame(f);return}
    const dt=ant?lim((t-ant)/1000,.004,.05):1/60;if(ant&&!calma?.()){s+=t-ant;if(++n==24){const m=s/n;s=n=0;if(m>48&&q<=.6){morto=true;ob.disconnect();lento?.();return}if(m>24&&q>.55){q*=.78;api.q=q;api.mede?.()}}}ant=t;quadro(dt);requestAnimationFrame(f)}
  const api={q:1,mata(){morto=true;ob.disconnect()}};return api}
window.M={lim,mix,sua,PAL,rgb,BASE,img,abre,roda,calmo:matchMedia('(prefers-reduced-motion:reduce)').matches,teste:location.hash=='#teste'};
}
