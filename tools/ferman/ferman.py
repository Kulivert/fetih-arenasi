# Tahmin sonucu ferman görseli (sade.webp). Çalıştırma: python3 -I ferman.py (numpy, scipy, Pillow gerekir, çalışılan klasöre yazar)
# Çıktı data/ferman.js içindeki "bg" alanına base64 olarak konur.
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, zoom, distance_transform_edt as EDT
S=2;W,H=760*S,416*S;R=np.random.default_rng(1453)
def nz(h,w,sy,sx):
    a=R.random((max(2,int(h/sy)+3),max(2,int(w/sx)+3)));z=zoom(a,(sy,sx),order=3)[:h,:w];return (z-z.min())/(z.max()-z.min())
def fbm(h,w,s,o=5,ax=1):
    t=np.zeros((h,w));k=1;n=0
    for _ in range(o):
        t+=k*nz(h,w,max(1.5,s),max(1.5,s*ax));n+=k;k*=.55;s/=2
    return t/n
yy,xx=np.mgrid[0:H,0:W].astype(float)
Lx,Ly,Lz=np.array([-.42,-.62,.66])/np.linalg.norm([-.42,-.62,.66])
def norm(h,k):
    gy,gx=np.gradient(h*k);n=np.sqrt(gx*gx+gy*gy+1);return -gx/n,-gy/n,1/n
def isik(h,k):
    a,b,c=norm(h,k);d=a*Lx+b*Ly+c*Lz;hz=(Lz+1);hl=np.sqrt(Lx*Lx+Ly*Ly+hz*hz);s=(a*Lx+b*Ly+c*hz)/hl;return d/Lz,np.clip(s,0,1)
def mix(a,b,t):return a*(1-t[...,None])+b*t[...,None]
def col(*c):return np.array(c,float)
sm=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
# --- parşömen dokusu
leke=fbm(H,W,190,6);ince=fbm(H,W,26,4);lif=.5*nz(H,W,2,34)+.5*nz(H,W,30,2);tane=R.random((H,W))
doku=mix(np.broadcast_to(col(241,221,176),(H,W,3)).copy(),col(211,170,108),sm(.44,.8,leke)*.62)
doku=mix(doku,col(184,134,74),sm(.62,.9,ince)*.34);doku*=(1+(lif-.5)*.075+(G(tane,.7)-.5)*.16)[...,None]
for _ in range(16):
    cx,cy,r=R.uniform(120,W-120),R.uniform(80,H-80),R.uniform(1.2,3.8);d=np.hypot(xx-cx,yy-cy);doku=mix(doku,col(150,98,46),np.clip(1-d/r,0,1)*R.uniform(.12,.4))
kab=G(R.random((H,W)),1.3)*5+ince*9+leke*46
kv=np.zeros((H,W))
for y,a in((262,.5),):kv+=a*np.exp(-((yy/S-y+3*np.sin(xx/S/90+y))/2.200)**2)
kab-=G(kv,2.2)*13
dif,_=isik(kab,.17);doku*=np.clip(.35+.65*dif,.6,1.22)[...,None]
# --- yaprağın kenarı
kx=lambda t:(nz(H,1,22,1)[:,0]*3+nz(H,1,7,1)[:,0]*1.5+nz(H,1,3,1)[:,0]*.8)*S
sol=(57*S+kx(0));sag=(703*S-kx(1))
for y,g,d,sd in((287,5,7,0),(150,4,6,1)):
    e=np.clip(1-np.abs(np.arange(H)/S-y)/g,0,1)*d*S
    if sd:sag-=e
    else:sol+=e
A=np.clip(xx-sol[:,None],0,1)*np.clip(sag[:,None]-xx,0,1)*((yy>24*S)&(yy<392*S))
kd=EDT(A>.5)/S
yan=np.clip(1-kd/(9+9*leke),0,1)**1.5;kag=mix(doku,col(112,62,22),yan*.78);kag=mix(kag,col(255,240,205),np.clip(1-np.abs(kd-1.100)/1.100,0,1)*.32)
kag*=(1-.2*np.exp(-kd/30))[...,None]
# --- tezhip
def lay(n):return np.asarray(Image.open(n+'.png').convert('RGBA')).astype(float)/255
def altin(m,yk=1.):
    h=G(m,1.0)*3.2*yk+G(m,2.2)*2;d,s=isik(h+G(R.random((H,W)),1.2)*.55,1.)
    t=np.clip(.52+.62*(d-1)+.18*(leke-.5)+.10*(ince-.5),0,1);ramp=np.array([[74,44,8],[138,92,28],[196,146,58],[236,199,112],[255,243,200]],float);i=t*4;a=np.floor(i).astype(int).clip(0,3);f=(i-a)[...,None]
    return np.clip(ramp[a]*(1-f)+ramp[a+1]*f+(s**46)[...,None]*110,0,255)
