/* Confere o que veio do cliente.js e espalha pelo site. Nenhum outro arquivo tem nome, telefone ou promessa. */
(g=>{
const C=g.CLIENTE=g.CLIENTE||{},txt=v=>String(v??'').trim(),letras=v=>txt(v).normalize('NFD').replace(/[^A-Za-z0-9]/g,'').toUpperCase();
C.completo=txt(C.completo)||txt(C.curto)||'Your Company';
// a abertura aguenta de 2 a 9 letras; passou disso, usa a primeira palavra que couber no nome
{const c=letras(C.curto),serve=v=>v.length>1&&v.length<10;C.cortou=!serve(c);C.curto=serve(c)?c:C.completo.split(/\s+/).map(letras).find(serve)||(c||letras(C.completo)).slice(0,9)||'PAINT'}
C.cidade=txt(C.cidade);C.logo=txt(C.logo);C.fone=txt(C.fone);
C.promessas=(Array.isArray(C.promessas)?C.promessas:[]).map(txt).filter(Boolean).slice(0,5);
{let n=txt(C.whatsapp).replace(/\D/g,'');if(n.length==10)n='1'+n;C.whatsapp=n}
C.amostra=!C.fone||/555\D*01\d\d$/.test(C.fone);// número 555-01xx é fictício
C.tel=C.fone?'tel:'+(/^\+/.test(C.fone)?'+':'+1')+C.fone.replace(/\D/g,'').replace(/^1(?=\d{10}$)/,/^\+/.test(C.fone)?'1':''):'';
C.titulo=C.completo+' | House painting, inside and out';
C.descricao=`House painting${C.cidade?' in '+C.cidade:''}, inside and out. Pick a color, watch the house change and ask for a free estimate. Demo site by Cinematic Sites.`;
C.aviso='A demo site by Cinematic Sites. '+(C.amostra?'The company, the phone and the promises are samples.':`Sample made for ${C.completo}, not its official website. The promises are examples.`);
C.icone='data:image/svg+xml,'+encodeURIComponent("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>"+(C.curto[0]=='T'?"<path fill='#1a3bd0' d='M3 4h26v9h-3v9a2.500 2.500 0 0 1-5 0v-9h-2v14a3 3 0 0 1-6 0V13h-3v4a2 2 0 0 1-4 0v-4H3z'/>":`<g fill='#1a3bd0'><text x='16' y='25' text-anchor='middle' font-family='Archivo,Arial Black,Arial,sans-serif' font-weight='900' font-size='29'>${C.curto[0]}</text><rect x='14' y='22' width='4' height='9' rx='2'/></g>`)+'</svg>');
if(!g.document)return;
const D=g.document;D.title=C.titulo;const meta=(s,v)=>D.querySelector(s)?.setAttribute('content',v);
meta('meta[name=description]',C.descricao);meta('meta[property="og:title"]',C.completo+' | Your house, in a new color.');D.querySelector('link[rel=icon]')?.setAttribute('href',C.icone);
g.zap=t=>`https://wa.me/${C.whatsapp}?text=${encodeURIComponent(t)}`;
g.vesteCliente=()=>{
  D.querySelectorAll('[data-marca]').forEach(e=>{e.textContent='';if(C.logo){const i=D.createElement('img');i.alt=C.completo;i.src=C.logo;i.onerror=()=>e.textContent=C.completo;e.append(i)}else e.textContent=C.completo;if(e.dataset.marca=='rodape'&&C.cidade){const s=D.createElement('small');s.textContent=C.cidade;e.append(s)}});
  // nome comprido encolhe até caber no menu; se nem assim, usa duas linhas
  {const b=D.querySelector('nav [data-marca]'),cabe=()=>{let t=19;b.classList.remove('duas');b.style.fontSize='';const passa=()=>b.scrollWidth>b.clientWidth+1;while(t>14&&passa())b.style.fontSize=--t+'px';if(passa())b.classList.add('duas')};cabe();D.fonts?.ready.then(cabe);g.addEventListener('resize',cabe)}
  D.querySelector('.quali').replaceChildren(...C.promessas.map(p=>{const l=D.createElement('li');l.textContent=p;return l}));
  D.querySelector('[data-aviso]').textContent=C.aviso;
  D.querySelectorAll('.liga').forEach(a=>{if(!C.tel){a.remove();return}a.href=C.tel;if(!a.classList.contains('tel'))a.textContent=C.fone+(C.amostra?' (sample number)':'')});
  D.querySelector('.z').href=g.zap('Hi! I saw your website and would like a free painting estimate.');
  if(g.GERADO&&g.GERADO.nome!=C.curto)console.error(`O nome mudou para ${C.curto}, mas o vídeo e as imagens ainda são de ${g.GERADO.nome}. Rode: node gerar.js`);
};
})(typeof window=='undefined'?globalThis:window);
