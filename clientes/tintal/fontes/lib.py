import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
rng=np.random.default_rng(7)
def fonte(px,wd=0,wg=0):return ImageFont.truetype('Archivo.ttf',px)
def hexc(h):h=h.lstrip('#');return np.array([int(h[i:i+2],16) for i in(0,2,4)],np.float32)/255
def ruido(H,W,s,o=4,seed=1):
  r=np.random.default_rng(seed);z=np.zeros((H,W),np.float32);a=1;t=0
  for _ in range(o):
    n=r.random((int(H/s)+4,int(W/s)+4)).astype(np.float32);z+=a*cv2.resize(n,(int(n.shape[1]*s)+2,int(n.shape[0]*s)+2),interpolation=cv2.INTER_CUBIC)[:H,:W];t+=a;a*=.5;s=max(1.5,s/2)
  return z/t
def tinta(mask,cor,R=26,bri=1.,seed=3,ond=.55):
  """mask 0..1 -> rgb,alpha de tinta molhada com volume e reflexo"""
  H,W=mask.shape;b=(mask>.5).astype(np.uint8);d=cv2.distanceTransform(b,cv2.DIST_L2,5)
  x=np.clip(d/R,0,1);h=np.sqrt(np.clip(1-(1-x)**2,0,1))*R;h=cv2.GaussianBlur(h,(0,0),R*.16)+ (ruido(H,W,R*6,3 if ond>.4 else 1,seed)-.5)*R*ond*np.clip(x,0,1)+(ruido(H,W,R*1.6,2,seed+1)-.5)*R*.05*min(1,ond/.55)
  h=cv2.GaussianBlur(h,(0,0),2.2);gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=5)/128*8;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=5)/128*8
  n=np.dstack([-gx,-gy,np.full_like(gx,3.4)]);n/=np.linalg.norm(n,axis=2,keepdims=True)
  L=np.array([-.5,-.68,.54]);L/=np.linalg.norm(L);dif=np.clip(n@L,0,1);r=2*n[...,2:3]*n-np.array([0,0,1]);rx,ry,rz=r[...,0],r[...,1],r[...,2]
  def caixa(cx,cy,sx,sy,s):return 1/(1+np.exp((np.maximum(np.abs(rx-cx)/sx,np.abs(ry-cy)/sy)-1)*s))
  env=caixa(-.42,-.62,.24,.20,16)*1.0+caixa(.50,-.40,.07,.34,12)*.42+np.clip(-ry,0,1)**2*.16+caixa(.1,.80,.5,.10,9)*.16
  fr=.10+.9*(1-np.clip(n[...,2],0,1))**3;c=hexc(cor)
  base=c*(.52+.62*dif)[...,None];sub=c**.75*.16*np.clip(1-n[...,2],0,1)[...,None]
  rgb=base+sub+(env*(.34+fr*.95)*bri)[...,None];a=cv2.GaussianBlur(mask,(0,0),.7);return np.clip(rgb,0,1),a
def junta(mask,k=9,t=.5):
  m=cv2.GaussianBlur(mask,(0,0),k);return np.clip((m-t)/(1.2/k)*.5+.5,0,1)
def salva(n,rgb,a=None):
  o=np.clip(rgb*255,0,255).astype(np.uint8);o=np.dstack([o,np.clip(a*255,0,255).astype(np.uint8)]) if a is not None else o;Image.fromarray(o).save(n)
def sombra(a,dx,dy,b,f):
  M=np.float32([[1,0,dx],[0,1,dy]]);return cv2.GaussianBlur(cv2.warpAffine(a,M,(a.shape[1],a.shape[0])),(0,0),b)*f
casa=np.array(Image.open('casa.jpg').convert('RGB')).astype(np.float32)/255;par=np.array(Image.open('parede.png')).astype(np.float32)/255;mat=np.array(Image.open('casa_a.png').convert('L')).astype(np.float32)/255
def pinta(cor,m=1.):
  L=casa.mean(2);c=hexc(cor);k=np.clip(L/.90,0,1.15)[...,None];q=c*k**1.25+np.clip(k-.93,0,1)*.22;q=q*(1-.06)+.06*k*np.array([1,.97,.9]);w=(par*m)[...,None];return casa*(1-w)+np.clip(q,0,1)*w
def parede_lisa(H,W):
  z=ruido(H,W,420,5,9);f=ruido(H,W,7,2,4);g=np.linspace(1.012,.975,W)[None,:]*np.linspace(1.01,.985,H)[:,None];b=np.array([.973,.961,.922]);return np.clip(b*(g*(.985+.03*z)+(f-.5)*.014)[...,None],0,1)
