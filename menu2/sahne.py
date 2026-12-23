# 2. adım: üç boyutlu sahne. python3 sahne.py ÇIKTI [ölçek]
import sys,json,numpy as np,time
sys.path.insert(0,'/home/user/fetih-arenasi/tools/harita');A=sys.argv[1:];sys.argv=['x','.']
from harita import *
t0=time.time();D=np.load('dunya.npz');z,tr,rg,land,B,k=[D[a] for a in('z','tr','rg','land','B','k')];k=float(k);x0,y0=B[0],B[1];HH,WW=z.shape
OW,OH=2048,1024;ss=float(A[1]) if len(A)>1 else 1;W,Hh=int(OW*ss),int(OH*ss)
# ---- renk katmanı (dünya) ----
hz=np.maximum(z,0)*land;deniz_=1-land
d=EDT(land<.5)/k;dep=np.clip(-G(z,3*k),0,2600);t=np.clip(.5*(1-np.exp(-d/24))+.5*(dep/2200)**.7,0,1)
sea=ramp(t,[(0,'#4fc3c0'),(.08,'#2ba0b2'),(.28,'#17749b'),(.6,'#0f5080'),(1,'#0a3560')])
ds=EDT(land>.5)/k
for a,w,o in((1.6,.55,.42),(4.6,.7,.20)):sea=mix(sea,np.array([214,244,240],np.float32),np.exp(-((d-a)/w)**2)*o)
ik=iklim(z.shape,(x0,y0),k,z,deniz_)
kuru=ramp(hz,[(0,'#d3b872'),(500,'#d9ba74'),(1000,'#d2aa68'),(1600,'#bf9058'),(2300,'#9f7a57'),(2900,'#b7a594'),(3300,'#fbf8f2')])
yes=ramp(hz,[(0,'#86b552'),(500,'#6fa047'),(1100,'#548a41'),(1700,'#64864b'),(2300,'#878660'),(2800,'#b9ae99'),(3200,'#fbf8f2')])
c=mix(kuru,yes,ik);c=c+(nz(z.shape,[(1.1,.5),(3.5,.5)])*4.5)[...,None]
gl=goller(z,k,120)*land;c=golciz(c,gl,k)
# komşu ülkeler soluk ve soğuk
g=c.mean(-1,keepdims=True);nb=(c*.5+g*.5)*np.array([.56,.62,.64],np.float32)+np.array([10,18,26],np.float32);c=mix(nb,c,tr)
# ---- bölge renkleri ve sınırları (Türkiye) ----
R=json.load(open('bolge.json'));cx={}
for r in range(18):
    m=rg==r;yy,xx=np.nonzero(m[::4,::4]);cx[r]=(xx.mean()*4/k+x0,yy.mean()*4/k+y0)
RENK={'b':((22,52,120),(58,128,228),(176,214,250)),'g':((22,70,34),(92,166,74),(214,232,160)),'r':((104,26,24),(214,86,58),(250,200,150))}
sah={r:('b' if cx[r][0]<330 else 'g' if cx[r][0]<655 else 'r') for r in cx}
print({R['R'][r]['n']:(sah[r],[int(v) for v in cx[r]]) for r in cx})
rr=np.pad(rg,1,mode='edge');sin=np.zeros(rg.shape,bool);osin=np.zeros(rg.shape,bool);LUT=np.array([{'b':0,'g':1,'r':2}[sah[r]] for r in range(18)]+[-1]);ow=LUT[rg];oo=np.pad(ow,1,mode='edge')
for a,b in((0,1),(1,0),(0,-1),(-1,0)):
    q=rr[1+a:HH+1+a,1+b:WW+1+b];sin|=(q!=rg)&(q>=0)&(rg>=0);p=oo[1+a:HH+1+a,1+b:WW+1+b];osin|=(p!=ow)&(ow>=0)
e1=EDT(~sin)/k;e2=EDT(~osin)/k
tint=np.zeros(c.shape,np.float32)
lm=np.clip(c.mean(-1),0,255)
for i,n in enumerate('bgr'):
    a_,b_,c_=[np.array(v,np.float32) for v in RENK[n]];q=np.clip(lm/255,0,1)[...,None];v=np.where(q<.55,a_+(b_-a_)*(q/.55),b_+(c_-b_)*((q-.55)/.45));tint[ow==i]=v[ow==i]
