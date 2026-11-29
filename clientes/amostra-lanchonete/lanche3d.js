// Lanche 3D da Chapa 77: hambúrguer procedural em Three.js.
// Cada ingrediente é uma peça própria; a cena expõe progresso (0..1) por camada para o scroll e para o "Monte o seu".
import * as THREE from 'three';
import { RoomEnvironment } from 'https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/environments/RoomEnvironment.js';

// ---------- texturas geradas em canvas (sem imagem externa) ----------
function tex(w, h, desenha, rep = 1) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  desenha(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep);
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}
let semente = 7; const rnd = () => (semente = (semente * 16807) % 2147483647) / 2147483647;
function ruido(ctx, w, h, n, cores, rMin, rMax, alfa) {
  for (let i = 0; i < n; i++) { ctx.globalAlpha = alfa * (0.4 + rnd() * 0.6); ctx.fillStyle = cores[(rnd() * cores.length) | 0];
    ctx.beginPath(); ctx.arc(rnd() * w, rnd() * h, rMin + rnd() * (rMax - rMin), 0, 7); ctx.fill(); }
  ctx.globalAlpha = 1;
}
const T = {
  pao: () => tex(512, 512, (x, w, h) => { const g = x.createRadialGradient(w / 2, h / 2, 20, w / 2, h / 2, w / 1.4);
      g.addColorStop(0, '#c8742a'); g.addColorStop(.5, '#a45318'); g.addColorStop(1, '#5c280a'); x.fillStyle = g; x.fillRect(0, 0, w, h);
      ruido(x, w, h, 1800, ['#e0953f', '#7e3a0e', '#c06a22', '#4a2008'], 1, 6, .22); }),
  miolo: () => tex(256, 256, (x, w, h) => { x.fillStyle = '#efd4a0'; x.fillRect(0, 0, w, h);
      ruido(x, w, h, 900, ['#d9b47a', '#f8e6c2', '#caa067'], 1, 4, .5); }),
  carne: () => tex(512, 512, (x, w, h) => { x.fillStyle = '#2b160c'; x.fillRect(0, 0, w, h);
      ruido(x, w, h, 4200, ['#4a2614', '#160904', '#5e3018', '#0d0502', '#7a3f1e', '#2a0f05'], 1, 7, .8); }, 2),
  carneRug: () => tex(256, 256, (x, w, h) => { x.fillStyle = '#888'; x.fillRect(0, 0, w, h);
      ruido(x, w, h, 2500, ['#fff', '#000', '#aaa', '#333'], 1, 4, .6); }, 2),
  tomate: () => tex(256, 256, (x, w, h) => { x.fillStyle = '#c92a1c'; x.fillRect(0, 0, w, h);
      x.translate(w / 2, h / 2); for (let i = 0; i < 5; i++) { x.rotate(Math.PI * 2 / 5); x.fillStyle = '#f0603e'; x.beginPath();
      x.ellipse(0, -h * .24, w * .1, h * .17, 0, 0, 7); x.fill(); x.fillStyle = '#f7d36b'; ruido(x, w * .1, h * .1, 6, ['#f7d36b'], 2, 4, .9); }
      x.setTransform(1, 0, 0, 1, 0, 0); ruido(x, w, h, 300, ['#a31a12', '#e2442e'], 1, 3, .4); }),
  folha: () => tex(512, 512, (x, w, h) => { x.fillStyle = '#4c9a22'; x.fillRect(0, 0, w, h);
      ruido(x, w, h, 900, ['#3a7d16', '#6fb83a', '#8fcf55', '#2f6a12'], 6, 26, .35); ruido(x, w, h, 1500, ['#a6dc70', '#2c5f10'], 1, 3, .4); }, 2),
  bacon: () => tex(256, 64, (x, w, h) => { for (let i = 0; i < h; i++) { const t = i / h; x.fillStyle = (Math.sin(t * 18) > .35) ? '#e9b08a' : '#7e1d10'; x.fillRect(0, i, w, 1); }
      ruido(x, w, h, 500, ['#6d1d10', '#d77d5a', '#3a120a'], 1, 3, .5); }),
};

