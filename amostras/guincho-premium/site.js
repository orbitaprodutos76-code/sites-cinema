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
    abertura: 'img/abertura', chegada: 'img/chegada', resgate: 'img/resgate',
    estrada: 'img/estrada', casa: 'img/casa',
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
const LARGA = '(min-width:900px) and (min-aspect-ratio:1/1)';
const botaoLigar = (E, txt = 'Ligar agora') => `<a class="botao ligar" href="${tel(E)}">${icone.fone}<span>${txt}</span></a>`;
const botaoZap = (E, msg = PEDIDO) => `<a class="botao zap" href="${zap(E, msg)}" target="_blank" rel="noopener">${icone.zap}<span>WhatsApp</span></a>`;
const botaoLocal = E => `<a class="botao local" data-local href="${zap(E, PEDIDO + ' Estou em: ')}" target="_blank" rel="noopener">${icone.pino}<span aria-live="polite">Enviar minha localização</span></a>`;
const marca = E => `<a class="marca letra" href="#inicio">${E.logo ? `<img src="${esc(E.logo)}" alt="${esc(E.nome)}" height="40">` : esc(E.nome)}</a>`;

const MOLDES = {
  cabeca: E => {
    const t = `${E.nome} em ${E.cidade}, ${E.uf}: guincho 24 horas`;
    const d = `Carro parou em ${E.cidade} ou região? Guincho 24 horas, preço combinado antes de sair. Ligue ${E.telefone} ou chame no WhatsApp.`;
    const ld = { '@context': 'https://schema.org', '@type': 'AutomotiveBusiness', name: E.nome, telephone: E.telefone, areaServed: E.cidades.length ? E.cidades : [E.cidade], openingHours: 'Mo-Su 00:00-23:59', address: { '@type': 'PostalAddress', ...(E.endereco && { streetAddress: E.endereco }), addressLocality: E.cidade, addressRegion: E.uf, addressCountry: 'BR' } };
    return `<title>${esc(t)}</title>
<meta name="description" content="${esc(d)}">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR">
<meta property="og:title" content="${esc(t)}"><meta property="og:description" content="${esc(d)}"><meta property="og:image" content="img/og.jpg">
<meta name="theme-color" content="#05163a">${FALSO.test(E.telefone) ? '\n<meta name="robots" content="noindex">' : ''}
<script type="application/ld+json">${JSON.stringify(ld).replace(/</g, '\\u003c')}</script>`;
  },
  cores: E => `<style>:root{--cor:${E.corPrincipal};--sobre-cor:${tintaSobre(E.corPrincipal)};--apoio:${E.corApoio};--sobre-apoio:${tintaSobre(E.corApoio)};--anel:${contraste(E.corPrincipal, '#05163a') < 3 ? 'rgba(255,255,255,.5)' : 'transparent'}}</style>`,
  topo: E => `<header class="topo">${marca(E)}<nav aria-label="Principal"><a href="#servicos">Serviços</a><a href="#onde">Onde atende</a><a href="#duvidas">Dúvidas</a></nav><span>${esc(E.cidade)}, ${esc(E.uf)}</span></header>`,
  chamada: E => `<h1><span style="--d:.55s">Parou?</span> <span style="--d:.8s">A gente</span> <span style="--d:1.05s">busca.</span></h1><p>Guincho 24 horas em ${esc(E.cidade)} e região. Preço combinado antes de sair.</p>`,
  palco: E => { const f = E.fotos.abertura; return `<div class="palco" data-fx="${f}"><picture><source media="${LARGA}" srcset="${f}-g.avif" type="image/avif" width="1920" height="1080"><source media="${LARGA}" srcset="${f}-g.webp" type="image/webp" width="1920" height="1080"><source srcset="${f}-m.avif" type="image/avif"><img src="${f}-m.webp" width="1080" height="1350" fetchpriority="high" alt="Guincho plataforma branco com o giroflex aceso, parado no asfalto molhado à noite"></picture><div class="escuro"></div></div>`; },
  acoes: E => `<div class="acoes">${botaoLigar(E)}${botaoZap(E)}${botaoLocal(E)}</div>`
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
    new IntersectionObserver(([e]) => palco.classList.toggle('dorme', !e.isIntersecting)).observe(palco);
  }
}
