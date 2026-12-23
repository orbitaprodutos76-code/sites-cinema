/* A produção: carrega o estúdio por trás da página comum e liga claquete, som e botões ao relógio. */
import { CENAS } from './foto.js';
import { limpa, pinta, apara, CABEM, EMOJI } from './nome.js';
import { faixa, passaSuave } from './util.js';
import { Som } from './som.js';

const F = window.__filme, { T, TEXTOS, CONFIG } = F, $ = s => document.querySelector(s);
const pagina = $('#pagina'), filme = $('#filme'), tela = $('#cena');
const fotos = {};

/* ---------- carregamento com progresso de verdade (bytes que chegaram) ---------- */
const conta = {};
const soma = () => { const v = Object.values(conta), t = v.reduce((s, x) => s + x[1], 0); F.progresso = t ? v.reduce((s, x) => s + x[0], 0) / t : 0; };
async function imagem(nome, peso) {
  const url = new URL(`../img/${nome}.webp`, import.meta.url), c = conta[nome] = [0, peso]; let blob;
  try {
    const r = await fetch(url); if (!r.ok) throw Error(r.status + ' ' + nome);
    const total = +r.headers.get('content-length') || peso * 1024, partes = [], lei = r.body.getReader();
    for (let veio = 0; ;) { const { done, value } = await lei.read(); if (done) break; partes.push(value); veio += value.length; c[0] = peso * Math.min(1, veio / total); soma(); }
    blob = new Blob(partes, { type: 'image/webp' });
  } catch (e) { if (!(e instanceof TypeError)) throw e; }                     // sem fetch de fluxo: vai pela imagem comum
  const i = new Image(); i.decoding = 'async'; if (!blob) i.crossOrigin = 'anonymous'; i.src = blob ? URL.createObjectURL(blob) : url;
  await i.decode(); if (blob) setTimeout(() => URL.revokeObjectURL(i.src), 9e3); c[0] = peso; soma(); return i;
}
async function trazFotos(tipo) {
  if (fotos[tipo]) return fotos[tipo];
  const [foto, luzes, ambar] = await Promise.all([imagem(`cena-${tipo}`, 150), imagem(`cena-${tipo}-luzes`, 40), imagem(`cena-${tipo}-ambar`, 40)]);
  return fotos[tipo] = { foto, luzes, ambar };
}
const passo = (nome, peso, p) => { const c = conta[nome] = [0, peso]; return p.then(v => { c[0] = peso; soma(); return v; }); };
const temWebGL = () => { try { return !!document.createElement('canvas').getContext('webgl2', { failIfMajorPerformanceCaveat: false }); } catch { return false; } };

const css = () => new Promise((ok, erro) => { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = new URL('../filme.css', import.meta.url); l.onload = ok; l.onerror = () => erro(Error('filme.css')); document.head.append(l); });

export async function comeca() {
  const tipo = innerWidth / innerHeight < .9 ? 'm' : 'g', plano = F.plano || !temWebGL();
  const [mod, imgs] = await Promise.all([passo('motor', 330, plano ? import('./plano.js') : import('./estudio.js')), trazFotos(tipo), passo('letra', 14, Promise.all([css(), document.fonts.load('40px Dela', 'AÇÃO'), document.fonts.load('700 20px Sofia', 'Ação')]))]);
  F.palco = plano ? new mod.Plano(tela, pagina, T) : new mod.Estudio(tela, pagina, T);
  F.palco.poeFotos(tipo, imgs); batiza(''); await F.palco.aquece?.();
  F.camadas.push((t, vida) => { const no = t >= T.recuo; tela.style.visibility = no ? 'visible' : 'hidden'; if (no) F.palco.quadro(t, vida); else F.palco.prende(t); });
  formato(); montaMesa(); addEventListener('resize', janela); addEventListener('orientationchange', () => setTimeout(janela, 250));
  /* a placa de vídeo caiu no meio: segue em 2D no mesmo segundo */
  tela.addEventListener('webglcontextlost', async e => { e.preventDefault(); const { Plano } = await import('./plano.js'), velho = F.palco, p = new Plano(tela, pagina, T); p.poeFotos(velho.foto.arq.slice(5), fotos[velho.foto.arq.slice(5)]); if (F.arte) p.poeNome(F.arte); F.palco = p; });
  F.ficouPronto();
}