ic=.60+.26*np.exp(-e2/9);lum=c.mean(-1,keepdims=True)/158
c=mix(c,tint,np.where(ow>=0,ic,0)*tr*(1-gl*.9))
# ---- ışık: sol arkadan alçak güneş, yumuşak gölge ----
AZ,ALT=np.radians(292),np.radians(24);EX=7.5;M=1658.
def nrm(q,ex):
    gy,gx=np.gradient(q*ex/(M/k));n=np.sqrt(gx*gx+gy*gy+1);return -gx/n,-gy/n,1/n
L=np.array([np.sin(AZ)*np.cos(ALT),-np.cos(AZ)*np.cos(ALT),np.sin(ALT)])
def lam(q,ex):a,b,cc=nrm(q,ex);return a*L[0]+b*L[1]+cc*L[2]
hh=np.where(gl>.5,G(hz,2),hz);s1=.5*lam(G(hh,.7),3.4)+.5*lam(G(hh,2.6),6.5);s1=s1/np.sin(ALT)
# gölge düşürme: ışığa doğru adımla
hs=G(hh,1.0)*EX/M*k;top=np.full_like(hs,-1e9);dx,dy=np.sin(AZ),-np.cos(AZ)
from scipy.ndimage import shift as SH
q=hs[::2,::2];tp=np.full_like(q,-1e9)
for i in range(1,46):
    sx,sy=int(round(dx*i)),int(round(dy*i));w=np.roll(q,(-sy,-sx),(0,1))-np.tan(ALT)*2*np.hypot(sx,sy);tp=np.maximum(tp,w)
gol=np.clip((tp-q)/2.2,0,1);gol=G(gol,.8);gol=np.asarray(Image.fromarray(gol).resize((WW,HH),Image.BILINEAR))
isik=np.clip(s1,.0,2.1)*(1-gol*.62);isik=np.where(tr>.5,isik,1+(isik-1)*.8)
gun=np.array([1.16,1.0,.76],np.float32);gok=np.array([.36,.47,.72],np.float32)
la=c*(gun*np.clip(isik,0,1.75)[...,None]*.80+gok*.42)
# sınır çizgileri: ince altın, sahipler arasında parlak
li=np.exp(-(e1/.75)**2)*.72*tr;lo=np.exp(-(e2/.9)**2)*tr;ha=np.exp(-e2/2.6)*tr
la=mix(la,np.array([255,236,178],np.float32),np.clip(li,0,1));la=la+ha[...,None]*np.array([120,88,34],np.float32)*.8;la=mix(la,np.array([255,240,190],np.float32),np.clip(lo,0,1)*.95)
# Türkiye'nin kıyı ve sınır kenarı
et=EDT(tr>.5)/k;la=mix(la,np.array([255,244,206],np.float32),np.exp(-(et/.7)**2)*tr*.65)
sh=G(np.roll(tr,(int(5*k),int(4*k)),(0,1)),5*k)*(1-tr);la=la*(1-.5*sh[...,None]);sea=sea*(1-.55*sh[...,None])
dun=mix(sea*np.array([.92,.92,.98],np.float32),la,land)
print('dünya',round(time.time()-t0,1))
# ---- kamera (dikeyler dik kalır: ufuk kaydırmalı) ----
CX,CY,CZ,FO,V0,RC,RX,DC=508.,1090.,520.,.80,-.39,1500.,6500.,900.   # yer, yükseklik, odak(genişlik oranı), kaydırma, yer eğriliği (uzak, yan)
f=FO*W;uf=V0*Hh;DUS=lambda X,s:np.maximum(s-DC,0)**2/(2*RC)+(X-CX)**2/(2*RX)*np.clip((s-600)/600,0,1.4);hy=np.where(land>.5,np.maximum(hz,0)*EX/M,0);hy=.45*G(hy,1.2)+.55*G(hy,3.2)
st=1/np.linspace(1/560.,1/1700.,2600)   # uzaklık örnekleri: ekranda eşit aralık
u=(np.arange(W)+.5-W/2)/f;X=CX+u[None,:]*st[:,None];Y=np.repeat((CY-st)[:,None],W,1)
def al2(a,X,Y,o=1):return map_coordinates(a,[(Y-y0)*k-.5,(X-x0)*k-.5],order=o,mode='nearest')
h=al2(hy,X,Y).astype(np.float32);ys=uf+(CZ-h+DUS(X,st[:,None]))/st[:,None]*f
mn=np.minimum.accumulate(ys,0);rows=np.arange(Hh)+.5;DI=np.full((Hh,W),np.nan,np.float32);nstep=len(st)
for i in range(W):
    a=-mn[:,i];j=np.searchsorted(a,-rows);ok=(j<nstep)&(j>0);jj=j[ok];a0,a1=a[jj-1],a[jj];fr=np.clip((-rows[ok]-a0)/np.maximum(a1-a0,1e-6),0,1)
    col=np.full(Hh,np.nan);col[ok]=st[jj-1]*(1-fr)+st[jj]*fr;col[j==0]=st[0];DI[:,i]=col
