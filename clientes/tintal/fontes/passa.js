// fotografa a passagem entre as cenas: node passa.js W H saida
const {chromium} = require('playwright');
const http = require('http'), fs = require('fs');
const ty = {html: 'text/html', js: 'text/javascript', webp: 'image/webp', woff2: 'font/woff2', jpg: 'image/jpeg', mp4: 'video/mp4', webm: 'video/webm'};
const [w, h] = process.argv.slice(2, 4).map(Number), out = process.argv[4];
const sv = http.createServer((q, r) => {
  const u = q.url.split('?')[0], f = 'abre' + (u == '/' ? '/index.html' : u);
  if (!fs.existsSync(f)) { console.log('404', u); r.statusCode = 404; return r.end(); }
  r.setHeader('content-type', ty[f.split('.').pop()] || ''); r.end(fs.readFileSync(f));
}).listen(0, async () => {
  const b = await chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']});
  const p = await b.newPage({viewport: {width: w, height: h}});
  p.on('console', m => /GPU stall/.test(m.text()) || console.log(m.text().slice(0, 900)));
  p.on('pageerror', e => console.log('ERRO', e.message));
  await p.goto('http://localhost:' + sv.address().port + '/#teste');
  await p.waitForFunction(() => window.__cenas?.every(c => c.pg && c.W) && window.__linha && window.__cor && window.__anda, null, {timeout: 25000});
  await p.evaluate(() => { for (let i = 0; i < 180; i++) __anda(1 / 30, i < 179); });
  let i = 0;
  for (const id of ['linha', 'cor', 'partes', 'dentro', 'antes', 'reviews', 'estimate']) {
    await p.evaluate(id => {
      const s = document.getElementById(id); scrollTo(0, s.offsetTop - innerHeight * .42);
      const a = s.previousElementSibling.id || 'cap';
      for (const k of [a, id]) {
        if (k == 'linha') __linha(60); else if (k == 'cor') __cor.anda(80);
        else { const c = __cenas.find(c => c.sec.id == k); if (c) { for (let i = 0; i < 160; i++) c.passa(1 / 60); c.pinta(); } }
      }
    }, id);
    await p.waitForTimeout(150);
    await p.screenshot({path: out + (i++) + '.png'});
  }
  console.log(w, await p.evaluate(() => document.documentElement.scrollWidth + ' altura ' + (document.body.scrollHeight / innerHeight).toFixed(1)));
  await b.close(); sv.close();
});
