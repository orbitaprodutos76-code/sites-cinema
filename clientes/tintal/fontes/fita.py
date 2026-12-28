from casa import *
from dois_rolo import rolo
import sys
W,H=2400,1350;AZ='#1a3bd0';w0=86;y0,y1=190,560;hh=w0/2
X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
# tiras: (letra, x1,y1,x2,y2) pelo eixo
def nome():
  L=[];x=150;g=96
  def T(x,k):return[(k,x,y0+hh,x+330,y0+hh),(k,x+165,y0+w0-6,x+165,y1)],330
  def I(x,k):return[(k,x+hh,y0,x+hh,y1)],w0
  def N(x,k):return[(k,x+hh,y0,x+hh,y1),(k,x+330-hh,y0,x+330-hh,y1),(k,x+hh+4,y0+30,x+330-hh-4,y1-30)],330
  def A(x,k):return[(k,x+196,y0+4,x+hh,y1),(k,x+214,y0+4,x+410-hh,y1),(k,x+110,y1-104,x+300,y1-104)],410
  def Lh(x,k):return[(k,x+hh,y1-w0,x+hh,y0),(k,x,y1-hh,x+290,y1-hh)],290
  for k,f in enumerate((T,I,N,T,A,Lh)):
    s,l=f(x,k);L+=s;x+=l+[84,88,84,34,62,0][k]
  return L,x
S,fim=nome();dx=(W-fim-150)/2;S=[(k,a+dx,b,c+dx,d) for k,a,b,c,d in S]
def tira(k,a,b,c,d,seed):
  """máscara com cantos quase retos, corte levemente rasgado nas pontas; devolve máscara, comprimento e largura locais"""
  L=np.hypot(c-a,d-b);tx,ty=(c-a)/L,(d-b)/L;s=(X-a)*tx+(Y-b)*ty;u=-(X-a)*ty+(Y-b)*tx
  r=np.random.default_rng(seed);n=(np.interp(u[...],np.linspace(-hh,hh,40),r.uniform(-1.5,1.5,40))).astype(np.float32)
  m=np.clip(np.minimum(hh-np.abs(u),np.minimum(s+n,L-s+n))+.5,0,1);return m,s,u,L
crepe=lambda s,u,seed:cv2.remap(ruido(1200,1200,2.0,2,seed),((s*1.15+600)%1190).astype(np.float32),((u*.07+300+ruido(H,W,30,2,seed)*9)).astype(np.float32),cv2.INTER_LINEAR)
TAN=np.array([.905,.815,.60])
def cola(out,lista,pintada=False):
  for i,t in enumerate(lista):
    m,s,u,L=tira(*t,60+i);g=crepe(s,u,20+i)-.5;so=sombra(m,3,4,3,.34)[...,None]*(1-m[...,None]);out=out*(1-so)
    gx=np.gradient(cv2.GaussianBlur(g,(0,0),.8),axis=1)+np.gradient(cv2.GaussianBlur(g,(0,0),.8),axis=0)
    borda=np.exp(-((hh-np.abs(u))/2.2)**2)*np.where((u*(t[3]-t[1])/L*0+ -u)>0,1,-1)
    if pintada:c=out*(1.03+.07*g[...,None]-.28*gx[...,None])+(.09*np.clip(borda,0,1)-.10*np.clip(-borda,0,1))[...,None]
    else:c=TAN*(1+.08*g[...,None]-.42*gx[...,None])*(1-.05*np.clip(-borda,0,1))[...,None]+(.05*np.clip(borda,0,1))[...,None];c=c*.93+out*.07
    out=out*(1-m[...,None])+np.clip(c,0,1)*m[...,None]
  return out
