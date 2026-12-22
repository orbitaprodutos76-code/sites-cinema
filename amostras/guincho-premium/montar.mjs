// Grava os dados do objeto EMPRESA (topo do site.js) dentro do index.html.
// Uso: node montar.mjs                      (amostra)
//      node montar.mjs https://dominio.com.br  (no ar: grava endereço completo da imagem de link)
import { readFileSync, writeFileSync } from 'node:fs';
import vm from 'node:vm';
const aqui = n => new URL(n, import.meta.url);
const ctx = vm.createContext({});
vm.runInContext(readFileSync(aqui('site.js'), 'utf8'), ctx);
const site = process.argv[2] ? process.argv[2].replace(/\/*$/, '/') : '';
const { EMPRESA, MOLDES, digital } = ctx.MODELO;
let html = readFileSync(aqui('index.html'), 'utf8');
for (const [nome, molde] of Object.entries(MOLDES)) {
  const marca = new RegExp(`(<!--\\[${nome}\\]-->)[\\s\\S]*?(<!--\\[/${nome}\\]-->)`, 'g');
  if (!marca.test(html)) throw new Error(`Falta a marca [${nome}] no index.html`);
  html = html.replace(marca, (_, a, b) => a + molde(EMPRESA, site) + b);
}
html = html.replace(/<html lang="pt-BR"[^>]*>/, `<html lang="pt-BR" data-dados="${digital(EMPRESA)}">`);
writeFileSync(aqui('index.html'), html);
console.log(`Pronto: ${EMPRESA.nome}, ${EMPRESA.cidade}-${EMPRESA.uf}.`);
