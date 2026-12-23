/* O som do filme, feito na hora com WebAudio. Sem arquivo.
   Os volumes são função do tempo do filme, como todo o resto. */
import { dado, passaSuave, faixa } from './util.js';

export const niveis = (t, T) => {
  const dentro = passaSuave(t, T.acorda + .2, T.dentro), estudio = faixa(t, T.batida, T.batida + .6);
  return {
    zumbido: estudio * (1 - .92 * passaSuave(t, T.acorda, T.dentro)) * (.55 + .45 * passaSuave(t, T.painel, T.painel + .6)),
    chuva: dentro, abre: passaSuave(t, T.acorda + .6, T.dentro + .4),
    motor: passaSuave(t, T.acorda + .35, T.acorda + 1.7) * (.45 + .55 * dentro), giraMotor: .55 + .45 * passaSuave(t, T.acorda + .3, T.acorda + 1.3)
  };
};

const VOLUME = .62;
export class Som {
  constructor(ctx, T) {
    this.c = ctx; this.T = T;
    const g = v => { const n = ctx.createGain(); n.gain.value = v; return n; }, r = dado(11), sr = ctx.sampleRate;
    const filtro = (tipo, f, q = .7) => { const n = ctx.createBiquadFilter(); n.type = tipo; n.frequency.value = f; n.Q.value = q; return n; };
    const buffer = (seg, faz) => { const n = Math.floor(seg * sr), b = ctx.createBuffer(1, n, sr); faz(b.getChannelData(0), n); return b; };
    const gira = b => { const s = ctx.createBufferSource(); s.buffer = b; s.loop = true; s.start(); return s; };
    const liga = (...nos) => nos.reduce((a, b) => (a.connect(b), b));
    const comp = ctx.createDynamicsCompressor(); comp.threshold.value = -14; comp.ratio.value = 3;
    this.geral = g(VOLUME); liga(this.geral, comp, ctx.destination);
    this.chiado = buffer(3, d => { for (let i = 0; i < d.length; i++) d[i] = r() * 2 - 1; });

    /* a sala: um eco curto de galpão */
    const sala = ctx.createConvolver(); sala.buffer = buffer(1.7, (d, n) => { let b = 0; for (let i = 0; i < n; i++) { b += ((r() * 2 - 1) - b) * .32; d[i] = b * Math.exp(-i / n * 6.2) * (i < sr * .012 ? 0 : 1); } });
    this.sala = g(.8); liga(this.sala, sala, this.geral);

    /* refletores: 120 Hz da rede elétrica e os irmãos dele */
    this.zumbido = g(0); liga(this.zumbido, this.geral);
    for (const [f, v, tipo] of [[60, .03, 'sine'], [120, .042, 'sine'], [240, .013, 'sine'], [120, .006, 'sawtooth']]) { const o = ctx.createOscillator(); o.type = tipo; o.frequency.value = f; liga(o, filtro('lowpass', 900), g(v), this.zumbido); o.start(); }

    /* chuva: corpo grave, chiado e pingos soltos. A porta abre conforme a câmera chega. */
    this.chuva = g(0); this.porta = filtro('lowpass', 500, .4); liga(this.chuva, this.porta, this.geral);
    liga(gira(this.chiado), filtro('highpass', 1400, .5), filtro('lowpass', 7800, .5), g(.085), this.chuva);
    const corpo = gira(this.chiado); corpo.playbackRate.value = .53; liga(corpo, filtro('bandpass', 420, .5), g(.16), this.chuva);
    const pingos = buffer(4, (d, n) => {
      for (let k = 0; k < 230; k++) {
        const i0 = Math.floor(r() * (n - sr * .07)), f = 1100 + r() * r() * 5200, a = .1 + .9 * r() ** 4, dur = sr * (.004 + .012 * r());
        for (let i = 0; i < dur * 4 && i0 + i < n; i++) d[i0 + i] += a * Math.sin(2 * Math.PI * f * i / sr) * Math.exp(-i / dur * 1.6);
      }
    }); liga(gira(pingos), g(.1), this.chuva);

    /* motor a diesel parado: 26 batidas por segundo, nenhuma igual à outra */
    this.motor = g(0); liga(this.motor, filtro('lowpass', 260, .6), this.geral);
    this.rotacao = gira(buffer(2, (d, n) => {
      const passo = n / 52;
      for (let k = 0; k < 52; k++) {
        const i0 = Math.floor(k * passo), a = (k % 4 === 0 ? 1 : .72) * (.86 + .28 * r()), f = 50 + 7 * r(); let b = 0;
        for (let i = 0; i < passo * 2.4; i++) { b += ((r() * 2 - 1) - b) * .12; d[(i0 + i) % n] += a * (Math.sin(2 * Math.PI * f * i / sr) * .8 + b * .9) * Math.min(1, i / 40) * Math.exp(-i / passo * 2.1); }
      }
    })); liga(this.rotacao, g(.42), this.motor);
  }
  estalo(em, { f, q = 1, dur, v, eco = .5, tipo = 'bandpass' }) {
    const c = this.c, s = c.createBufferSource(), b = c.createBiquadFilter(), a = c.createGain(), e = c.createGain(); s.buffer = this.chiado; b.type = tipo; b.frequency.value = f; b.Q.value = q; e.gain.value = eco;
    a.gain.setValueAtTime(v, em); a.gain.exponentialRampToValueAtTime(1e-4, em + dur); s.connect(b).connect(a); a.connect(this.geral); a.connect(e).connect(this.sala); s.start(em, .7); s.stop(em + dur + .02);
  }
  pancada(em, { de, ate, dur, v, eco = .4 }) {
    const c = this.c, o = c.createOscillator(), a = c.createGain(), e = c.createGain(); e.gain.value = eco; o.frequency.setValueAtTime(de, em); o.frequency.exponentialRampToValueAtTime(ate, em + dur);
    a.gain.setValueAtTime(v, em); a.gain.exponentialRampToValueAtTime(1e-4, em + dur); o.connect(a); a.connect(this.geral); a.connect(e).connect(this.sala); o.start(em); o.stop(em + dur + .02);
  }
  /* madeira contra madeira */
  claquete(em = this.c.currentTime) { this.estalo(em, { f: 1900, q: .8, dur: .055, v: .95 }); this.estalo(em, { f: 4200, dur: .016, v: .45, tipo: 'highpass' }); this.pancada(em, { de: 640, ate: 380, dur: .06, v: .38 }); this.pancada(em, { de: 230, ate: 150, dur: .09, v: .36 }); }
  /* chave de luz pesada */
  chave(em = this.c.currentTime) { this.estalo(em, { f: 1000, q: 1.2, dur: .035, v: .8, eco: .9 }); this.pancada(em, { de: 120, ate: 62, dur: .16, v: .5, eco: .8 }); this.pancada(em + .012, { de: 2300, ate: 2150, dur: .09, v: .03 }); }
  poe(n, em, liso) {
    for (const [a, v] of [[this.zumbido.gain, n.zumbido], [this.chuva.gain, n.chuva], [this.porta.frequency, 420 + 8600 * n.abre ** 2], [this.motor.gain, n.motor], [this.rotacao.playbackRate, n.giraMotor]]) liso ? a.setTargetAtTime(v, em, liso) : a.linearRampToValueAtTime(v, em);
  }
  /* ao vivo, a cada quadro. Os golpes saem quando o tempo cruza a marca. */
  quadro(t) {
    const a = this.antes ?? t, cruzou = m => a < m && t >= m && t - a < .5; this.antes = t;
    if (cruzou(this.T.batida)) this.claquete(); if (cruzou(this.T.painel)) this.chave(); this.poe(niveis(t, this.T), this.c.currentTime, .05);
  }
  mudo(sim) { this.geral.gain.setTargetAtTime(sim ? 0 : VOLUME, this.c.currentTime, .03); }
}

/* o mesmo som gravado fora do ar, de t0 a t1, para o vídeo de captura */
export async function grava(T, t0, t1, sr = 44100) {
  const c = new OfflineAudioContext(1, Math.ceil((t1 - t0) * sr), sr), s = new Som(c, T);
  for (let t = t0; t <= t1; t += .05) s.poe(niveis(t, T), t - t0, 0);
  s.claquete(T.batida - t0); s.chave(T.painel - t0); return c.startRendering();
}
