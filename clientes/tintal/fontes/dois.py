from casa import *
W,H=2400,1350;cor='#1a3bd0';c=hexc(cor);lw=196
# caminho: haste do L -> pé -> curva -> volta -> desce até o rolo
P=[]
def reta(a,b):
  n=int(np.hypot(b[0]-a[0],b[1]-a[1])/2);P.extend([(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n)])
def arco(cx,cy,r,a0,a1):
  n=int(abs(a1-a0)*r/2);P.extend([(cx+r*np.cos(a0+(a1-a0)*i/n),cy+r*np.sin(a0+(a1-a0)*i/n)) for i in range(n)])
pi=np.pi;y1,y2=300,790;R=(y2-y1)/2
reta((330,y1),(2040,y1));arco(2040,y1+R,R,-pi/2,pi/2);reta((2040,y2),(560,y2));arco(560,y2+190,190,-pi/2,-pi);reta((370,y2+190),(370,1060))
P=np.array(P,np.float32);n=len(P)
im=np.full((H,W),255,np.uint8);lab=np.zeros((H,W),np.int32)
# distância e posição ao longo do traço
d2=np.full((H,W),1e9,np.float32);S=np.zeros((H,W),np.float32);side=np.zeros((H,W),np.float32);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);g=170
for i in range(0,n,2):
  x,y=P[i];a,b,e,f=max(0,int(x-g)),min(W,int(x+g)),max(0,int(y-g)),min(H,int(y+g))
  if a>=b or e>=f:continue
  Y,X=np.mgrid[e:f,a:b];dx=X-x;dy=Y-y;q=dx*dx+dy*dy;al=np.abs(dx*T[i,0]+dy*T[i,1])<3.4;m=(q<d2[e:f,a:b])&al
  d2[e:f,a:b][m]=q[m];S[e:f,a:b][m]=i*2;side[e:f,a:b][m]=(dx*-T[i,1]+dy*T[i,0])[m]