/* ---------- o nome ---------- */
export function batiza(bruto) {
  F.nome = limpa(bruto); const c = F.palco.foto, f = fotos[c.arq.slice(5)]; if (!f) return;
  if (F.arte?.cena !== c.arq || F.arte.de !== F.nome) { F.arte = pinta(F.nome || TEXTOS.nomePadrao, c, f.foto); F.arte.de = F.nome; F.palco.poeNome(F.arte); }
  zap();
}
F.batiza = batiza;

/* ---------- janela mudou de tamanho ---------- */
let larguraDe = innerWidth, alturaDe = innerHeight, espera;
/* o formato em pé ou deitado é decidido aqui, não no CSS: o teclado do celular encolhe a janela e não pode virar a claquete de lado */
const formato = () => filme.classList.toggle('deitado', innerWidth / innerHeight >= .9 && innerWidth >= 480);
const trava = h => document.documentElement.style.setProperty('--alto', h ? h + 'px' : '100%');
function janela() {
  if (document.activeElement === campo && innerWidth === larguraDe) { if (innerHeight < alturaDe) { trava(alturaDe); teclado(); } return; }     // o teclado do celular não mexe no cenário
  clearTimeout(espera); espera = setTimeout(async () => {
    larguraDe = innerWidth; alturaDe = innerHeight; trava(0); formato(); if (F.cortado) F.fixa(); ajustaCampo(); const antes = F.palco.foto; F.palco.mede();
    if (F.palco.foto !== antes) { const tipo = F.palco.foto.arq.slice(5); F.palco.poeFotos(tipo, await trazFotos(tipo)); batiza(F.nome); }
    F.desenha();
  }, 120);
}

/* ---------- claquete, atalhos e fim ---------- */
let campo, forma, cima, barra, pular, fim, linhas, botoes, mudo, som, veu, aviso, calado = false;
const cria = (tag, props = {}, ...filhos) => { const e = Object.assign(document.createElement(tag), props); e.append(...filhos); return e; };
const desenho = d => { const n = 'http://www.w3.org/2000/svg', s = document.createElementNS(n, 'svg'), p = document.createElementNS(n, 'path'); s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('aria-hidden', 'true'); p.setAttribute('d', d); s.append(p); return s; };
const CAIXA = 'M4 9.5v5h3.5L12 18.5v-13L7.500 9.5z', ALTO = CAIXA + 'M15.5 9a4.2 4.2 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11', QUIETO = CAIXA + 'M16 9.5l5 5M21 9.500l-5 5';

