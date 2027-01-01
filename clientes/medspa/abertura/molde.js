/* Confere o que veio do cliente.js e espalha pelo site. Nenhum outro arquivo tem nome, telefone ou promessa. */
(g=>{
const C=g.CLIENTE=g.CLIENTE||{},txt=v=>String(v??'').trim(),lista=(v,n)=>(Array.isArray(v)?v:[]).filter(Boolean).slice(0,n);
const PRONTOS={
  facials:['fotos/facials.webp','Cleansing, masks and massage, chosen after we look at your skin.','Aesthetician brushing a clay mask onto a client'],
  laser:['fotos/laser.webp','Light-based care for tone and texture, planned over several visits.','Handheld light device on a client\u2019s cheek'],
  injectables:['fotos/injectables.webp','Small, careful doses, with room to say no. You should still look like you.','Fine needle beside a client\u2019s brow'],
  body:['fotos/body.webp','Massage and care for everything below the neck.','Therapist massaging a client\u2019s shoulders']};
C.completo=txt(C.completo)||txt(C.curto)||'Your Med Spa';
C.cortou=txt(C.curto).length>14;C.curto=(txt(C.curto)||C.completo).toUpperCase();if(C.curto.length>14)C.curto=C.curto.slice(0,14).replace(/\s+\S*$/,'').trim()||C.curto.slice(0,14);
C.cidade=txt(C.cidade);C.logo=txt(C.logo);C.logoNaCapa=!!(C.logoNaCapa&&C.logo);C.fone=txt(C.fone);C.promessas=lista(C.promessas,5).map(txt);
C.tratamentos=lista(C.tratamentos,5).map(t=>{const o=typeof t=='string'?{nome:t}:t,p=PRONTOS[txt(o.nome).toLowerCase()]||['fotos/outro.webp','Ask us how it works and whether it suits your skin.',''];return{nome:txt(o.nome),foto:txt(o.foto)||p[0],texto:txt(o.texto)||p[1],alt:o.foto?'':p[2]}}).filter(t=>t.nome);
{let n=txt(C.whatsapp).replace(/\D/g,'');if(n.length==10)n='1'+n;C.whatsapp=n}
C.amostra=!C.fone||/555\D*01\d\d$/.test(C.fone);// número 555-01xx é fictício
{const d=C.fone.replace(/\D/g,'');C.tel=d?'tel:+'+(/^\+/.test(C.fone)?d:'1'+d.replace(/^1(?=\d{10}$)/,'')):''}
{const n=C.tratamentos.map((t,i)=>i?t.nome.toLowerCase():t.nome);C.frase=`${n.slice(0,-1).join(', ')} and ${n.at(-1)}${C.cidade?' in '+C.cidade:''}, by appointment.`}
C.titulo=C.completo+' | Your skin, in its best light';
C.descricao=`${C.frase} Demo site by Cinematic Sites.`;
C.aviso='A demo site by Cinematic Sites. '+(C.amostra?'The company, the phone and the promises are samples.':`Sample made for ${C.completo}, not its official website. The promises are examples.`)+' Photos are stock models, not clients. Treatments vary by person. Consultation required.';
if(!g.document)return;
const D=g.document,cria=(t,o)=>Object.assign(D.createElement(t),o),todos=(s,f)=>D.querySelectorAll(s).forEach(f);
D.title=C.titulo;const meta=(s,v)=>D.querySelector(s)?.setAttribute('content',v);meta('meta[name=description]',C.descricao);meta('meta[property="og:title"]',C.titulo);
g.zap=t=>`https://wa.me/${C.whatsapp}?text=${encodeURIComponent(t)}`;
/* O nome da capa enche a largura, com qualquer número de letras, e a base dele passa atrás da cabeça. */
g.ajustaCapa=()=>{
  const c=D.querySelector('#capa'),n=D.querySelector('#nome'),i=c.querySelector('img');if(!i.naturalWidth)return;
  const W=c.clientWidth,H=c.clientHeight,pe=W/H<=4/5,m=pe?18:W*.04,alt=i.naturalHeight*Math.max(W/i.naturalWidth,H/i.naturalHeight),sobra=alt-H;
  const teto=pe?60:84,dentro=alt*(pe?.022:.05),acento=!C.logoNaCapa&&/[\u00C0-\u00DD]/.test(C.curto)?1.36:1;
  let cab=alt*(pe?.292:.286)-sobra*(pe?0:.2),h;// cab = altura da cabeça na tela
  if(C.logoNaCapa){const l=n.firstChild;if(!l.naturalWidth)return;h=(W-2*m)*l.naturalHeight/l.naturalWidth}else{n.style.fontSize='100px';h=(W-2*m)/n.firstChild.offsetWidth*70}
  h=Math.min(h,pe?H*.2:(cab+dentro-teto)/acento);const entra=Math.min(.24*h,dentro);
  if(pe){const sobe=Math.min(sobra,Math.max(0,cab+entra-h*acento-teto));cab-=sobe;c.style.setProperty('--y',(sobra>1?sobe/sobra*100:0)+'%')}// tela baixa: a foto sobe para o texto não cobrir o rosto
  if(C.logoNaCapa)n.firstChild.style.height=h+'px';else n.style.fontSize=h/.7+'px';
  n.style.top=Math.max(cab+entra-h,teto)+'px';n.style.height=h+'px';c.classList.add('ok')};
g.vesteCliente=()=>{
  todos('[data-marca]',e=>{e.textContent='';if(C.logo){const i=cria('img',{alt:C.completo,src:C.logo});i.onerror=()=>e.textContent=C.completo;e.append(i)}else e.textContent=C.completo});
  todos('[data-nome]',e=>{if(C.logoNaCapa&&e.id=='nome'){const i=cria('img',{alt:'',src:C.logo});i.onload=g.ajustaCapa;e.replaceChildren(i)}else e.replaceChildren(cria('span',{textContent:C.curto}))});
  todos('[data-aviso]',e=>e.textContent=C.aviso);todos('[data-frase]',e=>e.textContent=C.frase);
  todos('[data-promessas]',e=>e.replaceChildren(...C.promessas.map(t=>cria('li',{textContent:t}))));
  todos('.liga',a=>{if(!C.tel)return a.remove();a.href=C.tel;a.textContent='Call '+C.fone+(C.amostra?' (sample)':'')});
  const L=D.querySelector('#lista'),F=D.querySelector('#fotos');
  C.tratamentos.forEach((t,i)=>{
    const b=cria('button',{type:'button',textContent:t.nome}),p=cria('p',{textContent:t.texto}),li=cria('li',{}),f=cria('img',{src:t.foto,alt:t.alt,width:1000,height:1250,loading:i?'lazy':'eager'});
    const liga=()=>{[...L.children].forEach((x,k)=>{x.classList.toggle('on',k==i);x.firstChild.setAttribute('aria-expanded',k==i)});[...F.children].forEach((x,k)=>x.classList.toggle('on',k==i))};
    b.onclick=liga;b.onmouseenter=()=>matchMedia('(hover:hover)').matches&&liga();b.onfocus=liga;li.append(b,p);L.append(li);F.append(f);if(!i)liga()});
  const grupo=(s,v)=>{const e=D.querySelector(s);v.forEach(t=>{const l=cria('label',{}),r=cria('input',{type:'radio',name:e.id,value:t});l.append(r,cria('span',{textContent:t}));e.append(l)})};
  grupo('#oque',[...C.tratamentos.map(t=>t.nome),'Not sure yet']);grupo('#quando',['Morning','Afternoon','Evening']);
  const fm=D.querySelector('#pedido'),bt=fm.querySelector('.b'),v=n=>fm.elements[n].value,muda=()=>{const q=v('oque'),h=v('quando');bt.href=g.zap(`Hi, ${C.completo}. I would like to book ${!q||q=='Not sure yet'?'a first visit':'a visit for '+q.toLowerCase()}${h?', in the '+h.toLowerCase():''}. What times do you have?`)};
  fm.onchange=muda;muda();
  g.ajustaCapa();addEventListener('resize',g.ajustaCapa);D.fonts?.ready.then(g.ajustaCapa);D.querySelector('#capa img').addEventListener('load',g.ajustaCapa);
  const rod=()=>{const e=D.querySelector('#fim span'),p=e.parentNode;p.style.fontSize='100px';p.style.fontSize=Math.min((p.clientWidth-4)/e.offsetWidth*100,innerWidth*.26)+'px'};rod();addEventListener('resize',rod);D.fonts?.ready.then(rod);
  const fx=D.querySelector('#fixo');const o=new IntersectionObserver(e=>{for(const x of e)x.target.v=x.isIntersecting;fx.classList.toggle('on',!D.querySelector('#capa').v&&!D.querySelector('#agenda').v)});o.observe(D.querySelector('#capa'));o.observe(D.querySelector('#agenda'))
};
})(typeof window=='undefined'?globalThis:window);
