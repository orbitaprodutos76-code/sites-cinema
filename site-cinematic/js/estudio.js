/* O estúdio em 3D: aparelho, refletores, chão, painel e a câmera que atravessa tudo. */
import * as T from '../vendor/three.js';
import { Costura, V, lugar, tubo, cabo, refletor, camera as camaraDeCinema, trilho, painel, texMadeira, texRuido, contorno, pernas } from './objetos.js';
import { CENAS, materialFoto } from './foto.js';
import { trilha, passaSuave, mistura, dado, faixa } from './util.js';

const VEM = new T.Vector3(), RAD = Math.PI / 180, QUENTE = new T.Color(1, .72, .4);

/* Onde fica cada coisa. O celular vê uma fatia estreita, então o cenário dele é outro. */
const PLANTA = {
  deitado: {
    foto: 'g', fov: 30, tela: .36, D: V(0, 1.3, 0), painel: [V(3.05, 1.975, -11), -14],
    recuo: { pos: V(.46, -.06, 1.62), ndc: [-.47, .1] },
    refletores: [
      { pos: V(-2.01, 2.78, -5.4), alvo: V(.1, .5, -.4), escala: 1.15, i: 1 },
      { pos: V(.62, 3.2, -7.4), alvo: V(.35, 0, -2.6), escala: 1.1, pendurado: 4.1, i: .9 },
      { pos: V(2.34, 3.22, -7.13), alvo: V(1.5, 0, -2.7), escala: 1.1, pendurado: 4.1, i: .85 }       // no alto, acima do painel: acende à vista e não tapa a foto
    ],
    luzPainel: { pos: V(-1.75, 3, -7.1), alvo: V(3.1, 2, -11), escala: 1.2, i: 1 },
    camera: { pos: V(-.3, 0, -3), alvo: V(3, 0, -11) }, trilho: [V(.95, 0, -1.7), V(1.75, 0, -7.6)],
    meio: [V(1.02, 1.24, -1.6), -11, .6]
  },
  emPe: {
    foto: 'm', fov: 44, tela: .21, D: V(0, 1.34, 0), painel: [V(.95, 2.425, -9.6), -9],
    recuo: { pos: V(.1, -.1, .78), ndc: [-.04, .46] },
    refletores: [
      { pos: V(-1.06, 1.84, -3.85), alvo: V(.15, .4, -.2), escala: 1.05, i: 1 },
      { pos: V(-.74, 2.8, -4.4), alvo: V(.3, 0, -1.6), escala: 1, pendurado: 5.7, i: .9 },
      { pos: V(.12, 1.68, -1.5), alvo: V(.06, 1.1, .9), escala: .56, pendurado: 5.7, i: .4 }
    ],
    luzPainel: { pos: V(-2.35, 3.5, -6.2), alvo: V(.9, 2.4, -9.6), escala: 1.2, i: 1 },
    camera: { pos: V(-.34, 0, -2.7), alvo: V(.9, 0, -9.6) }, trilho: [V(.4, 0, -1.3), V(.72, 0, -6.6)],
    inteiro: [V(.66, 1.3, 1.05), -1.4, 4.6]                                             // o painel de ponta a ponta no quadro, antes do mergulho
  }
};

export class Estudio {
  constructor(tela, pagina, Tm) {
    this.pagina = pagina; this.Tm = Tm; this.tela = tela;
    const r = this.r = new T.WebGLRenderer({ canvas: tela, alpha: true, antialias: true, powerPreference: 'high-performance', failIfMajorPerformanceCaveat: false });
    r.setClearColor(0x050404, 1); r.toneMapping = T.ACESFilmicToneMapping; r.autoClear = true; r.info.autoReset = true;
    this.ruido = texRuido(); this.madeira = texMadeira();
    this.toque = matchMedia('(pointer: coarse)').matches;
    this.teto = Math.min(devicePixelRatio || 1, this.toque ? 2 : 1.6); this.nitidez = this.teto; this.fotos = {};
    this.mede();
  }

  /* ---------- tamanho da janela: escolhe a planta e refaz o aparelho na proporção dela ---------- */
  mede(w = innerWidth, h = innerHeight) {
    this.w = w; this.h = h; const a = w / h, tipo = a < .9 ? 'emPe' : 'deitado';
    this.r.setPixelRatio(this.nitidez); this.r.setSize(w, h, false);
    if (tipo !== this.tipo) { this.tipo = tipo; this.P = PLANTA[tipo]; this.monta(); }
    this.cam.aspect = a; this.cam.updateProjectionMatrix();
    if (this.a !== a || this.hv !== h) { this.a = a; this.hv = h; this.aparelho(); this.roteiro(); }
    const e = this.toque ? .32 : .42; this.alvo.setSize(Math.max(64, w * e | 0), Math.max(64, h * e | 0));
    this.uf.janela.value = h * this.nitidez;
    this.pagina.style.width = this.pagina.style.height = '';
  }