// ---------- geometrias ----------
function paoBase() {
  const p = [new THREE.Vector2(0, 0), new THREE.Vector2(1.38, 0), new THREE.Vector2(1.5, .05), new THREE.Vector2(1.56, .16), new THREE.Vector2(1.55, .3), new THREE.Vector2(1.47, .38), new THREE.Vector2(0, .38)];
  const g = new THREE.LatheGeometry(p, 96);
  const casca = new THREE.Mesh(g, new THREE.MeshPhysicalMaterial({ map: T.pao(), roughness: .55, clearcoat: .25, clearcoatRoughness: .5, sheen: .4, sheenColor: new THREE.Color('#ffcc88') }));
  const corte = new THREE.Mesh(new THREE.CircleGeometry(1.47, 96), new THREE.MeshStandardMaterial({ map: T.miolo(), roughness: .95 }));
  corte.rotation.x = -Math.PI / 2; corte.position.y = .381;
  const o = new THREE.Group(); o.add(casca, corte); o.userData.altura = .38; return o;
}
function paoTopo() {
  const p = []; for (let i = 0; i <= 24; i++) { const a = i / 24 * Math.PI / 2; p.push(new THREE.Vector2(Math.cos(a) * 1.58 + .0, Math.sin(a) * 1.05 * (1 - .12 * Math.cos(a)))); }
  p[0] = new THREE.Vector2(1.5, 0); p.unshift(new THREE.Vector2(0, 0));
  const g = new THREE.LatheGeometry(p.map(v => new THREE.Vector2(Math.max(0, v.x), v.y)), 128);
  const casca = new THREE.Mesh(g, new THREE.MeshPhysicalMaterial({ map: T.pao(), roughness: .38, clearcoat: .75, clearcoatRoughness: .28, sheen: .35, sheenColor: new THREE.Color('#ffb060') }));
  const o = new THREE.Group(); o.add(casca);
  // gergelim: elipsoides espalhados sobre a cúpula
  const sem = new THREE.InstancedMesh(new THREE.SphereGeometry(.045, 10, 6).scale(1, .55, 1.9), new THREE.MeshStandardMaterial({ color: '#f5e6bd', roughness: .45 }), 140);
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler();
  for (let i = 0; i < 140; i++) {
    const u = rnd(), a = rnd() * Math.PI * 2, el = Math.acos(1 - u * .72); // concentra no alto
    const r = Math.sin(el) * 1.58, y = Math.cos(el) * 1.05 * (1 - .12 * Math.sin(el)) + .01;
    const n = new THREE.Vector3(Math.cos(a) * r, y, Math.sin(a) * r);
    e.set(-el * Math.cos(a), rnd() * 6, el * Math.sin(a)); q.setFromEuler(e);
    m.compose(n, q, new THREE.Vector3(1, 1, 1)); sem.setMatrixAt(i, m);
  }
  o.add(sem); o.userData.altura = 1.05; return o;
}
function carne() {
  const g = new THREE.CylinderGeometry(1.62, 1.58, .36, 96, 6);
  const pos = g.attributes.position, v = new THREE.Vector3();
  for (let i = 0; i < pos.count; i++) { v.fromBufferAttribute(pos, i); const a = Math.atan2(v.z, v.x);
    const r = Math.hypot(v.x, v.z); if (r > .5) { const k = 1 + .035 * Math.sin(a * 7) + .025 * Math.sin(a * 13 + 1) + .02 * (rnd() - .5); v.x *= k; v.z *= k; }
    v.y += .03 * Math.sin(a * 5) * (r / 1.6); pos.setXYZ(i, v.x, v.y, v.z); }
  g.computeVertexNormals();
  const mt = new THREE.MeshPhysicalMaterial({ map: (() => { const t = T.carne(); t.repeat.set(7, .3); return t; })(), bumpMap: (() => { const t = T.carneRug(); t.repeat.set(7, .3); return t; })(), bumpScale: 3.5, roughness: .62, clearcoat: .25, clearcoatRoughness: .6 });
  const o = new THREE.Group(); const me = new THREE.Mesh(g, mt); me.position.y = .18; o.add(me); o.userData.altura = .38; return o;
}
function queijo() {
  const g = new THREE.PlaneGeometry(3.0, 3.0, 90, 90); g.rotateX(-Math.PI / 2); g.rotateY(Math.PI / 4);
  const pos = g.attributes.position, v = new THREE.Vector3();
  for (let i = 0; i < pos.count; i++) { v.fromBufferAttribute(pos, i); const r = Math.hypot(v.x, v.z);
    const fora = Math.max(0, r - 1.6); const s = fora / (fora + .3); v.y = -s * .5 - fora * .15; // derrete pela borda do hambúrguer
    const k = r > 1.6 ? 1 - Math.min(.12, fora * .25) : 1; if (r > 1.6) { const f = 1.66 / r; v.x *= Math.max(f, k); v.z *= Math.max(f, k); } v.x *= k; v.z *= k; pos.setXYZ(i, v.x * (r > 1.6 ? 1 : k), v.y + .075, v.z * (r > 1.6 ? 1 : k)); }
  g.computeVertexNormals();
  const me = new THREE.Mesh(g, new THREE.MeshPhysicalMaterial({ color: '#eea010', roughness: .26, clearcoat: .5, clearcoatRoughness: .25, sheen: .3, side: THREE.DoubleSide, transmission: 0 }));
  me.castShadow = true; const o = new THREE.Group(); o.add(me); o.userData.altura = .06; return o;
}
function alface() {
  const g = new THREE.CircleGeometry(1.82, 160, 0, Math.PI * 2); g.rotateX(-Math.PI / 2);
  const pos = g.attributes.position, v = new THREE.Vector3();
  for (let i = 0; i < pos.count; i++) { v.fromBufferAttribute(pos, i); const r = Math.hypot(v.x, v.z), a = Math.atan2(v.z, v.x);
    const borda = Math.max(0, (r - 1.1) / .72); const k = 1 + .045 * Math.sin(a * 13) * borda;
    v.x *= k; v.z *= k; v.y = .07 * Math.sin(a * 11 + r * 5) * borda - .16 * borda * borda + .05; pos.setXYZ(i, v.x, v.y, v.z); }
  g.computeVertexNormals();
  const me = new THREE.Mesh(g, new THREE.MeshPhysicalMaterial({ map: T.folha(), roughness: .45, side: THREE.DoubleSide, sheen: .35, sheenColor: new THREE.Color('#a8f070'), clearcoat: .55, roughness: .35 }));
  const o = new THREE.Group(); o.add(me); o.userData.altura = .1; return o;
}
function tomate() {
  const o = new THREE.Group(); const mat = [new THREE.MeshStandardMaterial({ color: '#b8231a', roughness: .35 }), new THREE.MeshPhysicalMaterial({ map: T.tomate(), roughness: .25, clearcoat: .8 }), new THREE.MeshStandardMaterial({ color: '#b8231a' })];
  [[-.62, .0], [.62, .05]].forEach(([x, z], i) => { const s = new THREE.Mesh(new THREE.CylinderGeometry(1.0, 1.0, .16, 64), mat); s.position.set(x, .08 + i * .02, z); s.rotation.y = i; o.add(s); });
  o.userData.altura = .2; return o;
}
function bacon() {
  const o = new THREE.Group(); const t = T.bacon();
  for (let i = 0; i < 2; i++) { const g = new THREE.PlaneGeometry(3.2, .55, 80, 4); const pos = g.attributes.position, v = new THREE.Vector3();
    for (let j = 0; j < pos.count; j++) { v.fromBufferAttribute(pos, j); pos.setXYZ(j, v.x, v.y, .09 * Math.sin(v.x * 4 + i)); }
    g.computeVertexNormals(); g.rotateX(-Math.PI / 2);
    const me = new THREE.Mesh(g, new THREE.MeshPhysicalMaterial({ map: t, roughness: .4, clearcoat: .7, side: THREE.DoubleSide }));
    me.position.set(0, .08 + i * .05, (i - .5) * .55); me.rotation.y = (i - .5) * .5; o.add(me); }
  o.userData.altura = .14; return o;
}
function ovo() {
  const o = new THREE.Group();
  const cl = new THREE.CircleGeometry(1.45, 90); cl.rotateX(-Math.PI / 2); const pos = cl.attributes.position, v = new THREE.Vector3();
  for (let i = 0; i < pos.count; i++) { v.fromBufferAttribute(pos, i); const a = Math.atan2(v.z, v.x); const k = 1 + .09 * Math.sin(a * 3 + 1) + .05 * Math.sin(a * 7); pos.setXYZ(i, v.x * k, .02, v.z * k); }
  const clara = new THREE.Mesh(cl, new THREE.MeshPhysicalMaterial({ color: '#fbf6ea', roughness: .25, clearcoat: .7 }));
  const gema = new THREE.Mesh(new THREE.SphereGeometry(.42, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2).scale(1, .55, 1), new THREE.MeshPhysicalMaterial({ color: '#f7a20c', roughness: .15, clearcoat: 1 }));
  gema.position.set(.25, .03, -.1); o.add(clara, gema); o.userData.altura = .18; return o;
}
export const INGREDIENTES = { paoBase, carne, queijo, bacon, ovo, alface, tomate, paoTopo };

