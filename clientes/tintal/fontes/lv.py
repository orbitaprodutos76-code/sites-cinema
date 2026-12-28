from casa import *
from dois_rolo import rolo
for t in 'md':
  for i in range(4):Image.open(f'g/{t}{i}.png').convert('RGB').save(f'abre/leve/{t}{i}.webp',quality=82,method=6)
Image.open('g/v/0000.jpg').save('abre/leve/capa.webp',quality=70)
f=np.array(Image.open('abre/folhas.webp').convert('L'));Image.fromarray(np.dstack([np.zeros((*f.shape,3),np.uint8)+np.array([40,38,30],np.uint8),f])).resize((420,420)).save('abre/leve/folhas.webp',quality=60)
H,W=1800,132;y=np.arange(H,dtype=np.float32)[:,None];x=np.arange(W,dtype=np.float32)[None,:];u=(x-W/2)/62;tt=cv2.remap(ruido(400,3000,9,3,5),np.broadcast_to(y/22,(H,W)).astype(np.float32),np.broadcast_to(np.clip(u*.5+.5,0,1)*380,(H,W)).astype(np.float32),cv2.INTER_LINEAR)
k=np.clip((1+.05*(ruido(H,W,14,2,50)-.5)-np.abs(u))*62/1.5,0,1)*np.clip((ruido(H,W,5,3,70)*.55+tt*.45-(.20+.16*np.clip((np.abs(u)-.8)/.2,0,1)))/.035,0,1)
for i,c in enumerate(['#1a3bd0','#1c5a47','#b9563a','#dfa32a']):
  Image.fromarray((np.dstack([np.clip(hexc(c)*(.92+.32*(tt-.5))[...,None],0,1),k])*255).astype(np.uint8)).save(f'abre/leve/f{i}.webp',quality=72)
  a=rolo(np.zeros((560,300,3)),130,76,136,72,c);b=rolo(np.ones((560,300,3)),130,76,136,72,c);al=np.clip(1-(b-a).mean(2),0,1)
  yy=np.arange(560)[:,None];al=al*np.clip((440-yy)/3,0,1);Image.fromarray((np.dstack([np.clip(a/np.maximum(al,1e-3)[...,None],0,1),al])*255).astype(np.uint8)).crop((40,0,300,450)).save(f'abre/leve/r{i}.webp',quality=80)
