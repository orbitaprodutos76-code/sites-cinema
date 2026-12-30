# rolo largo da cena 5: braço com cabo e sombra, cilindro em cada cor e a lã que gira. python3 fontes/rolo_largo.py (dentro de clientes/tintal)
import numpy as np
from PIL import Image,ImageFilter
S=2;D='abertura/leve/';R=np.random.default_rng(5)
def ruido(h,w,a,b):
    fy=np.fft.fftfreq(h)[:,None];fx=np.fft.fftfreq(w)[None];f=np.hypot(fx/a,fy/b);z=np.fft.ifft2(np.fft.fft2(R.standard_normal((h,w)))*np.exp(-f*f)).real
    return (z-z.mean())/z.std()
passo=lambda e0,e1,v:(lambda t:t*t*(3-2*t))(np.clip((v-e0)/(e1-e0),0,1))
def salva(c,a,n,q=86):Image.fromarray((np.clip(np.dstack([c,a]),0,1)*255+.5).astype('uint8'),'RGBA').save(D+n+'.webp',quality=q,alpha_quality=90,method=6)
# M = meia largura do cilindro; r0 = raio; g = escala do cabo
def gera(W,H,OX,OY,M,r0,g,dob,desce,fio,raio,h0,h1):
    y,x=np.mgrid[:H*S,:W*S]/S+.25;x=x-OX;y=y-OY
    # arame com dobras redondas
    P=np.array([(M,0),(M+dob,0),(M+dob,r0*1.6),(0,r0*1.6+desce),(0,h0+14)],float)
    for _ in range(4):
        Q=[P[0]]
        for a,b in zip(P[:-1],P[1:]):
            l=np.hypot(*(b-a));t=min(.25,raio/l) if _==0 else .25;Q+=[a+(b-a)*t,b-(b-a)*t]
        P=np.array(Q+[P[-1]])
    d=np.full(x.shape,1e9);nx=np.zeros_like(x);ny=np.zeros_like(x)
    for a,b in zip(P[:-1],P[1:]):
        v=b-a;t=np.clip(((x-a[0])*v[0]+(y-a[1])*v[1])/(v@v+1e-9),0,1);ex=x-a[0]-v[0]*t;ey=y-a[1]-v[1]*t;q=np.hypot(ex,ey);m=q<d;d=np.where(m,q,d);nx=np.where(m,ex,nx);ny=np.where(m,ey,ny)
    L=np.array([-.45,-.58,.68]);L/=np.linalg.norm(L)
    def luz(ax,ay):
        az=np.sqrt(np.clip(1-ax*ax-ay*ay,.03,1));return np.clip(ax*L[0]+ay*L[1]+az*L[2],0,1)
    rw=fio;aw=passo(.5,-.5,d-rw);q=luz(np.clip(nx/rw,-1,1),np.clip(ny/rw,-1,1))
    aco=np.array([.73,.76,.80])*(.20+.74*q[...,None])+(q**26)[...,None]*.8
    rgb=aco;al=aw
    # cabo torneado inteiro, com anel e ponta redonda
    t=(y-h0)/(h1-h0);tt=np.clip(t,0,1)
    w=(10+7.5*passo(0,.30,tt)-4.5*passo(.32,.66,tt)+5*passo(.62,.90,tt))*g;w=w*np.sqrt(np.clip(1-np.clip((tt-.93)/.07,0,1)**2,0,1))
    ac=passo(.6,-.6,np.abs(x)-w)*(t>=0)*(t<=1);u=np.clip(x/np.maximum(w,.5),-1,1);q=luz(u,np.zeros_like(u))
    veio=ruido(H*S,W*S,.10,.012)*.5+ruido(H*S,W*S,.3,.02)*.25
    mad=np.array([.70,.455,.245])*(.34+.86*q[...,None])*(1+.13*veio[...,None])+(q**40)[...,None]*.30
    an=passo(.075,.068,tt)[...,None];mad=mad*(1-an)+an*(np.array([.76,.78,.81])*(.22+.82*q[...,None])+(q**22)[...,None]*.6)
    mad*=(1-.45*np.exp(-((tt-.074)/.006)**2)-.20*np.exp(-((tt-.115)/.004)**2)-.20*np.exp(-((tt-.90)/.004)**2))[...,None]
    fu=np.hypot(x,y-(h1-20*g));mad=np.where((fu<4.6*g)[...,None],np.array([.12,.08,.05]),mad)
    rgb=rgb*(1-ac[...,None])+mad*ac[...,None];al=np.maximum(al,ac)
    # tampas claras nas pontas
    for s in(-1,1):
        c=passo(.6,-.6,np.hypot((x-s*(M-1))/(7*g),y/(r0*.75))*7*g-7*g);k=np.array([.90,.905,.91])*(.98-.32*np.clip(y/(r0*.75)*.5+.5,0,1))[...,None];rgb=rgb*(1-c[...,None])+k*c[...,None];al=np.maximum(al,c)
    # sombra na parede, com folga até a borda
    cil=(np.abs(x)<M)*(np.abs(y)<r0);f=Image.fromarray((np.maximum(np.maximum(aw,ac),cil)*255).astype('uint8'));so=np.zeros(x.shape)
    for dx,dy,r,k in((9*g,15*g,10*g,.30),(3*g,5*g,3*g,.16)):
        m=np.asarray(f.filter(ImageFilter.GaussianBlur(r*S)),float)/255;so=np.maximum(so,np.roll(m,(int(dy*S),int(dx*S)),(0,1))*k)
    X,Y=np.mgrid[:H*S,:W*S];b=np.minimum(np.minimum(X,H*S-1-X),np.minimum(Y,W*S-1-Y));so*=np.clip(b/24,0,1)
    A=al+so*(1-al);C=np.where(A[...,None]>0,(rgb*al[...,None]+np.array([.10,.08,.06])*(so*(1-al))[...,None])/np.maximum(A,1e-4)[...,None],0)
    braco=(C,A)
    # cilindro: silhueta felpuda, luz de cima e brilho molhado
    ch,cw=int(r0*2+18),int(M*2+10);y,x=np.mgrid[:ch*S,:cw*S]/S+.25;x-=cw/2;y-=ch/2
    fe=ruido(ch*S,cw*S,.16,.16);fi=ruido(ch*S,cw*S,.45,.45);r=r0+fe*.9+fi*.7
    dx=np.abs(x)-(M-5+fe*.4);cc=np.clip((dx+9)/9,0,1);r=r-7*(1-np.sqrt(1-cc**2*.98));a=passo(.7,-.7,np.abs(y)-r)*passo(.7,-.7,dx)
    v=np.clip(y/r0,-1,1);z=np.sqrt(np.clip(1-v*v,0,1));q=np.clip(v*-.62+z*.72,0,1);br=np.exp(-((v+.50)/.13)**2)
    las=[]
    for i,hx in enumerate(['#1a3bd0','#1c5a47','#b9563a','#dfa32a']):
        c=np.array([int(hx[k:k+2],16) for k in(1,3,5)])/255
        k=c*(.30+.86*q+.07*fe*z+.05*fi)[...,None]+(br*(.20+.07*fe+.05*fi))[...,None]*(.6+.4*c)+c*(.16*passo(.6,1,v))[...,None]
        k*=(1-.28*passo(M-18*g,M-4,np.abs(x)))[...,None];las.append((k,a))
    return braco,las,cw,ch

b,las,cw,ch=gera(470,420,225,60,176,36,1,27,46,4.6,16,146,345);salva(*b,'rolo-braco')
for i,l in enumerate(las):salva(*l,f'rolo-la{i}')
n=ruido(240,700,.13,.13)*.62+ruido(240,700,.34,.34)*.55;aa=np.round(np.clip(np.abs(n)-.45,0,1.6)*.17*24)/24
salva(np.where(n[...,None]>0,1.,0.)*np.ones(3),aa,'rolo-fio',50)
# estreito, da faixa da cena 2: tudo numa imagem só, centro do cilindro em 80,40
b,las,cw,ch=gera(180,290,80,40,49,20,.8,18,30,3.6,9,86,238)
for i,(k,a) in enumerate(las):
    f=lambda c,a:Image.fromarray((np.clip(np.dstack([c,a]),0,1)*255+.5).astype('uint8'),'RGBA')
    v=f(*b);v.alpha_composite(f(k,a),(80*S-cw*S//2,40*S-ch*S//2));v.save(D+f'rolo-p{i}.webp',quality=86,alpha_quality=90,method=6)
import os;print({f:os.path.getsize(D+f) for f in sorted(os.listdir(D)) if f.startswith('rolo-')})
