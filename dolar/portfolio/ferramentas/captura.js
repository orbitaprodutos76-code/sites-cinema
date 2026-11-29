// uso: node captura.js URL LARGURA ALTURA SEGUNDOS PASTA [plano.json|-] [escala]
// Grava quadro a quadro com relógio falso (60 fps exatos, sem travadas).
const { chromium } = require('playwright');
const fs = require('fs');
const [url, W, H, SEG, OUT, PLANO, ESC] = process.argv.slice(2);
const plano = PLANO && PLANO !== '-' ? JSON.parse(fs.readFileSync(PLANO, 'utf8')) : { rolagem: [] };
const FPS = +(plano.fps || 60), N = Math.round(+SEG * FPS);
const PULA = +(plano.pula || 0); // segundos a avançar antes de começar a gravar
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: +W, height: +H }, deviceScaleFactor: +(ESC || 1), hasTouch: !!plano.toque, isMobile: !!plano.toque });
  const p = await ctx.newPage();
  // "servidor" interno: http://site.local/ -> /home/user/sites-cinema/
  const path = require('path'), RAIZ = '/home/user/sites-cinema';
  const TIPOS = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.svg': 'image/svg+xml', '.mp3': 'audio/mpeg', '.mp4': 'video/mp4', '.woff2': 'font/woff2', '.avif': 'image/avif' };
  await ctx.route('http://site.local/**', async r => {
    const arq = path.join(RAIZ, decodeURIComponent(new URL(r.request().url()).pathname));
    if (!arq.startsWith(RAIZ) || !fs.existsSync(arq)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ status: 200, body: fs.readFileSync(arq), headers: { 'content-type': TIPOS[path.extname(arq).toLowerCase()] || 'application/octet-stream' } });
  });
  // links externos (agenda, WhatsApp, API) viram página vazia: a página não sai do lugar durante a gravação
  await ctx.route(/appbarber|wa\.me|api\.whatsapp|\/api\//, r => r.fulfill({ status: 204, body: '' }));
  if (plano.init) await ctx.addInitScript(plano.init);
  const H0 = new Date(plano.hora || '2026-11-28T20:00:00');
  await p.clock.install({ time: H0 });
  await p.clock.pauseAt(new Date(H0.getTime() + 1000)); // relógio parado: só anda com runFor
  p.on('pageerror', e => console.error('ERRO pagina:', e.message));
  await p.goto(url, { waitUntil: 'load' });
  await p.waitForTimeout(2500); // fontes e imagens (tempo real; o relógio da página fica parado)
  if (plano.antes) { await p.evaluate(plano.antes); await p.clock.runFor(100); }
  const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  const passo = async () => {
    await p.clock.runFor(1000 / FPS);
    await p.evaluate(dt => { for (const a of document.getAnimations()) { if (a.playState !== 'paused') a.pause(); a.currentTime = (a.currentTime || 0) + dt; } }, 1000 / FPS);
  };
  for (let f = 0; f < Math.round(PULA * FPS); f++) await passo();
  for (let f = 0; f < N; f++) {
    const t = f / FPS;
    for (const r of plano.rolagem) {
      if (t >= r.de && t <= r.ate) {
        const k = ease((t - r.de) / (r.ate - r.de));
        await p.evaluate(([y0, y1, k]) => {
          const max = document.documentElement.scrollHeight - innerHeight;
          const res = v => { if (v === 'fim') return max; if (typeof v !== 'string') return v; const m = v.match(/^(.*?)([+-]\d+)?$/); return document.querySelector(m[1]).getBoundingClientRect().top + scrollY + (+(m[2] || 0)); };
          const y = res(y0) + (res(y1) - res(y0)) * k;
          scrollTo(0, y);
        }, [r.y0, r.y1, k]);
      }
    }
    for (const ev of (plano.eventos || [])) if (Math.abs(t - ev.t) < 0.5 / FPS) await p.evaluate(ev.js);
    await passo();
    await p.screenshot({ path: `${OUT}/q${String(f).padStart(5, '0')}.png` });
    if (f % 60 === 0) process.stdout.write(`${t.toFixed(0)}s `);
  }
  await b.close(); console.log('ok', N, 'quadros');
})();
