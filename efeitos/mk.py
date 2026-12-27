import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
F='fotos/';O='pag/a/'
def sv(n,a,q=78): Image.fromarray(a).save(O+n+'.webp',quality=q,method=6)
def ph(src,n,w,crop=None,q=76):
  m=Image.open(F+src).convert('RGB')
  if crop: m=m.crop((int(crop[0]*m.width),int(crop[1]*m.height),int(crop[2]*m.width),int(crop[3]*m.height)))
  if m.width>w: m=m.resize((w,round(m.height*w/m.width)),Image.LANCZOS)
  m.save(O+n+'.webp',quality=q,method=6); print(n,m.size)
ph('pet-hero-1400.webp','campo',1280); ph('pet-final-1400.webp','praia',1400)
ph('g-abertura-g.webp','noite',1600,q=80); ph('g-estrada-m.webp','sol',1440); ph('estetica-hero-1400.webp','rosto',933)
ph('b-r-conversa.webp','salao',1024,q=84); ph('z-hero.webp','pizza',1000)
ph('casa-full.jpg','casa',1280)
# lapis
g=cv2.cvtColor(np.array(Image.open(O+'casa.webp').convert('RGB')),cv2.COLOR_RGB2GRAY).astype(np.float32)
g=cv2.bilateralFilter(g,7,30,5)
def dodge(s): 
  b=cv2.GaussianBlur(255-g,(0,0),s); return np.clip(g*255/(256-b),0,255)
line=np.minimum(dodge(3),dodge(9))/255
line=np.clip((line-.55)/.43,0,1)**1.3
rng=np.random.default_rng(4);h,w=g.shape
def hatch(ang,L=23):
  nz=rng.random((h,w)).astype(np.float32);k=np.zeros((L,L),np.float32);c=L//2
  dx,dy=np.cos(ang),np.sin(ang);cv2.line(k,(int(c-dx*c),int(c-dy*c)),(int(c+dx*c),int(c+dy*c)),1);k/=k.sum()
  q=cv2.filter2D(nz,-1,k);return np.clip((q-.5)*5+.5,0,1)
tone=cv2.GaussianBlur(g,(0,0),2)/255
sk=line.copy()
for th,ang,st in((.62,-.8,.30),(.42,-.55,.38),(.24,.7,.42)):
  a=np.clip((th-tone)/.16,0,1)*st; sk*=1-a*(1-hatch(ang)*.85)
sk*= .94+.06*rng.random((h,w))
sv('lapis',np.clip(sk*255,0,255).astype(np.uint8),70)
# relevo: pedra com letras cavadas
W,H=1280,720
def fb(s,oct=6,seed=1):
  r=np.random.default_rng(seed);o=np.zeros((H,W),np.float32);a=1
  for i in range(oct):
    n=r.random((max(2,int(H/s)+3),max(2,int(W/s)+3))).astype(np.float32);o+=a*cv2.resize(n,(int(n.shape[1]*s)+1,int(n.shape[0]*s)+1),interpolation=cv2.INTER_CUBIC)[:H,:W];a*=.52;s=max(1.01,s/2)
  return (o-o.min())/(o.max()-o.min())
rock=fb(240,8,3)*46+(1-np.abs(fb(130,7,8)*2-1))**3*20+rng.random((H,W)).astype(np.float32)*1.1
rock=cv2.GaussianBlur(rock,(0,0),.8)
rid=np.abs(fb(300,6,21)-.5); crack=np.clip(1-rid/.012,0,1); crack=cv2.GaussianBlur(crack.astype(np.float32),(0,0),1.1); rock-=crack*9
im=Image.new('L',(W*2,H*2));f=ImageFont.truetype('/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf',800);d=ImageDraw.Draw(im)
bb=d.textbbox((0,0),'LUZ',font=f);d.text((W-(bb[0]+bb[2])/2,H-(bb[1]+bb[3])/2),'LUZ',font=f,fill=255)
m2=np.array(im);dt=cv2.distanceTransform((m2>127).astype(np.uint8),cv2.DIST_L2,5);dt=cv2.resize(dt,(W,H),interpolation=cv2.INTER_AREA)/2
mask=np.array(im.resize((W,H),Image.LANCZOS)).astype(np.float32)/255
prof=np.minimum(dt,34)                     # corte em V
surf=rock*(1-mask)+ (rock*.05)*mask - prof*1.15*mask - 5*mask + (cv2.GaussianBlur(rng.random((H,W)).astype(np.float32),(0,0),3)-.5)*14*mask
surf=cv2.GaussianBlur(surf.astype(np.float32),(0,0),.9)
gx=cv2.Sobel(surf,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(surf,cv2.CV_32F,0,1,ksize=3)/8
n=np.dstack([-gx,-gy,np.ones_like(gx)*.9]);n/=np.linalg.norm(n,axis=2,keepdims=True)
sv('normal',((n*.5+.5)*255).astype(np.uint8),90)
hh=(surf-surf.min())/(surf.max()-surf.min()); alb=np.clip(.42+.5*fb(90,7,5)-crack*.3,0,1)
sv('altura',(np.dstack([hh,mask,alb])*255).astype(np.uint8),86)
