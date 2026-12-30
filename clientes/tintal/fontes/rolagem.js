// node scrub.js dir w h zoom hash : rola devagar por dentro das cenas longas e fotografa
const {chromium}=require('playwright');const srv=require('./serve'),fs=require('fs');(async()=>{const[,,dir,w=360,h=647,z=1,hash='',out='s']=process.argv;const s=await srv(dir);const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const c=await b.newContext({viewport:{width:+w,height:+h},isMobile:true,hasTouch:true,deviceScaleFactor:1});const p=await c.newPage();p.on('pageerror',e=>console.log('ERRO',e.message,e.stack.split('\n')[1]));p.on('response',r=>r.status()>=400&&console.log(r.status(),r.url()));
if(z!=1)await p.route('**/',async r=>{const q=await r.fetch();let t=await q.text();t=t.replace(/font-size:([^;}"]+)/g,`font-size:calc(($1)*${z})`).replace(/font:(\d+) ([\d.]+)px/g,(m,a,b)=>`font:${a} ${b*z}px`);r.fulfill({response:q,body:t})});
await p.goto('http://localhost:'+s.address().port+'/'+hash);await p.waitForTimeout(3500);let n=0;for(const y of[0,1,1.4,1.8,2.2,3.2,3.8,4.4,4.8,5.2,5.6,6.2,6.8,7.8]){await p.evaluate(y=>{document.documentElement.style.scrollSnapType='none';scrollTo({top:y*innerHeight,behavior:'instant'})},y);await p.waitForTimeout(y==3.2||y==3.8||y==4.4||y==6.2||y==6.8?3900:1800);await p.screenshot({path:`${out}-${n++}.png`})}
console.log(await p.evaluate(()=>JSON.stringify({w:document.documentElement.scrollWidth,q:__cam?.q,f:window.FRACO})));await b.close();s.close();require('child_process').execFileSync('python3',['-c',`
from PIL import Image
v=Image.new('RGB',(7*254,2*(int(250*${h}/${w})+4)),'red')
for i in range(${n}):
  o=Image.open('${out}-%d.png'%i).convert('RGB').resize((250,int(250*${h}/${w})));v.paste(o,(i%7*254,i//7*(o.height+4)))
v.save('${out}.png')`])})()