def cer(k,w):  # köşeleri içe kıvrık ince çerçeve
    x,y=np.abs(xx/S-380),np.abs(yy/S-208);hx,hy,rr=297-k,151-k,11
    kut=np.maximum(x-hx,y-hy);ko=rr-np.hypot(x-hx,y-hy);d=np.maximum(kut,ko);return np.clip((w/2-np.abs(d))*S+.5,0,1)
g=cer(0,1.5);kag=mix(kag,col(122,72,24),g*.82);kag=mix(kag,col(122,72,24),cer(4.5,.8)*.55)
# --- rulo gölgeleri
Y=yy/S
for y,s in((39,1),(377,-1)):
    d=(Y-y)*s;kag*=(1-.62*np.exp(-np.clip(d,0,None)/9)*(d>-2)-.16*np.exp(-np.clip(d,0,None)/34)*(d>-2))[...,None]
out=np.zeros((H,W,4));out[...,:3]=kag;out[...,3]=A
def ust(c,a):
    global out
    a=np.clip(a,0,1);o=out[...,3];n=a+o*(1-a);out[...,:3]=(c*a[...,None]+out[...,:3]*(o*(1-a))[...,None])/np.maximum(n,1e-6)[...,None];out[...,3]=n
# --- tornalı çubuk + topuz (gerçek dönel yüzey)
def prof(x):  # merkezden uzaklık -> (yarıçap, malzeme)
    P=[(0,7,0),(326,7,0),(326.01,9.5,1),(329,10.5,1),(332,9.5,1),(332.01,7.5,0),(336,8.5,0),(341,11.5,0),(346,12.5,0),(351,11.5,0),(355,8,0),(358,3,0),(359,.3,0)]
    X=[p[0] for p in P];return np.interp(x,X,[p[1] for p in P]),np.array([p[2] for p in P])[np.searchsorted(X,x,side='right').clip(1,len(P))-1]
def cubuk(yc):
    x=np.abs(xx[0]/S-380);r,m=prof(x);r=G(r,.8);dr=np.gradient(r)*S;v=(Y-yc)/np.maximum(r,.2)[None,:];ic=np.abs(v)<1;ny=np.clip(v,-1,1);nz_=np.sqrt(1-ny*ny);nx=-np.broadcast_to(dr[None,:],ny.shape);l=np.sqrt(nx*nx+1);nx,ny,nz2=nx/l,ny/l,nz_/l
    d=np.clip(nx*Lx+ny*Ly+nz2*Lz,0,1);hz=Lz+1;hl=np.sqrt(Lx**2+Ly**2+hz**2);s=np.clip((nx*Lx+ny*Ly+nz2*hz)/hl,0,1)
    dam=G(nz(H,W,9,60),3);ahs=mix(np.broadcast_to(col(92,48,20),(H,W,3)).copy(),col(48,22,8),sm(.3,.8,dam)*.6);ahs=ahs*(.28+1.25*d)[...,None]+(s**26)[...,None]*120
    t=np.clip(.10+.92*d+.35*(s**9)-.25*(ny>.55)*(ny-.55)*2,0,1);ramp=np.array([[52,28,4],[122,78,20],[190,138,50],[240,204,118],[255,247,214]],float);i=t*4;a=np.floor(i).astype(int).clip(0,3);f=(i-a)[...,None];al=ramp[a]*(1-f)+ramp[a+1]*f+(s**60)[...,None]*120
    yk=np.broadcast_to(col(150,20,32),(H,W,3))*(.2+1.15*d)[...,None]+(s**70)[...,None]*235+(np.clip(-nz2+.62,0,1)*np.clip(ny,0,1))[...,None]*col(150,60,50)
    # yakut topuzun altın dilimleri
    ang=np.arcsin(np.clip(v,-1,1));dil=np.clip(1-np.abs((ang/np.pi*7)%1-.5)*9,0,1)*(m[None,:]==2);yk=mix(yk,al,dil*.95)
    M=np.broadcast_to(m[None,:],(H,W));c=np.where((M==0)[...,None],ahs,np.where((M==1)[...,None],al,yk));a=np.clip((1-np.abs(v))*np.maximum(r,.2)[None,:]*S,0,1)*(r[None,:]>.4)
    ust(np.clip(c,0,255),a)