def pintura(cor,ate=99,top=112,seed=5,fins=None):
  """demãos verticais de rolo"""
  c=hexc(cor);fx=ruido(400,3000,9,3,seed);k=np.zeros((H,W),np.float32);tex=np.full((H,W),.5,np.float32);r=np.random.default_rng(seed);lar=100;n=13
  for i in range(n):
    if i>ate:break
    xa=150+i*175;tp=top+r.uniform(-15,16);fm=(fins or {}).get(i,r.uniform(730,800) if i<4 else r.uniform(860,960))
    u=(X-xa)/lar;ed=np.clip((1+.05*(ruido(H,W,14,2,50+i)-.5)-np.abs(u))*lar/1.5,0,1)*np.clip((Y-tp+10*(ruido(H,W,8,2,60+i)-.5))/2,0,1)*np.clip((fm-Y)/2,0,1)
    tt=cv2.remap(fx,(Y/22+40*i).astype(np.float32),(np.clip(u*.5+.5,0,1)*380).astype(np.float32),cv2.INTER_LINEAR);fal=np.clip((ruido(H,W,5,3,70+i)*.55+tt*.45-(.165+.20*np.clip((Y-fm+190)/190,0,1)**1.5))/.035,0,1)
    k=np.maximum(k,ed*fal);tex=np.where(ed>.5,tt,tex)
  return k,np.clip(c*(.95+.15*(tex-.5)+.05*(ruido(H,W,3,2,99)-.5))[...,None],0,1)
