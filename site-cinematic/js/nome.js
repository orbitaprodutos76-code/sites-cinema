/* O nome da empresa pintado na lataria. O nome é sempre texto, nunca HTML, e não sai do navegador. */

/* o que cabe pintado na frente do caminhão */
export const CABEM = 40;
export const EMOJI = /[\p{Extended_Pictographic}\u{1F1E6}-\u{1F1FF}\u{1F3FB}-\u{1F3FF}\u200B-\u200F\u2028-\u202E\u2060-\u206F\uFE0F\u20E3\uFEFF]/gu;

/* tira emoji, controle e espaço sobrando; limita o tamanho */
export function limpa(bruto) {
  return String(bruto ?? '').normalize('NFC')
    .replace(EMOJI, ' ')
    .replace(/[\p{Cc}\p{Cs}\p{Co}\p{Cn}]/gu, ' ').replace(/\s+/g, ' ').trim().slice(0, CABEM).trim();
}
/* comprido demais: para na última palavra inteira que cabe */
export function apara(v) {
  if (v.length <= CABEM) return v; const c = v.slice(0, CABEM), e = c.lastIndexOf(' '); return v[CABEM] === ' ' || e < CABEM * .5 ? c : c.slice(0, e);
}

const LETRA = '"Dela","Arial Black",Impact,sans-serif';

/* transformação de perspectiva: do retângulo [0,1]x[0,1] para quatro cantos, e a volta */
function perspectiva([[x0, y0], [x1, y1], [x2, y2], [x3, y3]]) {
  const dx1 = x1 - x2, dx2 = x3 - x2, sx = x0 - x1 + x2 - x3, dy1 = y1 - y2, dy2 = y3 - y2, sy = y0 - y1 + y2 - y3, k = dx1 * dy2 - dx2 * dy1;
  const g = (sx * dy2 - dx2 * sy) / k, h = (dx1 * sy - sx * dy1) / k;
  return [x1 - x0 + g * x1, x3 - x0 + h * x3, x0, y1 - y0 + g * y1, y3 - y0 + h * y3, y0, g, h, 1];
}
function inversa([a, b, c, d, e, f, g, h, i]) {
  const A = e * i - f * h, B = f * g - d * i, C = d * h - e * g, k = 1 / (a * A + b * B + c * C);
  return [A * k, (c * h - b * i) * k, (b * f - c * e) * k, B * k, (a * i - c * g) * k, (c * d - a * f) * k, C * k, (b * g - a * h) * k, (a * e - b * d) * k];
}
function borra(src, w, h, s) {
  if (s <= .05) return src; const r = Math.ceil(s * 3), k = []; let t = 0;
  for (let i = -r; i <= r; i++) { const v = Math.exp(-i * i / (2 * s * s)); k.push(v); t += v; }
  const passa = (o, dx) => { const d = new Float32Array(o.length); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let v = 0; for (let i = -r; i <= r; i++) { const X = dx ? Math.min(w - 1, Math.max(0, x + i)) : x, Y = dx ? y : Math.min(h - 1, Math.max(0, y + i)); v += o[Y * w + X] * k[i + r]; } d[y * w + x] = v / t; } return d; };
  return passa(passa(src, true), false);
}

/* escolhe uma ou duas linhas: vence a que deixa a letra maior */
function arruma(nome, W, H) {
  const c = document.createElement('canvas').getContext('2d'); c.font = `100px ${LETRA}`;
  const larg = s => c.measureText(s).width / 100, CAPA = .74;                               // altura da maiúscula em relação ao corpo
  const tenta = (linhas, altCapa) => { const m = Math.max(...linhas.map(larg)), corpo = Math.min(altCapa * H / CAPA, W * .965 / m); return { linhas, corpo, larg: linhas.map(l => larg(l) * corpo) }; };
  const uma = tenta([nome], .74); let melhor = uma, nota = uma.corpo * 1.08;
  const p = nome.split(' ');
  for (let i = 1; i < p.length; i++) { const d = tenta([p.slice(0, i).join(' '), p.slice(i).join(' ')], .385); // linha que começa com "&" ou "da" fica feia; no empate, a mais equilibrada
    const n = d.corpo * (/^(&|E|DE|DA|DO|DAS|DOS)$/.test(p[i]) ? .86 : 1) * (1 - .04 * Math.abs(d.larg[0] - d.larg[1]) / W); if (n > nota) { melhor = d; nota = n; } }
  if (p.length === 1 && uma.corpo * CAPA / H < .3) { const m = Math.ceil(nome.length / 2), d = tenta([nome.slice(0, m) + '-', nome.slice(m)], .385); if (d.corpo > melhor.corpo * 1.2) melhor = d; }
  return { ...melhor, CAPA };
}

