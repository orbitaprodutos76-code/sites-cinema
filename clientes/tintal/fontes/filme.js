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
  await p.waitForTimeout(11000);
  const cdp = await c.newCDPSession(p); let ult = null, tot = 0;
  cdp.on('Page.screencastFrame', f => { ult = f.data; tot++; cdp.send('Page.screencastFrameAck', {sessionId: f.sessionId}).catch(() => {}); });
  await cdp.send('Page.startScreencast', {format: 'jpeg', quality: 90});
  let i = 0;
  for (const id of ['linha', 'cor', 'partes', 'dentro', 'antes', 'reviews', 'estimate']) {
    await p.evaluate(async id => { const s = document.getElementById(id), a = scrollY, z = s.offsetTop - innerHeight * .45; for (let k = 1; k <= 60; k++) { scrollTo(0, a + (z - a) * k / 60); await new Promise(r => requestAnimationFrame(r)); } }, id);
    await p.waitForTimeout(1300);
    fs.writeFileSync('k' + (i++) + '.jpg', Buffer.from(ult, 'base64'));
  }
  console.log('quadros', tot);
  await b.close(); sv.close();
});