  /* ---------- montagem do cenário ---------- */
  monta() {
    const P = this.P, C = this.cena = new T.Scene(), cena = this.foto = CENAS[P.foto];
    this.cam = new T.PerspectiveCamera(P.fov, 1, .02, 60); this.a = 0;
    this.alvo ||= new T.WebGLRenderTarget(64, 64, { depthBuffer: true }); this.espelho = new T.PerspectiveCamera(); this.matEspelho = new T.Matrix4();

    const mPreto = new T.MeshStandardMaterial({ color: 0x1b1917, roughness: .52, metalness: .15 }), mFerro = new T.MeshStandardMaterial({ color: 0x8d8983, roughness: .36, metalness: .55 });
    const mMadeira = new T.MeshStandardMaterial({ map: this.madeira, roughness: .82, metalness: 0 });
    const mDormente = new T.MeshStandardMaterial({ map: this.madeira, color: 0x8f6f55, roughness: .9, metalness: 0 });      // madeira pisada e escura
    this.mats = { mPreto, mFerro, mMadeira };
    const preto = new Costura(), ferro = new Costura(), madeira = new Costura(), solto = new Costura(), soltoFerro = new Costura();

    /* refletores */
    const todos = [...P.refletores, P.luzPainel];
    this.luzes = todos.map((o, k) => {
      const perto = this.P.foto === 'm' && (k === 1 || k === 2), b = refletor(perto ? solto : preto, perto ? soltoFerro : ferro, o), s = new T.SpotLight(0xffd3a0, 0, 0, k === 3 ? .66 : .42, k === 3 ? .95 : .75, 1.6);
      s.position.copy(b.boca); s.target.position.copy(o.alvo); C.add(s, s.target);
      return { ...b, i: o.i, spot: s, alvo: o.alvo };
    });
    this.rasteiro = new T.HemisphereLight(0x6f6659, 0x15110d, .0); C.add(this.rasteiro);
    this.brilho = new T.PointLight(0xdfe8ff, 0, 1.6, 2); C.add(this.brilho);

    /* grade do teto, câmera, trilho e uma caixa de cabos no fundo */
    const teto = P.refletores[1].pendurado, larg = P.foto === 'g' ? 7 : 3.4;
    for (const z of [-4.4, P.refletores[1].pos.z]) ferro.mais(tubo(V(-larg, teto, z), V(larg, teto, z), .026));
    for (const x of [-larg * .55, larg * .42]) ferro.mais(tubo(V(x, teto + .05, -1), V(x, teto + .05, -10), .026));
    camaraDeCinema(preto, ferro, P.camera); trilho(ferro, madeira, ...P.trilho);

    /* painel */
    const A = cena.altura, L = A * cena.W / cena.H, [cp, giro] = P.painel, g = this.gPainel = new T.Group(); g.position.copy(cp); g.rotation.y = giro * RAD; C.add(g);
    const pm = new Costura(), pc = new Costura(), pp = new Costura(); painel(pm, pc, pp, L, A); this.costas = [pc.malha(mMadeira), pp.malha(mPreto)]; g.add(pm.malha(mMadeira), ...this.costas);
    this.mFoto = materialFoto(cena, this.ruido); this.uf = this.mFoto.uniforms;
    const f = new T.Mesh(new T.PlaneGeometry(L, A), this.mFoto); f.position.z = .004; g.add(f);
    this.painelMedida = { L, A }; g.updateMatrixWorld(true);
    if (this.fotos[P.foto]) this.vesteFoto();

    this.solto = this.P.foto === 'm' ? [solto.malha(mPreto), soltoFerro.malha(mFerro)] : []; C.add(preto.malha(mPreto), ferro.malha(mFerro), madeira.malha(mDormente), ...this.solto);
    this.chao(C); this.nevoa(C); this.poeira(C); this.lente(C);
    this.gAparelho = new T.Group(); this.gAparelho.position.copy(P.D); C.add(this.gAparelho);
    if (this.nomeArte) this.poeNome(this.nomeArte);
  }

  /* chão preto encerado: reflexo borrado mais a poça de luz de cada refletor */
  chao(C) {
    const n = this.luzes.length;
    const u = this.uc = { tReflexo: { value: this.alvo.texture }, tRuido: { value: this.ruido }, mE: { value: this.matEspelho }, lp: { value: this.luzes.map(l => l.boca) }, ld: { value: this.luzes.map(l => l.dir) }, li: { value: this.luzes.map(() => 0) }, tela: { value: V(0, 1, 0) }, luzTela: { value: 0 }, giraP: { value: new T.Vector3(Math.cos(this.P.painel[1] * RAD), Math.sin(this.P.painel[1] * RAD), this.painelMedida.L / 2) }, painel: { value: 0 }, centro: { value: this.P.painel[0] }, solo: { value: 0 } };
    this.mChao = new T.Mesh(new T.PlaneGeometry(60, 60), new T.ShaderMaterial({
      uniforms: u,
      vertexShader: `uniform mat4 mE; varying vec4 e; varying vec3 m; void main(){ vec4 w = modelMatrix * vec4(position, 1.); m = w.xyz; e = mE * w; gl_Position = projectionMatrix * viewMatrix * w; }`,
      fragmentShader: `
        precision highp float; uniform sampler2D tReflexo, tRuido; uniform vec3 lp[${n}], ld[${n}], centro, tela, giraP; uniform float li[${n}], painel, solo, luzTela; varying vec4 e; varying vec3 m;
        void main(){
          vec3 V = cameraPosition - m; float d = length(V); V /= d;
          float cimento = texture2D(tRuido, m.xz * .22).r, fino = texture2D(tRuido, m.xz * 1.9 + .3).g, gasto = smoothstep(.36, .66, cimento);
          vec2 q = e.xy / e.w + (vec2(fino, cimento) - .5) * vec2(.012, .03);
          float esp = mix(.010, .034, gasto); vec3 r = vec3(0.); float w = 0.;
          for (int i = -3; i <= 3; i++) { float k = float(i), p = exp(-k * k * .16); r += texture2D(tReflexo, q + vec2(k * .0016 * (fino - .5) * 4., k * esp)).rgb * p; w += p; }
          r /= w;
          float fres = mix(.1, .8, pow(1. - clamp(V.y, 0., 1.), 3.2)) * mix(1., .55, gasto);
          vec3 poca = vec3(0.);
          for (int i = 0; i < ${n}; i++) {
            vec3 p = m - lp[i]; float x = length(p), a = dot(p / x, ld[i]);
            poca += vec3(1., .72, .44) * li[i] * smoothstep(.915, .985, a) * max(0., -p.y / x) / (x * x) * 5.;
            vec3 h = normalize(V - p / x); poca += vec3(1., .7, .4) * li[i] * pow(max(h.y, 0.), mix(420., 90., gasto)) * smoothstep(.86, .97, a) * .5;
          }
          vec3 base = vec3(.052, .048, .044) * (.45 + 1.1 * cimento) * (.7 + .6 * fino);
          vec3 gt = m - tela; float dt = dot(gt.xz, gt.xz);
          vec3 c = base * (poca * 8. + solo + vec3(.66, .8, 1.) * luzTela * 7. / (1. + dt * .5)) + r * fres + poca * .012;
          /* o painel pousa no chão: clarão quente na frente e sombra no pé */
          vec2 pp = m.xz - centro.xz; pp = vec2(pp.x * giraP.x - pp.y * giraP.y, pp.x * giraP.y + pp.y * giraP.x); float fora = max(0., abs(pp.x) - giraP.z);
          c += base * vec3(1., .74, .46) * li[3] * 5. * exp(-fora * 1.6) * smoothstep(-.1, .5, pp.y) * exp(-max(pp.y, 0.) * .55); c *= 1. - .9 * exp(-fora * 5.) * exp(-abs(pp.y) * 7.);
          c = mix(c, vec3(.02, .0165, .013) * (.3 + solo * 4.), smoothstep(7., 24., d) * .8);
          gl_FragColor = vec4(c + (texture2D(tRuido, gl_FragCoord.xy / 256.).b - .5) / 150., 1.);
        }`
    }));
    this.mChao.rotation.x = -Math.PI / 2; C.add(this.mChao);
  }