# --- kâğıt rulo (silindir)
def rulo(yc,r):
    sl=50*S+nz(H,1,9,1)[:,0]*3*S;sr=710*S-nz(H,1,9,1)[:,0]*3*S;v=(Y-yc)/r;ny=np.clip(v,-1,1);n=np.sqrt(1-ny*ny);d=np.clip(ny*Ly+n*Lz,0,1);s=np.clip((ny*Ly+n*(Lz+1))/np.sqrt(Ly**2+(Lz+1)**2),0,1)
    D=np.roll(doku,137,0);ex=np.minimum(xx-sl[:,None],sr[:,None]-xx)/S;c=mix(D,col(120,70,28),np.clip(1-ex/11,0,1)**1.500*.72)
    kat=np.exp(-((v-.34-.03*np.sin(xx/S/60))/.035)**2);c=c*(.20+.86*d-.34*kat+.15*np.exp(-((v-.41)/.04)**2))[...,None]+(s**20)[...,None]*16
    ust(np.clip(c,0,255),np.clip((1-np.abs(v))*r*S,0,1)*np.clip(ex*S,0,1))
cubuk(26);cubuk(390);rulo(26,14);rulo(390,14)
# --- mum mühür
def muhur(cx,cy,r,ren):
    dx,dy=xx/S-cx,yy/S-cy;d=np.hypot(dx,dy);th=np.arctan2(dy,dx);rb=r*(1+.05*np.sin(3*th+.6)+.035*np.sin(5*th+2)+.022*np.sin(9*th+1));q=rb-d
    m=np.zeros((H,W));e=Image.open('mhr.png').getchannel('A').resize((int(r*1.34*S),)*2,Image.LANCZOS);e=np.asarray(e)/255.;y0,x0=int(cy*S-e.shape[0]/2),int(cx*S-e.shape[1]/2);yb,xb=min(H,y0+e.shape[0]),min(W,x0+e.shape[1]);m[y0:yb,x0:xb]=e[:yb-y0,:xb-x0]
    h=np.sqrt(np.clip(q/7,0,1)*(2-np.clip(q/7,0,1)))*9;ic=sm(r*.76,r*.70,d);h-=ic*4.2;h+=G(m,.9)*2.6+G(R.random((H,W)),3)*3
    di,s=isik(G(h,.8),1.05);c=np.broadcast_to(ren,(H,W,3))*np.clip(.18+.86*di,.12,1.7)[...,None]+(s**34)[...,None]*120+(np.clip(di-1.12,0,1)*60)[...,None]
    g=np.clip(1-(np.hypot(dx-1.500,dy-3.500)-rb)/7,0,1)*(np.hypot(dx,dy)>0);ust(np.zeros((H,W,3))+col(30,12,4),g**2*.55);ust(np.clip(c,0,255),np.clip(q*S,0,1))
import sys
def kurdele(x0,x1,y0,y1,eg,ters):
    t=np.clip((Y-y0)/(y1-y0),0,1);cx=x0+(x1-x0)*t+eg*np.sin(t*3.1);w=8.5;u=(xx/S-cx)/w;uc=np.where(np.abs(u)<1,y1-6*(1-np.abs(u)),0);ic=(Y>y0)&(Y<uc);d=.62+.30*np.cos(u*2.2+ters*.9+t*2.6)+.12*np.sin(t*9+ters);tel=1+(nz(H,W,2,14)-.5)*.10;c=np.broadcast_to(col(168,26,38),(H,W,3))*(d*tel)[...,None];c=mix(c,col(226,182,92)*1.0,np.clip(1-np.abs(np.abs(u)-.8)/.07,0,1)*.9);ust(np.clip(c,0,255),np.clip((1-np.abs(u))*w*S,0,1)*ic)
if '--muhur' in sys.argv:
    muhur(380,390,24,col(170,22,34))
# --- alt gölge
a=out[...,3];g=G(np.roll(a,10*S//2,0),9*S//2)*.62;n=a+g*(1-a);rgb=out[...,:3]*(a/np.maximum(n,1e-6))[...,None]
im=np.dstack([np.clip(rgb,0,255),n*255]).astype(np.uint8);I=Image.fromarray(im,'RGBA');I.save('sade.png');I.save('sade.webp',quality=82,method=6,alpha_quality=85)
import os;print(os.path.getsize('sade.webp')//1024,'KB',I.size)

