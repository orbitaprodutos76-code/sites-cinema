const { chromium } = require('playwright'); const fs=require('fs'), path=require('path');
(async () => {
  const RAIZ='/home/user/sites-cinema/clientes/body-gym', TIPOS={'.html':'text/html','.json':'application/json','.js':'text/javascript','.webp':'image/webp','.png':'image/png','.jpg':'image/jpeg','.mp3':'audio/mpeg','.mp4':'video/mp4','.webm':'video/webm'};
  const b = await chromium.launch({ args:['--use-gl=swiftshader','--ignore-gpu-blocklist'] });
  for (const [n,w,h,rm] of [['1440',1440,900,false],['390',390,844,false],['390-calmo',390,844,true]]) {
    const ctx = await b.newContext({ viewport:{width:w,height:h}, reducedMotion: rm?'reduce':'no-preference' }); const p=await ctx.newPage();
    const errs=[]; p.on('pageerror',e=>errs.push(e.message)); p.on('console',m=>{ if(m.type()==='error') errs.push(m.text().slice(0,160)); });
    await p.route('http://bodygym.teste/**', r => { const f=path.join(RAIZ, decodeURIComponent(new URL(r.request().url()).pathname)); if(!fs.existsSync(f)) return r.fulfill({status:404,body:''}); r.fulfill({status:200, body:fs.readFileSync(f), contentType:TIPOS[path.extname(f)]||'application/octet-stream'}); });
    const t0=Date.now(); await p.goto('http://bodygym.teste/site-v8.html',{timeout:120000});
    const tocou = await p.waitForFunction(()=>document.querySelector('.abertura.tocando'),null,{timeout:6000}).then(()=>((Date.now()-t0)/1000).toFixed(1)).catch(()=>'não');
    if(tocou!=='não'){ await p.waitForTimeout(2500); await p.screenshot({path:`t-${n}-abertura.jpg`,type:'jpeg'}); }
    await p.waitForFunction(()=>!document.documentElement.classList.contains('com-abertura'),null,{timeout:20000}).catch(()=>{});
    const fim=((Date.now()-t0)/1000).toFixed(1); await p.waitForTimeout(3500); await p.screenshot({path:`t-${n}-topo.png`});
    const sx = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    const wa = await p.evaluate(() => [...document.querySelectorAll('a[href*="wa.me"]')].map(a=>a.href).filter(h=>!/wa\.me\/5564992319285/.test(h)));
    console.log(n,'vídeo tocou em',tocou,'s · site liberado em',fim,'s · scroll-x',sx,'· WA fora do padrão',wa,errs.slice(0,5)); await ctx.close(); }
  await b.close();
})();
