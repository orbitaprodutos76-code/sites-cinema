// Renderiza o vídeo quadro a quadro: node render.js <pretto|bodygym> <saida.mp4> [ini] [fim] [--png dir]
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const http=require('http'), fs=require('fs'), path=require('path'), {spawn}=require('child_process');
const ROOT=path.resolve(__dirname,'..'), SCR=process.env.SCRATCH;
const MIME={'.html':'text/html','.js':'text/javascript','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{ let u=decodeURIComponent(q.url.split('?')[0]); let f=u.startsWith('/scratch/')?path.join(SCR,u.slice(9)):path.join(ROOT,u);
  fs.readFile(f,(e,d)=>{ if(e){r.writeHead(404);r.end();return;} r.writeHead(200,{'Content-Type':MIME[path.extname(f)]||'application/octet-stream'}); r.end(d); }); });
(async()=>{
  const [ver,out,a0,b0]=process.argv.slice(2); const pngDir=process.argv.includes('--png')?process.argv[process.argv.indexOf('--png')+1]:null;
  await new Promise(r=>srv.listen(0,r)); const port=srv.address().port;
  const br=await chromium.launch({args:['--disable-web-security']}); const pg=await br.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  pg.on('console',m=>{ if(m.type()==='error') console.log('console:',m.text()); }); pg.on('pageerror',e=>console.log('pageerror:',e.message));
  await pg.goto(`http://localhost:${port}/src/render.html`);
  const total=await pg.evaluate(v=>window.init(v),ver);
  const a=+(a0??0), b=Math.min(+(b0??total),total);
  let ff=null;
  if(out!=='-'){ ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-r','30',out],{stdio:['pipe','inherit','inherit']}); }
  const t0=Date.now();
  const list=process.env.FRAMES?process.env.FRAMES.split(',').map(Number):null;
  for(let f of (list||Array.from({length:b-a},(_,i)=>a+i))){
    await pg.evaluate(f=>window.draw(f),f);
    const buf=await pg.screenshot({type:'png',clip:{x:0,y:0,width:1080,height:1920}});
    if(pngDir) fs.writeFileSync(path.join(pngDir,`${String(f).padStart(4,'0')}.png`),buf);
    if(ff){ if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r)); }
    if(f%60===0) console.log('quadro',f,'/',b,((Date.now()-t0)/1000).toFixed(0)+'s');
  }
  if(ff){ ff.stdin.end(); await new Promise(r=>ff.on('close',r)); }
  await br.close(); srv.close();
})();
