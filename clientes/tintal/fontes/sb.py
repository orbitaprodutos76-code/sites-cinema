from casa import *
import sys
AZ,AM,VE='#1a3bd0','#dfa32a','#1c5a47';W,H=2400,1350
CO,PK,TQ='#ff5a36','#f588ad','#12a5c4'
fundo=lambda c:np.ones((H,W,3),np.float32)*hexc(c)*(.97+.05*ruido(H,W,700,2,3))[...,None]
Y0,X0=np.mgrid[0:CH,0:CW].astype(np.float32)
def comp(bg,rgb,al,f=1):
  s=np.maximum(sombra(al,22*f,30*f,22*f,.30),sombra(al,6*f,8*f,6*f,.26))[...,None];o=bg*(1-s*np.array([.86,.90,1.]));return o*(1-al[...,None])+rgb*al[...,None]
def nome(W,H,linhas,px,topo,ent,gotas=24,seed=44,comp_=470,f=1.):
  m=Image.new('L',(W,H));d=ImageDraw.Draw(m);ft=fonte(px);b=0
  for i,l in enumerate(linhas):
    x0,y0,x1,y1=d.textbbox((0,0),l,font=ft);d.text(((W-(x1-x0))/2-x0,topo+i*ent-y0),l,font=ft,fill=255);b=int(topo+i*ent+y1-y0)
  t=np.array(m).astype(np.float32)/255;p=np.zeros((H,W),np.uint8);r=np.random.default_rng(seed);col=t[b-14];xs=[x for x in range(40,W-40) if min(col[x],col[max(0,x-20)],col[min(W-1,x+20)])>.5];us=[]
  for _ in range(600 if gotas else 0):
    x=int(r.choice(xs));w=int(r.integers(19,34)*f)
    if any(abs(x-u)<w+30*f for u in us):continue
    us.append(x);L=int((r.random()**1.6)*comp_+40);y=b-int(30*f);cv2.fillPoly(p,[np.array([(x-w*.95,y),(x+w*.95,y),(x+w*.45,y+30+L*.35),(x+w*.43,y+L),(x-w*.43,y+L),(x-w*.45,y+30+L*.35)],np.int32)],255);cv2.ellipse(p,(x,y+L),(int(w*.62),w),0,0,360,255,-1)
    if len(us)>gotas:break
  return t,p/255.,b
def porta(cor):
  o=casa.copy();m=np.zeros((CH,CW),np.float32);m[887:1214,1274:1446]=1;m=cv2.GaussianBlur(m,(0,0),.8);L=casa.mean(2);m=m*np.clip((L-.13)/.10,0,1);b=cv2.GaussianBlur(L,(0,0),30);q=np.clip(hexc(cor)*(.55+.62*np.clip(L/.42,0,1.3))[...,None],0,1);return o,m[...,None],q
def rolinho(out,cx,cy,cor,L,D,H_,W_):
  import dois_rolo as R;return R.rolo(out,cx,cy,L,D,cor)
cena=sys.argv[1]
if cena=='a1':
  t,_,b=nome(W,H,['TINTAL'],547,165,0,0);y=np.arange(H)[:,None];x=np.arange(W);fr=390+(ruido(1,W,240,2,5)[0]-.5)*150;r=np.random.default_rng(3);st=np.zeros((H,W),np.float32)
  for u,w in((285,30),(588,34),(795,30),(1360,34),(1052,22),(1745,30),(2046,36)):
    lar=w*(.62+.38*np.exp(-np.arange(H)/260.))+ (ruido(1,H,120,2,u)[0]-.5)*10;base=fr[u]+40;st=np.maximum(st,((np.abs(x[None,:]-u)<lar[:,None])&(y<base)));fr=np.where(np.abs(x-u)<130,fr-60*np.exp(-((x-u)/55.)**2),fr)
  a=junta(np.maximum(t*(y>fr[None,:]),st),10,.47);ap=np.pad(a,((160,0),(0,0)),mode='edge');g,al=tinta(ap,AZ,64,1.1);vazio=t*(1-a);bg=parede_lisa(H,W);bg=bg*(1-.05*vazio[...,None]);salva('a1.png',comp(bg,g[160:],al[160:]))
