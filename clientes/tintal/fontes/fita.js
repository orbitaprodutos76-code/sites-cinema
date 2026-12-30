// node fita.js dir saida [hash] [modo:calmo|semvideo] [w h]  -> tira de quadros por passada + ritmo
const {chromium}=require('playwright');const srv=require('./serve'),fs=require('fs');(async()=>{const[,,dir,out,hash='',modo='',w=412,h=785]=process.argv;const s=await srv(dir);const b=await chromium.launch({args:modo=='semgl'?['--disable-gpu','--disable-3d-apis']:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:+w,height:+h},isMobile:true,hasTouch:true,deviceScaleFactor:1,reducedMotion:modo.startsWith('calmo')?'reduce':'no-preference',userAgent:'Mozilla/5.0 (Linux; Android 15; moto g05) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36'});const p=await c.newPage();p.on('pageerror',e=>console.log('ERRO',e.message,e.stack?.split('\n')[1]));p.on('console',m=>/stall|no longer/.test(m.text())||console.log(m.text().slice(0,200)));p.on('response',r=>r.status()>=400&&console.log(r.status(),r.url()));
if(modo=='semvideo')await p.addInitScript(()=>{HTMLMediaElement.prototype.play=()=>Promise.reject(new Error('NotAllowed'))});
await p.addInitScript(()=>{window.__L=[];let a=0;const f=t=>{if(a)__L.push(t-a);a=t;requestAnimationFrame(f)};requestAnimationFrame(f)});
const d=await c.newCDPSession(p);let F=[],t0;d.on('Page.screencastFrame',f=>{F.push([Date.now()-t0,f.data]);d.send('Page.screencastFrameAck',{sessionId:f.sessionId}).catch(()=>{})});fs.mkdirSync(out,{recursive:true});
const grava=async(n,ms,ts)=>{F=[];t0=Date.now();await d.send('Page.startScreencast',{format:'jpeg',quality:70,maxWidth:260});await n();await p.waitForTimeout(ms);await d.send('Page.stopScreencast');return ts.map(t=>F.filter(f=>f[0]<=t).at(-1)||F[0]).filter(Boolean)};
const dedo=async(k=1)=>{const y=k>0?600:200;await d.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:400,y}]});for(let i=1;i<=7;i++){await d.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:400,y:y-60*i*k}]});await p.waitForTimeout(14)}await d.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]})};
const T=[250,600,950,1300,1700,2200,3000,4300];let li=0;const linha=async(n,f)=>{const q=await grava(f,4600,T);q.forEach((f,i)=>fs.writeFileSync(`${out}/${li}-${i}.jpg`,Buffer.from(f[1],'base64')));li++;const r=await p.evaluate(()=>{const L=__L.sort((a,b)=>a-b);__L=[];return{y:+(scrollY/innerHeight).toFixed(2),med:Math.round(L[L.length>>1]),p95:Math.round(L[L.length*.95|0]),pior:Math.round(L.at(-1)),q:window.__cam?.q,fr:window.FRACO,cls:document.documentElement.className,c:window.corIdx}});console.log(n,JSON.stringify(r))};
await linha('abre',()=>p.goto('http://localhost:'+s.address().port+'/'+hash));
if(modo=='calmo+'){await linha('liga',()=>p.click('.mover'))}
for(let i=0;i<+(process.env.N||8);i++)await linha('passada'+(i+1),()=>dedo());
await b.close();s.close();require('child_process').execFileSync('python3',['-c',`
import glob
from PIL import Image
fs=glob.glob('${out}/*.jpg');R=${li}
w,h=150,${Math.round(150*h/w)}
for parte in range(2):
    rr=[r for r in range(R) if r//5==parte]
    if not rr: continue
    s=Image.new('RGB',(8*(w+4),len(rr)*(h+4)),'red')
    for j,r in enumerate(rr):
        for i in range(8):
            try: s.paste(Image.open(f'${out}/{r}-{i}.jpg').resize((w,h)),(i*(w+4),j*(h+4)))
            except Exception: pass
    s.save(f'${out}/fita{parte}.png')
`])})();
