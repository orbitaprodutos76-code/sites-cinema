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
      rNome: { value: new T.Vector4(0, 0, 1, 1) }, temNome: { value: 0 }, mNome: { value: new T.Matrix3() }, duas: { value: 0 }, pincel: { value: 0 }, tam: { value: new T.Vector2(W / H, H) }, chao: { value: chao }, janela: { value: 1 },
      lampA: { value: new T.Vector2(lamp[0][0] / H, lamp[0][1] / H) }, lampB: { value: new T.Vector2(lamp[1][0] / H, lamp[1][1] / H) },
      nivel: { value: 0 }, farol: { value: 0 }, giro: { value: 0 }, roda: { value: 0 }, gira: { value: 0 }, chuva: { value: 0 }, calma: { value: 0 }, perto: { value: 0 }, vida: { value: 0 }
    },
    vertexShader: `varying vec2 st; void main(){ st = vec2(uv.x, 1. - uv.y); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }`,
    fragmentShader: `
      precision highp float;
      uniform sampler2D tFoto, tLuz, tAmbar, tNome, tRuido;
      uniform vec4 rNome; uniform vec2 tam, lampA, lampB;
      uniform mat3 mNome; uniform float temNome, duas, pincel, chao, nivel, farol, giro, roda, gira, chuva, calma, perto, vida, janela;
      varying vec2 st;
      float s1(float n){ n = fract(n * .1031); n *= n + 33.33; n *= n + n; return fract(n); }
      /* uma camada de riscos de chuva: colunas, cada uma com a sua velocidade */
      float riscos(vec2 p, float n, float vel, float comp, float fina, float s, float dens){
        p.x += p.y * .085;
        float c = floor(p.x * n), r = s1(c + s), y = p.y * comp + r * 37. - vida * vel * (.86 + .28 * s1(c * 1.7 + s + 9.));
        float k = floor(y), f = y - k, x = fract(p.x * n) - .5 - (s1(k * 1.3 + c * 2.3 + s) - .5) * .66;
        return step(s1(k * 3.1 + c * .7 + s + 5.), dens) * smoothstep(0., .42, f) * smoothstep(.52, .44, f) * smoothstep(fina, fina * .25, abs(x));
      }
      /* gota parada na lataria: borda escura embaixo, ponto de luz em cima */
      vec4 gotinha(vec2 g, float s, float dens){
        vec2 cel = floor(g); float r = s1(cel.x * 1.7 + cel.y * 91. + s), vez = vida * .16 + r * 9., q = floor(vez), a = s1(q * 7.1 + r * 53.);
        vec2 f = fract(g) - .5 - (vec2(s1(q * 3. + r * 17.), s1(q * 5. + r * 29.)) - .5) * .5; float raio = .1 + .2 * a * a, d = length(f * vec2(1., .86)) / raio, fr = vez - q;
        float ha = step(s1(r * 71. + q), dens) * smoothstep(1., .82, d) * smoothstep(0., .04, fr) * smoothstep(1., .8, fr);
        vec3 n = vec3(f / raio, sqrt(max(0., 1. - d * d))); float l = max(0., dot(n, normalize(vec3(-.35, -.7, .62))));
        return vec4(vec3(pow(l, 9.) * .85 + .05), ha) * vec4(1., 1., 1., 1.) + vec4(vec3(.16 * smoothstep(.1, .95, n.y) * (1. - l)), 0.);
      }
      void main(){
        vec2 p = vec2(st.x * tam.x, st.y);                                  // medida em alturas de foto
        vec3 foto = texture2D(tFoto, st).rgb; float pinta = 0.;
        if (perto > 0.) { vec2 e = vec2(1.1 / (tam.x * tam.y), 1.1 / tam.y); foto = max(foto + (foto - .25 * (texture2D(tFoto, st + vec2(e.x, 0.)).rgb + texture2D(tFoto, st - vec2(e.x, 0.)).rgb + texture2D(tFoto, st + vec2(0., e.y)).rgb + texture2D(tFoto, st - vec2(0., e.y)).rgb)) * .9 * perto * (1. - .8 * smoothstep(chao, chao + .03, st.y)), 0.); }   // de perto, a foto recupera o fio; no asfalto não, que serrilha
        /* o nome é pintado na frente da pessoa: um clarão varre a lataria e a tinta fica atrás dele, ainda molhada */
        vec2 n = (st - rNome.xy) / rNome.zw; vec3 t3 = mNome * vec3(st * vec2(tam.x * tam.y, tam.y), 1.); vec2 q = t3.xy / t3.z;
        float lata = smoothstep(.42, .6, dot(foto, vec3(.33))) * smoothstep(-.75, -.2, q.y) * smoothstep(1.75, 1.2, q.y) * smoothstep(-.14, -.02, q.x) * smoothstep(1.14, 1.02, q.x), fresca = 0., faisca = 0.;
        if (temNome > 0. && lata > 0.) {
          float linha = duas * step(.5, q.y), passo = mix(pincel, clamp(pincel * 2. - linha, 0., 1.), duas), anda = smoothstep(0., .05, passo) * smoothstep(1., .9, passo);
          float frente = mix(-.14, 1.16, passo) + (texture2D(tRuido, vec2(q.y * .9, .31)).b - .5) * .1 + (.5 - q.y) * .03, atras = frente - q.x, cerda = texture2D(tRuido, vec2(q.y * 4.3, q.x * .22 + .6)).b;   // cada cerda do pincel solta a tinta no seu tempo
          faisca = .42 * anda * exp(-atras * atras * 140.) * (.4 + cerda) * mix(1., smoothstep(.12, .0, abs(q.y - .25 - linha * .5) - .3), duas);
          if (n.x > 0. && n.x < 1. && n.y > 0. && n.y < 1.) { vec4 tinta = texture2D(tNome, n); pinta = tinta.a * temNome * smoothstep(0., .03 + .3 * cerda * cerda, atras); foto = mix(foto, tinta.rgb, pinta); }
          fresca = pinta * anda * exp(-max(atras, 0.) * 5.);
        }
        float seca = 1. - .88 * pinta;                                      // tinta escura quase não devolve luz: o nome não lava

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
        c *= mix(vec3(1.), vec3(.2) + vec3(.95, .8, .6) * ia, ma * ambar);
        c *= mix(vec3(1.), vec3(.2) + vec3(.95, .8, .6) * ib, mb * ambar);

        /* a luz âmbar que o giroflex joga na lataria, no nome e no asfalto */
        vec3 lavado = texture2D(tAmbar, st).rgb;
        float varre = ia * exp(-abs(p.x - lampA.x + .05 * sin(gira)) * 1.3) + ib * exp(-abs(p.x - lampB.x + .05 * sin(gira + 2.7)) * 1.3);
        c += lavado * varre * .62 * seca;
        vec2 ea = (da - vec2(sin(gira) * .05, 0.)) * vec2(1., 1.7), eb = (db - vec2(sin(gira + 2.7) * .05, 0.)) * vec2(1., 1.7);
        float brilhoA = ia * exp(-length(ea) * 15.), brilhoB = ib * exp(-length(eb) * 15.);
        c += vec3(1., .47, .08) * (brilhoA + brilhoB) * .42 * seca;

        /* a lataria envernizada: céu e giroflex escorrem por cima da tinta */
        c += pinta * (vec3(.36, .46, .72) * .045 * smoothstep(.9, -.1, q.y) + vec3(1., .5, .13) * .13 * (ia * exp(-abs(q.x - .2) * 6.) + ib * exp(-abs(q.x - .82) * 6.)));
        c += lata * faisca * vec3(1., .95, .86) * .3 + fresca * vec3(.5, .58, .75) * .55;
        /* gotas na frente inteira da cabine, do para-brisa ao para-choque */
        float cabine = smoothstep(-4.2, -3.3, q.y) * smoothstep(5.4, 4.2, q.y) * smoothstep(-.12, .0, q.x) * smoothstep(1.12, 1., q.x), pele = max(lata, cabine * .85) * chuva * perto;
        if (pele > 0.) {
          vec2 gp = st * vec2(tam.x * tam.y, tam.y); vec4 g1 = gotinha(gp / 8.5, 3., .3), g2 = gotinha(gp / 4.6 + .4, 37., .34);
          c = mix(c, c * .74 + g1.rgb * .8, g1.a * pele * .75); c = mix(c, c * .8 + g2.rgb * .6, g2.a * pele * .6);
        }

        /* faróis no ar molhado e no asfalto que treme com a chuva */
        c += halo * farol * mix(.1, .055, perto) * (1. - .8 * rua) * seca * (.55 + .9 * mix(.45, r1.g, chuva));
        c += luz * farol * rua * chuva * (r1.r + r2.r - .98) * .42;
        c = max(c, 0.);
        /* o clarão no asfalto fica abaixo do branco e treme de leve com a chuva: quem brilha no quadro é o nome */
        float lum = dot(c, vec3(.3, .45, .25)), alto = max(lum - .3, 0.), manso = .3 + .5 * (1. - exp(-alto / .5)) * (.94 + (r1.r + r2.r - 1.) * .5);
        if (alto > 0.) c *= mix(1., manso / lum, rua * perto);
        c *= 1. + rua * perto * (texture2D(tRuido, p * vec2(5., 11.)).b + texture2D(tRuido, p * vec2(9.7, 17.) + .3).b - 1.) * .3;                       // aspereza do asfalto, que a foto perde no zoom

        if (chuva > 0.) {
          /* duas profundidades: a de longe pertence à cena, a de perto passa rente à lente. Quase nada na frente do nome. */
          vec2 vao = abs(st - rNome.xy - rNome.zw * .5) / (rNome.zw * .5), tela = gl_FragCoord.xy / janela; tela.y = 1. - tela.y;
          float livre = 1. - .94 * calma * smoothstep(1.55, .95, vao.x) * smoothstep(3.2, 1.3, vao.y);
          float longe = riscos(p, 210., 23., 19., .15, 3., .42) + riscos(p + .37, 150., 19., 15., .13, 41., .3) * .8, rente = riscos(tela, 74., 19., 9.5, .075, 77., .2);
          vec3 pega = vec3(.075, .09, .125) + halo * farol * .34 * (1. - .75 * rua) + vec3(1., .55, .18) * (brilhoA + brilhoB) * .5;
          c += pega * (longe * 1.05 + rente * perto * .95) * chuva * livre;
          /* respingo: pontos que nascem e somem no asfalto */
          float fundura = mix(1.9, 1., smoothstep(chao, 1., st.y)); vec2 g = vec2(p.x * 74., p.y * 172.) * fundura; g.x += s1(floor(g.y) * 3.7) * 9.; vec2 cel = floor(g); float ph = s1(cel.x * 1.3 + cel.y * 57.) + vida * 2.6, q = floor(ph), fr = ph - q;
          vec2 lugar = (vec2(s1(cel.x * 5.3 + cel.y * 11. + q * 3.), s1(cel.x * 7.9 + cel.y * 23. + q * 13.)) - .5) * .6; float raio = length(fract(g) - .5 - lugar), abre = .05 + .15 * fr;
          float cai = step(.8, s1(cel.x * 3.1 + cel.y * 17. + q * 7.)) * smoothstep(.055, .0, abs(raio - abre)) * (1. - fr) * (1. - fr) * smoothstep(chao + .02, chao + .12, st.y);      // um anel pequeno que abre e some
          c += (vec3(.05, .055, .07) + c * .35) * cai * chuva;
        }
        /* longe da lente é um painel iluminado por refletor: quente no meio, caindo nas pontas */
        float longe1 = 1. - perto; vec2 e1 = (st - vec2(.56, .36)) * vec2(1.25, 1.1); float foco = exp(-dot(e1, e1) * 3.1), queda = mix(.34 + 1.12 * foco, 1., perto);
        /* lona: fios irregulares, e a sombra que a moldura joga em cima e na esquerda */
        float lona = texture2D(tRuido, p * vec2(1.7, 15.)).b + texture2D(tRuido, p.yx * vec2(1.7, 15.) + .37).b - 1., beira = .55 * exp(-st.y * 55.) + .4 * exp(-st.x * tam.x * 55.) + .25 * exp(-(1. - st.x) * tam.x * 70.);
        c *= 1. + longe1 * lona * .34; c *= 1. - longe1 * min(beira, .8);
        c = c * nivel * queda * mix(vec3(1.), vec3(1.14, 1., .8), foco * longe1) + vec3(.085, .056, .026) * nivel * longe1 * foco * (1. + lona * .5);
        gl_FragColor = vec4(c + (texture2D(tRuido, gl_FragCoord.xy / 256.).b - .5) / 160., 1.);
      }`
  });
}
