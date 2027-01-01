import cv2,numpy as np
im=cv2.imread('g/6663585.jpg');H,W=im.shape[:2];k=W/535;rng=np.random.default_rng(3)
P=np.array([(18,605),(33,480),(58,385),(88,280),(112,212),(146,170),(178,133),(207,125),(250,133),(291,158),(319,190),(341,235),(354,290),(357,335),(340,420),(330,470),(300,600)],float)
q=4;s=cv2.resize(im,(W//q,H//q),interpolation=cv2.INTER_AREA);p=np.zeros(s.shape[:2],np.uint8);cv2.fillPoly(p,[(P*k/q).astype(np.int32)],255)
e=np.ones((3,3),np.uint8);inn=cv2.erode(p,e,iterations=9);out=cv2.dilate(p,e,iterations=8)
m=np.where(inn>0,1,np.where(out==0,0,np.where(p>0,3,2))).astype(np.uint8);h1=int(620*k/q);m[h1:]=0
b=np.zeros((1,65));f=np.zeros((1,65));cv2.grabCut(s,m,None,b,f,6,cv2.GC_INIT_WITH_MASK)
a=((m==1)|(m==3)).astype(np.uint8);a=cv2.morphologyEx(cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5))),cv2.MORPH_CLOSE,np.ones((9,9)))
A=cv2.resize(cv2.GaussianBlur(a.astype(np.float32),(0,0),1.6),(W,H),interpolation=cv2.INTER_CUBIC);A=np.clip((A-.5)/.45,0,1);A=A*A*(3-2*A)
g=im.astype(np.float32)/255
def tela(esq,dir,topo,base):
  """amplia a parede em volta da foto (unidades da foto de 535 px)"""
  x0,x1,y0,y1=[int(v*k) for v in(-esq,535+dir,-topo,base)];w,h=x1-x0,y1-y0
  X,Y=np.meshgrid(np.arange(x0,x1,dtype=np.float32),np.arange(y0,y1,dtype=np.float32))
  R=np.clip(X-(W-14),0,None);Y=Y+.56*R;L=np.clip(10-X,0,None)
  suave=cv2.GaussianBlur(g,(0,0),22);forab=((R>0)|(L>0)|(Y<8));mx=np.clip(X,10,W-14);my=np.clip(Y,8,H-3)
  o=cv2.remap(g,mx,my,cv2.INTER_LINEAR);z=cv2.remap(suave,mx,my,cv2.INTER_LINEAR);t=cv2.GaussianBlur(forab.astype(np.float32),(0,0),14)[...,None];t=np.maximum(t,forab[...,None]);o=o*(1-t)+z*t
  al=cv2.remap(A,X,np.arange(y0,y1,dtype=np.float32)[:,None]*np.ones((1,w),np.float32),cv2.INTER_LINEAR,borderValue=0)
  return o,al,forab
def grau(o,sombra):
  o=np.clip(o,0,1);o=o*sombra[...,None];L=o.mean(2,keepdims=True);o=L+(o-L)*1.02
  o=o*np.array([.97,.985,1.01]);return np.clip(o,0,1)
def salva(n,o,al,w):
  h=round(o.shape[0]*w/o.shape[1]);o=cv2.resize(o.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA);al=cv2.resize(al.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)
  o=np.clip(o+cv2.GaussianBlur(rng.normal(0,1,(h,w,1)).astype(np.float32),(0,0),.7)[...,None]*.014,0,1)
  cv2.imwrite(f'capa-{n}.png',(o*255).astype(np.uint8));cv2.imwrite(f'capa-{n}-frente.png',(np.dstack([o,al])*255).astype(np.uint8));print(n,w,h)
# computador 16:9
o,al,_=tela(430,190,58,592);h,w=al.shape;x,y=np.linspace(0,1,w),np.linspace(0,1,h)[:,None]
ss=lambda v,a,b:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
s=(.46+.54*ss(x,0,.5))*(1-.16*ss(y,.5,1))*(1-.16*ss(x,.5,1)*(1-ss(y,.35,.6)))*np.ones((h,w));salva('d',grau(o,s),al,2400)
# celular 9:19.5
o,al,_=tela(0,0,150,800);o=o[:,int(30*k):int(468*k)];al=al[:,int(30*k):int(468*k)];h,w=al.shape;y=np.linspace(0,1,h)[:,None]
s=(1-.10*ss(y,0,.4)-.0*y)*np.ones((h,w));salva('m',grau(o,s),al,1080)
