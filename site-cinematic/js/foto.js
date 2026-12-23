/* A foto do guincho pintada no painel. De longe é foto; de perto acorda: farol, giroflex, chuva. */
import * as T from '../vendor/three.js';

/* medidas em pixels de cada foto */
export const CENAS = {
  g: { arq: 'cena-g', W: 1920, H: 1080, altura: 3.6, cantos: [[1016, 533], [1290, 523], [1284, 567], [1016, 572]], lamp: [[1117, 346], [1358, 322]], chao: .705 },
  m: { arq: 'cena-m', W: 1080, H: 1350, altura: 4.5, cantos: [[124, 645], [409, 635], [402, 680], [124, 686]], lamp: [[235, 438], [468, 416]], chao: .665 }
};

export function materialFoto(cena, ruido) {
  const { W, H, lamp, chao } = cena;
  return new T.ShaderMaterial({
    uniforms: {
      tFoto: { value: null }, tLuz: { value: null }, tAmbar: { value: null }, tNome: { value: null }, tRuido: { value: ruido },
      rNome: { value: new T.Vector4(0, 0, 1, 1) }, temNome: { value: 0 }, tam: { value: new T.Vector2(W / H, H) }, chao: { value: chao }, janela: { value: 1 },
      lampA: { value: new T.Vector2(lamp[0][0] / H, lamp[0][1] / H) }, lampB: { value: new T.Vector2(lamp[1][0] / H, lamp[1][1] / H) },
      nivel: { value: 0 }, farol: { value: 0 }, giro: { value: 0 }, roda: { value: 0 }, gira: { value: 0 }, chuva: { value: 0 }, perto: { value: 0 }, vida: { value: 0 }
    },
    vertexShader: `varying vec2 st; void main(){ st = vec2(uv.x, 1. - uv.y); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }`,
    fragmentShader: `
      precision highp float;
      uniform sampler2D tFoto, tLuz, tAmbar, tNome, tRuido;
      uniform vec4 rNome; uniform vec2 tam, lampA, lampB;
      uniform float temNome, chao, nivel, farol, giro, roda, gira, chuva, perto, vida, janela;
      varying vec2 st;
      float s1(float n){ n = fract(n * .1031); n *= n + 33.33; n *= n + n; return fract(n); }
      /* uma camada de riscos de chuva: colunas, cada uma com a sua velocidade */
      float riscos(vec2 p, float n, float vel, float comp, float fina, float s, float dens){
        p.x += p.y * .085;
        float c = floor(p.x * n), r = s1(c + s), y = p.y * comp + r * 37. - vida * vel * (.86 + .28 * s1(c * 1.7 + s + 9.));
        float k = floor(y), f = y - k, x = fract(p.x * n) - .5 - (s1(k * 1.3 + c * 2.3 + s) - .5) * .66;
        return step(s1(k * 3.1 + c * .7 + s + 5.), dens) * smoothstep(0., .42, f) * smoothstep(.52, .44, f) * smoothstep(fina, fina * .25, abs(x));
      }
      void main(){
        vec2 p = vec2(st.x * tam.x, st.y);                                  // medida em alturas de foto
        vec3 foto = texture2D(tFoto, st).rgb;
        vec2 n = (st - rNome.xy) / rNome.zw;
        if (temNome > 0. && n.x > 0. && n.x < 1. && n.y > 0. && n.y < 1.) { vec4 tinta = texture2D(tNome, n); foto = mix(foto, tinta.rgb, tinta.a * temNome); }

        float rua = smoothstep(chao, chao + .03, st.y);
        vec4 r1 = texture2D(tRuido, vec2(p.x * 1.6, p.y * 5. - vida * .22)), r2 = texture2D(tRuido, vec2(p.x * 2.3 + .4, p.y * 7. + vida * .31));
        vec3 luz = texture2D(tLuz, st + vec2((r1.r - .5) * .004, (r2.r - .5) * .011) * rua * chuva).rgb;
        vec3 halo = texture2D(tLuz, st, 4.2).rgb * .6 + texture2D(tLuz, st, 5.6).rgb * .7;
        float forca = max(luz.r, max(luz.g, luz.b));

        /* giroflex: dois faróis girando, um de costas para o outro */
        float ca = mix(.4, cos(gira), roda), cb = mix(.4, cos(gira + 2.7), roda), ia = giro * (.32 + .78 * pow(.5 + .5 * ca, 2.5)), ib = giro * (.32 + .78 * pow(.5 + .5 * cb, 2.5));
        vec2 da = p - lampA, db = p - lampB;
        float ma = exp(-dot(da, da) / .0085), mb = exp(-dot(db, db) / .0085), ambar = clamp((foto.r - foto.b) * 2.4, 0., 1.);
        vec3 c = foto * (1. - forca * (1. - farol) * .9 * (1. - max(ma, mb)));
        c *= mix(vec3(1.), vec3(.2) + vec3(.95, .9, .85) * ia, ma * ambar);
        c *= mix(vec3(1.), vec3(.2) + vec3(.95, .9, .85) * ib, mb * ambar);

        /* a luz âmbar que o giroflex joga na lataria, no nome e no asfalto */
        vec3 lavado = texture2D(tAmbar, st).rgb;
        float varre = ia * exp(-abs(p.x - lampA.x + .05 * sin(gira)) * 1.3) + ib * exp(-abs(p.x - lampB.x + .05 * sin(gira + 2.7)) * 1.3);
        c += lavado * varre * .62;
        vec2 ea = (da - vec2(sin(gira) * .05, 0.)) * vec2(1., 1.7), eb = (db - vec2(sin(gira + 2.7) * .05, 0.)) * vec2(1., 1.7);
        float brilhoA = ia * exp(-length(ea) * 15.), brilhoB = ib * exp(-length(eb) * 15.);
        c += vec3(1., .47, .08) * (brilhoA + brilhoB) * .5;

        /* faróis no ar molhado e no asfalto que treme com a chuva */
        c += halo * farol * .2 * (.55 + .9 * mix(.45, r1.g, chuva));
        c += luz * farol * rua * chuva * (r1.r + r2.r - .98) * .8;
        c = max(c, 0.);

        if (chuva > 0.) {
          vec3 pega = vec3(.06, .075, .11) + halo * farol * 1.25 + vec3(1., .55, .18) * (brilhoA + brilhoB) * 1.1;
          float gota = riscos(p, 190., 14., 8.4, .3, 3., .5) * .5 + riscos(p + .37, 112., 10.5, 6., .24, 41., .42) * .7 + riscos(p + .71, 58., 8., 4.1, .15, 77., .3) * .8;
          c += pega * gota * chuva * 1.9;
          /* respingo: pontos que nascem e somem no asfalto */
          vec2 g = vec2(p.x * 70., p.y * 150.), cel = floor(g); float ph = s1(cel.x * 1.3 + cel.y * 57.) + vida * 1.7, q = floor(ph), fr = ph - q;
          float cai = step(.86, s1(cel.x * 3.1 + cel.y * 17. + q * 7.)) * smoothstep(.5, .1, length(fract(g) - .5)) * (1. - fr) * smoothstep(chao + .02, chao + .12, st.y);
          c += (vec3(.03, .04, .06) + halo * .9) * cai * chuva;
          /* chuva colada na lente, já dentro da cena */
          vec2 s = gl_FragCoord.xy / janela; s.y = 1. - s.y;
          float lente = riscos(s, 13., 5.6, 1.9, .05, 13., .16) + riscos(s + .43, 21., 6.4, 2.3, .06, 29., .2) * .7;
          c += (vec3(.045, .055, .08) + halo * .3) * lente * chuva * perto;
        }
        /* longe da lente é um painel iluminado por refletor: quente no meio, caindo nas pontas */
        float queda = mix(1.05 - .55 * length((st - vec2(.55, .42)) * vec2(1.1, 1.)), 1., perto);
        c = c * nivel * queda + vec3(.05, .035, .018) * nivel * (1. - perto) * queda;
        gl_FragColor = vec4(c + (texture2D(tRuido, gl_FragCoord.xy / 256.).b - .5) / 160., 1.);
      }`
  });
}
