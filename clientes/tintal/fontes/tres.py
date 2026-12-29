from casa import *
import sys
W,H=2400,1350;azul='#1a3bd0';nova=sys.argv[1] if len(sys.argv)>1 else '#f4b01e'
# cortina de tinta nova descendo do topo
r=np.random.default_rng(12);x=np.arange(W,dtype=np.float32);y0=470+(ruido(1,W,900,2,4)[0]-.5)*150;p=np.zeros((H,W),np.uint8);Y=np.arange(H)[:,None];p[Y[:,0][:,None]*np.ones((1,W))<y0[None,:]]=255;us=[]
for _ in range(500):
  u=int(r.integers(10,W-10));w=int(r.integers(24,46))
  if any(abs(u-a)<w+b+26 for a,b in us):continue
  us.append((u,w));h=int((r.random()**1.5)*480+50);y=int(y0[u])-24
  cv2.fillPoly(p,[np.array([(u-w*1.25,y),(u+w*1.25,y),(u+w*.62,y+34+h*.3),(u+w*.44,y+h),(u-w*.44,y+h),(u-w*.62,y+34+h*.3)],np.int32)],255);cv2.ellipse(p,(u,y+h),(int(w*.60),int(w*.95)),0,0,360,255,-1)
  if len(us)>17:break
a=junta(p/255.,14,.47);ap=np.pad(a,((200,0),(200,200)),mode='edge');rgb,al=tinta(ap,nova,80,1.1,9,.07);rgb,al=rgb[200:,200:-200],al[200:,200:-200]
rgb=np.clip(rgb*1.13,0,1);bg=parede_lisa(H,W);s=np.maximum(sombra(al,16,26,24,.28),sombra(al,5,8,6,.22))[...,None];out=bg*(1-s);out=out*(1-al[...,None])+rgb*al[...,None]
out=poe(out,pintada(nova,frente(560,60,190,21,16),azul),.80,W/2+330,H-70,W,H);salva(sys.argv[2] if len(sys.argv)>2 else 'f3.png',out)
