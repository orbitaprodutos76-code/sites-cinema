/* =====================================================================
   DADOS DA EMPRESA — é só isto que muda de um cliente para outro.
   Depois de trocar, rode:  node montar.mjs
   Campo vazio ('' , [] ou null) faz o bloco inteiro sumir da página.
   ===================================================================== */
const EMPRESA = {
  nome: 'Guincho 24h',
  logo: '',                        // ex.: 'img/logo.svg' (vazio = nome em texto)
  telefone: '(62) 90000-0000',     // número falso de propósito
  whatsapp: '5562900000000',       // 55 + DDD + número, só dígitos
  cidade: 'Goiânia',
  uf: 'GO',
  cidades: ['Goiânia', 'Aparecida de Goiânia', 'Trindade', 'Senador Canedo', 'Goianira', 'Anápolis'],
  minutos: null,                   // ex.: 30 (só preencha se for verdade)
  servicos: ['reboque', 'bateria', 'pneu', 'moto'],
  pagamentos: ['Pix', 'cartão', 'dinheiro'],
  seguradoras: [],                 // só as que o cliente atende de fato
  avaliacoes: [],                  // reais: { nome: '', texto: '' }
  endereco: '',
  corPrincipal: '#FFB400',
  corApoio: '#0B1226',
  fotos: {
    abertura: 'img/abertura', resgate: 'img/resgate',
    estrada: 'img/estrada', detalhe: 'img/detalhe', casa: 'img/casa',
    bateria: '', pneu: '', moto: '' // ex.: 'img/bateria.jpg'
  }
};

/* ---------------------------------------------------------------------
   Daqui para baixo não precisa mexer.
   MOLDES: cada função devolve o HTML de um trecho marcado no index.html.
   O montar.mjs grava esses trechos no arquivo; assim a página inteira
   funciona sem JavaScript. Se alguém trocar os dados e esquecer de rodar
   o montar.mjs, o próprio navegador refaz os trechos.
   --------------------------------------------------------------------- */
const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const lista = (v, e = 'e') => v.length < 2 ? v.join('') : v.slice(0, -1).join(', ') + ` ${e} ` + v[v.length - 1];
const tel = E => 'tel:+55' + E.telefone.replace(/\D/g, '');
const zap = (E, msg) => `https://wa.me/${E.whatsapp.replace(/\D/g, '')}?text=${encodeURIComponent(msg)}`;
const PEDIDO = 'Olá! Meu carro parou e preciso de um guincho.';
const FALSO = /9?0000-?0000$/;

