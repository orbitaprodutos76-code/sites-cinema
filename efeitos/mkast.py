import subprocess,numpy as np,cv2
from PIL import Image
F='fotos/';O='pag/a/'
def av(n):
  subprocess.run(['ffmpeg','-v','error','-y','-i',F+n+'.avif',F+n+'.png']);
from PIL import features
print('avif',features.check('avif'))
def op(n):
  try:return Image.open(F+n)
  except Exception:
    return None
car=op('g-resgate-carro.avif');print(car and (car.mode,car.size))
car=car.convert('RGBA').transpose(Image.FLIP_LEFT_RIGHT);car.save(O+'carro.webp',quality=84,method=6)
a=np.array(car);g=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2GRAY).astype(np.float32);al=a[...,3].astype(np.float32)/255
g=cv2.bilateralFilter(g,9,28,7);g=np.clip((g/255)**.55*255,0,255)
L=np.zeros_like(g)
for s,k in((1.1,1.6),(2.2,1.5)):
  d=cv2.GaussianBlur(g,(0,0),s)-cv2.GaussianBlur(g,(0,0),s*1.7);L=np.maximum(L,np.clip(-d*k/9-.18,0,1))
m=(al>.55).astype(np.uint8);ed=cv2.GaussianBlur((cv2.dilate(m,np.ones((3,3)))-cv2.erode(m,np.ones((3,3)))).astype(np.float32),(0,0),.8);L=np.clip(np.maximum(L*cv2.erode(m,np.ones((9,9))),ed),0,1)
Image.fromarray(np.dstack([np.full(g.shape,v,np.uint8) for v in(20,22,26)]+[(L*255).astype(np.uint8)]),'RGBA').save(O+'carrot.webp',quality=80,method=6)
for n,o,w in(('g-estrada-noite.avif','solnoite',1440),('g-resgate-fundo.avif','rfundo',720),('g-resgate-meio.avif','rmeio',1000),('g-resgate-frente.avif','rfrente',420),('l-heroi.webp','burger',760),('z-p-pepperoni.webp','piz',560),('z-i-tomate.webp','tomate',240),('z-i-manjericao.webp','folha',240),('b-r-toalha.webp','barb',900),('a-e-chao.webp','ferro',900)):
  m=op(n);m=m.convert('RGBA' if m.mode in('RGBA','LA','P') else 'RGB')
  if m.width>w:m=m.resize((w,round(m.height*w/m.width)),Image.LANCZOS)
  m.save(O+o+'.webp',quality=78,method=6);print(o,m.size,m.mode)
C=Image.new('RGB',(1600,900),(235,232,225))
m=Image.open(O+'carrot.webp');C.paste(m,(0,0),m);m=Image.open(O+'carro.webp');C.paste(m,(750,0),m)
f=Image.open(O+'rfundo.webp').convert('RGB').resize((500,408));C.paste(f,(0,480));q=Image.open(O+'rmeio.webp').convert('RGBA').resize((400,411));C.paste(q,(20,480),q)
q=Image.open(O+'burger.webp').convert('RGBA').resize((300,250));C.paste(q,(560,520),q);q=Image.open(O+'piz.webp').convert('RGBA').resize((300,300));C.paste(q,(900,520),q)
C.save('chk2.png')
