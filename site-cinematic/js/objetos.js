/* Os objetos do estúdio: refletor, tripé, câmera, trilho, aparelho, painel de madeira.
   Tudo vira poucas malhas grandes, uma por material, para o celular aguentar. */
import * as T from '../vendor/three.js';
import { dado } from './util.js';

const V = (x, y, z) => new T.Vector3(x, y, z), CIMA = V(0, 1, 0);

/* ---- costura: junta geometrias já posicionadas numa só ---- */
export class Costura {
  constructor() { this.p = []; this.n = []; this.u = []; this.i = []; }
  mais(geo, matriz) {
    if (matriz) geo.applyMatrix4(matriz);
    const base = this.p.length / 3, { position: p, normal: n, uv: u } = geo.attributes;
    for (let k = 0; k < p.count; k++) { this.p.push(p.getX(k), p.getY(k), p.getZ(k)); this.n.push(n.getX(k), n.getY(k), n.getZ(k)); this.u.push(u ? u.getX(k) : 0, u ? u.getY(k) : 0); }
    if (geo.index) for (let k = 0; k < geo.index.count; k++) this.i.push(base + geo.index.getX(k)); else for (let k = 0; k < p.count; k++) this.i.push(base + k);
    geo.dispose(); return this;
  }
  malha(material) {
    const g = new T.BufferGeometry();
    g.setAttribute('position', new T.BufferAttribute(new Float32Array(this.p), 3));
    g.setAttribute('normal', new T.BufferAttribute(new Float32Array(this.n), 3));
    g.setAttribute('uv', new T.BufferAttribute(new Float32Array(this.u), 2));
    g.setIndex(this.i); return new T.Mesh(g, material);
  }
}
export const lugar = (pos, rot, esc) => {
  const m = new T.Matrix4(), q = new T.Quaternion();
  if (rot instanceof T.Quaternion) q.copy(rot);
  else if (rot) { const a = new T.Quaternion(); q.setFromAxisAngle(V(0, 1, 0), rot[1] || 0); q.multiply(a.setFromAxisAngle(V(1, 0, 0), rot[0] || 0)); q.multiply(a.setFromAxisAngle(V(0, 0, 1), rot[2] || 0)); }
  return m.compose(pos, q, esc || V(1, 1, 1));
};
/* tubo reto entre dois pontos */
export const tubo = (a, b, r, r2 = r, lados = 10) => {
  const d = b.clone().sub(a), g = new T.CylinderGeometry(r2, r, d.length(), lados, 1);
  return g.applyMatrix4(lugar(a.clone().add(b).multiplyScalar(.5), new T.Quaternion().setFromUnitVectors(CIMA, d.normalize())));
};
export const cabo = (pontos, r, n = 40) => new T.TubeGeometry(new T.CatmullRomCurve3(pontos), n, r, 6);
/* sarrafo: caixa com o veio da madeira correndo no comprimento, medido em metros */
export const sarrafo = (l, a, p, semente = 0) => {
  const g = new T.BoxGeometry(l, a, p), u = g.attributes.uv, dims = [[p, a], [p, a], [l, p], [l, p], [l, a], [l, a]];
  for (let f = 0; f < 6; f++) for (let k = 0; k < 4; k++) {
    const i = f * 4 + k, x = u.getX(i) * dims[f][0], y = u.getY(i) * dims[f][1], gira = dims[f][0] < dims[f][1];
    u.setXY(i, (gira ? x : y) * 1.7 + semente * .37 + f * .13, (gira ? y : x) * .42 + semente * .61);
  }
  return g;
};

