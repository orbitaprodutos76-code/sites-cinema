const { chromium } = require('playwright'); const fs=require('fs'), path=require('path');
(async () => {
  const RAIZ='/home/user/sites-cinema/clientes/body-gym', TIPOS={'.html':'text/html','.json':'application/json','.js':'text/javascript','.webp':'image/webp','.png':'image/png','.jpg':'image/jpeg','.mp4':'video/mp4'};
  const b = await chromium.launch({ args:['--use-gl=swiftshader','--ignore-gpu-blocklist'] });
  for (const [n,w,h] of [['1440',1440,900],['390',390,844]]) {
    const p = await b.newPage({ viewport:{width:w,height:h} }); const errs=[]; p.on('pageerror',e=>errs.push(e.message)); p.on('console',m=>{ if(m.type()==='error') errs.push(m.text().slice(0,160)); });
    await p.route('http://bodygym.teste/**', r => { const f=path.join(RAIZ, decodeURIComponent(new URL(r.request().url()).pathname)); if(!fs.existsSync(f)) return r.fulfill({status:404,body:''}); r.fulfill({status:200, body:fs.readFileSync(f), contentType:TIPOS[path.extname(f)]||'application/octet-stream'}); });
    await p.clock.install(); await p.clock.pauseAt(new Date('2026-12-05T18:00:00'));
    await p.goto('http://bodygym.teste/site-v8.html',{timeout:120000});
    for(let i=0;i<100;i++){ if(await p.evaluate(()=>{const f=document.querySelector('.ab-fio'); return f&&f.complete&&!!window.gsap;})) break; await p.clock.runFor(16); await new Promise(r=>setTimeout(r,100)); } await p.clock.runFor(16);
    let t=0; const fotos=[0.3,0.6,0.9,1.2,1.45,1.8,4];
    for (const alvo of fotos){ while(t<alvo-1e-6){ await p.clock.runFor(1000/60); t+=1/60; } await p.screenshot({path:`lg-${n}-${alvo}.png`}); }
    const sx = await p.evaluate(() => [document.documentElement.scrollWidth - innerWidth, !!document.getElementById('abertura'), document.documentElement.className]);
    console.log(n, sx, errs.slice(0,5)); await p.close(); }
  await b.close();
})();
