// Lê abertura/cliente.js e refaz tudo que tem o nome gravado: vídeo do celular, imagens, relevo e gotas.
// No fim monta a pasta "pronto", que é a que vai para o ar.   Uso: node gerar.js        (só remontar a pasta: node gerar.js --so-montar)
const fs=require('fs'),os=require('os'),path=require('path'),vm=require('vm'),http=require('http'),{spawn,spawnSync}=require('child_process');
const A=path.join(__dirname,'abertura'),S=path.join(A,'leve'),P=path.join(__dirname,'pronto'),le=f=>fs.readFileSync(path.join(A,f)),t0=Date.now(),diz=m=>console.log(`[${((Date.now()-t0)/1000).toFixed(0).padStart(3)}s] ${m}`);
const erro=m=>{console.error('\nPAROU: '+m+'\n');process.exit(1)};
const cliente=()=>{const g={};g.window=g;g.console=console;vm.createContext(g);try{vm.runInContext(le('cliente.js')+'',g);vm.runInContext(`var globalThis=this;`+le('molde.js'),g)}catch(e){erro('o cliente.js tem erro de escrita. '+e.message)}return g.CLIENTE};
const C=cliente();if(C.cortou)console.log(`Aviso: o nome curto precisa ter de 2 a 9 letras. Vou usar "${C.curto}" na abertura e "${C.completo}" no resto.`);
if(C.logo&&!/^(https?:|data:)/.test(C.logo)&&!fs.existsSync(path.join(A,C.logo)))erro(`não achei o logo "${C.logo}" dentro da pasta abertura.`);
if(C.promessas.length<3)erro('coloque de 3 a 5 promessas no cliente.js.');
const acha=n=>{try{return require(n)}catch(e){return null}};

