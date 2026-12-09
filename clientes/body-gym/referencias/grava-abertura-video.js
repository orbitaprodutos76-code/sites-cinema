// Grava a abertura quadro a quadro com relógio falso (30 fps exatos), sem "Pular" nem linha de carregando.
const { chromium } = require('playwright'); const fs=require('fs'), path=require('path');
const [nome,w,h,dsf,saida] = process.argv.slice(2); const FPS=30, SEG=5.6;
(async () => {
  const RAIZ='/home/user/sites-cinema/clientes/body-gym', TIPOS={'.html':'text/html','.json':'application/json','.js':'text/javascript','.webp':'image/webp','.png':'image/png','.mp3':'audio/mpeg'};
  const b = await chromium.launch({ args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport:{width:+w,height:+h}, deviceScaleFactor:+dsf });
  const errs=[]; p.on('pageerror',e=>errs.push(e.message)); p.on('console',m=>{ if(m.type()==='error') errs.push(m.text().slice(0,160)); });
  await p.route('http://bodygym.teste/**', r => { const f=path.join(RAIZ, decodeURIComponent(new URL(r.request().url()).pathname)); if(!fs.existsSync(f)) return r.fulfill({status:404,body:''}); r.fulfill({status:200, body:fs.readFileSync(f), contentType:TIPOS[path.extname(f)]||'application/octet-stream'}); });
  await p.clock.install(); await p.clock.pauseAt(new Date('2026-12-05T18:00:00'));
  await p.goto('http://bodygym.teste/abertura.html?embed=1',{timeout:120000, waitUntil:'load'});
  await p.addStyleTag({content:'.pular,.som,.carrega{display:none!important}'});
  for (let i=0;i<600;i++){ if(await p.evaluate(()=>document.documentElement.classList.contains('pronta'))) break; await p.clock.runFor(1); await new Promise(r=>setTimeout(r,100)); }
  fs.mkdirSync(saida,{recursive:true});
  for (let f=0; f<Math.round(SEG*FPS); f++){ await p.clock.runFor(1000/FPS); await p.screenshot({path:`${saida}/${String(f).padStart(4,'0')}.jpg`, type:'jpeg', quality:92}); }
  console.log(nome,'quadros',Math.round(SEG*FPS),'erros',errs.slice(0,5)); await b.close();
})();
