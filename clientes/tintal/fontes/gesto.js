// toques no palco: cor, parte, arrastar, cartao, formulario, menu
const {chromium}=require('playwright');const http=require('http'),fs=require('fs');const ty={html:'text/html',js:'text/javascript',webp:'image/webp',woff2:'font/woff2',jpg:'image/jpeg',mp4:'video/mp4',webm:'video/webm'};
const sv=http.createServer((q,r)=>{const u=q.url.split('?')[0],f='abre'+(u=='/'?'/index.html':u);r.setHeader('content-type',ty[f.split('.').pop()]||'');r.end(fs.readFileSync(f))}).listen(0,async()=>{
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const c=await b.newContext({viewport:{width:390,height:700},isMobile:true,hasTouch:true});const p=await c.newPage();p.on('pageerror',e=>console.log('ERRO',e.message));
await p.goto('http://localhost:'+sv.address().port+'/');await p.waitForFunction(()=>window.__palco,null,{timeout:25000});await p.waitForTimeout(500);
const ir=async t=>{await p.evaluate(t=>scrollTo(0,document.getElementById('palco').offsetTop+t*innerHeight*.86),t);await p.waitForTimeout(1500)};
const c0=()=>p.evaluate(()=>getComputedStyle(document.documentElement).getPropertyValue('--c'));
await ir(1.3);console.log('auto',await c0());await p.tap('[data-cor]:nth-child(3)');await p.waitForTimeout(2600);console.log('cartao clay',await c0());await p.touchscreen.tap(195,360);await p.waitForTimeout(2600);console.log('toque na casa',await c0());
await ir(2.4);await p.tap('[data-parte]:nth-child(3)');await p.waitForTimeout(900);console.log('porta',await p.evaluate(()=>document.querySelectorAll('[data-parte]')[2].style.getPropertyValue('--t')));await p.touchscreen.tap(195,430);await p.waitForTimeout(900);console.log('porta 2',await p.evaluate(()=>[...document.querySelectorAll('[data-parte]')].map(e=>e.style.getPropertyValue('--t')+e.getAttribute('aria-pressed')).join(' ')));
await ir(7.8);const x=()=>p.evaluate(()=>document.querySelector('.pega').style.transform);const a=await x();await p.touchscreen.tap(330,300);await p.waitForTimeout(700);console.log('divisor',a,await x());
await ir(9.4);console.log('perguntas',await p.evaluate(()=>[...document.querySelectorAll('.aval')].map(e=>{const r=e.getBoundingClientRect();return[r.top|0,r.bottom|0]}).join(' | ')));
await ir(-3);await ir(1.2);console.log('volta',await c0());
await p.evaluate(()=>document.querySelector('.fx').click());await p.waitForTimeout(2500);console.log('form topo',await p.evaluate(()=>document.getElementById('estimate').getBoundingClientRect().top|0));
await p.fill('#nome','Teste');await p.fill('#fone','555');await p.evaluate(()=>document.querySelector('form').requestSubmit());await p.waitForTimeout(900);console.log('ok',await p.evaluate(()=>document.querySelector('form').className));await b.close();sv.close()});
