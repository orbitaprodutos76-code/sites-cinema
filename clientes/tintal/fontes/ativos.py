from casa import *
# casa em 1600 px, máscara: R parede, G recorte, B vidro
S=(1600,904)
def g(n,a,q=None):Image.fromarray(np.clip(a*255,0,255).astype(np.uint8)).resize(S,Image.LANCZOS).save(n,quality=q or 90,method=6,**({'lossless':True} if q is None else {}))
g('abre/casa.webp',casa,86)
L=casa.mean(2);az=casa[...,2]-casa[...,0]
v=np.zeros((CH,CW),np.float32)
# janelas em coords da foto (a partir da cena 2400: x=(X-1425)/.735+1358, y=(Y-1262)/.735+1300)
for a,b,c,d in((1015,676,1088,788),(1330,602,1510,762),(1760,676,1833,788),(997,980,1181,1140),(1670,980,1855,1140)):
  X=lambda q:int((q-1425)/.735+1358);Y=lambda q:int((q-1262)/.735+1300);v[Y(b):Y(d),X(a):X(c)]=1
v=v*np.clip((.62-L)/.12,0,1);v=cv2.GaussianBlur(v,(0,0),1.2)
A=np.maximum(MATE,SEBE);g('abre/masc.webp',np.dstack([par,A,v]))
# sombra de folhas
r=np.random.default_rng(8);T=1024;im=Image.new('L',(T,T));d=ImageDraw.Draw(im)
def folha(x,y,a,s):
  p=[]
  for t in np.linspace(0,2*np.pi,18):u,w=np.cos(t)*s,np.sin(t)*s*.40*(1-.35*np.cos(t));p.append((x+u*np.cos(a)-w*np.sin(a),y+u*np.sin(a)+w*np.cos(a)))
  d.polygon(p,fill=255)
def galho(x,y,a,c,w):
  n=int(c/17)
  for i in range(n):
    a+=r.normal(0,.07);x2,y2=x+np.cos(a)*17,y+np.sin(a)*17;d.line((x,y,x2,y2),fill=255,width=max(1,int(w*(1-i/n))));x,y=x2,y2
    if i>1:
      for sgn in(-1,1):
        if r.random()<.62:folha(x+np.cos(a+sgn)*20,y+np.sin(a+sgn)*20,a+sgn*r.uniform(.5,1.1),r.uniform(13,23))
    if w>4 and r.random()<.13:galho(x,y,a+r.choice([-1,1])*r.uniform(.5,.9),c*.5,w*.55)
for x,y,a,c in((1040,60,2.75,760),(1040,250,2.95,560),(820,-20,2.1,520),(560,-20,1.95,330),(1040,480,2.8,380)):galho(x,y,a,c,9)
m=np.array(im).astype(np.float32)/255;Image.fromarray((np.clip(cv2.GaussianBlur(m,(0,0),4),0,1)*255).astype(np.uint8)).resize((640,640)).save('abre/folhas.webp',quality=70)
