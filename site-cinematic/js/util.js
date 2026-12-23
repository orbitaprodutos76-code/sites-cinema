/* Contas pequenas usadas por todo o filme. Nada aqui depende de tela nem de relógio. */
export const faixa = (v, a, b) => Math.min(1, Math.max(0, (v - a) / (b - a)));
export const mistura = (a, b, x) => a + (b - a) * x;
export const suave = x => x * x * (3 - 2 * x);
export const passaSuave = (v, a, b) => suave(faixa(v, a, b));
export const expoSai = x => x >= 1 ? 1 : 1 - 2 ** (-10 * x);
export const cuboSai = x => 1 - (1 - x) ** 3;

/* Curva que passa por pontos [tempo, valor] sem estourar nem quicar (Hermite monótona).
   Começa e termina parada: é o peso da câmera. */
export function trilha(pontos) {
  const n = pontos.length, d = [], m = new Array(n).fill(0);
  for (let i = 0; i < n - 1; i++) d.push((pontos[i + 1][1] - pontos[i][1]) / (pontos[i + 1][0] - pontos[i][0]));
  for (let i = 1; i < n - 1; i++) {
    if (d[i - 1] * d[i] <= 0) continue;
    const h0 = pontos[i][0] - pontos[i - 1][0], h1 = pontos[i + 1][0] - pontos[i][0], w1 = 2 * h1 + h0, w2 = h1 + 2 * h0;
    m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i]);
  }
  return t => {
    if (t <= pontos[0][0]) return pontos[0][1];
    if (t >= pontos[n - 1][0]) return pontos[n - 1][1];
    let i = 0; while (t > pontos[i + 1][0]) i++;
    const h = pontos[i + 1][0] - pontos[i][0], x = (t - pontos[i][0]) / h, x2 = x * x, x3 = x2 * x;
    return (2 * x3 - 3 * x2 + 1) * pontos[i][1] + (x3 - 2 * x2 + x) * h * m[i] + (3 * x2 - 2 * x3) * pontos[i + 1][1] + (x3 - x2) * h * m[i + 1];
  };
}

/* sorteio repetível: o mesmo estúdio em toda visita e em toda captura */
export function dado(semente) {
  let s = semente >>> 0;
  return () => { s = s + 0x6D2B79F5 | 0; let x = Math.imul(s ^ s >>> 15, 1 | s); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; };
}
