from lib import *
def rolo(out,cx,cy,L,D,cor):
  H,W=out.shape[:2];c=hexc(cor)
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