// ---------- cena ----------
export function criaCena(canvas, { pilha, mobile = false, fundo = null }) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: !fundo, powerPreference: 'high-performance', preserveDrawingBuffer: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, mobile ? 1.5 : 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = .82; renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const cena = new THREE.Scene(); if (fundo) cena.background = new THREE.Color(fundo);
  const pm = new THREE.PMREMGenerator(renderer); cena.environment = pm.fromScene(new RoomEnvironment(renderer), .04).texture; cena.environmentIntensity = .4;
  const cam = new THREE.PerspectiveCamera(30, 1, .1, 100);
  // luz de estúdio: chave quente, recorte laranja atrás, preenchimento frio
  const chave = new THREE.DirectionalLight('#fff1dc', 3.2); chave.position.set(4, 7, 5); chave.castShadow = true;
  chave.shadow.mapSize.set(mobile ? 1024 : 2048, mobile ? 1024 : 2048); chave.shadow.camera.left = chave.shadow.camera.bottom = -4; chave.shadow.camera.right = chave.shadow.camera.top = 4; chave.shadow.bias = -.0006; chave.shadow.radius = 6;
  const recorte = new THREE.DirectionalLight('#ff8a3c', 3.4); recorte.position.set(-5, 3, -6);
  const fill = new THREE.DirectionalLight('#9fc2ff', .6); fill.position.set(-4, 1, 6);
  cena.add(chave, recorte, fill, new THREE.HemisphereLight('#ffe2c0', '#2a1408', .35));
  // chão que só recebe sombra
  const chao = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), new THREE.ShadowMaterial({ opacity: .45 })); chao.rotation.x = -Math.PI / 2; chao.receiveShadow = true; cena.add(chao);
  const lanche = new THREE.Group(); cena.add(lanche);
  const pecas = [];
  function monta(lista) {
    pecas.forEach(p => lanche.remove(p.obj)); pecas.length = 0;
    let y = 0;
    for (const nome of lista) { const obj = INGREDIENTES[nome](); obj.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
      lanche.add(obj); pecas.push({ nome, obj, y, k: 0, gira: (rnd() - .5) * 1.2 }); y += obj.userData.altura * .92; }
    lanche.userData.altura = y; posiciona();
  }
  // k: 0 = no alto, fora da tela; 1 = assentado. Queda com aceleração e um leve "achatar" no impacto.
  function posiciona() {
    for (const p of pecas) { const k = Math.min(1, Math.max(0, p.k));
      const cai = 1 - Math.pow(1 - k, 2.6) ; // easeOut forte: começa rápido, freia ao encostar
      const alt = (1 - cai) * 7.5;
      const imp = k > .82 ? Math.sin((k - .82) / .18 * Math.PI) : 0; // amassa e volta
      p.obj.position.y = p.y + alt; p.obj.rotation.y = p.gira * (1 - cai);
      p.obj.scale.set(1 + imp * .05, 1 - imp * .12, 1 + imp * .05); p.obj.visible = k > 0.001; }
  }
  let w = 1, h = 1;
  function tamanho() { const r = canvas.getBoundingClientRect(); w = Math.max(1, r.width); h = Math.max(1, r.height); renderer.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); }
  // câmera: orbita em volta; az em graus, el em graus, dist relativa ao lanche
  const camEstado = { az: 28, el: 14, dist: 7.6, alvoY: 1.15 };
  function render() {
    const a = camEstado.az * Math.PI / 180, e = camEstado.el * Math.PI / 180, d = camEstado.dist;
    cam.position.set(Math.sin(a) * Math.cos(e) * d, camEstado.alvoY + Math.sin(e) * d, Math.cos(a) * Math.cos(e) * d);
    cam.lookAt(0, camEstado.alvoY, 0); renderer.render(cena, cam);
  }
  monta(pilha); tamanho();
  return { cena, cam: camEstado, pecas, monta, posiciona, render, tamanho, lanche, renderer };
}