u=side/(lw/2)
fio=ruido(400,4096,9,3,5);fio2=ruido(400,4096,2.5,2,6)
def tira(tex,ex,ey):return cv2.remap(tex,((S/ex)%4000).astype(np.float32),((u*.5+.5)*380+8).astype(np.float32),cv2.INTER_LINEAR)
est=tira(fio,22,1);est2=tira(fio2,5,1);dirt=ruido(H,W,5,3,12)
borda=1+(tira(ruido(400,4096,14,3,8),3,1)-.5)*.05
ink=np.clip((borda-np.abs(u))*lw/2/1.3+.5,0,1)*(d2<1e8)
k=S/S.max();seco=np.clip((np.abs(u)-.72)/.28,0,1)*.7+.12;falha=np.clip((dirt*.55+est*.45-(.215+.17*np.clip((np.abs(u)-.80)/.2,0,1)+.10*np.clip((k-.80)/.2,0,1)))/.035,0,1);ink2=ink*np.where(k>.0,falha,1)
rel=np.exp(-((np.abs(u)-.95)/.035)**2)*np.sign(-u)
f=c*(.90+.34*(est-.5)+.16*(est2-.5))[...,None]+(.10*np.clip(rel,0,1)*1.0)[...,None]-(.10*np.clip(-rel,0,1))[...,None]
f=f+(np.exp(-((u+.35)/.5)**2)*.05)[...,None]
bg=parede_lisa(H,W)*1.012;so=sombra(ink,3,5,5,.16)[...,None];out=np.clip(bg*(1-so),0,1);out=out*(1-ink2[...,None])+np.clip(f,0,1)*ink2[...,None]
# L brilhante no começo
fpx=fonte(980);m=Image.new('L',(W,H));dr=ImageDraw.Draw(m);x0,_,_,yb=dr.textbbox((0,0),'L',font=fpx)
L=np.zeros((H,W),np.float32);L[0:y1+lw//2,120:312]=1;L[y1-lw//2:y1+lw//2,120:760]=1
pz=np.zeros((H,W),np.uint8)
for x,w,h in((160,26,250),(236,19,96),(400,22,130)):
  y=y1+lw//2-20;cv2.fillPoly(pz,[np.array([(x-w,y),(x+w,y),(x+w*.45,y+40+h*.35),(x+w*.38,y+h),(x-w*.38,y+h),(x-w*.45,y+40+h*.35)],np.int32)],255);cv2.ellipse(pz,(x,y+h),(int(w*.62),w),0,0,360,255,-1)
a=junta(np.maximum(L,pz/255.),11,.47);lx=np.pad(a,((160,0),(0,0)),mode='edge');rgb,al=tinta(lx,cor,72,1.1);rgb,al=rgb[160:],al[160:]
fx=1-np.clip((np.arange(W)-500)/230,0,1)[None,:];al=al*fx;s=(np.maximum(sombra(al,18,24,20,.26),sombra(al,5,7,6,.2))*(1-ink*.6))[...,None];out=out*(1-s);out=out*(1-al[...,None])+rgb*al[...,None]
# rolo
def rolo(out,cx,cy,L=214,D=104):
  hh,ww=D,L;Y,X=np.mgrid[0:H,0:W].astype(np.float32);v=(Y-cy)/(D/2);h=(X-cx)/(L/2);pelo=(ruido(H,W,3.2,2,31)-.5);bz=1+pelo*.10
  A=np.clip((bz-np.abs(v))*D/2/1.2,0,1)*np.clip((1+pelo*.025-np.abs(h))*L/2/1.2,0,1);nz=np.sqrt(np.clip(1-v*v,0,1));li=np.clip(-v*.62+nz*.62,0,1)
  lu=np.zeros((H,W,3),np.float32)+c*(.36+.86*li+pelo*.55)[...,None]+(np.exp(-((v+.52+pelo*.25)/.11)**2)*.34*(np.clip(pelo+.55,0,1)))[...,None]
  # ferro: sai pela direita, desce e entra no cabo no centro
  fe=np.zeros((H,W),np.uint8);xr=cx+L//2;pts=np.array([(xr-4,cy),(xr+38,cy),(xr+46,cy+8),(xr+46,cy+88),(xr+38,cy+97),(cx+10,cy+112),(cx,cy+122),(cx,cy+190)],np.int32);cv2.polylines(fe,[pts],False,255,15,cv2.LINE_AA)
  cap=np.zeros((H,W),np.uint8);cv2.rectangle(cap,(xr-3,cy-38),(xr+9,cy+38),255,-1);ca=np.zeros((H,W),np.uint8)
  cv2.fillPoly(ca,[np.array([(cx-20,cy+165),(cx+20,cy+165),(cx+27,cy+200),(cx+24,cy+300),(cx+31,cy+420),(cx+31,H+20),(cx-31,H+20),(cx-31,cy+420),(cx-24,cy+300),(cx-27,cy+200)],np.int32)],255,cv2.LINE_AA)
  fe,cap,ca=[cv2.GaussianBlur(q.astype(np.float32)/255,(0,0),.8) for q in(fe,cap,ca)];tot=np.maximum.reduce([A,fe,cap,ca]);s=np.maximum(sombra(tot,26,34,22,.30),sombra(tot,8,10,6,.25))[...,None];out=out*(1-s)
  def vol(m,r):
    d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5);x=np.clip(d/r,0,1);z=cv2.GaussianBlur(np.sqrt(np.clip(1-(1-x)**2,0,1))*r,(0,0),1.5);gx=cv2.Sobel(z,cv2.CV_32F,1,0)/8;gy=cv2.Sobel(z,cv2.CV_32F,0,1)/8;n=np.dstack([-gx,-gy,np.ones_like(gx)]);return n/np.linalg.norm(n,axis=2,keepdims=True)
  N=vol(fe,7);t=np.clip(N@np.array([-.5,-.6,.62]),0,1);met=np.array([.80,.82,.85])*(.25+.75*t)[...,None]+(t**24*.6)[...,None];out=out*(1-fe[...,None])+np.clip(met,0,1)*fe[...,None]
  N=vol(ca,29);t=np.clip(N@np.array([-.55,-.35,.76]),0,1);mad=np.array([.13,.135,.15])*(.35+1.0*t)[...,None]+(np.clip(N@np.array([-.62,-.2,.76]),0,1)**30*.34)[...,None];out=out*(1-ca[...,None])+np.clip(mad,0,1)*ca[...,None]
  out=out*(1-A[...,None])+np.clip(lu,0,1)*A[...,None];return out*(1-cap[...,None])+np.array([.86,.87,.88])*(1-.5*np.clip(v*1.3,-0.2,1))[...,None]*cap[...,None]
out=rolo(out,370,1062);salva('f2.png',out)
