from lib import *
CH,CW=casa.shape[:2]
def frente(y0,amp,comp,seed,n=34,xs=(620,2100)):
  """altura da tinta em cada coluna, com gotas arredondadas"""
  x=np.arange(CW,dtype=np.float32);fr=y0+(ruido(1,CW,330,2,seed)[0]-.5)*amp*2;r=np.random.default_rng(seed);add=np.zeros(CW,np.float32);c=[]
  for _ in range(800):
    u=r.uniform(*xs);w=r.uniform(9,21)
    if any(abs(u-a)<w+b+7 for a,b in c):continue
    c.append((u,w));L=(r.random()**1.5)*comp+w;t=np.abs(x-u)/w
    d=np.where(t<1,L-w+w*np.sqrt(np.clip(1-t**2,0,1)),0);q=np.clip((t-1)/1.5,0,1);d=np.where((t>=1)&(t<2.5),w*.9*(1-np.sqrt(np.clip(1-(1-q)**2,0,1))),d);add=np.maximum(add,d)
    if len(c)>=n:break
  return fr+add
def pintada(cor,fr=None,cor2=None):
  yy=np.arange(CH)[:,None];b=pinta(cor2) if cor2 else casa.copy()
  if fr is None:return pinta(cor)
  k=np.clip((fr[None,:]-yy)/1.6+.5,0,1).astype(np.float32);p=pinta(cor);o=b*(1-k[...,None])+p*k[...,None]
  dist=fr[None,:]-yy;gx=np.gradient(cv2.GaussianBlur(fr.astype(np.float32)[None,:],(0,0),1.5)[0])[None,:]
  e=np.exp(-((dist-8)/5.)**2)*np.clip(.6-.25*gx,0,1.2)*par;so=np.exp(-np.clip(-dist,0,99)/7.)*(dist<0)*par
  o=o*(1-.30*so[...,None]);o=o+e[...,None]*np.array([.26,.30,.36]);return np.clip(o,0,1)
_mx=casa.max(2);_mn=casa.min(2)
_sb=(((_mx-_mn)>.17)|(_mx<.55)).astype(np.uint8);_sb[:1175]=0;_sb[1400:]=0
_sb=cv2.morphologyEx(_sb,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8));_sb=cv2.morphologyEx(_sb,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
SEBE=cv2.GaussianBlur(_sb.astype(np.float32),(0,0),1.0)
_a=(mat>.5).astype(np.uint8);_a[1225:]=0;_a[1192:,:508]=0;_a[1192:,2212:]=0;_e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23));_o=cv2.morphologyEx(_a,cv2.MORPH_OPEN,_e);_n,_l,_st,_=cv2.connectedComponentsWithStats(_o);_o=(_l==1+np.argmax(_st[1:,4])).astype(np.uint8)
_esc=np.zeros_like(_o);_esc[1190:1357,1104:1611]=1;_o=np.maximum(_o,_esc)
MATE=np.clip(cv2.GaussianBlur(cv2.erode(_o,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.3),0,1)
FUNDO=np.median(casa[60:200,60:400].reshape(-1,3),0)
def poe(out,pin,s,cx,yb,W,H,chao=True):
  M=np.float32([[s,0,cx-1358*s],[0,s,yb-1300*s]]);w=lambda q,b=cv2.BORDER_CONSTANT:cv2.warpAffine(q.astype(np.float32),M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=b)
  A=np.clip(w(np.maximum(MATE,SEBE)),0,1);C=np.clip(w(pin,cv2.BORDER_REPLICATE),0,1);Y=np.arange(H)[:,None];X=np.arange(W)[None,:]
  yg=1235*s+M[1,2];k=np.clip((Y-yg-4*s)/(70*s),0,1);k=k*k*(3-2*k);xl=M[0,2]+330*s;xr=M[0,2]+2390*s;lat=np.clip(np.maximum(xl-X,X-xr)/(330*s),0,1);lat=lat*lat*(3-2*lat)
  hs=np.clip(w(casa,cv2.BORDER_REPLICATE)/FUNDO,0,1.0);hs=cv2.GaussianBlur(hs,(0,0),1.2);fb=np.clip((CH*s+M[1,2]-6-Y)/(170*s),0,1);R=1+(hs-1)*(k*(1-lat)*fb)[...,None]
  ss=sombra(A*(Y<yg),30,16,30,.20)*(1-k);piso=1-.045*np.clip((Y-yg)/(H-yg+1),0,1)-.05*np.exp(-np.clip(Y-yg,0,None)/40.)*(Y>yg)*np.clip(1-np.abs(X-cx)/(1500*s),0,1)
  out=out*(1-ss[...,None])*R*piso[...,None];return out*(1-A[...,None])+C*A[...,None]