/* ---- texturas desenhadas ---- */
const tela2d = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
export function texMadeira() {
  const [c, x] = tela2d(256, 1024), r = dado(7);
  x.fillStyle = '#cfb48c'; x.fillRect(0, 0, 256, 1024);
  for (let i = 0; i < 150; i++) {
    const px = r() * 256, l = .4 + r() * 2.2, amp = 2 + r() * 7, f = .002 + r() * .004, fase = r() * 9;
    x.strokeStyle = `rgba(${r() < .75 ? '112,78,44' : '240,214,172'},${.05 + r() * .16})`; x.lineWidth = l; x.beginPath();
    for (let y = -10; y <= 1034; y += 16) x.lineTo(px + Math.sin(y * f + fase) * amp, y); x.stroke();
  }
  for (let i = 0; i < 3; i++) { const kx = 30 + r() * 196, ky = r() * 1024; for (let k = 9; k > 0; k--) { x.strokeStyle = `rgba(80,46,20,${.32 - k * .03})`; x.lineWidth = 1.4; x.beginPath(); x.ellipse(kx, ky, k * 1.7, k * 4.4, 0, 0, 7); x.stroke(); } x.fillStyle = 'rgba(66,36,16,.8)'; x.beginPath(); x.ellipse(kx, ky, 3.4, 7, 0, 0, 7); x.fill(); }
  const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = 4; return t;
}
/* ruído que emenda nas bordas: chão, névoa e grão */
export function texRuido(n = 256) {
  const r = dado(21), soma = [0, 1, 2, 3].map(() => new Float32Array(n * n));
  soma.forEach((alvo, canal) => {
    let peso = 1, total = 0;
    for (let g = canal === 3 ? n : 8; g <= n; g *= 2) {
      const v = new Float32Array(g * g).map(() => r()), e = g / n;
      for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
        const fx = x * e, fy = y * e, ix = fx | 0, iy = fy | 0, sx = fx - ix, sy = fy - iy, ax = sx * sx * (3 - 2 * sx), ay = sy * sy * (3 - 2 * sy), jx = (ix + 1) % g, jy = (iy + 1) % g;
        alvo[y * n + x] += peso * ((v[iy * g + ix] * (1 - ax) + v[iy * g + jx] * ax) * (1 - ay) + (v[jy * g + ix] * (1 - ax) + v[jy * g + jx] * ax) * ay);
      }
      total += peso; peso *= .55;
    }
    for (let i = 0; i < n * n; i++) alvo[i] /= total;
  });
  const [c, x] = tela2d(n, n), d = x.createImageData(n, n);
  for (let i = 0; i < n * n; i++) { d.data[i * 4] = soma[0][i] * 255; d.data[i * 4 + 1] = soma[1][i] * 255; d.data[i * 4 + 2] = soma[3][i] * 255; d.data[i * 4 + 3] = 255; }
  x.putImageData(d, 0, 0);
  const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.colorSpace = T.NoColorSpace; return t;
}

/* ---- pernas de tripé ---- */
export function pernas(c, pe, alto, raio, r, giro = .4) {
  for (let i = 0; i < 3; i++) {
    const a = giro + i * Math.PI * 2 / 3, p = V(pe.x + Math.cos(a) * raio, .012, pe.z + Math.sin(a) * raio), meio = V(pe.x, alto, pe.z);
    c.mais(tubo(meio, p, r, r * .85, 8));
    c.mais(tubo(V(pe.x, alto * .42, pe.z), meio.clone().lerp(p, .6), r * .6, r * .6, 6));
    c.mais(tubo(p.clone().setY(0), p.clone().setY(.03), r * 1.7, r * 1.7, 8));
  }
}

