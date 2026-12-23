// Quadros da abertura pelo relógio único.
// node captura.mjs <endereço> celular|computador <segundos...> [--nome=Texto] [--pasta=quadros]
import { mkdirSync } from 'fs';
import { createRequire } from 'module';
const { chromium } = createRequire(process.cwd() + '/')('playwright');
const [, , url, tipo, ...resto] = process.argv, op = Object.fromEntries(resto.filter(x => x.startsWith('--')).map(x => x.slice(2).split(/=(.*)/s)));
const tempos = resto.filter(x => !x.startsWith('--')).map(Number), cel = tipo === 'celular', pasta = op.pasta || 'quadros'; mkdirSync(pasta, { recursive: true });
const nav = await chromium.launch({ args: ['--ignore-gpu-blocklist', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const p = await nav.newPage({ viewport: cel ? { width: 390, height: 844 } : { width: 1440, height: 900 }, deviceScaleFactor: cel ? 2 : 1, isMobile: cel, hasTouch: cel });
p.on('pageerror', e => console.error(e)); await p.goto(url); await p.waitForFunction(() => window.__filme?.pronto, null, { timeout: 9e4 }); await p.evaluate(() => __filme.irPara(0));
if (op.nome) { await p.evaluate(n => { const c = document.querySelector('#campo'); c.value = n; c.dispatchEvent(new Event('input', { bubbles: true })); }, op.nome); await p.waitForTimeout(700); }
for (const t of tempos) {
  await p.evaluate(t => __filme.irPara(t), t); await p.evaluate(() => new Promise(f => requestAnimationFrame(() => requestAnimationFrame(f))));
  await p.screenshot({ path: `${pasta}/${tipo}-${t.toFixed(3).padStart(6, '0')}.${op.jpg ? 'jpg' : 'png'}`, ...(op.jpg ? { type: 'jpeg', quality: 94 } : {}) });
}
await nav.close();