  /* ar com poeira: um clarão no fundo e o feixe de cada refletor */
  nevoa(C) {
    const soma = { blending: T.CustomBlending, blendEquation: T.AddEquation, blendSrc: T.OneFactor, blendDst: T.OneFactor, blendSrcAlpha: T.ZeroFactor, blendDstAlpha: T.OneFactor, transparent: true, depthWrite: false };
    this.soma = soma;
    const [cp] = this.P.painel, larg = this.P.foto === 'g' ? 26 : 15;
    this.un = { forca: { value: 0 }, tRuido: { value: this.ruido }, vida: { value: 0 } };
    const fundo = new T.Mesh(new T.PlaneGeometry(larg, 9), new T.ShaderMaterial({
      ...soma, uniforms: this.un, vertexShader: `varying vec2 u; void main(){ u = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }`,
      fragmentShader: `precision highp float; uniform float forca, vida; uniform sampler2D tRuido; varying vec2 u;
        void main(){ vec2 p = u - vec2(.42, .2); float g = exp(-dot(p * vec2(1.7, 1.5), p * vec2(1.7, 1.5)) * 5.5), n = texture2D(tRuido, u * vec2(1.3, .6) + vec2(vida * .004, 0.)).r;
          ${this.P.foto === 'g' ? 'vec2 p2 = u - vec2(.63, .3); g = max(g, exp(-dot(p2 * vec2(3.1, 2.6), p2 * vec2(3.1, 2.6)) * 3.2) * .85);' : ''}
          float ripa = .82 + .18 * smoothstep(.0, .5, abs(fract(u.x * ${(larg * 1.6).toFixed(1)}) - .5) * 2.);
          vec3 c = mix(vec3(.30, .17, .08), vec3(.46, .32, .18), g) * g * (.35 + .9 * n) * ripa * forca * smoothstep(0., .03, u.y);
          gl_FragColor = vec4(c + (texture2D(tRuido, gl_FragCoord.xy / 256.).b - .5) / 150. * step(.001, forca), 0.); }`
    }));
    fundo.position.set(cp.x * .4, 4.5, cp.z - 3.4); C.add(fundo);

    this.luzes.forEach((l, k) => {
      const comp = k === 3 ? 4.6 : 5.6, r0 = l.raio * .82, r1 = r0 + comp * .235, g = new T.CylinderGeometry(r1, r0, comp, 48, 1, true);
      g.applyMatrix4(lugar(V(0, comp / 2, 0))); g.applyMatrix4(lugar(l.boca, new T.Quaternion().setFromUnitVectors(V(0, 1, 0), l.dir)));
      l.uf = { forca: { value: 0 }, tRuido: this.un.tRuido, vida: this.un.vida, o: { value: l.boca }, d: { value: l.dir }, comp: { value: comp } };
      const m = new T.Mesh(g, new T.ShaderMaterial({
        ...soma, side: T.BackSide, uniforms: l.uf,
        vertexShader: `varying vec3 n, v, m; varying float x; void main(){ x = uv.y; m = (modelMatrix * vec4(position, 1.)).xyz; vec4 q = viewMatrix * vec4(m, 1.); v = q.xyz; n = normalMatrix * normal; gl_Position = projectionMatrix * q; }`,
        fragmentShader: `precision highp float; uniform float forca, vida, comp; uniform vec3 o, d; uniform sampler2D tRuido; varying vec3 n, v, m; varying float x;
          void main(){ float b = abs(dot(normalize(n), normalize(v))); b = pow(b, 2.4);
            float a = dot(m - o, d) / comp, q = pow(1. - clamp(a, 0., 1.), 1.7) * (.35 + .65 / (1. + a * 9.));
            float f = texture2D(tRuido, m.xy * .33 + vec2(vida * .012, m.z * .2 - vida * .008)).r * .7 + texture2D(tRuido, m.zy * .8 - vec2(vida * .02, 0.)).g * .5;
            q *= smoothstep(.25, 1.6, -v.z) * smoothstep(0., .5, m.y) * (.45 + .95 * f);
            gl_FragColor = vec4(vec3(1., .74, .46) * b * q * forca * 1.05 + (texture2D(tRuido, gl_FragCoord.xy / 256.).b - .5) / 170. * step(.001, forca), 0.); }`
      })); m.frustumCulled = false; C.add(m);

      /* a boca: vidro com anéis e o halo em volta */
      const disco = new T.Mesh(new T.PlaneGeometry(1, 1), new T.ShaderMaterial({
        uniforms: l.uv = { forca: { value: 0 } }, vertexShader: `varying vec2 u; varying float f; void main(){ u = uv * 2. - 1.; vec4 q = modelViewMatrix * vec4(position, 1.); f = max(0., dot(normalize(normalMatrix * vec3(0., 0., 1.)), normalize(-q.xyz))); gl_Position = projectionMatrix * q; }`,
        fragmentShader: `precision highp float; uniform float forca; varying vec2 u; varying float f; void main(){ float r = length(u); if (r > 1.) discard; float fio = fwidth(r * 7.), anel = 1. - .05 * smoothstep(.55, .98, fract(r * 7.)) * smoothstep(.6, .1, fio) * smoothstep(.15, .5, r); float q = exp(-r * r * 2.6), n = clamp(exp(-r * r * 5.5) * 1.5 * (.25 + f), 0., 1.);
          vec3 c = mix(vec3(1., .6, .29), vec3(1., .95, .87), smoothstep(1.02, .3, r)) * mix(.72, 1.12, smoothstep(1., .55, r)) * anel * min(1., forca * 1.25) * (.6 + .4 * f); gl_FragColor = vec4(vec3(.018, .016, .015) + c, 1.); }`
      })); disco.scale.setScalar(l.raio * 2); disco.position.copy(l.boca); disco.quaternion.copy(l.q); C.add(disco); if (this.P.foto === 'm' && (k === 1 || k === 2)) this.solto.push(disco);
    });
  }
  lente(C) {
    this.luzes.forEach(l => {
      l.uh = { forca: { value: 0 }, giz: { value: 1 } };
      const h = new T.Mesh(new T.PlaneGeometry(2, 2), new T.ShaderMaterial({
        ...this.soma, uniforms: l.uh, vertexShader: `varying vec2 u; void main(){ u = position.xy; vec4 c = viewMatrix * modelMatrix * vec4(0., 0., 0., 1.); c.xy += position.xy * ${(l.raio * 5.4).toFixed(3)}; c.z += .12; gl_Position = projectionMatrix * c; }`,
        fragmentShader: `precision highp float; uniform float forca; varying vec2 u; void main(){ float r = length(u), g = (exp(-r * r * 26.) * .62 + exp(-r * 4.4) * .55 * smoothstep(1., .5, r)) * smoothstep(.1, .2, r); gl_FragColor = vec4(mix(vec3(1., .5, .19), vec3(1., .66, .36), exp(-r * r * 30.)) * g * forca, 0.); }`
      })); h.position.copy(l.boca); h.frustumCulled = false; h.renderOrder = 5; C.add(h);
    });
    /* sombra das bordas e grão de filme, numa passada só. Onde a página aparece, o buraco é preto e nada muda. */
    this.ug = { tRuido: { value: this.ruido }, salto: { value: new T.Vector2() }, forca: { value: 0 }, janela: { value: new T.Vector2(1, 1) } };
    this.grao = new T.Mesh(new T.PlaneGeometry(2, 2), new T.ShaderMaterial({
      uniforms: this.ug, transparent: true, depthTest: false, depthWrite: false, blending: T.CustomBlending, blendEquation: T.AddEquation, blendSrc: T.ZeroFactor, blendDst: T.SrcColorFactor, blendSrcAlpha: T.ZeroFactor, blendDstAlpha: T.OneFactor,
      vertexShader: `varying vec2 u; void main(){ u = position.xy; gl_Position = vec4(position.xy, 0., 1.); }`,
      fragmentShader: `precision highp float; uniform sampler2D tRuido; uniform vec2 salto; uniform float forca; varying vec2 u; void main(){ float g = texture2D(tRuido, gl_FragCoord.xy / 256. + salto).b; float v = 1. - .42 * smoothstep(.55, 1.55, length(u)); gl_FragColor = vec4(vec3(mix(1., v * (1. - .065 * g), forca)), 1.); }`
    })); this.grao.frustumCulled = false; this.grao.renderOrder = 99; C.add(this.grao);
  }
  /* poeira que só aparece quando cruza um feixe */
  poeira(C) {
    const n = this.toque ? 260 : 460, r = dado(5), p = new Float32Array(n * 3), s = new Float32Array(n), em = this.P.foto === 'm';
    for (let i = 0; i < n; i++) { p.set([(r() - .5) * (em ? 3.4 : 7) + .4, .15 + r() * 3.1, -8.5 + r() * 9.4], i * 3); s[i] = r(); }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(p, 3)); g.setAttribute('s', new T.BufferAttribute(s, 1));
    const k = this.luzes.length; this.up = { vida: this.un.vida, o: this.uc.lp, d: this.uc.ld, li: { value: this.luzes.map(() => 0) }, px: { value: 900 } };
    const m = new T.Points(g, new T.ShaderMaterial({
      ...this.soma, uniforms: this.up,
      vertexShader: `attribute float s; uniform float vida, px, li[${k}]; uniform vec3 o[${k}], d[${k}]; varying float f;
        void main(){ vec3 p = position + vec3(sin(vida * .11 + s * 40.) * .28, sin(vida * .07 + s * 71.) * .2, cos(vida * .09 + s * 23.) * .28); f = 0.;
          for (int i = 0; i < ${k}; i++) { vec3 q = p - o[i]; float x = length(q), a = dot(q / x, d[i]); f += li[i] * smoothstep(.955, .985, a) / (.5 + x * .7); }
          vec4 v = viewMatrix * vec4(p, 1.); float z = -v.z; f *= smoothstep(.25, .8, z) * (.5 + s); gl_PointSize = clamp(px * (.0022 + .0032 * s * s) / z, 1., 9.); gl_Position = projectionMatrix * v; }`,
      fragmentShader: `precision highp float; varying float f; void main(){ float r = length(gl_PointCoord - .5); gl_FragColor = vec4(vec3(1., .8, .56) * f * smoothstep(.5, .1, r) * .85, 0.); }`
    })); m.frustumCulled = false; C.add(m);
  }

  /* ---------- o aparelho: a tela tem a proporção exata da janela ---------- */
  aparelho() {
    const g = this.gAparelho; for (const m of [...g.children]) { m.geometry.dispose(); g.remove(m); }
    const P = this.P, h = P.tela, w = h * this.a, cel = P.foto === 'm', D = P.D; this.telaMedida = { w, h };
    const preto = new Costura(), ferro = new Costura(), borda = new Costura(), frente = h * (cel ? .005 : .006);
    /* a borda cobre um fio da página e esconde a emenda. No primeiro quadro esse fio cai fora da janela, porque a borda está um pouco à frente. */
    const e = .9 * frente / (h / 2 / Math.tan(P.fov / 2 * RAD));
    const anel = (W, H, R, w, h, dy, prof, z, c, chanfro = 0) => c.mais(moldura(W, H, R, w, h, dy, prof, z, chanfro));
    if (cel) {
      const topo = h * .058, base = h * .04, lado = h * .011, H = h + topo + base, W = w + lado * 2, dy = (topo - base) / 2, R = w * .15;
      anel(W, H, R, w * (1 - e), h * (1 - e), dy, h * .004, frente - h * .004, borda);
      const corpo = new T.ExtrudeGeometry(contorno(W + h * .012, H + h * .012, R + h * .006), { depth: h * .045, bevelEnabled: true, bevelSize: h * .006, bevelThickness: h * .006, bevelOffset: -h * .006, bevelSegments: 4, curveSegments: 16 });
      ferro.mais(corpo.applyMatrix4(lugar(V(0, dy, -h * .054))));
      for (const y of [.18, .06]) ferro.mais(new T.BoxGeometry(h * .006, h * .085, h * .014), lugar(V(W / 2 + h * .007, h * y + dy, -h * .028)));
      preto.mais(new T.CylinderGeometry(h * .0085, h * .0085, h * .002, 20), lugar(V(0, h / 2 + topo * .52, frente), [Math.PI / 2, 0, 0]));
      ferro.mais(contornoFino(w * .3, h * .0045), lugar(V(0, -h / 2 - base * .55, frente + h * .001)));
      /* garra e haste */
      preto.mais(new T.BoxGeometry(W + h * .06, h * .1, h * .05), lugar(V(0, dy - h * .12, -h * .085))); for (const s of [-1, 1]) preto.mais(new T.BoxGeometry(h * .022, h * .1, h * .085), lugar(V(s * (W / 2 + h * .025), dy - h * .12, -h * .045)));
      const y0 = -h * .12 + dy; ferro.mais(new T.CylinderGeometry(h * .028, h * .028, h * .09, 18), lugar(V(0, y0, -h * .15), [Math.PI / 2, 0, 0]));
      ferro.mais(tubo(V(0, y0 + h * .05, -h * .19), V(0, -D.y * .45, -h * .19), h * .02)); preto.mais(tubo(V(0, -D.y * .4, -h * .19), V(0, .1 - D.y, -h * .19), h * .032));
      const pe = new Costura(); pernas(pe, V(0, 0, -h * .19), .55, .3, .008, .5); preto.mais(pe.malha().geometry, lugar(V(0, -D.y, 0)));
    } else {
      const b = h * .026, base = h * .05, H = h + b + base, W = w + b * 2, dy = (b - base) / 2;
      anel(W, H, h * .02, w * (1 - e), h * (1 - e), dy, h * .016, frente - h * .016, borda, h * .004);
      preto.mais(new T.ExtrudeGeometry(contorno(W * .995, H * .99, h * .02), { depth: h * .05, bevelEnabled: true, bevelSize: h * .02, bevelThickness: h * .02, bevelOffset: -h * .02, bevelSegments: 4, curveSegments: 8 }).applyMatrix4(lugar(V(0, dy, -h * .085))));
      preto.mais(new T.BoxGeometry(W * .5, H * .5, h * .09), lugar(V(0, dy, -h * .13)));
      ferro.mais(new T.BoxGeometry(h * .035, h * .006, .001), lugar(V(0, -h / 2 - base * .55, frente + .0004)));
      /* haste e tripé de monitor de set */
      preto.mais(new T.BoxGeometry(h * .3, h * .3, h * .05), lugar(V(0, -h * .05, -h * .2))); preto.mais(tubo(V(-h * .1, -h * .05, -h * .26), V(h * .1, -h * .05, -h * .26), h * .05));
      ferro.mais(tubo(V(0, h * .06, -h * .27), V(0, -D.y * .6, -h * .27), .014)); preto.mais(tubo(V(0, -D.y * .56, -h * .27), V(0, .14 - D.y, -h * .27), .02));
      for (const y of [-.56]) preto.mais(tubo(V(0, D.y * y - .04, -h * .27), V(0, D.y * y + .04, -h * .27), .029));
      const pe = new Costura(); pernas(pe, V(0, 0, -h * .27), .6, .46, .012, .5); preto.mais(pe.malha().geometry, lugar(V(0, -D.y, 0)));
      preto.mais(cabo([V(.05, -h * .2, -h * .16), V(.09, -h * 1.1, -h * .2), V(.03, -D.y * .7, -h * .3), V(.12, .012 - D.y, -.2), V(.5, .012 - D.y, -.7), V(.3, .012 - D.y, -1.6), V(-.6, .012 - D.y, -2.8)], .006, 60));
    }
    const mVidro = this.mats.mVidro ||= new T.MeshStandardMaterial({ color: 0x050505, roughness: .6, metalness: 0 });
    const quadro = borda.malha(cel ? mVidro : this.mats.mPreto), corpo3 = ferro.malha(this.mats.mFerro); g.add(preto.malha(this.mats.mPreto), corpo3, quadro);
    quadro.renderOrder = 3; corpo3.renderOrder = 4;

    /* o contorno do aparelho pega um fio de luz desde o começo do recuo: sem ele a tela parece um retângulo solto */
    const Wf = cel ? w + h * .022 : w + h * .052, Hf = cel ? h * 1.098 : h * 1.076, df = cel ? h * .009 : h * .012, Rf = cel ? w * .15 : h * .02, ef = h * (cel ? .0055 : .0046), aro = contorno(Wf, Hf, Rf); aro.holes.push(contorno(Wf - 2 * ef, Hf - 2 * ef, Math.max(Rf - ef, .0001), T.Path));
    this.uFio ||= { forca: { value: 0 }, meia: { value: new T.Vector2() } }; this.uFio.meia.value.set(Wf / 2, Hf / 2);
    const fio = new T.Mesh(new T.ShapeGeometry(aro, 16), new T.ShaderMaterial({ ...this.soma, side: T.DoubleSide, uniforms: this.uFio, vertexShader: `uniform vec2 meia; varying vec2 u; void main(){ u = position.xy / meia; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }`,
      fragmentShader: `precision highp float; uniform float forca; varying vec2 u; void main(){ float cima = smoothstep(-.2, 1.05, u.y), lado = smoothstep(-1., 1., u.x); gl_FragColor = vec4(mix(vec3(.5, .58, .72), vec3(1., .74, .46), cima * .8) * (.12 + .75 * cima * (.45 + .55 * lado) + .2 * lado) * forca, 0.); }` }));
    fio.position.set(0, cel ? df : -h * .012, frente + h * .0012); fio.renderOrder = 5; g.add(fio);

    /* o buraco: aqui o 3D fica transparente e quem aparece é a página de verdade, embaixo */
    this.ub ||= { escuro: { value: 0 } };
    const furo = new T.Mesh(new T.PlaneGeometry(w * 1.012, h * 1.008), new T.ShaderMaterial({
      uniforms: this.ub, blending: T.NoBlending, depthFunc: T.AlwaysDepth, vertexShader: `void main(){ gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }`, fragmentShader: `uniform float escuro; void main(){ gl_FragColor = vec4(0., 0., 0., escuro); }`
    })); g.add(furo); furo.renderOrder = 2; this.furo = furo;                              // passa por cima de tudo que está atrás da tela
    this.brilho.position.copy(D).add(V(h * .12, -h * (cel ? .82 : .86), h * .3)); this.brilho.distance = cel ? 2.6 : 3.4; this.uc.tela.value.copy(D); this.uc.tela.value.z -= .1; g.updateMatrixWorld(true);
  }

  /* ---------- o caminho da câmera ---------- */
  roteiro() {
    const { P, a, Tm, foto } = this, t2 = Math.tan(P.fov / 2 * RAD), D = P.D, d0 = P.tela / 2 / t2, { L, A } = this.painelMedida, [cp, giro] = P.painel, yaw = giro * RAD;
    const normal = V(Math.sin(yaw), 0, Math.cos(yaw)), dir = V(Math.cos(yaw), 0, -Math.sin(yaw));
    /* câmera de frente para a foto, vendo "vis" pixels de altura, com o centro em (x, y) da foto */
    const diante = (x, y, vis) => {
      const vw = vis * a; x = vw >= foto.W ? foto.W / 2 : Math.min(foto.W - vw / 2, Math.max(vw / 2, x)); y = Math.min(foto.H - vis / 2, Math.max(vis / 2, y));
      const d = vis / foto.H * A / 2 / t2; return cp.clone().addScaledVector(dir, (x / foto.W - .5) * L).add(V(0, (.5 - y / foto.H) * A, 0)).addScaledVector(normal, d);
    };
    const cheia = Math.min(foto.H, foto.W / a) * .965, emPe = P.foto === 'm';
    const visFim = emPe ? cheia : Math.min(cheia, Math.max(640, 760 / a, this.h / 1.12)), meioX = emPe ? 60 + visFim * a / 2 : 1150 - .145 * visFim * a, meioY = emPe ? foto.H / 2 : 588;
    const pertoV = emPe ? Math.min(cheia, Math.max(490 / a, 800)) : visFim, vista = diante(emPe ? 304 : meioX, emPe ? 650 : meioY, pertoV), entra = diante(emPe ? 330 : 1060, foto.H / 2, cheia), fim = diante(meioX, meioY, visFim);
    this.enquadre = { visFim, cheia };

    /* fim do recuo: o aparelho cai no lugar pedido do quadro */
    const p1 = D.clone().add(P.recuo.pos), alcance = P.recuo.pos.z, mw = t2 * a * alcance, mh = t2 * alcance, estreito = P.foto === 'g' ? Math.min(1, a / 1.6) : 1;
    const yaw1 = Math.atan2(P.recuo.pos.x, alcance) - Math.atan(-P.recuo.ndc[0] * estreito * mw / alcance) * 1, pitch1 = Math.atan2(-P.recuo.pos.y, alcance) - Math.atan(P.recuo.ndc[1] * mh / alcance);
    const q = Tm, meio = (o, em) => [em, o[0].x, o[0].y, o[0].z, o[1] * RAD, o[2] * RAD], k = [
      [q.recuo, D.x, D.y, D.z + d0, 0, 0], [q.recuoFim, p1.x, p1.y, p1.z, yaw1, pitch1], [q.viagem, p1.x, p1.y, p1.z, yaw1, pitch1],
      ...(P.inteiro ? [meio(P.inteiro, q.painel + .75), [q.painel + 1.65, P.inteiro[0].x + .01, P.inteiro[0].y + .02, P.inteiro[0].z - .22, P.inteiro[1] * RAD, P.inteiro[2] * RAD]] : [meio(P.meio, mistura(q.viagem, q.dentro, .48))]), [q.dentro - .7, entra.x, entra.y, entra.z, yaw, 0], [q.pintou + .15, vista.x, vista.y, vista.z, yaw, 0], [q.frase + .5, fim.x, fim.y, fim.z, yaw, 0]     // no celular chega no nome e depois abre, para mostrar a plataforma
    ];
    this.voo = [1, 2, 3, 4, 5].map(i => trilha(k.map(l => [l[0], l[i]]))); this.d0 = d0;
    this.paradas = { recuo: k[1].slice(1), fim: k.at(-1).slice(1) };
  }

  /* ---------- fotos e nome ---------- */
  poeFotos(tipo, { foto, luzes, ambar }) {
    const faz = i => { const x = new T.Texture(i); x.flipY = false; x.colorSpace = T.NoColorSpace; x.minFilter = T.LinearMipmapLinearFilter; x.generateMipmaps = true; x.anisotropy = 4; x.needsUpdate = true; return x; };
    this.fotos[tipo] = { tFoto: faz(foto), tLuz: faz(luzes), tAmbar: faz(ambar) }; if (tipo === this.P.foto) this.vesteFoto();
  }
  vesteFoto() { for (const [k, v] of Object.entries(this.fotos[this.P.foto])) this.uf[k].value = v; }
  poeNome(arte) {
    this.nomeArte = arte; const { W, H } = this.foto; if (arte.cena !== this.foto.arq) return;
    this.uf.tNome.value?.dispose(); const x = new T.CanvasTexture(arte.tela); x.flipY = false; x.colorSpace = T.NoColorSpace; x.premultiplyAlpha = false; x.anisotropy = 4;
    this.uf.tNome.value = x; this.uf.rNome.value.set(arte.x / W, arte.y / H, arte.w / W, arte.h / H); this.uf.temNome.value = 1; this.uf.mNome.value.set(...arte.paraUV); this.uf.duas.value = arte.linhas.length > 1 ? 1 : 0; this.r.initTexture(x);
  }

  /* ---------- fôlego: se o aparelho não acompanha, baixa a nitidez; depois, o reflexo do chão ---------- */
  folego(dt) {
    if (!dt || document.hidden) return; this.soma1 = (this.soma1 || 0) + dt; this.n1 = (this.n1 || 0) + 1; if (this.n1 < 36) return;
    const media = this.soma1 / this.n1; this.soma1 = this.n1 = 0; if (media > 1 / 40) this.alivia(); this.fps = 1 / media;
  }
  alivia(k = .8) {
    const um = Math.min(1, this.teto), desce = p => { if (this.nitidez <= p + .01) return false; this.nitidez = Math.max(p, this.nitidez * k); this.r.setPixelRatio(this.nitidez); this.uf.janela.value = this.h * this.nitidez; return true; };
    if (desce(um)) return true;
    if (!this.semReflexo) { this.semReflexo = true; this.r.setRenderTarget(this.alvo); this.r.clear(); this.r.setRenderTarget(null); return true; }
    return desce(um * .8);
  }

  /* dentro da foto o estúdio some e sobra fôlego: a nitidez volta ao normal e é medida de novo */
  troca(naFoto) {
    if (naFoto === !!this.naFoto) return; this.naFoto = naFoto; if (naFoto) this.nitEstudio = this.nitidez;
    this.nitidez = naFoto ? Math.max(this.nitidez, Math.min(this.teto, 1.25)) : this.nitEstudio; this.r.setPixelRatio(this.nitidez); this.uf.janela.value = this.h * this.nitidez; this.soma1 = this.n1 = 0;
  }

  /* deixa tudo na placa de vídeo antes de a câmera sair do lugar */
  async aquece() {
    for (const x of Object.values(this.fotos[this.P.foto] || {})) this.r.initTexture(x);
    this.acende(9e9); this.poeCamera(9e9, 0); this.r.compileAsync ? await this.r.compileAsync(this.cena, this.cam) : this.r.compile(this.cena, this.cam);
    const T0 = this.Tm; this.ensaio = true; for (const t of [T0.recuoFim, T0.viagem + 2.2, T0.fim]) { this.quadro(t, t); await new Promise(r => setTimeout(r, 0)); }
    /* mede quanto custa um quadro pesado e já começa na nitidez certa */
    const gl = this.r.getContext(), px = new Uint8Array(4), custo = () => { const a = performance.now(); this.quadro(T0.viagem + 2, 1); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); return performance.now() - a; };
    if (!window.__filme.manual) for (let i = 0; i < 4; i++) { custo(); const c = this.custo = custo(); if (c < 20 || !this.alivia(Math.min(.85, Math.sqrt(18 / c)))) break; await new Promise(r => setTimeout(r, 0)); }
    this.ensaio = false;
  }

  /* ---------- um quadro ---------- */
  acende(t) {
    const Q = this.Tm, liga = (a, d = .5) => 1 - Math.exp(-Math.max(0, t - a) / d * 4.2), baixa = 1 - .55 * passaSuave(t, Q.painel, Q.painel + 2);
    const ar = 1 - .62 * passaSuave(t, Q.viagem + .2, Q.viagem + 1.7);                 // com a câmera dentro do feixe o ar não pode lavar a cena
    const v = [liga(Q.luz1) * baixa, liga(Q.luz2) * baixa, liga(Q.luz3) * baixa, liga(Q.painel, .8)];
    this.luzes.forEach((l, i) => {
      const f = v[i] * l.i; l.spot.intensity = f * (i === 3 ? 150 : 62); l.uf.forca.value = f * (i === 3 ? .55 : 1) * ar; l.uv.forca.value = liga([Q.luz1, Q.luz2, Q.luz3, Q.painel][i]) * 1.1; l.f = f; const olho = VEM.copy(this.cam.position).sub(l.boca).normalize().dot(l.dir); l.uh.forca.value = f * Math.max(.12, olho) * (.55 + .45 * ar);
      this.uc.li.value[i] = f * (i === 3 ? 1 : mistura(.45, 1, ar)); this.up.li.value[i] = f;
    });
    const total = (v[0] + v[1] + v[2]) / 3; this.un.forca.value = .06 + .66 * total * (1 - .3 * passaSuave(t, Q.painel, Q.painel + 2)); this.uc.solo.value = .03 + .12 * total; this.rasteiro.intensity = .12 + .5 * total;
    /* a tela branca é a única luz do estúdio até o primeiro refletor */
    const clara = passaSuave(t, Q.recuo + .1, Q.recuo + 1.1) * (1 - .45 * passaSuave(t, Q.claquete, Q.espera)); this.brilho.intensity = clara * (this.P.foto === 'm' ? .05 : .16); this.uc.luzTela.value = clara; this.uFio.forca.value = passaSuave(t, Q.recuo + .1, Q.recuo + .9) * (.55 + .45 * total);
    return v;
  }
  poeCamera(t, vida) {
    const F = window.__filme, Q = this.Tm; let p;
    if (F.calmo) p = t < Q.recuo + .5 ? this.voo.map(f => f(Q.recuo)) : t < Q.viagem + .5 ? this.paradas.recuo : this.paradas.fim;
    else p = this.voo.map(f => f(t));
    const solta = F.calmo ? 0 : passaSuave(t, Q.recuo + 2, Q.recuoFim + 1), dentro = passaSuave(t, Q.dentro - 3, Q.dentro), amp = solta * mistura(this.P.tela * .016, .006, dentro);
    this.cam.position.set(p[0] + Math.sin(vida * .61) * amp, p[1] + Math.sin(vida * .47 + 1) * amp * .7, p[2]);
    this.cam.rotation.set(p[4], p[3], 0, 'YXZ'); this.cam.updateMatrixWorld(true);
  }
  /* câmera do reflexo: a mesma, vista por baixo do chão */
  reflete() {
    const c = this.cam, e = this.espelho, p = c.position, d = V(0, 0, -1).applyQuaternion(c.quaternion);
    e.position.set(p.x, -p.y, p.z); e.up.set(0, 1, 0); e.lookAt(p.x + d.x, -p.y - d.y, p.z + d.z); e.projectionMatrix.copy(c.projectionMatrix); e.updateMatrixWorld(true); e.matrixWorldInverse.copy(e.matrixWorld).invert();
    this.matEspelho.set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1).multiply(e.projectionMatrix).multiply(e.matrixWorldInverse);
    this.mChao.visible = this.grao.visible = false; const ap = this.gAparelho.visible; this.gAparelho.visible = false;
    this.r.setRenderTarget(this.alvo); this.r.clear(); this.r.render(this.cena, e); this.r.setRenderTarget(null);
    this.mChao.visible = this.grao.visible = true; this.gAparelho.visible = ap;
  }
  quadro(t, vida) {
    const Q = this.Tm, u = this.uf, F = window.__filme, calmo = F.calmo;
    if (!this.ensaio) this.troca(t >= Q.dentro);
    this.acende(t); this.poeCamera(t, vida); this.un.vida.value = vida;
    const acorda = calmo ? passaSuave(t, Q.viagem + .5, Q.viagem + 1.2) : passaSuave(t, Q.acorda, Q.acorda + 1.6), perto = calmo ? acorda : passaSuave(t, Q.dentro - 2.2, Q.dentro - .5);
    u.vida.value = calmo ? vida * .5 : vida; u.nivel.value = calmo ? .004 + .996 * passaSuave(t, Q.painel, Q.painel + .4) : .004 + .996 * (1 - Math.exp(-Math.max(0, t - Q.painel) * 3.2)); if (t < Q.painel && !calmo) u.nivel.value = .004;      // apagado é apagado: nada de caminhão antes da hora
    /* de longe é impressa, com as luzes paradas; de perto elas viram luz */
    u.farol.value = .66 + .34 * acorda; u.roda.value = calmo ? 0 : passaSuave(t, Q.acorda + .5, Q.acorda + 1.5); u.giro.value = .42 + .58 * (calmo ? acorda : u.roda.value); u.gira.value = calmo ? .9 : vida * 2 * Math.PI * .8; u.chuva.value = calmo ? acorda * .6 : passaSuave(t, Q.acorda + .2, Q.dentro - .6); u.perto.value = perto; u.pincel.value = calmo ? 2 : faixa(t, Q.pinta, Q.pintou); if (calmo) u.temNome.value = this.nomeArte ? passaSuave(t, Q.pinta, Q.pintou) : 0; u.calma.value = calmo ? perto : passaSuave(t, Q.dentro - 1, Q.pinta + 1);
    this.ub.escuro.value = .34 * passaSuave(t, Q.claquete, Q.espera); this.up.px.value = this.h * this.nitidez;
    this.ug.forca.value = passaSuave(t, Q.recuo + .3, Q.recuo + 1.8) * (1 - .55 * perto); const s = Math.floor(vida * 18); this.ug.salto.value.set(s * .618 % 1, s * .381 % 1);
    /* montantes, travessas e escoras: existem, mas de frente estão escondidos pela foto */
    for (const m of this.solto) m.visible = t < (calmo ? this.Tm.viagem + .5 : this.Tm.acorda - .6);                   // a câmera passa raspando nestes dois refletores, já fora do quadro: eles saem do caminho
    const lc = this.gPainel.worldToLocal(this.cam.position.clone()), atras = lc.z < .6 || Math.abs(lc.x) > this.painelMedida.L * .5 + lc.z; for (const m of this.costas) m.visible = atras;
    /* já em movimento, a moldura avança um fio sobre a página e esconde a borda serrilhada dela. No primeiro quadro do recuo, nada. */
    const fio = passaSuave(t, Q.recuo, Q.recuo + .5); this.furo.scale.set(mistura(1, (1 - 4 / this.w) / 1.012, fio), mistura(1, (1 - 4 / this.h) / 1.008, fio), 1);
    this.gAparelho.visible = this.cam.position.z > -.4 && t < Q.dentro;
    if (perto < 1 && !this.semReflexo) this.reflete(); this.mChao.visible = perto < 1;
    this.r.render(this.cena, this.cam); if (this.ensaio) return; this.prende(t); if (!F.manual) this.folego(F.dt);
  }

  /* cola a página de verdade no aparelho: a mesma conta da câmera, em CSS */
  prende(t) {
    const s = this.pagina.style, { w, h } = this, tm = this.telaMedida;
    if (t <= this.Tm.recuo && !this.forca) { if (t >= this.Tm.escuro || t < this.Tm.corta) s.transform = 'none'; s.visibility = ''; return; }
    const M = this.mTela ||= new T.Matrix4(); M.multiplyMatrices(this.cam.projectionMatrix, this.cam.matrixWorldInverse).multiply(this.gAparelho.matrixWorld);
    const e = M.elements, sx = tm.w / w, sy = tm.h / h, X = -tm.w / 2, Y = tm.h / 2;
    /* clipe = M · (X + sx·x, Y − sy·y, 0, 1) */
    const l = i => [e[i] * sx, -e[i + 4] * sy, e[i] * X + e[i + 4] * Y + e[i + 12]], cx = l(0), cy = l(1), cw = l(3);
    const nx = cx.map((v, i) => (v + cw[i]) * w / 2), ny = cy.map((v, i) => (cw[i] - v) * h / 2), k = 1 / cw[2];
    const cantos = [[0, 0], [w, 0], [0, h], [w, h]].map(([x, y]) => cw[0] * x + cw[1] * y + cw[2]), some = !this.gAparelho.visible || Math.min(...cantos) < .02;
    s.visibility = some ? 'hidden' : ''; if (some) return;
    const f = v => { const x = v * k; return Math.abs(x) < 1e-9 ? 0 : +x.toFixed(9); };
    this.ultima = [nx, ny, cw].map(l => l.map(f));
    s.transform = `matrix3d(${f(nx[0])},${f(ny[0])},0,${f(cw[0])},${f(nx[1])},${f(ny[1])},0,${f(cw[1])},0,0,1,0,${f(nx[2])},${f(ny[2])},0,1)`;
  }
}
/* moldura da tela em tiras, sem triangulação automática: um triângulo torto aqui riscaria a página */
function moldura(W, H, R, w, h, dy, prof, z, ch) {
  const volta = (l, a, r) => { const o = [], n = 9; for (const [sx, sy, a0] of [[1, 1, 0], [-1, 1, 1], [-1, -1, 2], [1, -1, 3]]) for (let i = 0; i < n; i++) { const t = (a0 + i / (n - 1)) * Math.PI / 2; o.push([sx * (l / 2 - r) + Math.cos(t) * r, sy * (a / 2 - r) + Math.sin(t) * r]); } return o; };
  const fora = volta(W, H, R), frente = volta(W - 2 * ch, H - 2 * ch, Math.max(R - ch, 1e-4)), dentro = fora.map(([x, y]) => [Math.max(-w / 2, Math.min(w / 2, x)), Math.max(-h / 2 - dy, Math.min(h / 2 - dy, y))]);
  const aneis = [fora.map(p => [...p, z]), fora.map(p => [...p, z + prof - ch]), frente.map(p => [...p, z + prof]), dentro.map(p => [...p, z + prof]), dentro.map(([x, y]) => [x * 1.02, (y + dy) * 1.02 - dy, z])], P = [];              // a parede de dentro abre para trás, senão apareceria no primeiro quadro
  for (let k = 0; k < 4; k++) for (let i = 0, n = fora.length; i < n; i++) { const a = aneis[k][i], b = aneis[k][(i + 1) % n], c = aneis[k + 1][(i + 1) % n], d = aneis[k + 1][i]; P.push(a, b, c, a, c, d); }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(new Float32Array(P.flat()), 3)); g.computeVertexNormals(); return g.applyMatrix4(lugar(V(0, dy, 0)));
}
/* tracinho arredondado da barra de início do celular */
const contornoFino = (w, h) => new T.ShapeGeometry(contorno(w, h, h / 2));
