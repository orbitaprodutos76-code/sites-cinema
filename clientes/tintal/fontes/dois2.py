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
pc=[hexc(q) for q in('#12a5c4','#ff5a36','#f7b21b')];kk=lambda a,b:np.clip((S-a)/(b-a),0,1)[...,None]
un=(ruido(H,W,40,3,33)-.5)*160
S2=S+un;ka=np.clip((S2-1890)/260,0,1)[...,None];kb=np.clip((S2-3950)/240,0,1)[...,None]
c=pc[0]*(1-ka)+pc[1]*ka;c=c*(1-kb)+pc[2]*kb
f=c*(.90+.34*(est-.5)+.16*(est2-.5))[...,None]+(.10*np.clip(rel,0,1)*1.0)[...,None]-(.10*np.clip(-rel,0,1))[...,None]
f=f+(np.exp(-((u+.35)/.5)**2)*.05)[...,None]
bg=parede_lisa(H,W)*1.012;so=sombra(ink,3,5,5,.16)[...,None];out=np.clip(bg*(1-so),0,1);out=out*(1-ink2[...,None])+np.clip(f,0,1)*ink2[...,None]
# L brilhante no começo
fpx=fonte(980);m=Image.new('L',(W,H));dr=ImageDraw.Draw(m);x0,_,_,yb=dr.textbbox((0,0),'L',font=fpx)
L=np.zeros((H,W),np.float32);L[0:y1+lw//2,120:312]=1;L[y1-lw//2:y1+lw//2,120:760]=1
pz=np.zeros((H,W),np.uint8)
for x,w,h in((160,26,250),(236,19,96),(400,22,130)):
  y=y1+lw//2-20;cv2.fillPoly(pz,[np.array([(x-w,y),(x+w,y),(x+w*.45,y+40+h*.35),(x+w*.38,y+h),(x-w*.38,y+h),(x-w*.45,y+40+h*.35)],np.int32)],255);cv2.ellipse(pz,(x,y+h),(int(w*.62),w),0,0,360,255,-1)
a=junta(np.maximum(L,pz/255.),11,.47);lx=np.pad(a,((160,0),(0,0)),mode='edge');rgb,al=tinta(lx,'#12a5c4',72,1.1);rgb,al=rgb[160:],al[160:]
fx=1-np.clip((np.arange(W)-500)/230,0,1)[None,:];al=al*fx;s=(np.maximum(sombra(al,18,24,20,.26),sombra(al,5,7,6,.2))*(1-ink*.6))[...,None];out=out*(1-s);out=out*(1-al[...,None])+rgb*al[...,None]
# rolo
from dois_rolo import rolo
out=rolo(out,370,1062,214,104,'#f7b21b');salva('f2.png',out);print(S.max())
