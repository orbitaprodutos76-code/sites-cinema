import cv2,numpy as np,os
D='/home/user/medspa-wt/clientes/medspa/abertura/fotos';os.makedirs(D,exist_ok=True)
def quente(im,piso=9.,k=5.,a0=.8):
  """curva contínua: nada fica mais frio que o bege"""
  L=cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2Lab);b=L[...,2];a=L[...,1]
  l=L[...,0];p=piso*np.clip(l/60,0.25,1.15);L[...,2]=(p+k*np.logaddexp(0,(b-p)/k))*.9;L[...,1]=4*np.logaddexp(0,a/4)*a0+1.2*np.clip(l/60,0,1)
  return np.clip(cv2.cvtColor(L,cv2.COLOR_Lab2BGR),0,1)
def casa(im):g=im.astype(np.float32)/255*np.array([.97,.985,1.01]);return np.clip(g,0,1)
def corta(g,x,y,w,ar):
  H,W=g.shape[:2];w=int(w*W);h=int(w/ar);x=int(x*W);y=min(int(y*H),H-h);assert h<=H and x+w<=W,(h,H,x+w,W);return g[y:y+h,x:x+w]
def sai(g,n,w,q=80):
  g=cv2.resize(g.astype(np.float32),(w,round(g.shape[0]*w/g.shape[1])),interpolation=cv2.INTER_AREA);cv2.imwrite(f'{D}/{n}.webp',(np.clip(g,0,1)*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,q]);print(n,g.shape[1],g.shape[0],os.path.getsize(f'{D}/{n}.webp')//1024,'KB')
r=lambda i:cv2.imread(f'g/{i}.jpg')
ar=4/5
sai(corta(casa(r(6663374)),.30,0,.533,ar),'facials',1000)
sai(corta(quente(r(5069609))*.96,.0,.12,1,ar),'laser',1000)
sai(corta(quente(r(7581577))*.93,.13,0,.53,ar),'injectables',1000)
sai(corta(casa(r(6663360)),.12,.19,.86,ar),'body',1000)
sai(corta(casa(r(6663568)),0,.05,1,ar),'outro',1000)
sai(corta(casa(r(6663592)),0,.1,1,ar),'pedras',1000)
sai(corta(casa(r(6663567)),0,0,1,1.5),'hora-d',2000,78)
sai(corta(casa(r(6663578)),.30,0,.69,.462),'hora-m',1000,76)
sai(corta(casa(r(6663596)),0,.12,1,ar),'espera',1000)
for n,w in(('d',2200),('m',1000)):
  a=cv2.imread(f'capa-{n}.png');sai(a/255.,f'capa-{n}',w,90)
  b=cv2.imread(f'capa-{n}-frente.png',-1);b=cv2.resize(b,(w,round(b.shape[0]*w/b.shape[1])),interpolation=cv2.INTER_AREA);h=int(b.shape[0]*(.62 if n=='d' else .56));b[...,3]=b[...,3]*np.clip((h-np.arange(b.shape[0]))/60,0,1)[:,None];b[h:]=0;cv2.imwrite(f'{D}/capa-{n}-frente.webp',b,[cv2.IMWRITE_WEBP_QUALITY,90]);print(os.path.getsize(f'{D}/capa-{n}-frente.webp')//1024)
