/* Confere o que veio do cliente.js e espalha pelo site. Nenhum outro arquivo tem nome, telefone ou promessa. */
(g=>{
const C=g.CLIENTE=g.CLIENTE||{},txt=v=>String(v??'').trim(),letras=v=>txt(v).normalize('NFD').replace(/[^A-Za-z0-9]/g,'').toUpperCase(),lista=(v,n)=>(Array.isArray(v)?v:[]).map(txt).filter(Boolean).slice(0,n);
C.completo=txt(C.completo)||txt(C.curto)||'Your Med Spa';
{const c=letras(C.curto),serve=v=>v.length>1&&v.length<10;C.cortou=!serve(c);C.curto=serve(c)?c:C.completo.split(/\s+/).map(letras).find(serve)||(c||letras(C.completo)).slice(0,9)||'MEDSPA'}
C.cidade=txt(C.cidade);C.logo=txt(C.logo);C.logoNaSeda=!!(C.logoNaSeda&&C.logo);C.fone=txt(C.fone);C.promessas=lista(C.promessas,5);C.tratamentos=lista(C.tratamentos,4);
{let n=txt(C.whatsapp).replace(/\D/g,'');if(n.length==10)n='1'+n;C.whatsapp=n}
C.amostra=!C.fone||/555\D*01\d\d$/.test(C.fone);// número 555-01xx é fictício
{const d=C.fone.replace(/\D/g,'');C.tel=d?'tel:+'+(/^\+/.test(C.fone)?d:'1'+d.replace(/^1(?=\d{10}$)/,'')):''}
C.marca=C.logoNaSeda?'logo:'+C.logo:C.curto;// o que está esculpido na seda
C.titulo=C.completo+' | Quiet luxury for your skin';
C.descricao=`Med spa${C.cidade?' in '+C.cidade:''}. Private rooms, unhurried visits and a plan made for you. Demo site by Cinematic Sites.`;
C.aviso='A demo site by Cinematic Sites. '+(C.amostra?'The company, the phone and the promises are samples.':`Sample made for ${C.completo}, not its official website. The promises are examples.`)+' Treatments vary by person. Consultation required.';
if(!g.document)return;
const D=g.document;D.title=C.titulo;const meta=(s,v)=>D.querySelector(s)?.setAttribute('content',v);meta('meta[name=description]',C.descricao);meta('meta[property="og:title"]',C.titulo);
g.zap=t=>`https://wa.me/${C.whatsapp}?text=${encodeURIComponent(t)}`;
g.vesteCliente=()=>{
  D.querySelectorAll('[data-marca]').forEach(e=>{e.textContent='';if(C.logo){const i=D.createElement('img');i.alt=C.completo;i.src=C.logo;i.onerror=()=>e.textContent=C.completo;e.append(i)}else e.textContent=C.completo;if(e.dataset.marca=='rodape'&&C.cidade){const s=D.createElement('small');s.textContent=C.cidade;e.append(s)}});
  D.querySelectorAll('[data-aviso]').forEach(e=>e.textContent=C.aviso);D.querySelectorAll('[data-tratamentos]').forEach(e=>e.replaceChildren(...C.tratamentos.map(t=>{const s=D.createElement('span');s.textContent=t;return s})));
  D.querySelectorAll('.liga').forEach(a=>{if(!C.tel)return a.remove();a.href=C.tel;a.textContent=C.fone+(C.amostra?' (sample number)':'')});
  if(g.GERADO&&g.GERADO.marca!=C.marca)console.error(`O nome mudou para ${C.marca}, mas a seda ainda está esculpida com ${g.GERADO.marca}. Rode: node gerar.js`);
};
})(typeof window=='undefined'?globalThis:window);
