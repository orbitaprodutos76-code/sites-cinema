// quadros da versão em camadas, tirados das cenas ao vivo: node fontes/camadas.js [antes,depois: só estas] (dentro de clientes/tintal)
const{chromium}=require('playwright'),http=require('http'),fs=require('fs'),{execFileSync}=require('child_process');
const ty={html:'text/html',js:'text/javascript',webp:'image/webp',woff2:'font/woff2'},A='abertura/',PAL=['#1a3bd0','#1c5a47','#b9563a','#dfa32a'];
const troca={'/linha.js':[['if(cab>0.)col=rolo(col,p);',''],['Math.max(0,-sec.getBoundingClientRect().top)','0']],'/palco.js':[['window.__palco={','window.__palco={set v(q){v=al=q;vv=0;uso=1},FOLHA,']]};
const sv=http.createServer((q,r)=>{let u=q.url.split('?')[0];if(u=='/')u='/index.html';if(!fs.existsSync(A+u)){r.statusCode=404;return r.end()}let b=fs.readFileSync(A+u);if(troca[u]){b=b.toString();for(const[a,z]of troca[u]){if(!b.includes(a))throw a;b=b.replace(a,z)}}r.setHeader('content-type',ty[u.split('.').pop()]||'');r.end(b)}).listen(0,async()=>{
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),tmp=fs.mkdtempSync('/tmp/camadas-');
const um=async i=>{const p=await(await b.newContext({viewport:{width:412,height:800},isMobile:true,hasTouch:true,deviceScaleFactor:1.6})).newPage();p.on('pageerror',e=>console.log('ERRO',e.message));p.on('console',m=>/stall|no longer/.test(m.text())||console.log(m.text().slice(0,300)));
await p.goto('http://localhost:'+sv.address().port+'/#teste');await p.waitForFunction(()=>window.__palco&&window.__linha,null,{timeout:60000});
await p.evaluate(({i,h})=>{corIdx=i;corViva=[1,3,5].map(q=>parseInt(h.substr(q,2),16)/255)},{i,h:PAL[i]});const guarda=(n,d)=>{fs.writeFileSync(`${tmp}/${n}.png`,Buffer.from(d.split(',')[1],'base64'))};
const cv=s=>p.evaluate(s=>document.querySelector(s+' canvas').toDataURL('image/png'),s);
// faixa de tinta
if(!i){await p.evaluate(()=>scrollTo(0,0));guarda('faixa-base',await p.evaluate(()=>{__linha(2);return document.querySelector('#linha canvas').toDataURL('image/png')}))}
guarda('faixa'+i,await p.evaluate(()=>{const e=document.getElementById('linha');scrollTo({top:e.offsetTop+e.offsetHeight-innerHeight,behavior:'instant'});__linha(260);return document.querySelector('#linha canvas').toDataURL('image/png')}));
// sala, antes e depois
const pal=(t,n)=>p.evaluate(([t,n])=>{__palco.vai(t,n);return document.querySelector('#palco canvas').toDataURL('image/png')},[t,n]);
await pal(3,90);await p.evaluate(i=>corIdx=i,i);await pal(3,240);if(!i)guarda('sala-base',await pal(4.84,60));
await pal(7.6,60);await p.evaluate(()=>__palco.v=1.1);guarda('depois'+i,await p.evaluate(()=>{__palco.v=1.1;__palco.vai(7.6,1);return document.querySelector('#palco canvas').toDataURL('image/png')}));
if(!i)guarda('antes',await p.evaluate(()=>{__palco.v=-.02;__palco.vai(7.6,1);return document.querySelector('#palco canvas').toDataURL('image/png')}));
// folha de tinta com gotas, fundo transparente
guarda('tinta'+i,await p.evaluate(h=>{const c=document.createElement('canvas');c.width=577;c.height=1848;const G=M.abre(c),gl=G.gl,W=412,H=1320;const g=G.prog(M.BASE+M.CASA+__palco.FOLHA+`void main(){vec2 p=vec2(gl_FragCoord.x,0.)/dpr;p.y=W.y-gl_FragCoord.y/dpr;tapa(p);dS=fd(p);float a=smoothstep(.8,-.8,dS),s=min(fd(p-vec2(9,14)*E),fd(p-vec2(3,5)*E)+3.*E),sh=.24*smoothstep(9.*E,-9.*E,s)*(1.-a);vec3 k=cobre(B,p);float A2=a+sh*(1.-a);o=vec4(k*a,A2);}`);
gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);G.liga(g,{});const u=g.u,B=M.rgb(h),ga=new Float32Array(36);let z=3;const r=()=>(z=z*16807%2147483647)/2147483647;for(let q=0;q<9;q++)r();for(let q=0;q<7;q++)ga.set([(q+.5+(r()-.5)*.55)/7*W,(.24+r()**1.4*.76)*125,(12+r()*9)*.72],q*3);
gl.viewport(0,0,c.width,c.height);gl.uniform2f(u.W,W,H);gl.uniform1f(u.dpr,1.4);gl.uniform1f(u.tm,2);gl.uniform1f(u.E,.72);gl.uniform2f(u.m,.1,-.1);gl.uniform3fv(u.g,ga);gl.uniform1i(u.n,7);gl.uniform1f(u.dd,170);gl.uniform1f(u.yb,1150);gl.uniform1f(u.yt,150);gl.uniform1f(u.onda,4e3);gl.uniform3fv(u.A,B);gl.uniform3fv(u.B,B);gl.uniform4f(u.J,0,0,9,0);G.tri();return c.toDataURL('image/png')},PAL[i]));await p.context().close()};
await um(0);await Promise.all([1,2,3].map(um));await b.close();sv.close();
execFileSync('python3',['-c',`
import glob,os
from PIL import Image
for f in glob.glob('${tmp}/*.png'):
    n=os.path.basename(f)[:-4]
    if '${process.argv[2]||''}' and not n.startswith(tuple('${process.argv[2]||''}'.split(','))): continue
    im=Image.open(f);im=im if n.startswith('tinta') else im.convert('RGB')
    im.save('abertura/leve/'+n+'.webp',quality=80,method=6);print(n,im.size,os.path.getsize('abertura/leve/'+n+'.webp'))
`],{stdio:'inherit'})});
