import base64,json
r=lambda f:open(f,encoding='utf8').read()
F={n:'data:image/webp;base64,'+base64.b64encode(open(f'a/{n}.webp','rb').read()).decode() for n in 'campo casa lapis salao noite sol rosto praia normal altura prato'.split()}
h=r('base.html').replace('/*FOTOS*/',json.dumps(F)).replace('/*DADOS*/',r('dados.js')).replace('/*FX*/',r('fx.js'))
import os;os.makedirs('../saida',exist_ok=True);open('../saida/index.html','w',encoding='utf8').write(h);print(len(h)//1024,'KB')
