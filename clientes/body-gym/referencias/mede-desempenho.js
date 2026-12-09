// Mede a abertura e a rolagem em 390 px com CPU 4x mais lenta. uso: node mede.js arquivo.html rotulo
const { chromium } = require('playwright'); const fs=require('fs'), path=require('path');
const [arq, rot] = process.argv.slice(2);
(async () => {
  const RAIZ='/home/user/sites-cinema/clientes/body-gym', TIPOS={'.html':'text/html','.js':'text/javascript','.webp':'image/webp','.png':'image/png','.jpg':'image/jpeg'};
  const b = await chromium.launch({ args:['--use-gl=swiftshader','--ignore-gpu-blocklist'] });
  const ctx = await b.newContext({ viewport:{width:390,height:844}, deviceScaleFactor:1 }); const p=await ctx.newPage();
  await p.route('http://bodygym.teste/**', r => { const f=path.join(RAIZ, decodeURIComponent(new URL(r.request().url()).pathname)); if(!fs.existsSync(f)) return r.fulfill({status:404,body:''}); r.fulfill({status:200, body:fs.readFileSync(f), contentType:TIPOS[path.extname(f)]||'application/octet-stream'}); });
  await p.addInitScript(()=>{ window.__q=[]; window.__lt=0; let u=performance.now(); (function f(t){ window.__q.push(t-u); u=t; requestAnimationFrame(f); })(u);
    try{ new PerformanceObserver(l=>l.getEntries().forEach(e=>window.__lt+=e.duration)).observe({type:'longtask',buffered:true}); }catch(e){} });
  const cdp = await ctx.newCDPSession(p); await cdp.send('Emulation.setCPUThrottlingRate',{rate:4});
  await p.goto('http://bodygym.teste/'+arq,{timeout:180000, waitUntil:'domcontentloaded'});
  const res = s => { const q=s.slice(2), med=q.reduce((a,b)=>a+b,0)/q.length, ruins=q.filter(x=>x>50).length, pior=Math.max(...q); return {quadros:q.length, fps:+(1000/med).toFixed(1), acima50ms:ruins, pior:Math.round(pior)}; };
  await p.evaluate(()=>{window.__q=[];window.__lt=0});
  await p.waitForFunction(()=>!document.getElementById('abertura')||!document.documentElement.classList.contains('com-abertura'),null,{timeout:30000}).catch(()=>{});
  const abq=await p.evaluate(()=>window.__q); const ab = res(abq); const abDur=Math.round(abq.reduce((a,b)=>a+b,0)), ltA=await p.evaluate(()=>Math.round(window.__lt));
  await p.waitForTimeout(1500); await p.evaluate(()=>{window.__q=[];window.__lt=0});
  for(let i=0;i<40;i++){ await p.mouse.wheel(0,350); await p.waitForTimeout(150); }
  const ro = res(await p.evaluate(()=>window.__q)), ltR=await p.evaluate(()=>Math.round(window.__lt));
  console.log(JSON.stringify({rot, abertura:{...ab, duracaoMs:abDur, tarefasLongasMs:ltA}, rolagem:{...ro, tarefasLongasMs:ltR}}));
  await b.close();
})();