if cena=='a2':
  t,_,b=nome(W,H,['TINTAL'],547,165,0,0);a=junta(t,10,.47);g,al=tinta(a,AZ,64,1.1);salva('a2.png',poe(comp(parede_lisa(H,W),g,al),casa,.735,W/2+225,H+330,W,H))
if cena=='p':
  base,m,q=porta(AM);pin=pintada(AZ);pin=pin*(1-m)+q*m;salva('p.png',poe(parede_lisa(H,W),pin,1.03,W/2+470,H+10,W,H))
if cena=='i':
  # sala: parede, sol da janela, rodapé e chão
  par2=parede_lisa(H,W)*.985;x=np.arange(W,dtype=np.float32)[None,:];y=np.arange(H,dtype=np.float32)[:,None]
  fx=ruido(400,3000,9,3,5);f2=ruido(400,3000,2.5,2,6);c=hexc('#1c5a47');k=np.zeros((H,W),np.float32);tex=np.zeros((H,W),np.float32)
  for i in range(8):
    xa=1010+i*176;top=150+[0,14,-10,20,4,-14,10,0][i];fim=[1400,1400,1400,1400,1400,1120,760,0][i]
    if not fim:continue
    u=(x-xa)/98.;ed=np.clip((1+.05*(ruido(H,W,14,2,50+i)-.5)-np.abs(u))*98/1.5,0,1)*np.clip((y-top+10*(ruido(H,W,8,2,60+i)-.5))/2,0,1)*np.clip((fim-y)/2,0,1);tt=cv2.remap(fx,np.broadcast_to(y/22+40*i,(H,W)).astype(np.float32),np.broadcast_to(np.clip(u*.5+.5,0,1)*380,(H,W)).astype(np.float32),cv2.INTER_LINEAR)
    fal=np.clip((ruido(H,W,5,3,70+i)*.55+tt*.45-(.18+.18*np.clip((y-fim+330)/330,0,1)*(fim<1300)))/.035,0,1);k=np.maximum(k,ed*fal);tex=np.where(ed>.5,tt,tex)
  cor=c*(.95+.16*(tex-.5))[...,None];o=par2*(1-k[...,None])+np.clip(cor,0,1)*k[...,None]
  sol=np.zeros((H,W),np.uint8)
  for a in range(2):
    for b in range(3):
      X=1150+a*330;Yy=250+b*250;sk=.34
      cv2.fillPoly(sol,[np.array([(X+sk*(Yy-250),Yy+a*60),(X+300+sk*(Yy-250),Yy+a*60+54),(X+300+sk*(Yy-20),Yy+a*60+54+226),(X+sk*(Yy-20),Yy+a*60+226)],np.int32)],255)
  sol=cv2.GaussianBlur(sol.astype(np.float32)/255,(0,0),7);amb=.84+.05*np.clip(1-x/W,0,1);o=o*(amb+.24*sol)[...,None]*(1+np.array([.03,.0,-.05])*sol[...,None])
  yr=1130;ch=np.clip((y-yr)/1.5,0,1);rod=np.ones((H,W,3))*np.array([.955,.95,.93])*(.88+.10*np.exp(-((y-yr-14)/7)**2)-.10*np.exp(-((y-yr-2)/3)**2)-.16*np.exp(-((y-yr-38)/3)**2)-.10*np.clip((y-yr-60)/60,0,1))[...,None];o=o*(1-ch[...,None])+rod*ch[...,None]
  yp=1236;v=np.clip((y-yp)/(H-yp),0,1);z=1/(.30+v);wx=(x-1200)*z/1.5;tb=np.floor((v*0+z)*5.2);gr=ruido(H,W,60,3,90);mad=np.array([.66,.47,.30])*(.86+.16*np.sin(tb*7.3)*.5+.22*(gr-.5)+.10*(ruido(H,W,4,2,91)-.5))[...,None];jun=np.exp(-((z*5.2-tb)/.045)**2);mad=mad*(1-.4*jun[...,None])*(.72+.3*v)[...,None];ch=np.clip((y-yp)/1.5,0,1)[...,None];o=o*(1-ch)+mad*ch;o=o*(1-.35*np.exp(-np.clip(y-yp,0,None)/16)*(y>yp))[...,None]
  o=rolinho(np.clip(o,0,1),1010+6*176,770,'#1c5a47',206,100,H,W);salva('i.png',np.clip(o,0,1))