/* ---- refletor de lente (fresnel) ---- */
export function refletor(preto, ferro, { pos, alvo, escala = 1, pendurado = 0 }) {
  const dir = alvo.clone().sub(pos).normalize(), q = new T.Quaternion().setFromUnitVectors(V(0, 0, 1), dir);
  const olho = new T.Matrix4().lookAt(V(0, 0, 0), dir.clone().negate(), CIMA); q.setFromRotationMatrix(olho);
  const M = lugar(pos, q, V(escala, escala, escala)), por = (g, p, rot) => preto.mais(g.applyMatrix4(lugar(p, rot)), M);
  const perfil = [[0, -.21], [.09, -.21], [.125, -.185], [.13, -.12], [.15, -.115], [.15, -.09], [.135, -.085], [.135, -.05], [.155, -.045], [.155, -.02], [.14, -.015], [.14, .03], [.165, .04], [.165, .13], [.15, .13]];
  por(new T.LatheGeometry(perfil.map(([x, y]) => new T.Vector2(x, y)), 28), V(0, 0, 0), [Math.PI / 2, 0, 0]);
  por(new T.BoxGeometry(.17, .07, .2), V(0, -.15, -.05));
  /* moldura e abas */
  for (const [x, y, w, h] of [[0, .172, .37, .02], [0, -.172, .37, .02], [.176, 0, .02, .35], [-.176, 0, .02, .35]]) por(new T.BoxGeometry(w, h, .022), V(x, y, .14));
  const aba = (larg, comp, abre, giro) => {
    const s = new T.Shape(); s.moveTo(-larg / 2, 0); s.lineTo(larg / 2, 0); s.lineTo(larg * .74, comp); s.lineTo(-larg * .74, comp); s.closePath();
    const g = new T.ExtrudeGeometry(s, { depth: .004, bevelEnabled: false });
    g.applyMatrix4(lugar(V(0, .178, .148), [Math.PI / 2 - abre, 0, 0])); g.applyMatrix4(lugar(V(0, 0, 0), [0, 0, giro])); preto.mais(g, M);
  };
  aba(.3, .2, .62, 0); aba(.3, .2, .5, Math.PI); aba(.3, .15, .85, Math.PI / 2); aba(.3, .15, .85, -Math.PI / 2);
  /* garfo, sempre no prumo */
  const lado = V(0, 1, 0).cross(dir).normalize(), s = pendurado ? 1 : -1, e = escala;
  const a = pos.clone().addScaledVector(lado, .2 * e), b = pos.clone().addScaledVector(lado, -.2 * e), a2 = a.clone().add(V(0, s * .26 * e, 0)), b2 = b.clone().add(V(0, s * .26 * e, 0));
  ferro.mais(tubo(a, a2, .011 * e)); ferro.mais(tubo(b, b2, .011 * e)); ferro.mais(tubo(a2, b2, .011 * e));
  for (const p of [a, b]) preto.mais(tubo(p.clone().addScaledVector(lado, -.02), p.clone().addScaledVector(lado, .02), .035 * e));
  const nó = pos.clone().add(V(0, s * .26 * e, 0));
  if (pendurado) { ferro.mais(tubo(nó, V(nó.x, pendurado, nó.z), .016)); preto.mais(new T.BoxGeometry(.07, .1, .07), lugar(V(nó.x, pendurado - .01, nó.z))); }
  else {
    const y = nó.y;
    ferro.mais(tubo(V(pos.x, y, pos.z), V(pos.x, y * .62, pos.z), .011, .011)); ferro.mais(tubo(V(pos.x, y * .64, pos.z), V(pos.x, y * .32, pos.z), .015, .015)); preto.mais(tubo(V(pos.x, y * .34, pos.z), V(pos.x, .14, pos.z), .019, .019));
    for (const k of [.63, .33]) preto.mais(tubo(V(pos.x, y * k - .035, pos.z), V(pos.x, y * k + .035, pos.z), .027));
    pernas(preto, pos, .62, .56, .011, pos.x * 2);
    const r = dado((pos.x * 97 + pos.z * 31) | 0), tras = pos.clone().addScaledVector(dir, -.2 * e);
    preto.mais(cabo([tras, V(tras.x + .07, y * .7, tras.z - .05), V(pos.x + .05, y * .3, pos.z - .03), V(pos.x + .12, .012, pos.z - .1), V(pos.x + .5 * r(), .012, pos.z - .6), V(pos.x - .7 * r(), .012, pos.z - 1.5), V(pos.x + 1.2, .012, pos.z - 2.6)], .008, 60));
  }
  return { pos: pos.clone(), dir, boca: pos.clone().addScaledVector(dir, .125 * escala), q, raio: .148 * escala };
}

/* ---- câmera de cinema com dois rolos, no tripé ---- */
export function camera(preto, ferro, { pos, alvo, alto = 1.42 }) {
  const dir = alvo.clone().sub(pos).setY(0).normalize(), q = new T.Quaternion().setFromRotationMatrix(new T.Matrix4().lookAt(V(0, 0, 0), dir.clone().negate(), CIMA));
  const M = lugar(V(pos.x, alto, pos.z), q), por = (g, p, rot, c = preto) => c.mais(g.applyMatrix4(lugar(p, rot)), M);
  por(new T.BoxGeometry(.13, .2, .3), V(0, .14, 0)); por(new T.BoxGeometry(.06, .13, .16), V(.092, .15, -.03));
  por(new T.CylinderGeometry(.045, .05, .13, 20), V(0, .14, .21), [Math.PI / 2, 0, 0]); por(new T.CylinderGeometry(.06, .06, .035, 20), V(0, .14, .24), [Math.PI / 2, 0, 0], ferro);
  por(new T.BoxGeometry(.2, .15, .07), V(0, .14, .33)); por(new T.BoxGeometry(.24, .005, .15), V(0, .235, .4), [.35, 0, 0]);
  for (const [z, y] of [[-.1, .385], [.115, .36]]) { por(new T.CylinderGeometry(.135, .135, .055, 32), V(0, y, z), [0, 0, Math.PI / 2]); por(new T.CylinderGeometry(.05, .05, .065, 20), V(0, y, z), [0, 0, Math.PI / 2], ferro); }
  por(new T.CylinderGeometry(.022, .03, .16, 14), V(-.085, .2, -.16), [Math.PI / 2, 0, 0]);
  por(new T.BoxGeometry(.15, .035, .24), V(0, .02, 0)); por(new T.CylinderGeometry(.075, .05, .09, 20), V(0, -.045, 0));
  preto.mais(tubo(V(0, -.02, -.08), V(.05, -.16, -.52), .011).applyMatrix4(M));
  for (let i = 0; i < 3; i++) {
    const a = .5 + i * Math.PI * 2 / 3, p = V(pos.x + Math.cos(a) * .52, .02, pos.z + Math.sin(a) * .52), c = V(pos.x + Math.cos(a) * .05, alto - .08, pos.z + Math.sin(a) * .05), o = V(-Math.sin(a), 0, Math.cos(a)).multiplyScalar(.032);
    const joelho = c.clone().lerp(p, .52);
    preto.mais(tubo(c.clone().add(o), joelho.clone().add(o), .011)); preto.mais(tubo(c.clone().sub(o), joelho.clone().sub(o), .011)); preto.mais(tubo(joelho, p, .014)); preto.mais(tubo(joelho.clone().add(o), joelho.clone().sub(o), .017));
    ferro.mais(tubo(V(pos.x, .42, pos.z), joelho.clone().lerp(p, .45), .007));
  }
}