/* Devolve um retalho já pintado, com transparência, para colar sobre a foto.
   esc = quantos pixels do retalho para cada pixel da foto. */
export function pinta(bruto, cena, foto, esc = 3) {
  const nome = limpa(bruto).toLocaleUpperCase('pt-BR'), q = cena.cantos, W = 1480, H = Math.round(W * .158);
  /* 1. o letreiro reto */
  const t = document.createElement('canvas'); t.width = W; t.height = H; const x = t.getContext('2d', { willReadFrequently: true });
  const a = arruma(nome, W, H); x.fillStyle = '#fff'; x.textAlign = 'center'; x.textBaseline = 'alphabetic'; x.font = `${a.corpo}px ${LETRA}`;
  const capa = a.corpo * a.CAPA, vao = a.linhas.length > 1 ? H * .15 : 0, bloco = capa * a.linhas.length + vao, y0 = (H - bloco) / 2;
  a.linhas.forEach((l, i) => x.fillText(l, W / 2, y0 + capa * (i + 1) + vao * i));
  const letra = x.getImageData(0, 0, W, H).data;

  /* 2. o pedaço da foto que recebe a tinta */
  const m = 5, bx = Math.floor(Math.min(...q.map(p => p[0]))) - m, by = Math.floor(Math.min(...q.map(p => p[1]))) - m, bw = Math.ceil(Math.max(...q.map(p => p[0]))) + m - bx, bh = Math.ceil(Math.max(...q.map(p => p[1]))) + m + 2 - by;
  const f = document.createElement('canvas'); f.width = bw; f.height = bh; const fx = f.getContext('2d', { willReadFrequently: true }); fx.drawImage(foto, bx, by, bw, bh, 0, 0, bw, bh);
  const d = fx.getImageData(0, 0, bw, bh).data, media = new Float32Array(bw * bh); for (let i = 0; i < media.length; i++) media[i] = (d[i * 4] + d[i * 4 + 1] + d[i * 4 + 2]) / 765;
  const luz = borra(media, bw, bh, 2), grao = media.map((v, i) => v - luz[i]);
  const le = (v, X, Y) => { X = Math.min(bw - 1.001, Math.max(0, X)); Y = Math.min(bh - 1.001, Math.max(0, Y)); const i = X | 0, j = Y | 0, a = X - i, b = Y - j, k = j * bw + i; return (v[k] * (1 - a) + v[k + 1] * a) * (1 - b) + (v[k + bw] * (1 - a) + v[k + bw + 1] * a) * b; };

  /* 3. projeta nos cantos, com o painel levemente abaulado (centro 1,6 px mais baixo) */
  const w = bw * esc, h = bh * esc, I = inversa(perspectiva(q)), alfa = new Float32Array(w * h), em = (X, Y) => { const k = I[6] * X + I[7] * Y + I[8]; return [(I[0] * X + I[1] * Y + I[2]) / k, (I[3] * X + I[4] * Y + I[5]) / k]; };
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const X = bx + (i + .5) / esc, Y = by + (j + .5) / esc, [u0] = em(X, Y), [u, v] = em(X, Y - 1.6 * Math.max(0, 1 - (2 * u0 - 1) ** 2));
    const sx = u * W - .5, sy = v * H - .5; if (sx < 0 || sy < 0 || sx >= W - 1 || sy >= H - 1) continue;
    const ix = sx | 0, iy = sy | 0, ax = sx - ix, ay = sy - iy, k = (iy * W + ix) * 4 + 3;
    alfa[j * w + i] = ((letra[k] * (1 - ax) + letra[k + 4] * ax) * (1 - ay) + (letra[k + W * 4] * (1 - ax) + letra[k + W * 4 + 4] * ax) * ay) / 255;
  }
  /* 4. mesma nitidez da lataria, tinta multiplicada pela luz dela, reflexo do céu e grão por cima */
  const mole = borra(alfa, w, h, .75 * esc), r = document.createElement('canvas'); r.width = w; r.height = h; const rx = r.getContext('2d'), s = rx.createImageData(w, h);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const X = (i + .5) / esc - .5, Y = (j + .5) / esc - .5, l = le(luz, X, Y) / .62, g = le(grao, X, Y), k = (j * w + i) * 4;
    s.data[k] = (.04 * l + .035 * .8 + g) * 255; s.data[k + 1] = (.09 * l + .035 + g) * 255; s.data[k + 2] = (.24 * l + .035 * 1.25 + g) * 255; s.data[k + 3] = mole[j * w + i] * .93 * 255;
  }
  rx.putImageData(s, 0, 0);
  return { tela: r, x: bx, y: by, w: bw, h: bh, cena: cena.arq, nome, linhas: a.linhas, paraUV: I, capaPx: a.corpo * a.CAPA * (q[1][0] - q[0][0]) / W };
}