if cena=='d':
  L=casa.mean(2);g=ruido(CH,CW,60,5,21);g2=ruido(CH,CW,9,4,22);tab=ruido(CH,CW,26,3,23);g3=cv2.resize(ruido(CH,CW//5,8,4,24),(CW,CH));des=np.clip((g*.45+g3*.55-.645+.06*np.clip((Y0-300)/900,0,1))/.03,0,1)*par
  v=pinta('#c3bca6');mad=np.array([.50,.45,.39])*np.clip(L/.9,0,1.1)[...,None]*(.8+.5*(tab-.5))[...,None];v=v*(1-des[...,None]*.85)+mad*des[...,None]*.85;v=v*(1-.16*np.clip((g-.45)*3,0,1)*par)[...,None];v=v*np.array([.95,.95,.94])
  s=.90;cx=W/2+300;div=(1290-cx)/s+1358;k=np.clip((div-X0)/2+.5,0,1)[...,None];pin=v*(1-k)+pintada(AZ)*k;o=poe(parede_lisa(H,W),pin,s,cx,H-40,W,H);salva('d.png',o)
if cena=='o':
  bg=np.ones((H,W,3),np.float32)*hexc(AZ)*(.97+.05*ruido(H,W,700,2,3))[...,None]
  o=poe(bg,pintada(AM),.70,690,H-60,W,H);salva('o.png',np.clip(o,0,1))
if cena in('m1','m2','m3'):
  W,H=1170,2532
  if cena=='m1':
    t,p,b=nome(W,H,['TIN','TAL'],560,250,470,14,5,430,1.0);a=junta(np.maximum(t,p),10,.47);g,al=tinta(a,AZ,60,1.1);salva('m1.png',poe(comp(parede_lisa(H,W),g,al),pintada(AZ,frente(520,46,150,11,17)),.66,W/2,1990,W,H))
  if cena=='m3':
    r=np.random.default_rng(5);p=np.zeros((H,W),np.uint8);p[:860]=255
    for u,w,h in((70,34,150),(190,30,60),(330,40,330),(480,30,90),(700,30,60),(850,36,200),(980,30,90),(1100,40,390)):cv2.fillPoly(p,[np.array([(u-w*1.25,840),(u+w*1.25,840),(u+w*.6,880+h*.3),(u+w*.44,840+h),(u-w*.44,840+h),(u-w*.6,880+h*.3)],np.int32)],255);cv2.ellipse(p,(u,840+h),(int(w*.6),w),0,0,360,255,-1)
    a=junta(p/255.,14,.47);g,al=tinta(np.pad(a,((200,0),(200,200)),mode='edge'),AM,80,1.1,9,.07);salva('m3.png',poe(comp(parede_lisa(H,W),np.clip(g[200:,200:-200]*1.13,0,1),al[200:,200:-200]),pintada(AM,frente(560,60,190,21,16),AZ),.60,W/2,1810,W,H))
  if cena=='m2':
    o=parede_lisa(H,W)*1.01;o=np.clip(o,0,1);y=np.arange(H,dtype=np.float32)[:,None];x=np.arange(W,dtype=np.float32)[None,:];u=(x-190)/85;tt=cv2.remap(ruido(400,3000,9,3,5),np.broadcast_to(y/22,(H,W)).astype(np.float32),np.broadcast_to(np.clip(u*.5+.5,0,1)*380,(H,W)).astype(np.float32),cv2.INTER_LINEAR)
    k=np.clip((1+.05*(ruido(H,W,14,2,50)-.5)-np.abs(u))*85/1.5,0,1)*(y<1890)*np.clip((ruido(H,W,5,3,70)*.55+tt*.45-(.21+.16*np.clip((np.abs(u)-.8)/.2,0,1)+.1*np.clip((y-1400)/490,0,1)))/.035,0,1);o=o*(1-k[...,None])+np.clip(hexc(AZ)*(.92+.32*(tt-.5))[...,None],0,1)*k[...,None];salva('m2.png',rolinho(o,190,1890,AZ,184,96,H,W))