const rgb = h => { h = h.replace('#', ''); if (h.length === 3) h = h.replace(/./g, '$&$&'); return [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)); };
const brilho = h => { const [r, g, b] = rgb(h).map(v => (v /= 255) <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * r + .7152 * g + .0722 * b; };
const contraste = (a, b) => { const [x, y] = [brilho(a), brilho(b)].sort((m, n) => n - m); return (x + .05) / (y + .05); };
const tintaSobre = c => contraste(c, '#ffffff') >= contraste(c, '#0a0f1f') ? '#ffffff' : '#0a0f1f';

const icone = {
  fone: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.4 0 .7-.2 1l-2.3 2.2Z"/></svg>',
  zap: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2Zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3.1.8.8-3-.2-.3A8.2 8.2 0 1 1 12 20.200Zm4.500-6.100c-.2-.1-1.500-.700-1.700-.800-.2-.1-.4-.1-.6.1l-.8 1c-.1.200-.3.200-.500.100a6.700 6.700 0 0 1-3.300-2.900c-.3-.4.2-.4.700-1.300.1-.2 0-.3 0-.500l-.800-1.800c-.2-.500-.4-.400-.6-.400h-.5c-.2 0-.5.1-.7.300-.8.800-1.100 1.800-1 2.800.2 1.300.9 2.500 1.700 3.500a10.500 10.500 0 0 0 4.200 3.300c1.900.7 2.600.7 3.500.5.700-.1 1.700-.700 1.900-1.400.2-.6.2-1.200.2-1.300-.1-.1-.3-.2-.5-.300Z"/></svg>',
  pino: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7.500 7.500 0 0 0-7.500 7.500C4.500 15 12 22 12 22s7.500-7 7.500-12.500A7.500 7.500 0 0 0 12 2Zm0 10.200a2.700 2.700 0 1 1 0-5.400 2.700 2.700 0 0 1 0 5.400Z"/></svg>'
};
const LARGA = '(min-width:700px) and (min-aspect-ratio:1/1)';
const botaoLigar = (E, txt = 'Ligar agora') => `<a class="botao ligar" href="${tel(E)}">${icone.fone}<span>${txt}</span></a>`;
const botaoZap = (E, msg = PEDIDO) => `<a class="botao zap" href="${zap(E, msg)}" target="_blank" rel="noopener">${icone.zap}<span>WhatsApp</span></a>`;
const botaoLocal = E => `<a class="botao local" data-local href="${zap(E, PEDIDO + ' Estou em: ')}" target="_blank" rel="noopener">${icone.pino}<span aria-live="polite">Enviar minha localização</span></a>`;
const marca = E => `<a class="marca letra" href="#inicio">${E.logo ? `<img src="${esc(E.logo)}" alt="${esc(E.nome)}" height="40">` : esc(E.nome)}</a>`;

const foto = (f, t, alt) => { const g = t.g || t.m, n = t.g ? 'g' : 'm'; return `<picture class="plana"><source media="${LARGA}" srcset="${f}-${n}.avif" type="image/avif" width="${g[0]}" height="${g[1]}"><source media="${LARGA}" srcset="${f}-${n}.webp" type="image/webp" width="${g[0]}" height="${g[1]}"><source srcset="${f}-p.avif" type="image/avif"><img src="${f}-p.webp" width="${t.p[0]}" height="${t.p[1]}" loading="lazy" decoding="async" alt="${alt}"></picture>`; };
const SERVICOS = {
  reboque: { nome: 'Reboque', frase: 'Quebrou, bateu ou não anda mais.', pedido: 'Olá! Preciso de reboque. Meu carro não anda. Estou em: ' },
  bateria: { nome: 'Bateria', frase: 'O carro não liga de jeito nenhum.', pedido: 'Olá! Meu carro não liga, acho que é a bateria. Estou em: ' },
  pneu: { nome: 'Pneu', frase: 'Furou e você não consegue trocar.', pedido: 'Olá! Furou o pneu do meu carro e preciso de ajuda. Estou em: ' },
  moto: { nome: 'Moto', frase: 'Não liga ou caiu. Vai em cima do guincho.', pedido: 'Olá! Preciso de guincho para uma moto. Estou em: ' }
};

const MOLDES = {
  cabeca: (E, site = '') => {
    const t = `${E.nome} em ${E.cidade}, ${E.uf}: guincho 24 horas`;
    const d = `Carro parou em ${E.cidade} ou região? Guincho 24 horas, preço combinado antes de sair. Ligue ${E.telefone} ou chame no WhatsApp.`;
    const ld = { '@context': 'https://schema.org', '@type': 'AutomotiveBusiness', name: E.nome, telephone: E.telefone, areaServed: E.cidades.length ? E.cidades : [E.cidade], openingHours: 'Mo-Su 00:00-23:59', address: { '@type': 'PostalAddress', ...(E.endereco && { streetAddress: E.endereco }), addressLocality: E.cidade, addressRegion: E.uf, addressCountry: 'BR' } };
    return `<title>${esc(t)}</title>
<meta name="description" content="${esc(d)}">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR">
<meta property="og:title" content="${esc(t)}"><meta property="og:description" content="${esc(d)}"><meta property="og:image" content="${site}img/og.jpg">${site ? `<meta property="og:url" content="${site}"><link rel="canonical" href="${site}">` : ''}
<meta name="theme-color" content="#05163a">${FALSO.test(E.telefone) ? '\n<meta name="robots" content="noindex">' : ''}
<script type="application/ld+json">${JSON.stringify(ld).replace(/</g, '\\u003c')}</script>`;
  },
  cores: E => `<style>:root{--cor:${E.corPrincipal};--sobre-cor:${tintaSobre(E.corPrincipal)};--apoio:${E.corApoio};--sobre-apoio:${tintaSobre(E.corApoio)};--anel:${contraste(E.corPrincipal, '#05163a') < 3 ? 'rgba(255,255,255,.5)' : 'transparent'}}</style>`,
  topo: E => `<header class="topo${E.nome.length + E.cidade.length > 24 ? ' longo' : ''}">${marca(E)}<nav aria-label="Principal">${E.servicos.length ? '<a href="#servicos">Serviços</a>' : ''}${E.cidades.length ? '<a href="#onde">Onde atende</a>' : ''}<a href="#duvidas">Dúvidas</a></nav><span>${esc(E.cidade)}, ${esc(E.uf)}</span><a class="disca" href="${tel(E)}">${icone.fone}${esc(E.telefone)}</a></header>`,
  chamada: E => `<h1><span style="--d:.55s">Parou?</span> <span style="--d:.8s">A gente</span> <span style="--d:1.05s">busca.</span></h1><p>Guincho 24 horas em ${esc(E.cidade)} e região. <span>Preço combinado antes de sair.</span></p>`,
  palco: E => { const f = E.fotos.abertura; return `<div class="palco" data-fx="${f}"><picture><source media="${LARGA}" srcset="${f}-g.avif" type="image/avif" width="1920" height="1080"><source media="${LARGA}" srcset="${f}-g.webp" type="image/webp" width="1920" height="1080"><source srcset="${f}-m.avif" type="image/avif"><img src="${f}-m.webp" width="1080" height="1350" fetchpriority="high" alt="Guincho plataforma branco com o giroflex aceso, parado no asfalto molhado à noite"></picture><div class="escuro"></div></div>`; },
  acoes: E => `<div class="acoes">${botaoLigar(E)}${botaoZap(E)}${botaoLocal(E)}</div>`,

  indo: E => { const f = E.fotos.abertura; return `<section class="indo" id="como">
<h2>Chamou, a&nbsp;gente vai.</h2>
<div class="chega"><div class="carro-chega"><picture><source media="${LARGA}" srcset="${f}-x.avif" type="image/avif"><source srcset="${f}-m.avif" type="image/avif"><img src="${f}-m.webp" width="1080" height="1350" loading="lazy" alt="O guincho chegando de perto, com os faróis e as luzes âmbar refletidos no asfalto molhado"></picture></div></div>
<ol class="passos">
<li><h3>Você chama</h3><p>Ligue ou mande mensagem. Se não souber onde está, envie a localização.</p></li>
<li><h3>A gente combina o preço</h3><p>Você aprova o valor antes da saída.</p></li>
<li><h3>Seu carro sai dali</h3><p>${E.minutos ? `O guincho chega em cerca de ${esc(E.minutos)} minutos e leva` : 'O guincho leva'} para casa, para a oficina ou para onde você pedir.</p></li>
</ol></section>`; },

  resgate: E => { const f = E.fotos.resgate; return `<section class="resgate"><div class="cena"><h2>Seu carro sobe com cuidado.</h2>
<div class="trilho" data-camadas="${f}">${foto(f, { p: [640, 711], m: [1080, 1200] }, 'Carro sendo puxado para cima da plataforma do guincho, de madrugada')}</div></div></section>`; },

  servicos: E => !E.servicos.length ? '' : `<section class="servicos" id="servicos"><h2>O que aconteceu?</h2>
<ul class="letreiro">${E.servicos.map(s => { const v = typeof s === 'string' ? { foto: E.fotos[s], ...SERVICOS[s] } : s; return `
<li><a href="${zap(E, v.pedido)}" target="_blank" rel="noopener">${v.foto ? `<img src="${esc(v.foto)}" alt="" loading="lazy" width="1200" height="750">` : ''}<span class="letra">${esc(v.nome)}</span><small>${esc(v.frase)}</small><span class="pedir">${icone.zap}Chamar</span></a></li>`; }).join('')}
</ul></section>`,

  estrada: E => { const f = E.fotos.estrada; return `<section class="estrada"><div class="cena"><div class="fala"><h2>O preço vem antes da viagem.</h2><p>Você diz onde está e para onde o carro vai. A gente responde com o valor fechado.</p></div>
<div class="trilho" data-camadas="${f}">${foto(f, { p: [640, 800], g: [1920, 1280] }, 'Guincho rodando na estrada ao nascer do sol, com o carro preso na plataforma')}</div></div></section>`; },

  onde: E => {
    const b = [], li = v => v.map(x => `<li>${esc(x)}</li>`).join('');
    if (E.cidades.length) b.push(`<div><h2>Onde a gente busca</h2><ul class="nomes cidades">${li(E.cidades)}</ul><a class="vai" href="${zap(E, 'Olá! Vocês atendem na minha cidade? Estou em: ')}" target="_blank" rel="noopener">Está em outro lugar? Pergunte</a></div>`);
    if (E.fotos.detalhe && E.cidades.length) b.push(`<figure class="cinta"><picture><source srcset="${E.fotos.detalhe}.avif" type="image/avif"><img src="${E.fotos.detalhe}.webp" width="900" height="1038" loading="lazy" decoding="async" alt="Carro preso na plataforma do guincho com cintas laranja, com o sol nascendo atrás dos morros"></picture></figure>`);
    if (E.pagamentos.length) b.push(`<div class="paga"><h2>Como você paga</h2><ul class="nomes">${li(E.pagamentos.map(p => p.replace(/^./, c => c.toUpperCase())))}${E.seguradoras.length ? `<li class="seguro">Atende também pelo seguro: ${esc(lista(E.seguradoras))}.</li>` : ''}</ul></div>`);
    if (E.avaliacoes.length) b.push(`<div class="disse"><h2>Quem já chamou</h2><div class="falas">${E.avaliacoes.map(a => `<blockquote>${esc(a.texto)}<cite>${esc(a.nome)}</cite></blockquote>`).join('')}</div></div>`);
    return b.length ? `<section class="onde" id="onde">${b.join('\n')}</section>` : '';
  },

  duvidas: E => {
    const q = [
      ['Quanto custa?', 'Depende da distância e do tipo de carro. A gente passa o valor na conversa e só sai se você aceitar.'],
      ['Atende de madrugada?', 'Sim. São 24 horas, todos os dias, também no fim de semana e no feriado.'],
      ['Tenho seguro. Posso chamar?', E.seguradoras.length ? `Pode. A gente atende ${lista(E.seguradoras)}. Diga qual é o seu seguro quando chamar.` : 'Pode. Antes, confira com a sua seguradora se ela cobre ou devolve o valor, porque isso muda de um plano para outro.'],
      E.pagamentos.length && ['Como eu pago?', `Com ${lista(E.pagamentos, 'ou')}. Você combina a forma quando chamar.`]
    ].filter(Boolean);
    return `<section class="duvidas" id="duvidas"><h2>Dúvidas</h2><div class="perguntas">${q.map(([p, r], i) => `<details${i ? '' : ' open'}><summary>${p}</summary><p>${esc(r)}</p></details>`).join('')}</div><a class="vai" href="${zap(E, 'Olá! Tenho uma dúvida: ')}" target="_blank" rel="noopener">Outra pergunta? Chame no WhatsApp</a></section>`;
  },

  casa: E => { const f = E.fotos.casa; return `<section class="casa" id="contato"><div class="fim"><h2>Pronto. Em casa.</h2><a class="fone letra" href="${tel(E)}">${esc(E.telefone)}</a><div class="acoes">${botaoLigar(E)}${botaoZap(E)}${botaoLocal(E)}</div></div>
<figure>${foto(f, { p: [640, 640], g: [1920, 1280] }, 'Carro entregue na porta de casa, com o guincho atrás, numa rua tranquila de manhã')}</figure></section>`; },

  rodape: E => `<footer><div>${marca(E)}<a class="tel" href="${tel(E)}">${esc(E.telefone)}</a><p>Guincho em ${esc(E.cidade)}, ${esc(E.uf)}. 24 horas, todos os dias.</p>${E.endereco ? `<p>${esc(E.endereco)}</p>` : ''}</div><p class="assina">Site por Cinematic Sites</p></footer>`,

  barra: E => `<div class="barra" role="group" aria-label="Chamar o guincho">${botaoLigar(E, 'Ligar')}${botaoZap(E)}</div>`
};

const digital = E => { let h = 5381; for (const c of JSON.stringify(E)) h = (h * 33 ^ c.charCodeAt(0)) >>> 0; return h.toString(36); };

if (typeof document === 'undefined') globalThis.MODELO = { EMPRESA, MOLDES, digital };
else iniciar();

function iniciar() {
  const raiz = document.documentElement, E = EMPRESA;
  const $ = (s, p = document) => p.querySelector(s), $$ = (s, p = document) => [...p.querySelectorAll(s)];

  /* Dados trocados sem rodar o montar.mjs: refaz os trechos aqui mesmo. */
  if (raiz.dataset.dados !== digital(E)) {
    const it = document.createNodeIterator(raiz, NodeFilter.SHOW_COMMENT), abre = {}, pares = [];
    for (let n; (n = it.nextNode());) { const m = n.data.match(/^\[(\/?)(\w+)\]$/); if (!m) continue; m[1] ? pares.push([m[2], abre[m[2]], n]) : abre[m[2]] = n; }
    for (const [nome, a, b] of pares) { if (!MOLDES[nome]) continue; const r = document.createRange(); r.setStartAfter(a); r.setEndBefore(b); r.deleteContents(); r.insertNode(r.createContextualFragment(MOLDES[nome](E))); }
  }

  const carrega = src => new Promise((ok, erro) => { const i = new Image(); i.onload = () => (i.decode ? i.decode() : Promise.resolve()).then(() => ok(i), () => ok(i)); i.onerror = erro; i.alt = ''; i.src = src; });

  /* ---- abertura: acende o giroflex depois que a página carregou ---- */
  const palco = $('.palco');
  if (raiz.classList.contains('cinema')) {
    const pronta = () => {
      const foto = $('img', palco);
      if (!/\.avif$/.test(foto.currentSrc)) return raiz.classList.replace('cinema', 'leve');
      const base = foto.currentSrc.replace('.avif', '');
      Promise.all([carrega(base + '-luzes.avif'), carrega(base + '-ambar.avif')]).then(([l, a]) => {
        const farol = l.cloneNode(); l.className = 'cheia luz giro'; farol.className = 'cheia luz farol';
        const feixe = document.createElement('div'); feixe.className = 'feixe'; feixe.append(a);
        palco.append(feixe, farol, l);
        requestAnimationFrame(() => requestAnimationFrame(() => raiz.classList.add('aceso')));
      }).catch(() => raiz.classList.replace('cinema', 'leve'));
    };
    document.readyState === 'complete' ? pronta() : addEventListener('load', pronta);
    new IntersectionObserver(([e]) => { palco.classList.toggle('dorme', !e.isIntersecting); }).observe(palco);
    if (CSS.supports('mask-image', 'none') || CSS.supports('-webkit-mask-image', 'none')) try { cinema(); } catch (e) { raiz.className = 'js leve'; }
  }
  localizacao();
  const barra = $('.barra'), naTela = new Set();
  const vigia = new IntersectionObserver(es => { for (const e of es) naTela[e.isIntersecting ? 'add' : 'delete'](e.target); barra.classList.toggle('some', naTela.size > 0); }, { rootMargin: '-84px 0px 0px' });
  for (const e of $$('.acoes,footer')) vigia.observe(e);

  /* ---- viagem da noite ao dia: só mexe em transform e opacity ---- */
  function cinema() {
    raiz.classList.add('vivo');
    const larga = matchMedia(LARGA), faixa = (v, a, b) => Math.min(1, Math.max(0, (v - a) / (b - a))), suave = t => t * t * (3 - 2 * t), sai = t => 1 - (1 - t) ** 3;
    const novo = (cls, src) => { const e = document.createElement(src ? 'img' : 'div'); if (cls) e.className = cls; if (src) { e.alt = ''; e.decoding = 'async'; e.src = src; } return e; };
    const [azul, brasa, alba, manha] = $$('.ceu i'), indo = $('.indo'), chega = $('.chega'), carro = $('.carro-chega'), perto = $('img', carro);
    const resgate = $('.resgate'), estrada = $('.estrada'), tR = $('.trilho', resgate), tE = $('.trilho', estrada), cenaE = $('.cena', estrada);
    const c = {};

    /* camadas entram quando a pessoa chega perto */
    const perto1 = (alvo, faz) => { const o = new IntersectionObserver(([e]) => { if (e.isIntersecting) { o.disconnect(); faz(); } }, { rootMargin: '120% 0px' }); o.observe(alvo); };
    const monta = (t, itens) => {
      const f = t.dataset.camadas, els = itens.map(([k, s]) => c[k] = novo('cam c-' + k, s && f + s));
      Promise.all(els.filter(e => e.src).map(e => new Promise((ok, no) => { e.onload = () => e.decode().then(ok, ok); e.onerror = no; }))).then(() => { t.classList.add('posto'); pinta(); }).catch(() => t.classList.add('falhou'));
      t.append(...els);
    };
    perto1(chega, () => { const l = novo('luzes', E.fotos.abertura + '-m-luzes.avif'); c.luz = l; const fx = novo('feixe'); fx.append(novo('', E.fotos.abertura + '-m-ambar.avif')); c.fx = fx; carro.append(fx, l); pinta(); });
    new IntersectionObserver(([e]) => chega.classList.toggle('dorme', !e.isIntersecting)).observe(chega);
    perto1(resgate, () => { monta(tR, [['fundo', '-fundo.avif'], ['meio', larga.matches ? '-meio-g.avif' : '-meio.avif'], ['carro', larga.matches ? '-carro-g.avif' : '-carro.avif'], ['frente', '-frente.avif']]); tR.append(c.brilho = novo('c-brilho')); });
    perto1(estrada, () => { monta(tE, [['noite', '-noite.avif'], ['dia', larga.matches ? '-g.avif' : '-m.avif']]); c.solar = novo('trilho solar'); c.solar.append(c.sol = novo('sol')); tE.after(c.solar); pinta(); });
    if (!larga.matches) for (const s of $$('.casa source:not([media])')) s.srcset = s.srcset.replace('-p.', '-m.');

    let m = {}, pedido = 0;
    const mede = () => { const y = scrollY, r = e => { const b = e.getBoundingClientRect(); return { y: b.top + y, h: b.height, w: b.width }; }; m = { vw: raiz.clientWidth, vh: innerHeight, ch: r(chega), re: r(resgate), es: r(estrada), se: r($('.servicos') || estrada), wR: tR.offsetWidth, wE: tE.offsetWidth, L: larga.matches }; pinta(); };
    const pinta = () => {
      pedido = 0; if (!m.vh) return;
      const y = scrollY, { vw, vh, L } = m, T = (e, t) => { if (e) e.style.transform = t; }, O = (e, o) => { if (e) e.style.opacity = o; };
      /* cena 2: as luzes surgem longe e chegam */
      const a = faixa(y + vh, m.ch.y + m.ch.h * .25, m.ch.y + m.ch.h * .5 + vh * (L ? .5 : .56)), k = suave(a);
      T(carro, `translate3d(${(1 - k) * (L ? 14 : 9)}%,${(1 - k) * -3}%,0) scale(${.3 + .7 * k ** 1.5})`);
      O(perto, suave(faixa(a, .2, .78))); O(c.fx, faixa(a, .3, .8)); O(c.luz, faixa(a, .02, .2) * (1 - .8 * faixa(a, .9, 1)));
      /* cena 3: câmera no trilho, carro subindo */
      const p = faixa(y, m.re.y - vh * .35, m.re.y + m.re.h - vh * 1.1), q = suave(p);
      const u = suave(faixa(p, .06, .9));
      if (y + vh > m.re.y - vh && y < m.re.y + m.re.h) {
        T(tR, L ? `scale(${1.13 - .13 * q})` : `translate3d(${(-10 + 10 * q) / 100 * vw - (m.wR - vw) / 2 * q}px,0,0) scale(${1.18 - .18 * q})`);
        T(c.fundo, `translate3d(${(1 - q) * 4}%,0,0) scale(${1.09 - .06 * q})`);
        T(c.carro, `translate3d(${(1 - u) * 23.6}%,${(1 - u) * 16.4}%,0) scale(${1.045 - .045 * u})`);
        T(c.frente, L ? `translate3d(${q * 62}%,${q * 26}%,0) scale(${1.1 + q * .2})` : `translate3d(${q * 44}%,${q * 12}%,0) scale(${1.05 + q * .16})`);
      }
      /* cena 4: o sol nasce */
      const fimE = m.es.y + m.es.h - vh, s = faixa(y, m.es.y - vh * .3, fimE), dia = suave(faixa(s, .16, .7)), fim = suave(faixa(y, fimE - vh * .3, fimE + vh * .12));
      if (y + vh > m.es.y - vh && y < m.es.y + m.es.h) {
        const pan = suave(faixa(s, .04, .95)), falta = m.wE - vw;
        const mv = L ? `translate3d(${-falta * .5 - vw * .02 * pan}px,0,0) scale(${1.02 + .06 * pan})` : `translate3d(${-falta * (.24 + .06 * pan)}px,0,0) scale(${1.06 - .06 * pan})`;
        T(tE, mv); T(c.solar, mv);
        if (c.dia) c.dia.style.setProperty('opacity', dia, 'important');
        T(c.sol, `scale(${.2 + (L ? .55 : .8) * dia + .25 * fim})`); O(c.sol, dia * dia * .9);
        cenaE.style.setProperty('--fim', fim);
      }
      const clarao = suave(faixa(y, fimE + vh * .36, fimE + vh * .62));
      const b = suave(faixa(y + vh, m.re.y - vh * .1, m.re.y + vh * .9));
      O(azul, b); O(brasa, suave(faixa(y + vh, m.se.y + vh * .5, m.se.y + m.se.h + vh * .2))); O(alba, Math.max(.0, dia)); O(manha, clarao);
    };
    const pede = () => { pedido = pedido || requestAnimationFrame(pinta); };
    addEventListener('scroll', pede, { passive: true });
    addEventListener('resize', mede); new ResizeObserver(mede).observe($('.resto'));
    mede();

    const alvos = $$('.indo h2,.passos li,.servicos h2,.letreiro li,.onde>div:not(.paga)>*,.paga>*,.cinta,.duvidas h2,.duvidas .vai,.duvidas details,.fim>*');
    const olho = new IntersectionObserver(es => { let n = 0; for (const e of es) if (e.isIntersecting) { e.target.style.setProperty('--d', n++ * .08 + 's'); e.target.classList.add('visto'); olho.unobserve(e.target); } }, { rootMargin: '0px 0px -8% 0px' });
    for (const e of alvos) { e.classList.add('surge'); olho.observe(e); }
  }

  /* ---- localização: vai só para a mensagem, nada é guardado ---- */
  function localizacao() {
    for (const b of $$('[data-local]')) {
      const txt = $('span', b), rotulo = txt.textContent, vazio = b.href; let ocupado = 0, pronto = 0, relogio, volta;
      const diz = (t, m = '') => { txt.textContent = t; if (m) { const s = document.createElement('small'); s.textContent = m; txt.append(s); } };
      const zera = () => { ocupado = 0; b.classList.remove('busca'); clearTimeout(relogio); };
      const depois = t => { clearTimeout(volta); volta = setTimeout(() => { pronto = 0; b.href = vazio; diz(rotulo); }, t); };
      b.addEventListener('click', ev => {
        if (pronto || !isSecureContext || !navigator.geolocation) return;   // vira link comum
        if (ocupado) { zera(); ocupado = 0; diz('Escreva onde você está'); depois(9000); return; }   // segundo toque: abre já, sem a posição
        ev.preventDefault(); clearTimeout(volta);
        const vez = ocupado = {}; diz('Achando você...', 'ou toque de novo para abrir já'); b.classList.add('busca');
        const abre = (url, achou) => {
          if (ocupado !== vez) return; zera(); b.href = url;
          const j = window.open(url, '_blank');
          if (j) { j.opener = null; b.href = vazio; achou ? diz(rotulo) : diz('Escreva onde você está', 'a localização não veio'); depois(9000); }
          else { pronto = 1; achou ? diz('Achei você. Abrir WhatsApp') : diz('Abrir WhatsApp', 'e escrever onde estou'); }
        };
        relogio = setTimeout(() => abre(vazio, false), 8000);
        navigator.geolocation.getCurrentPosition(
          g => abre(zap(E, `${PEDIDO} Minha localização: https://maps.google.com/?q=${g.coords.latitude.toFixed(6)},${g.coords.longitude.toFixed(6)}`), true),
          () => abre(vazio, false),
          { enableHighAccuracy: true, timeout: 7800, maximumAge: 30000 });
      });
    }
  }
}