const TY={html:'text/html',js:'text/javascript',webp:'image/webp',woff2:'font/woff2',png:'image/png',svg:'image/svg+xml'};
// a página de gravação: só a abertura, no quadro da arte, com sorteio fixo para sair sempre igual
const pagina=(w,h)=>`<!doctype html><style>@font-face{font-family:Nome;src:url(nome.woff2);font-weight:900}html,body{margin:0}#h,#t{width:${w}px;height:${h}px;display:block}#x{position:absolute;opacity:0}</style><script>window.__arte=${w<h?1:0};let z=7;Math.random=()=>{z=(z*16807)%2147483647;return z/2147483647}</script><script src="cliente.js"></script><script src="molde.js"></script><section id=h style="position:relative"><canvas id=t></canvas><div id=x style="left:48px;top:${h*.555}px"><h1 style="width:300px">a</h1></div></section><script src="/grava.js"></script>`;
async function grava(){
  const pw=acha('playwright')||acha('playwright-core');if(!pw)erro('falta instalar as peças. Nesta pasta, rode uma vez: npm install && npx playwright install chromium');
  const FF=process.env.FFMPEG||(spawnSync('ffmpeg',['-version']).status===0?'ffmpeg':acha('ffmpeg-static'));if(!FF)erro('falta o ffmpeg. Nesta pasta, rode uma vez: npm install');
  const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'molde-')),N=208;
  const sv=await new Promise(ok=>{const s=http.createServer((q,r)=>{try{const u=q.url.split('?')[0],m=/^\/(\d+)x(\d+)\/$/.exec(u);let b;if(m){r.setHeader('content-type','text/html');b=pagina(+m[1],+m[2])}else if(u.startsWith('/_/'))b=fs.readFileSync(path.join(tmp,path.basename(u)));else if(u.endsWith('/grava.js'))b=fs.readFileSync(path.join(__dirname,'fontes','grava.js'));else b=le(u.replace(/^\/\d+x\d+\//,'/').slice(1));r.setHeader('content-type',m?'text/html':TY[u.split('.').pop()]||'');r.end(b)}catch(e){r.statusCode=404;r.end()}}).listen(0,'127.0.0.1',()=>ok(s))}),B='http://127.0.0.1:'+sv.address().port;
  const nav=[],abre=async(w,h,d)=>{const b=await pw.chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});nav.push(b);const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:d});p.on('pageerror',e=>erro('a gravação falhou: '+e.message));await p.goto(`${B}/${w}x${h}/#teste`);await p.waitForFunction(()=>window.__anda,null,{timeout:60000});await p.waitForTimeout(500);return p};
  const anda=(p,n)=>p.evaluate(n=>{for(let i=0;i<n;i++)__anda(1/30,i<n-1)},n);
  let feitos=0;const trecho=async(a,z)=>{const p=await abre(390,680,2.4);for(let i=a;i<z;i++){await anda(p,i==a?a+1:1);await p.screenshot({path:path.join(tmp,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:96});if(++feitos%52==0)diz(`vídeo: ${feitos} de ${N} quadros`)}await p.context().browser().close()};
  let pes;const parado=async(t,w,h,d,n)=>{const p=await abre(w,h,d);await anda(p,n);const foto=f=>p.screenshot({path:path.join(tmp,f+'.png')});
    if(t=='m'){pes=await p.evaluate(()=>{const L=__e.nome().L,u=L.at(-1).linha,r=[];for(const l of L){let g=[];const fecha=()=>{if(g.length){const a=g[0],z=g.at(-1),q=z-a>40?[a+(z-a)*.22,a+(z-a)*.78]:[(a+z)/2];for(const x of q)r.push([Math.round(x),Math.round(l.base),l.linha<u?1:0])}g=[]};for(const x of l.pt){if(g.length&&x-g.at(-1)>4)fecha();g.push(x)}fecha()}return r});
      for(const q of[1,2]){await p.evaluate(q=>__e.despeja(q),q);await foto('n'+q)}await p.evaluate(()=>__e.despeja(0))}
    for(let c=0;c<4;c++){await p.evaluate(c=>__e.pinta(c),c);await foto(t+c)}await p.context().browser().close()};
  diz(`gravando "${C.curto}"`);const K=Math.max(2,Math.min(4,os.cpus().length-1)),tr=[...Array(K)].map((_,i)=>[Math.round(N*i/K),Math.round(N*(i+1)/K)]);
  await Promise.all([parado('m',390,680,2.4,208).then(()=>parado('d',1200,675,1.6,200)),...tr.map(([a,z])=>trecho(a,z))]);
  if(!pes?.length)erro('não consegui medir as letras do nome.');
  diz('convertendo imagens');const b=await pw.chromium.launch();nav.push(b);const p=await b.newPage();await p.goto(B+'/1x1/');
  const conv=async(de,para,q,w,h,tipo='image/webp')=>{const d=await p.evaluate(async([u,q,w,h,t])=>{const i=new Image;i.src=u;await i.decode();const c=document.createElement('canvas');c.width=w||i.width;c.height=h||i.height;const x=c.getContext('2d',{alpha:false});x.imageSmoothingQuality='high';x.drawImage(i,0,0,c.width,c.height);return c.toDataURL(t,q)},[B+'/_/'+de,q,w,h,tipo]);fs.writeFileSync(path.join(tmp,'novo-'+path.basename(para)),Buffer.from(d.split(',')[1],'base64'));return[path.join(tmp,'novo-'+path.basename(para)),path.join(A,para)]};
  // o ffmpeg aperta mais as imagens; sem ele o navegador converte, com arquivo maior
  const aperta=/libwebp/.test(spawnSync(FF,['-hide_banner','-encoders']).stdout+'');
  const webp=async(de,para,q)=>{if(aperta){const f=path.join(tmp,'novo-'+path.basename(para)),k=spawnSync(FF,['-y','-v','error','-i',path.join(tmp,de),'-c:v','libwebp',...(q==1?['-lossless','1','-pix_fmt','bgra','-quality','100']:['-quality',String(q*100),'-pix_fmt','yuv420p']),'-compression_level','6','-frames:v','1',f]);if(k.status===0)return[f,path.join(A,para)]}return conv(de,para,q)};
  const troca=[];for(const t of'md')for(let c=0;c<4;c++)troca.push(await webp(t+c+'.png',`leve/${t+c}.webp`,.82));
  troca.push(await webp('n1.png','leve/relevo.webp',1),await webp('n2.png','leve/parede.webp',.82),await webp('0000.jpg','leve/capa.webp',.7),await conv('d0.png','parada.jpg',.88,1200,675,'image/jpeg'));await b.close();
  diz('montando o vídeo');const ff=a=>new Promise((ok,n)=>{const e=spawn(FF,['-y','-v','error','-framerate','30','-i',path.join(tmp,'%04d.jpg'),...a],{stdio:'inherit'});e.on('error',n);e.on('close',c=>c?n(new Error('ffmpeg')):ok())});
  const v=['mp4','webm'].map(x=>path.join(tmp,'abertura.'+x));await Promise.all([ff(['-c:v','libx264','-preset','slow','-crf','25','-pix_fmt','yuv420p','-profile:v','high','-level','4.0','-movflags','+faststart','-an',v[0]]),ff(['-c:v','libvpx-vp9','-crf','37','-b:v','0','-row-mt','1','-cpu-used','4','-pix_fmt','yuv420p','-an',v[1]])]);
  v.forEach(f=>troca.push([f,path.join(S,path.basename(f))]));
  // só troca os arquivos do site quando tudo deu certo: nunca fica metade com um nome e metade com outro
  for(const[de,para]of troca)fs.copyFileSync(de,para);
  fs.writeFileSync(path.join(S,'gerado.js'),`// escrito pelo gerar.js, não edite\nwindow.GERADO=${JSON.stringify({nome:C.curto,pes})};\n`);sv.close();fs.rmSync(tmp,{recursive:true,force:true})}

// pasta que vai para o ar: título e descrição já escritos na página, para o Google e o WhatsApp lerem
function monta(){
  const g={};g.window=g;vm.runInNewContext(le('leve/gerado.js')+'',g);if(g.GERADO.nome!=C.curto)erro(`as imagens são de "${g.GERADO.nome}" e o cliente é "${C.curto}". Rode: node gerar.js`);
  fs.mkdirSync(path.join(P,'leve'),{recursive:true});const b=(f,m)=>`data:${m};base64,`+le(f).toString('base64'),grava=(n,d)=>fs.writeFileSync(path.join(P,n),d);
  const at=(n,l)=>grava(n,'window.ATIVOS={\n'+l.map(f=>`"${f}":"${b(f,'image/webp')}"`).join(',\n')+'};\n'),dentro=['relevo.webp','parede.webp'];
  at('ativos.js',['casa.webp','masc.webp','partes.webp','folhas.webp']);at('ativos-leve.js',['leve/relevo.webp','leve/parede.webp','folhas.webp']);
  for(const f of['cliente.js','molde.js','mini.js','camadas.js','toque.js','linha.js','palco.js','cenas.js','leve.js','tinta.js','lenis.min.js','parada.jpg',...(C.logo&&!/^(https?:|data:)/.test(C.logo)?[C.logo]:[])]){fs.mkdirSync(path.dirname(path.join(P,f)),{recursive:true});grava(f,le(f))}
  for(const f of fs.readdirSync(S))if(!dentro.includes(f))grava('leve/'+f,le('leve/'+f));
  const e=t=>t.replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');let h=le('index.html')+'';const r=(a,z)=>{if(!(a instanceof RegExp?a.test(h):h.includes(a)))erro('o index.html mudou e a montagem não achou: '+a);h=h.replace(a,()=>z)};
  r(/<link rel="preload"[^>]*>\n/,'');r('url(nome.woff2)',`url(${b('nome.woff2','font/woff2')})`);r('url(texto.woff2)',`url(${b('texto.woff2','font/woff2')})`);
  r("pe('mini.js','camadas.js','toque.js'","pe(...(FRACO?[]:['ativos-leve.js']),'mini.js','camadas.js','toque.js'");r("pe('mini.js','tinta.js'","pe('ativos.js','mini.js','tinta.js'");
  r(/<title>[^<]*<\/title>/,`<title>${e(C.titulo)}</title>`);r(/(<meta name="description" content=")[^"]*/,`<meta name="description" content="${e(C.descricao)}`);r(/(<meta property="og:title" content=")[^"]*/,`<meta property="og:title" content="${e(C.completo)} | Your house, in a new color.`);
  grava('index.html',h)}
(async()=>{if(!process.argv.includes('--so-montar'))await grava();monta();diz(`pronto: ${P}`)})().catch(e=>erro(e.message));
