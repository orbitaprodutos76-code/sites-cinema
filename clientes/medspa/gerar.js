// Lê abertura/cliente.js, confere tudo e monta a pasta "pronto", que vai para o ar. Uso: node gerar.js
const fs=require('fs'),path=require('path'),vm=require('vm');
const A=path.join(__dirname,'abertura'),P=path.join(__dirname,'pronto'),le=f=>fs.readFileSync(path.join(A,f)),erro=m=>{console.error('\nPAROU: '+m+'\n');process.exit(1)},fora=f=>/^(https?:|data:)/.test(f),existe=f=>fora(f)||fs.existsSync(path.join(A,f));
const g={console};g.window=g;vm.createContext(g);try{vm.runInContext(le('cliente.js')+'',g);vm.runInContext('var globalThis=this;'+le('molde.js'),g)}catch(e){erro('o cliente.js tem erro de escrita. '+e.message)}const C=g.CLIENTE;
if(C.cortou)console.log(`Aviso: o nome curto passou de 14 letras. Na capa vai "${C.curto}".`);
if(C.logo&&!existe(C.logo))erro(`não achei o logo "${C.logo}" dentro da pasta abertura.`);
if(C.promessas.length<3)erro('coloque de 3 a 5 promessas no cliente.js.');if(C.tratamentos.length<3)erro('coloque de 3 a 5 tratamentos no cliente.js.');
for(const t of C.tratamentos)if(!existe(t.foto))erro(`não achei a foto "${t.foto}" do tratamento ${t.nome}.`);
const L=new Set(['cliente.js','molde.js',...['capa-d','capa-m','capa-d-frente','capa-m-frente','outro','hora-d','hora-m','pedras','espera'].map(n=>`fotos/${n}.webp`),...C.tratamentos.map(t=>t.foto),C.logo].filter(f=>f&&!fora(f)));
fs.rmSync(P,{recursive:true,force:true});for(const f of L){fs.mkdirSync(path.dirname(path.join(P,f)),{recursive:true});fs.writeFileSync(path.join(P,f),le(f))}
const e=t=>t.replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;'),b=f=>'url(data:font/woff2;base64,'+le(f).toString('base64')+')';
fs.writeFileSync(path.join(P,'index.html'),(le('index.html')+'').replace(/<title>[^<]*/,()=>'<title>'+e(C.titulo)).replace(/(name="description" content=")[^"]*/,(_,a)=>a+e(C.descricao)).replace(/(property="og:title" content=")[^"]*/,(_,a)=>a+e(C.titulo)).replace('url(titulo.woff2)',()=>b('titulo.woff2')).replace('url(texto.woff2)',()=>b('texto.woff2')));
console.log(`Pronto: "${C.curto}", ${L.size+1} arquivos em ${P}`);
