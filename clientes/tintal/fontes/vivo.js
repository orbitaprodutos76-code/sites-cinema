// site rodando de verdade no celular simulado: passagens e fluidez da rolagem
const {chromium} = require('playwright');
const http = require('http'), fs = require('fs');
const ty = {html: 'text/html', js: 'text/javascript', webp: 'image/webp', woff2: 'font/woff2', jpg: 'image/jpeg', mp4: 'video/mp4', webm: 'video/webm'};
const base = process.argv[2] || 'abre';
const sv = http.createServer((q, r) => {
  const u = q.url.split('?')[0], f = base + (u == '/' ? '/index.html' : u);
  if (!fs.existsSync(f)) { console.log('404', u); r.statusCode = 404; return r.end(); }
  r.setHeader('content-type', ty[f.split('.').pop()] || ''); r.end(fs.readFileSync(f));
}).listen(0, async () => {
  const b = await chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']});
  const c = await b.newContext({viewport: {width: 390, height: 700}, isMobile: true, hasTouch: true, deviceScaleFactor: 1});
  const p = await c.newPage();
  p.on('console', m => /GPU stall/.test(m.text()) || console.log(m.text().slice(0, 500)));
  p.on('pageerror', e => console.log('ERRO', e.message));
  await p.goto('http://localhost:' + sv.address().port + '/');
  await p.waitForTimeout(17000);
  let i = 0;
  for (const id of ['linha', 'cor', 'partes', 'dentro', 'antes', 'reviews', 'estimate']) {
    const g = await p.evaluate(async id => {
      const s = document.getElementById(id), a = scrollY, z = s.offsetTop - innerHeight * .45, L = [];
      let t = performance.now();
      for (let k = 1; k <= 60; k++) { scrollTo(0, a + (z - a) * k / 60); await new Promise(r => requestAnimationFrame(r)); const n = performance.now(); L.push(n - t); t = n; }
      L.sort((x, y) => x - y); return id + ' media ' + (L.reduce((x, y) => x + y) / 60).toFixed(0) + 'ms pior ' + L[59].toFixed(0);
    }, id);
    await p.waitForTimeout(900);
    await p.screenshot({path: 'k' + (i++) + '.png'});
    console.log(g);
  }
  console.log(await p.evaluate(() => ({sem: !!window.SEMVIDEO, w: document.documentElement.scrollWidth})));
  await b.close(); sv.close();
});
