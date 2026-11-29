// uso: node grava.js roteiro.json PASTA [t0] [t1] | node grava.js roteiro.json QUADROS.jpg --stills 1.2,5.0,9.4
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const BASE = path.resolve(__dirname, '..');
const [rot, OUT, a, b, c] = process.argv.slice(2);
const R = JSON.parse(fs.readFileSync(path.join(__dirname, rot), 'utf8'));
const TIPOS = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg' };
(async () => {
  const br = await chromium.launch();
  const ctx = await br.newContext({ viewport: { width: R.W, height: R.H } });
  await ctx.route('http://cap.local/**', r => {
    const arq = path.join(BASE, decodeURIComponent(new URL(r.request().url()).pathname));
    if (!arq.startsWith(BASE) || !fs.existsSync(arq)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ status: 200, body: fs.readFileSync(arq), headers: { 'content-type': TIPOS[path.extname(arq)] || 'application/octet-stream' } });
  });
  const p = await ctx.newPage();
  p.on('pageerror', e => console.error('ERRO', e.message));
  await p.goto(`http://cap.local/comp/comp.html?r=/comp/${rot}`);
  await p.waitForFunction(() => window.pronto === true, null, { timeout: 60000 });
  if (a === '--stills') {
    const ts = b.split(',').map(Number);
    fs.mkdirSync(OUT, { recursive: true });
    for (const t of ts) { await p.evaluate(t => window.render(t), t); await p.screenshot({ path: `${OUT}/quadro-${t.toFixed(2)}.jpg`, quality: 92 }); }
  } else {
    fs.mkdirSync(OUT, { recursive: true });
    const FPS = 60, f0 = Math.round((+a || 0) * FPS), f1 = Math.round((b != null ? +b : R.dur) * FPS);
    for (let f = f0; f < f1; f++) {
      await p.evaluate(t => window.render(t), f / FPS);
      await p.screenshot({ path: `${OUT}/m${String(f).padStart(5, '0')}.png` });
      if (f % 120 === 0) process.stdout.write(`${(f / FPS).toFixed(0)}s `);
    }
  }
  await br.close(); console.log('ok');
})();