gor=~np.isnan(DI);dd=np.where(gor,DI,1700.);UFK=np.argmax(gor,0)/Hh;UF=float(UFK[W//2]);print('ufuk',UF,UFK[0],UFK[-1])
PX=CX+u[None,:]*dd;PY=CY-dd;im=np.stack([al2(dun[...,q],PX,PY) for q in range(3)],-1)
denz=al2(1-land,PX,PY);print('izdüşüm',round(time.time()-t0,1))
# ---- deniz: gün ışığı parıltısı ----
GX=.22;rng2=np.random.default_rng(3);yy,xx=np.mgrid[0:Hh,0:W];xx=(xx+.5)/W;yy=(yy+.5)/Hh
dal=np.zeros((Hh,W),np.float32)
for s_,w_ in((.9,.6),(2.2,.4)):q=G(rng2.standard_normal((Hh,W)).astype(np.float32),(s_*.55*ss,s_*2.6*ss));dal+=w_*q/q.std()
yol=np.exp(-((xx-GX)/(.10+.30*np.clip(yy-UF,0,1)))**2)*np.exp(-np.clip(yy-UF,0,1)*3.2)
im=im+(denz*np.clip(dal*.55-.25,0,1.6)*yol)[...,None]*np.array([255,206,132],np.float32)*1.0
im=mix(im,np.array([255,190,120],np.float32),denz*yol*.36)
im=im+(denz*np.clip(dal-1.1,0,1)*.18)[...,None]*np.array([200,230,240],np.float32)
# ---- pus ----
def gokr(y):return ramp(np.clip(y/UF,0,1),[(0,'#12305f'),(.35,'#2f5f98'),(.62,'#7a93b4'),(.82,'#eab685'),(1,'#ffd9a0')])
sk=gokr(yy);b1=np.exp(-(((xx-GX)/.30)**2+((yy-UF)/.17)**2));b2=np.exp(-(((xx-GX)/.075)**2+((yy-UF+.012)/.05)**2))
sk=mix(sk,np.array([255,196,112],np.float32),b1*.62);sk=mix(sk,np.array([255,246,214],np.float32),b2*.95);sk=mix(sk,np.array([64,62,120],np.float32),np.clip((xx-.55)/.45,0,1)*.30*(1-yy/UF).clip(0,1))
pus=np.clip((dd-980)/560,0,1)**1.15;hzr=mix(np.broadcast_to(np.array([188,164,160],np.float32),im.shape),np.array([255,206,146],np.float32),np.exp(-((xx-GX)/.34)**2)*.85)
im=mix(im,hzr,pus*.93);im=np.where(gor[...,None],im,sk);kn=np.exp(-((yy-UFK[None,:])/.016)**2);im=mix(im,hzr*1.05,kn*.6)
# ---- son dokunuş: kontrast, köşe karartma ----
im=np.clip(im,0,400);im=255*(1-np.exp(-im/255*1.32))/(1-np.exp(-1.32*1.10));l=im.mean(-1,keepdims=True);im=l+(im-l)*1.14
vg=np.clip(((xx-.5)/.62)**2+((yy-.45)/.80)**2-.42,0,1);im=im*(1-.55*vg[...,None])
Image.fromarray(np.clip(im,0,255).astype(np.uint8)).resize((OW,OH),Image.LANCZOS).save(A[0]+'.png')
np.savez('kam.npz',v=np.array([CX,CY,CZ,FO,V0,RC,RX,DC,EX,M]));print('bitti',round(time.time()-t0,1))
def yer(x,y):  # dünya -> ekran oranı
    s=CY-y;return .5+(x-CX)/s*FO,V0+(CZ-float(al2(hy,np.array([[x]]),np.array([[y]]))[0,0])+DUS(x,s))/s*FO*OW/OH,s
json.dump({R['R'][r]['n']:[*map(float,yer(*cx[r])),sah[r]] for r in cx},open('yer.json','w'),ensure_ascii=False)