/* ---- trilho: dois tubos e dormentes de madeira ---- */
export function trilho(ferro, madeira, a, b) {
  const d = b.clone().sub(a), comp = d.length(), u = d.clone().normalize(), l = V(u.z, 0, -u.x), ang = Math.atan2(-u.z, u.x);
  for (const s of [-.31, .31]) ferro.mais(tubo(a.clone().addScaledVector(l, s).setY(.075), b.clone().addScaledVector(l, s).setY(.075), .021, .021, 12));
  const n = Math.round(comp / .62);
  for (let i = 0; i <= n; i++) { const p = a.clone().addScaledVector(u, .12 + i * (comp - .24) / n).setY(.03); madeira.mais(sarrafo(.86, .04, .1, i), lugar(p, [0, ang + Math.PI / 2, 0])); }
}

/* ---- painel: moldura, montantes, travessas e escoras. A foto entra por fora. ---- */
export function painel(frente, costas, preto, L, A) {
  let madeira = frente; const m = .075, fundo = .11, s = (l, a, p, pos, rot, k) => madeira.mais(sarrafo(l, a, p, k), lugar(pos, rot));
  s(L + 2 * m, m, fundo + .035, V(0, A / 2 + m / 2, -.02), 0, 1); s(L + 2 * m, m, fundo + .035, V(0, -A / 2 - m / 2, -.02), 0, 2);
  s(m, A, fundo + .035, V(L / 2 + m / 2, 0, -.02), 0, 3); s(m, A, fundo + .035, V(-L / 2 - m / 2, 0, -.02), 0, 4);
  for (const x of [-L / 2 + .2, 0, L / 2 - .2]) s(.09, .13, .5, V(x, -A / 2 - m - .035, -.02), 0, 41 + x); // pés
  madeira = costas;                                                                    // daqui para baixo só se vê por trás
  s(L, A, .012, V(0, 0, -.012), 0, 5);                                                 // compensado atrás da foto
  const n = Math.max(3, Math.round(L / .95));
  for (let i = 1; i < n; i++) s(.045, A, .07, V(-L / 2 + i * L / n, 0, -.055), 0, 6 + i);
  for (const y of [-A / 6, A / 6]) s(L, .045, .07, V(0, y, -.1), 0, 20 + y);
  for (const x of [-L * .32, L * .32]) {                                               // escoras até o chão
    const y0 = -A / 2 - .16, topo = V(x, A * .24, -.12), pe = V(x, y0, -A * .42), d = pe.clone().sub(topo);
    madeira.mais(sarrafo(.07, d.length(), .045, x), lugar(topo.clone().add(pe).multiplyScalar(.5), new T.Quaternion().setFromUnitVectors(CIMA, d.normalize())));
    s(.07, .045, A * .42, V(x, y0 + .03, -A * .21), 0, 31 + x);
    preto.mais(new T.LatheGeometry([[0, 0], [.17, .01], [.2, .05], [.15, .1], [0, .12]].map(([a, b]) => new T.Vector2(a, b)), 18), lugar(V(x, y0 + .05, -A * .36), 0, V(1, 1, 1.5)));
  }
}

/* contorno de cantos redondos, com ou sem furo */
export const contorno = (w, h, r, Tipo = T.Shape) => {
  const s = new Tipo(), x = w / 2 - r, y = h / 2 - r;                                 // o próprio arco emenda a reta: ponto repetido vira triângulo torto
  s.absarc(x, -y, r, -Math.PI / 2, 0); s.absarc(x, y, r, 0, Math.PI / 2); s.absarc(-x, y, r, Math.PI / 2, Math.PI); s.absarc(-x, -y, r, Math.PI, Math.PI * 1.5); return s;
};
export { V };