function montaMesa() {
  const C = TEXTOS.claquete, X = TEXTOS.barra, item = (a, b) => cria('div', {}, cria('dt', { textContent: a }), cria('dd', { textContent: b }));
  veu = cria('div', { id: 'veu' });
  campo = cria('input', { id: 'campo', type: 'text', name: 'empresa', placeholder: C.dica, autocomplete: 'organization', spellcheck: false, enterKeyHint: 'go' }); campo.setAttribute('autocapitalize', 'words');
  cima = cria('i', { className: 'taco cima' }); const sem = cria('button', { type: 'button', id: 'sem', textContent: C.semNome });
  forma = cria('form', { id: 'claquete', noValidate: true },
    cria('div', { className: 'tacos', ariaHidden: 'true' }, cria('i', { className: 'taco baixo' }), cria('i', { className: 'dobra' }), cima),
    cria('div', { className: 'placa' }, cria('div', { className: 'fala' }, cria('span', { textContent: C.frase }), cria('label', { textContent: C.pergunta, htmlFor: 'campo' })),
      cria('div', { className: 'filme' }, cria('span', { className: 'nome', textContent: C.filme }), campo),
      cria('dl', { className: 'ficha' }, item(C.cena, '1'), item(C.tomada, '1'), item(C.direcao, C.diretor)), cria('button', { id: 'acao', textContent: C.acao })), sem);
  mudo = cria('button', { type: 'button', id: 'mudo', hidden: true }, desenho(ALTO)); mudo.setAttribute('aria-label', X.mudo);
  pular = cria('button', { type: 'button', textContent: X.pular }); const denovo = cria('button', { type: 'button', id: 'denovo', textContent: TEXTOS.fim.denovo }), link = p => cria('a', { className: 'zap', target: '_blank', rel: 'noopener', ...p });
  barra = cria('div', { id: 'barra' }, link({ textContent: X.whatsapp }), pular, mudo);
  linhas = TEXTOS.fim.frase.map(x => cria('span', { textContent: x })); botoes = cria('div', { id: 'botoes' }, link({ id: 'quero', textContent: TEXTOS.fim.quero }), denovo);
  fim = cria('div', { id: 'fim' }, cria('h1', {}, linhas[0], ' ', linhas[1]), botoes);
  filme.append(cria('div', { id: 'palco-claquete' }, forma), fim, veu, barra); filme.addEventListener('wheel', e => e.preventDefault(), { passive: false });

  let demora; campo.addEventListener('input', e => {
    if (!e.isComposing) { const v = campo.value.replace(EMOJI, ''), c = e.inputType === 'insertText' && e.data?.length === 1 ? v.slice(0, CABEM) : apara(v); if (v !== c) pede(C.cabe); if (c !== campo.value) campo.value = c; }
    ajustaCampo(); clearTimeout(demora); demora = setTimeout(() => { if (!F.acao) batiza(campo.value); }, 260); });
  forma.addEventListener('submit', e => {
    e.preventDefault(); clearTimeout(demora);
    /* o nome é a graça do filme: vazio, a claquete pede uma vez. Na segunda, segue sem nome. */
    if (!limpa(campo.value) && !pediu) { pediu = true; campo.placeholder = C.vazio; pede(C.falta); campo.focus({ preventScroll: true }); return; }
    acao(campo.value);
  });
  sem.onclick = () => { clearTimeout(demora); campo.value = ''; ajustaCampo(); acao(''); };
  pular.onclick = () => { if (F.t < T.espera) salta(T.espera); else if (!F.acao) acao(campo.value); else if (F.t < T.fim) salta(T.fim); };
  denovo.onclick = () => salta(0);
  mudo.onclick = () => { calado = !calado; som?.mudo(calado); mudo.replaceChildren(desenho(calado ? QUIETO : ALTO)); mudo.setAttribute('aria-label', calado ? X.som : X.mudo); };
  for (const a of filme.querySelectorAll('.zap')) a.addEventListener('click', abreZap);
  document.addEventListener('visibilitychange', () => { if (som) document.hidden ? som.c.suspend() : som.c.resume(); });
  visualViewport?.addEventListener('resize', teclado); visualViewport?.addEventListener('scroll', teclado); campo.addEventListener('blur', () => setTimeout(() => { teclado(); janela(); }, 60));
  zap(); F.camadas.push(mesa); F.aoCortar.push(() => { focou = false; if (som) som.antes = T.corta - .001; });
}
/* nome comprido encolhe sem trocar de letra. É escala, não corpo menor: letra abaixo de 16 px faz o iPhone dar zoom na página. */
function ajustaCampo() {
  const s = campo.style, mede = () => { s.setProperty('--k', 1); return campo.clientWidth / campo.scrollWidth; }; campo.classList.remove('longo'); let k = mede();
  if (k < .52) { campo.classList.add('longo'); k = mede(); }                    // muito comprido: a letra estreita mostra o nome inteiro
  s.setProperty('--k', Math.max(.5, Math.min(1, k * .985)).toFixed(3));
}
/* a linha FILME acende e o leitor de tela explica */
let pediu = false;
function pede(texto) { $('#narrador').textContent = texto; const l = campo.parentElement; l.classList.remove('pede'); void l.offsetWidth; l.classList.add('pede'); }

/* teclado do celular: a claquete sobe com ele, com o campo e o botão sempre à vista */
let sobe = 0;
function teclado() {
  if (F.acao) return; const v = visualViewport, base = v.offsetTop + v.height, acaoY = forma.offsetTop + forma.offsetHeight - 46;      // o link de baixo pode ficar atrás do teclado, o botão não
  sobe = alturaDe - base > 90 ? Math.max(0, acaoY + 10 - base) : 0;
}

function acao(nome) {
  if (F.acao) return; batiza(nome); F.acao = true; campo.blur(); if (F.t < T.espera) F.ir(T.espera);
  F.abreSom(); ligaSom(T.espera); $('#narrador').textContent = '';
}

/* o som nasce no primeiro toque: na página, se a pessoa tocou nela, ou no botão Ação */
function ligaSom(desde) {
  if (!som && F.ctx) try { F.som = som = new Som(F.ctx, T); if (calado) som.mudo(true); } catch (e) { console.warn('sem som:', e); }
  if (som) som.antes = desde; mudo.hidden = !som;
}

/* pular ou voltar: um corte curto pelo preto */
let salto; const MEIO = .24;
const salta = para => { salto ||= { em: F.vida + MEIO, para }; };

