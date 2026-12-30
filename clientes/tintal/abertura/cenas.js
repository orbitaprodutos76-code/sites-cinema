/* Orçamento: a casa se pinta conforme o formulário é preenchido. O resto do site mora em palco.js. */
{
const{lim,mix,sua,PAL,rgb,BASE,CASA,ROLO,img,abre,roda,calmo,teste}=M,D=document,$=(s,e=D)=>e.querySelector(s),$$=(s,e=D)=>[...e.querySelectorAll(s)];
const TINTAS=[...PAL,'#cbbfa8','#f4efe2'],NOMES=['Cobalt','Pine','Clay','Ochre','Sand','White'],atual=()=>window.corIdx||0,apoio=()=>atual()==3?0:3;
const pedido=window.pedido=window.pedido||{partes:new Set};
// ---- telas compartilhadas
const tela=[];function pega(k){return tela[k]||(tela[k]=(async()=>{const cv=D.createElement('canvas');cv.setAttribute('aria-hidden','true');const G=abre(cv);if(!G)throw 0;const b=window.LEVE?'leve/':'',[c,m,p,l]=await Promise.all([b+'casa.webp',b+'masc.webp',b+'partes.webp','folhas.webp'].map(img));return{cv,G,gl:G.gl,t:{C:G.tex(c,1),K:G.tex(m,1),P:G.tex(p,1),L:G.tex(l,1)}}})())}
const cenas=[];
function cena(id,k,fs,o){const sec=D.getElementById(id),pal=$('.palco',sec);o.sec=sec;o.pal=pal;o.T=0;o.p=0;
  const desiste=()=>{if(sec.classList.contains('sem'))return;sec.classList.add('sem','on');const f=D.createElement('img');f.alt='';f.src=`leve/e${id}${innerWidth/innerHeight<.8?'m':'d'}.webp`;f.className='pinta';pal.prepend(f);o.morta=1;o.reserva?.()};
  let foi=0;const comeca=async()=>{if(foi)return;foi=1;if(window.SEMVIDEO||window.FRACO&&!D.documentElement.classList.contains('passo'))return desiste();
    // no celular o formulário não abre outra tela de desenho: cor lisa e a sombra das folhas em imagem
    if(D.documentElement.classList.contains('passo')){o.morta=1;const f=D.createElement('div');f.className='som';pal.append(f);new IntersectionObserver(e=>sec.classList.toggle('on',e.at(-1).isIntersecting),{threshold:.25}).observe(sec);return}let S;try{S=await pega(k)}catch(e){return desiste()}const{cv,G,gl}=S,pg=G.prog(BASE+CASA+fs);let q=1;o.S=S;o.pg=pg;
    o.mede=()=>{o.W=pal.clientWidth;o.H=pal.clientHeight;o.vert=o.W/o.H<.8;o.E=o.vert?.72:lim(o.W/1200,.7,1.4);const d=Math.min(devicePixelRatio||1,o.vert?2.4:2,Math.sqrt(3.4e6/(o.W*o.H)))*q;o.cw=Math.round(o.W*d);o.ch=Math.round(o.H*d);o.arruma?.()};
    const prende=()=>{if(cv.parentNode!=pal){pal.prepend(cv);cv.className='pinta'}if(cv.width!=o.cw||cv.height!=o.ch){cv.width=o.cw;cv.height=o.ch}};
    o.casa=(s,cx,by)=>[cx-1358*s,by-1300*s,s];
    o.passa=dt=>{o.T+=dt;const r=sec.getBoundingClientRect(),h=innerHeight,a=calmo?(o.fixo??1):lim(-r.top/Math.max(1,r.height-h-M.sobra(sec)),0,1);o.cru=a;o.ent=lim((h-r.top)/h,0,1);o.pq=mix(o.pq||0,a,1-Math.exp(-dt*13));o.p=mix(o.p,o.pq,1-Math.exp(-dt*13));sec.classList.toggle('on',calmo||o.ent>.55);o.passo?.(dt)};
    o.pinta=()=>{prende();G.liga(pg,{...S.t,...(o.tex?.()||{})});const u=pg.u;gl.viewport(0,0,o.cw,o.ch);gl.uniform2f(u.W,o.W,o.H);gl.uniform1f(u.dpr,o.cw/o.W);gl.uniform1f(u.tm,o.T);gl.uniform1f(u.E,o.E);gl.uniform1f(u.fl,1);gl.uniform2f(u.m,.1+Math.sin(o.T*.5)*.5,Math.cos(o.T*.4)*.35);o.uni(gl,u);G.tri()};
    await G.espera(pg);o.mede();o.pronto?.();addEventListener('resize',()=>{clearTimeout(o.z);o.z=setTimeout(()=>{if(pal.clientWidth!=o.W||Math.abs(pal.clientHeight-o.H)>90)o.mede()},160)});
    if(calmo){new IntersectionObserver(e=>{if(e.at(-1).isIntersecting){o.passa(.016);o.pinta()}}).observe(sec);return}
    if(!teste){o.passa(.016);o.pinta();gl.finish();const a=roda(sec,cv,dt=>{let t=dt;while(t>1e-4){const s=Math.min(t,1/60);o.passa(s);t-=s}o.pinta()},{lento:()=>{cv.remove();desiste()}});a.mede=()=>{q=a.q;o.mede()}}
  };
  o.reveja=()=>{if(calmo&&o.pg&&!o.morta){o.passa(.016);o.pinta()}};
  if(!teste)M.depois(comeca);if(teste)comeca();else new IntersectionObserver((e,b)=>{if(e.at(-1).isIntersecting){b.disconnect();comeca()}},{rootMargin:'70%'}).observe(sec);cenas.push(o);return o}
const pos=(e,el)=>{const r=el.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};

// ============ 8. orçamento
{const FIM=`uniform vec3 cor;uniform float f,noite;uniform vec4 J;
void main(){vec2 p=vec2(gl_FragCoord.x,0.)/dpr;p.y=W.y-gl_FragCoord.y/dpr;float yg=H.y+1235.*H.z;vec3 base=cor*(.97+.06*ns(p*.004+tm*.02));vec2 v=p-J.xy;float rr=length(v),on=sin(rr*.07/E-J.z*10.)*exp(-J.z*1.7)*exp(-pow((rr-J.z*420.*E)/(120.*E),2.))*J.w;base+=on*.10;base*=1.-.10*folha(p);
vec3 col=piso(base,p);vec2 hp=(p-H.xy)/H.z,hu=huv(hp);if(dentro(hu)){vec3 k=texture(K,hu).rgb;if(k.g>.01){vec3 c=texture(C,hu).rgb;float d=f+fr(hp.x,58.,4.)-hp.y,t=smoothstep(-2.,2.,d);float e=exp(-pow((d-7.)/6.,2.)),sb=exp(-pow((d+8.)/9.,2.));c=mix(c,mix(c*(1.-.2*sb),lambri(c,cor)+e*.14,t),k.r);c+=k.b*vidro(hp)*(1.-noite);c=mix(c,vec3(1.,.80,.42)*(.75+.35*ns(hp*.02)),k.b*noite);col=mix(col,c,k.g);}
float gl=textureLod(K,hu,5.).b*noite;col+=vec3(.5,.34,.12)*gl*.5;}
col=mix(cor,col,smoothstep(0.,W.y*.22,p.y));o=vec4(col+(h1(gl_FragCoord.xy)-.5)/255.,1);}`;
const sec=D.getElementById('estimate'),fm=$('form',sec),nm=$('#nome'),tl=$('#fone'),pt=$$('[name=parte]',fm),cr=$$('[name=tom]',fm),av=$('.aviso',fm);let F=-120,J=[0,0,9,0],n0=0,foi=0,luz=0;
const conta=()=>(nm.value.trim()?1:0)+(tl.value.trim()?1:0)+(pt.some(c=>c.checked)?1:0)+(cr.some(c=>c.checked)?1:0);
let c8;const onda=e=>{if(!c8?.W)return;const r=e?.getBoundingClientRect?.(),q=c8.pal.getBoundingClientRect();J=r?[r.left+r.width/2-q.left,r.top+r.height/2-q.top,0,1]:[c8.W/2,c8.H/2,0,1]};
c8=cena('estimate',0,FIM,{fixo:1,arruma(){if(this.vert){this.s=.0001;this.cx=-9e3;this.by=9e3}else{this.s=Math.min(this.H*.66/1258,this.W*.47/1756);this.cx=this.W*.305;this.by=this.H*.955}},
  passo(dt){const n=conta();if(n!=n0){n0=n;onda(D.activeElement?.closest?.('form')?D.activeElement:null)}const al=foi?1420:[-120,390,700,980,1420][n];F=calmo?al:mix(F,al,1-Math.exp(-dt*2.1));J[2]+=dt;luz=mix(luz,foi,1-Math.exp(-dt*2))},
  uni(gl,u){gl.uniform3f(u.H,...this.casa(this.s,this.cx,this.by));const c=rgb(PAL[atual()]);this.cor=(this.cor||c).map((q,i)=>mix(q,c[i],.07));gl.uniform3fv(u.cor,this.cor);gl.uniform1f(u.f,F);gl.uniform1f(u.noite,luz);gl.uniform4fv(u.J,J)}});
// o que a pessoa fez no site já chega preenchido
let mex=0;window.pedidoMuda=()=>{if(!mex)pt.forEach((c,i)=>c.checked=pedido.partes.has(i))};const poecor=()=>{cr.forEach((c,i)=>c.checked=i==atual())};poecor();addEventListener('cor',()=>setTimeout(poecor));addEventListener('cores',()=>{poecor();if(sec.getBoundingClientRect().top>innerHeight)c8.cor=null});
pt.forEach(c=>c.onchange=()=>{mex=1;c8.reveja()});cr.forEach((c,i)=>c.onchange=()=>{dispatchEvent(new CustomEvent('cor',{detail:i}));onda(c);c8.reveja()});
fm.onsubmit=e=>{e.preventDefault();const falta=!nm.value.trim()?nm:!tl.value.trim()?tl:null;if(falta){av.textContent=falta==nm?'Tell us your name so we know who to ask for.':'Add a phone or WhatsApp number so we can reply.';falta.setAttribute('aria-invalid','true');falta.focus();return}foi=1;onda($('button[type=submit]',fm));fm.classList.add('foi');av.textContent='';$('.ok',fm).focus();$('.manda',fm).href=zap(`Hi! I'm ${nm.value.trim()}. I would like a free painting estimate.\nWhat to paint: ${pt.filter(c=>c.checked).map(c=>c.value).join(', ')||'not sure yet'}\nColor: ${cr.find(c=>c.checked)?.value||'not sure yet'}\nMy phone: ${tl.value.trim()}`);c8.reveja()};[nm,tl].forEach(i=>i.oninput=()=>{i.removeAttribute('aria-invalid');av.textContent='';c8.reveja()});$('.outra',fm).onclick=()=>{fm.classList.remove('foi');foi=0;nm.focus();c8.reveja()};window.__c8=c8}
window.__cenas=cenas;
}
