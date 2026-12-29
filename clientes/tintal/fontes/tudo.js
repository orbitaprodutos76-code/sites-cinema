const fs = require('fs');
let s = fs.readFileSync('real3.js', 'utf8');
const i = s.indexOf('for(const[q,y]of'), j = s.indexOf('await b.close()};', i);
const meio = `let q=2;for(const[y,v]of[['partes',.5],['dentro',.6],['antes',.6],['reviews',.75],['estimate',0]]){
await p.evaluate(([y,v])=>{const e=document.getElementById(y);scrollTo(0,e.offsetTop+v*(e.offsetHeight-innerHeight*(e.dataset.fica===undefined?1:2)))},[y,v]);await p.waitForTimeout(4200);
if(y=='partes'){await p.evaluate(()=>document.querySelectorAll('[data-parte]')[2].click());await p.waitForTimeout(1200)}
await p.screenshot({path:N+(q++)+'.png'})}
await p.fill('#nome','Test');await p.evaluate(()=>document.querySelector('form button[type=submit]').click());await p.waitForTimeout(300);
const av=await p.evaluate(()=>document.querySelector('.aviso').textContent);await p.fill('#fone','555');await p.evaluate(()=>document.querySelector('form button[type=submit]').click());await p.waitForTimeout(2500);await p.screenshot({path:N+q+'.png'});
console.log(N,'fim',av,await p.evaluate(()=>({w:document.documentElement.scrollWidth,sem:[...document.querySelectorAll('.sem')].map(e=>e.id).join(),foi:!!document.querySelector('.foi')})));`;
fs.writeFileSync('tudo2.js', s.slice(0, i) + meio + s.slice(j));
