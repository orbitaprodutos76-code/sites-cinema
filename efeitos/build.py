import base64,json
r=lambda f:open(f,encoding='utf8').read()
F={n:'data:image/webp;base64,'+base64.b64encode(open(f'a/{n}.webp','rb').read()).decode() for n in 'normal altura'.split()}
h=r('base.html').replace('/*FOTOS*/',json.dumps(F)).replace('/*DADOS*/',r('dados.js')).replace('/*FX*/','\n'.join(r(f) for f in('fx.js','fx2.js','fx4.js','fx3.js')))
import os;os.makedirs('../saida',exist_ok=True);open('../saida/index.html','w',encoding='utf8').write(h)
import shutil;shutil.copy('three.min.js','../saida/three.min.js')
print(len(h)//1024,'KB')
