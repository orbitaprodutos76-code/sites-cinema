/* A mesma história sem WebGL: a página encolhe para dentro do aparelho, o estúdio é uma foto do cenário 3D
   e o guincho vem em camadas de imagem com chuva desenhada em 2D. Obedece ao mesmo relógio. */
import { CENAS } from './foto.js';
import { trilha, passaSuave, mistura, dado, faixa } from './util.js';

const caixa = (pai, css, tag = 'div') => { const e = document.createElement(tag); e.style.cssText = 'position:absolute;' + css; pai.append(e); return e; };

export class Plano {
  constructor(tela, pagina, Tm) {
    this.tela = tela; this.pagina = pagina; this.Tm = Tm; this.fotos = {}; tela.style.display = 'none';
    this.fundo = document.createElement('div'); this.fundo.style.cssText = 'position:fixed;inset:0;overflow:hidden;visibility:hidden;background:#0a0908'; pagina.before(this.fundo);
    this.estudio = caixa(this.fundo, 'inset:0;width:100%;height:100%;object-fit:cover', 'img'); this.estudio.alt = '';
    this.escuro = caixa(this.fundo, 'inset:0;background:#0a0908');
    this.haste = caixa(this.fundo, 'background:linear-gradient(90deg,#060505,#2a251f 40%,#0b0a09);transform-origin:50% 0'); this.corpo = caixa(this.fundo, 'background:#0b0a0a;transform-origin:0 0;box-shadow:0 0 0 1px #2b2724,0 0 90px rgba(255,180,100,.10)');
    this.frente = document.createElement('div'); this.frente.style.cssText = 'position:fixed;inset:0;overflow:hidden;z-index:2;pointer-events:none;visibility:hidden'; pagina.after(this.frente);
    this.painel = caixa(this.frente, 'left:0;top:0;transform-origin:0 0;will-change:transform;box-shadow:0 0 0 22px #6d4d2c');
    this.chuva = caixa(this.frente, 'inset:0;width:100%;height:100%', 'canvas'); const r = dado(9); this.gotas = Array.from({ length: 190 }, () => [r(), r(), .35 + r() * .65]);
    this.mede();
  }
  mede(w = innerWidth, h = innerHeight) {
    this.w = w; this.h = h; const tipo = w / h < .9 ? 'm' : 'g', emPe = tipo === 'm'; this.foto = CENAS[tipo]; this.emPe = emPe;
    this.estudio.src = new URL(`../img/estudio-${tipo}.webp`, import.meta.url); if (this.fotos[tipo]) this.veste(tipo);
    const k = emPe ? .36 : .42, cx = emPe ? w * .48 : w * .27, cy = emPe ? h * .27 : h * .45; this.fim = { k, x: cx - w * k / 2, y: cy - h * k / 2 };
    const q = this.Tm; this.encolhe = trilha([[q.recuo, 0], [q.recuoFim, 1]]);
    this.chuva.width = w / 2; this.chuva.height = h / 2;
    const F = this.foto, a = w / h, cheia = Math.min(F.H, F.W / a) * .97, vis = emPe ? cheia : Math.min(cheia, Math.max(640, 760 / a, h / 1.12)), em = (x, y, v) => { const vw = v * a; return [Math.min(F.W - vw / 2, Math.max(vw / 2, x)), Math.min(F.H - v / 2, Math.max(v / 2, y)), h / v]; };
    const longe = [F.W / 2, F.H / 2, Math.min(w / F.W, h / F.H) * .62], entra = em(emPe ? 330 : 1060, F.H / 2, cheia), fim = em(emPe ? 84 + vis * a / 2 : 1150 - .145 * vis * a, emPe ? F.H / 2 : 588, vis), vista = emPe ? em(285, 640, Math.min(cheia, Math.max(410 / a, 700))) : fim;
    this.voo = [0, 1, 2].map(i => trilha([[q.viagem, i < 2 ? longe[i] : Math.log(longe[2])], [q.dentro - .7, i < 2 ? entra[i] : Math.log(entra[2])], [q.pintou + .15, i < 2 ? vista[i] : Math.log(vista[2])], [q.frase + .5, i < 2 ? fim[i] : Math.log(fim[2])]]));
  }
  poeFotos(tipo, f) { this.fotos[tipo] = f; if (this.foto === CENAS[tipo]) this.veste(tipo); }
  veste(tipo) {
    const { W, H } = this.foto, { luzes, ambar } = this.fotos[tipo]; this.painel.replaceChildren(); this.painel.style.width = W + 'px'; this.painel.style.height = H + 'px';
    this.arte = caixa(this.painel, 'inset:0;width:100%;height:100%', 'canvas'); this.arte.width = W; this.arte.height = H; this.pintaFoto();
    this.luz = [luzes, ambar].map(i => { const estilo = 'position:absolute;inset:0;width:100%;height:100%;mix-blend-mode:screen;opacity:0;will-change:opacity'; const c = document.createElement('canvas'); c.width = i.naturalWidth; c.height = i.naturalHeight; c.getContext('2d').drawImage(i, 0, 0); c.style.cssText = estilo; this.painel.append(c); return c; }); if (this.tinta) this.painel.append(this.tinta);
  }
  poeNome(arte) { this.nome = arte; this.pintaFoto(); }
  pintaFoto() { const tipo = this.foto.arq.slice(5), f = this.fotos[tipo]; if (!f || !this.arte) return; const x = this.arte.getContext('2d'); x.drawImage(f.foto, 0, 0, this.foto.W, this.foto.H); const n = this.nome; this.tinta?.remove(); if (n?.cena === this.foto.arq) { this.tinta = n.tela; n.tela.style.cssText = `position:absolute;left:${n.x}px;top:${n.y}px;width:${n.w}px;height:${n.h}px`; this.painel.append(n.tela); } }
  prende(t) { if (t >= this.Tm.escuro || t < this.Tm.corta) this.pagina.style.transform = 'none'; this.pagina.style.visibility = this.fundo.style.visibility = this.frente.style.visibility = 'hidden'; this.pagina.style.visibility = ''; }
  quadro(t, vida) {
    const q = this.Tm, F = window.__filme, { w, h, fim } = this, corte = q.viagem + .5, noGuincho = t >= (F.calmo ? corte : q.viagem + .35);
    this.fundo.style.visibility = 'visible'; this.frente.style.visibility = noGuincho ? 'visible' : 'hidden'; this.pagina.style.visibility = noGuincho ? 'hidden' : '';
    const e = F.calmo ? +(t >= q.recuo + .5) : this.encolhe(t), k = mistura(1, fim.k, e), x = fim.x * e, y = fim.y * e, b = this.emPe ? [.012, .058, .04, .07] : [.016, .026, .05, .012];
    this.pagina.style.transform = e ? `translate(${x}px,${y}px) scale(${k})` : 'none';
    this.corpo.style.cssText += `;width:${w + 2 * b[0] * h}px;height:${h * (1 + b[1] + b[2])}px;border-radius:${b[3] * (this.emPe ? w * 2 : h)}px;transform:translate(${x - b[0] * h * k}px,${y - b[1] * h * k}px) scale(${k})`;
    this.haste.style.cssText += `;left:${x + w * k / 2 - h * .011}px;top:${y + h * k}px;width:${h * .022}px;height:${h}px;opacity:${passaSuave(t, q.recuo + .3, q.recuo + 1.5)}`;
    this.escuro.style.opacity = 1 - (passaSuave(t, q.luz1, q.luz1 + .5) + passaSuave(t, q.luz2, q.luz2 + .5) + passaSuave(t, q.luz3, q.luz3 + .5)) / 3 * (1 - passaSuave(t, q.sai, q.viagem + .35) * (1 - .42 * passaSuave(t, q.viagem + .4, q.painel + .5)));      // escurece para o aparelho sair e volta a meia-luz atrás do painel
    this.corpo.style.opacity = this.haste.style.opacity = noGuincho ? 0 : 1;
    if (!noGuincho) return;
    const p = F.calmo ? this.voo.map(f => f(1e9)) : this.voo.map(f => f(t)), s = Math.exp(p[2]); this.painel.style.transform = `translate(${w / 2 - p[0] * s}px,${h / 2 - p[1] * s}px) scale(${s})`;
    const acorda = F.calmo ? 1 : passaSuave(t, q.acorda, q.acorda + 1.6), giro = F.calmo ? .55 : .35 + .65 * (.5 + .5 * Math.cos(vida * 2 * Math.PI * .8)) ** 2;
    this.painel.style.filter = ''; this.painel.style.opacity = F.calmo ? 1 : passaSuave(t, q.painel - .4, q.painel + .5); this.luz[0].style.opacity = .55 * acorda; this.luz[1].style.opacity = .55 * acorda * giro;
    const cs = this.foto.cantos, nx = w / 2 + ((cs[0][0] + cs[1][0]) / 2 - p[0]) * s, ny = h / 2 + ((cs[0][1] + cs[2][1]) / 2 - p[1]) * s, nl = (cs[1][0] - cs[0][0]) / 2 * s, calma = F.calmo ? 1 : passaSuave(t, q.dentro - 1, q.pinta + 1); if (this.tinta) { const x = faixa(t, q.pinta, q.pintou); F.calmo ? this.tinta.style.opacity = passaSuave(x, 0, 1) : this.tinta.style.clipPath = `inset(0 ${((1 - x) * 100).toFixed(1)}% 0 0)`; }
    const livre = (x, y) => passaSuave(1.6 - Math.abs(x - nx) / nl, 0, .5) * passaSuave(1.7 - Math.abs(y - ny) / (nl * .3), 0, .5);   // na frente do nome quase não chove
    const c = this.chuva, g = c.getContext('2d'), forca = acorda * (F.calmo ? .5 : 1); g.clearRect(0, 0, c.width, c.height); g.lineWidth = .5;
    for (const [i, [gx, gy, z]] of this.gotas.entries()) { const v = (gy + vida * (F.calmo ? .5 : 1) * (1.1 + z)) % 1.15 - .1, X = ((gx - v * .05) % 1 + 1) % 1; g.strokeStyle = `rgba(178,198,236,${.26 * z * forca * (1 - .92 * calma * livre(X * w, v * h))})`; g.beginPath(); g.moveTo(X * c.width, v * c.height); g.lineTo(X * c.width - z * 1.6, v * c.height + z * c.height * .034); g.stroke(); }
  }
}