let focou = false, disse = false;
function mesa(t, vida) {
  if (salto && vida >= salto.em && !salto.foi) {
    salto.foi = true;
    if (salto.para === 0) { F.rebobina(); if (som) som.antes = 0; disse = false; $('#narrador').textContent = ''; salto = null; }
    else F.ir(salto.para);
    t = F.t; if (t >= T.recuo) F.palco.quadro(t, vida); else F.palco.prende(t);
  }
  let escuro = salto ? Math.max(0, 1 - Math.abs(vida - salto.em) / MEIO) : 0; if (salto?.foi && !escuro) salto = null;
  if (F.calmo) for (const c of [T.recuo + .5, T.viagem + .5]) escuro = Math.max(escuro, 1 - Math.abs(t - c) / .3);
  veu.style.opacity = Math.min(1, escuro * 1.3);

  /* claquete */
  const vista = F.cortado && t > T.claquete && t < T.viagem + .1; forma.style.visibility = vista ? 'visible' : 'hidden'; forma.inert = !(t >= T.espera - .4 && !F.acao);
  if (vista) {
    const e = 1 - (1 - faixa(t, T.claquete, T.espera)) ** 3.4, sai = faixa(t, T.sai, T.viagem) ** 2.2, bate = faixa(t, T.espera, T.batida) ** 3, tranco = t > T.batida ? Math.exp(-(t - T.batida) * 26) : 0;
    forma.style.opacity = F.calmo ? Math.min(faixa(t, T.claquete, T.claquete + .7), 1 - faixa(t, T.sai, T.viagem)) : 1;
    forma.style.transform = F.calmo ? `translateY(${-sobe}px)` : `translate3d(0,${(1 - e) * 112 + sai * 128}%,0) translateY(${-sobe + tranco * 7}px) rotateX(${(1 - e) * 34}deg) rotateZ(${-1.4 - (1 - e) * 9 + sai * 9 - tranco * .5}deg)`;
    cima.style.transform = `rotate(${(-17 - (F.calmo ? 0 : (1 - e) * 6)) * (1 - bate)}deg)`;
  }
  if (t >= T.espera && !F.acao && !focou && !F.manual) { focou = true; if (!matchMedia('(pointer: coarse)').matches) campo.focus({ preventScroll: true }); }

  /* atalhos: entram quando a borda do aparelho já entregou o truque */
  const b = F.cortado ? passaSuave(t, T.recuo + 1.4, T.recuo + 2) : 0; barra.style.opacity = b; barra.style.visibility = b ? 'visible' : 'hidden';

  /* fim */
  const f = passaSuave(t, T.frase - .3, T.frase + .8); fim.style.visibility = f ? 'visible' : 'hidden'; fim.inert = t < T.botoes; fim.style.setProperty('--s', f);
  linhas.forEach((l, i) => { const x = 1 - (1 - faixa(t, T.frase + i * .55, T.frase + 1 + i * .55)) ** 4; l.style.opacity = Math.min(1, x * 1.6); l.style.transform = F.calmo ? 'none' : `translateY(${(1 - x) * 46}%)`; });
  const q = passaSuave(t, T.botoes, T.botoes + .7); botoes.style.opacity = q; if (pular.hidden !== t >= T.botoes) { if (document.activeElement === pular) $('#quero').focus(); pular.hidden = t >= T.botoes; } botoes.style.transform = F.calmo ? 'none' : `translateY(${(1 - q) * 14}px)`;
  if (t >= T.frase && !disse) { disse = true; $('#narrador').textContent = TEXTOS.leitor.cena(F.nome || TEXTOS.nomePadrao); }
  if (F.ctx && !som) ligaSom(t < T.corta + .4 ? T.corta - .001 : t); if (som) som.quadro(t); if (aviso && t < T.recuo) { aviso.remove(); aviso = null; }
}

/* ---------- WhatsApp ---------- */
const zapUrl = () => `https://wa.me/${String(CONFIG.whatsapp).replace(/\D/g, '')}?text=${encodeURIComponent(TEXTOS.mensagem(F.nome))}`;
function zap() { for (const a of filme.querySelectorAll('.zap')) a.href = zapUrl(); }
function abreZap(e) {
  if (window === window.top) return;                                          // fora de iframe o link comum resolve
  e.preventDefault(); let j = null; try { j = window.open(zapUrl(), '_blank'); if (j) j.opener = null; } catch { /* bloqueado */ }
  if (j) return; aviso?.remove(); const i = cria('input', { readOnly: true, value: zapUrl() }); i.setAttribute('aria-label', 'Link'); aviso = cria('div', { id: 'aviso' }, TEXTOS.bloqueado, i); filme.append(aviso); i.focus(); i.select();
}