def descola(out,t,s0,seed=3):
  """tira descolando: gruda até s0, depois enrola para fora da parede"""
  k,a,b,c,d=t;L=np.hypot(c-a,d-b);tx,ty=(c-a)/L,(d-b)/L;nx,ny=-ty,tx;Q=2
  s=np.arange(s0,L,.28,dtype=np.float32);u=np.arange(-hh,hh,.28,dtype=np.float32);L=L+150;s=np.arange(s0,L,.28,dtype=np.float32);R=50;q=s-s0;T1=np.radians(163)
  th=np.minimum(q/R,T1);ex=np.clip(q-R*T1,0,None);ondu=np.radians(30)*np.sin(ex/88)
  # integra a curva
  ang=th-ondu*(ex>0);ds=.28;al=np.cumsum(np.cos(ang))*ds;z=np.cumsum(np.sin(ang))*ds;des=np.where(q<R*T1,.30*q*q/(R*T1),.30*R*T1+.62*ex)
  AL,UU=np.meshgrid(al,u,indexing='ij');Z=np.repeat(z[:,None],len(u),1);D=np.repeat(des[:,None],len(u),1);SS=np.repeat(s[:,None],len(u),1)
  per=1+Z/2600;px=a+tx*(s0+AL)+nx*(-UU)+D*1.0;py=b+ty*(s0+AL)+ny*(-UU)+D*.10;px=(px-W/2)*per+W/2;py=(py-H/2)*per+H/2
  Zs=(Z+UU*.02).ravel();ordm=np.argsort(Zs,kind='stable');ix=(px*Q).ravel()[ordm].astype(np.int32);iy=(py*Q).ravel()[ordm].astype(np.int32);ok=(ix>=0)&(iy>=0)&(ix<W*Q)&(iy<H*Q);ix,iy,oo=ix[ok],iy[ok],ordm[ok]
  A=np.repeat(ang[:,None],len(u),1).ravel();cr=.45*cv2.remap(ruido(1200,1200,2.0,2,seed),((SS*1.15)%1190).astype(np.float32),(UU*.07+300).astype(np.float32),cv2.INTER_LINEAR).ravel()-.5
  frente=np.cos(A)>0;luz=np.clip(np.cos(A-np.radians(34)),-1,1);li=np.where(frente,.62+.46*np.clip(luz,0,1),.60+.46*np.clip(-np.cos(A+np.radians(8)),0,1)**.8)
  bz=np.clip((hh-np.abs(UU.ravel()))/2.5,0,1);cz=hexc(AZ)
  cf=cz*(li*(1+.22*cr))[:,None]+(np.exp(-((A-np.radians(42))/.16)**2)*.22*(1+cr))[:,None]
  mancha=np.clip((ruido(len(s)//8+2,len(u)//8+2,5,3,9)-.60)*14,0,1);mancha=cv2.resize(mancha,(len(u),len(s))).ravel()*np.clip((np.abs(UU.ravel())-hh*.62)/(hh*.3),0,1)
  cv=(TAN*1.03)*(li*(1+.13*cr))[:,None];cv=cv*(1-.75*mancha[:,None])+cz*.9*mancha[:,None]
  col=np.where(frente[:,None],cf,cv)*(.90+.10*bz)[:,None]
  bufc=np.zeros((H*Q,W*Q,3),np.float32);bufa=np.zeros((H*Q,W*Q),np.float32);bufc[iy,ix]=col[oo];bufa[iy,ix]=1
  a1=cv2.morphologyEx(bufa,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8));f=bufa>0;bl=cv2.blur(bufc,(3,3))/np.maximum(cv2.blur(bufa,(3,3)),1e-3)[...,None];bufc=np.where(f[...,None],bufc,bl)*a1[...,None]
  C=cv2.resize(bufc,(W,H),interpolation=cv2.INTER_AREA);AA=cv2.resize(a1,(W,H),interpolation=cv2.INTER_AREA)
  # sombra projetada, mais longe e mais solta conforme sai da parede
  sh=np.zeros((H,W),np.float32)
  for za,zb in((0,40),(40,90),(90,150),(150,400)):
    g=((Z>=za)&(Z<zb)).ravel();b_=np.zeros((H,W),np.float32);x=(px+Z*.42+3).ravel()[g].astype(int);y=(py+Z*.55+4).ravel()[g].astype(int);o=(x>=0)&(y>=0)&(x<W)&(y<H);b_[y[o],x[o]]=1;b_=cv2.morphologyEx(b_,cv2.MORPH_CLOSE,np.ones((3,3)));sh=np.maximum(sh,cv2.GaussianBlur(b_,(0,0),3+zb*.10)*(.42-.0009*za))
  out=out*(1-sh[...,None]*np.array([.9,.92,1.]));return out*(1-AA[...,None])+C
folha=cv2.resize(np.array(Image.open('abre/folhas.webp').convert('L')).astype(np.float32)/255,(1500,1500))
def sol(o,f=.10):
  l=np.zeros((H,W),np.float32);l[:,W-1500:]=folha[:H];return o*(1-l[...,None]*np.array([f,f*.93,f*.75]))
def cena(o,pin=None,n='x',sc=.60):
  o=poe(o,casa if pin is None else pin,sc,W/2+300,H-70,W,H);salva(n,np.clip(o,0,1))
c=sys.argv[1]
if c=='1':cena(sol(cola(parede_lisa(H,W),S)),None,'t1.png')
if c=='2':
  o=cola(parede_lisa(H,W),S);k,p=pintura(AZ,7,fins={7:470});base=o;o=o*(1-k[...,None])+p*k[...,None]
  # fita pintada por baixo da tinta continua em relevo
  rel=cola(o.copy(),S,True);o=o*(1-k[...,None])+rel*k[...,None];o=sol(o);o=poe(o,casa,.60,W/2+300,H-70,W,H);o=rolo(np.clip(o,0,1),150+7*175,480,214,104,AZ);salva('t2.png',np.clip(o,0,1))
if c=='3':
  par=parede_lisa(H,W);k,p=pintura(AZ);o=par*(1-k[...,None])+p*k[...,None];M=np.zeros((H,W),np.float32)
  ult=[i for i,t in enumerate(S) if t[0]==5];v,pe=S[ult[0]],S[ult[1]]
  for i,t in enumerate(S):
    if t[0]<5:M=np.maximum(M,tira(*t,60+i)[0])
  M=np.maximum(M,tira(*pe,60+ult[1])[0])
  mv,s,u,L=tira(*v,60+ult[0]);M=np.maximum(M,mv*np.clip(s-64,0,1))
  br=par*1.02;o=o*(1-M[...,None])+br*M[...,None]
  # degrau fininho da tinta na borda do branco
  e=cv2.GaussianBlur(M,(0,0),1.6);gy=np.gradient(e,axis=0)+np.gradient(e,axis=1);o=o*(1-.35*np.clip(gy,0,1)[...,None]*M[...,None])+.10*np.clip(-gy,0,1)[...,None]
  rel=cola(o.copy(),[v],True);mk=(mv*np.clip(66-s,0,1))[...,None];o=o*(1-mk)+rel*mk
  o=sol(np.clip(o,0,1));o=descola(o,v,64);cena(o,None,'t3.png')
