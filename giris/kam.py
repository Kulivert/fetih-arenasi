# giriş sahnesi kamerası. python3 kam.py ÇIKTI olcek CX CY CZ FO UFUK RC GX [dunya.npz]
import sys,json,numpy as np,time
A=sys.argv[1:];sys.argv=['x','.'];sys.path.insert(0,'/home/user/fetih-arenasi/tools/harita')
from harita import *
from PIL import ImageFilter
t0=time.time();D=np.load(A[9] if len(A)>9 else 'd1.npz');dun,land,hy,ow=D['dun'],D['land'],D['hy'],D['ow'];x0,y0,k=float(D['x0']),float(D['y0']),float(D['k'])
ss=float(A[1]);OW,OH=2048,1024;W,Hh=int(OW*ss),int(OH*ss);CX,CY,CZ,FO,V0,RC,GX=map(float,A[2:9]);RX,DC=5200.,700.
f=FO*W;DUS=lambda X,s:np.maximum(s-DC,0)**2/(2*RC)+(X-CX)**2/(2*RX)*np.clip((s-600)/600,0,1.4)
SN,SF=90.,1750.;st=1/np.linspace(1/SN,1/SF,int(3600*max(ss,.6)));u=(np.arange(W)+.5-W/2)/f;X=CX+u[None,:]*st[:,None];Y=np.repeat((CY-st)[:,None],W,1)
al2=lambda a,X,Y,o=1:map_coordinates(a,[(Y-y0)*k-.5,(X-x0)*k-.5],order=o,mode='nearest')
h=al2(hy,X,Y).astype(np.float32);rel=(CZ-h+DUS(X,st[:,None]))/st[:,None]*f;mn=np.minimum.accumulate(rel,0)
# ufuk V0 oranına otursun
uf=V0*Hh-float(np.median(mn[-1]));mn=mn+uf
rows=np.arange(Hh)+.5;DI=np.full((Hh,W),np.nan,np.float32);nstep=len(st)
for i in range(W):
    a=-mn[:,i];j=np.searchsorted(a,-rows);ok=(j<nstep)&(j>0);jj=j[ok];a0,a1=a[jj-1],a[jj];fr=np.clip((-rows[ok]-a0)/np.maximum(a1-a0,1e-6),0,1)
    col=np.full(Hh,np.nan);col[ok]=st[jj-1]*(1-fr)+st[jj]*fr;col[j==0]=st[0];DI[:,i]=col
gor=~np.isnan(DI);dd=np.where(gor,DI,SF);UFK=np.argmax(gor,0)/Hh;UF=float(np.median(UFK))
PX=CX+u[None,:]*dd;PY=CY-dd;im=np.stack([al2(dun[...,q],PX,PY) for q in range(3)],-1);denz=al2(1-land,PX,PY)
rng2=np.random.default_rng(3);yy,xx=np.mgrid[0:Hh,0:W];xx=(xx+.5)/W;yy=(yy+.5)/Hh;V=np.clip(yy-UF,0,1)
dal=np.zeros((Hh,W),np.float32)
for s_,w_ in((.8,.5),(2.0,.5)):q=G(rng2.standard_normal((Hh,W)).astype(np.float32),(s_*.5*ss,s_*3.2*ss));dal+=w_*q/q.std()
gunk=lambda w0,w1,d:np.exp(-((xx-GX)/(w0+w1*V))**2)*np.exp(-V*d)
im=im*np.array([.80,.74,.90],np.float32)
im=im+(denz*np.clip(dal*.55-.2,0,1.6)*gunk(.05,.42,3.4))[...,None]*np.array([255,176,96],np.float32)*1.5
im=mix(im,np.array([255,158,92],np.float32),denz*gunk(.10,.7,3.6)*.42)
# gökyüzü
sk=ramp(np.clip(yy/UF,0,1),[(0,'#0a1838'),(.28,'#1d2f66'),(.52,'#5a4683'),(.70,'#a95f80'),(.84,'#ee8f62'),(.95,'#ffc37a'),(1,'#ffe0a4')])
def fb(sx,sy,sd):
    r=np.random.default_rng(sd);a=np.zeros((Hh,W),np.float32)
    for o,w in((1,.5),(.5,.28),(.25,.14),(.12,.08)):q=G(r.standard_normal((Hh,W)).astype(np.float32),(sy*o*Hh,sx*o*Hh));a+=w*q/q.std()
    return a/np.sqrt(.5**2+.28**2+.14**2+.08**2)
b=fb(.16,.020,11)+.25*fb(.5,.05,5);yv=yy/UF;ka=np.clip((b-.35)*.85,0,1)*np.clip((yv-.18)/.3,0,1)*np.clip((1.0-yv)/.10,0,1)
alt=np.clip((np.roll(b,-int(.012*Hh),0)-b)*1.6+.45,0,1);bul=ramp(np.clip(yv,0,1),[(0,'#33417a'),(.5,'#7a5590'),(.75,'#c06a78'),(1,'#ffb271')]);bul=bul*(.72+.62*alt[...,None])
sk=mix(sk,bul,ka*.82)
g1=np.exp(-(((xx-GX)/.42)**2+((yy-UF)/.30)**2));g2=np.exp(-(((xx-GX)/.13)**2+((yy-UF)/.13)**2));g3=np.exp(-(((xx-GX)/.030)**2+((yy-UF+.022)/.052)**2)**2)
sk=mix(sk,np.array([255,150,84],np.float32),g1*.45);sk=mix(sk,np.array([255,214,140],np.float32),g2*.75);sk=mix(sk,np.array([255,248,222],np.float32),g3)
# pus: uzakta sıcak, yanlarda mor
pus=np.clip((dd-620)/900,0,1)**1.05;hz1=mix(np.broadcast_to(np.array([146,92,128],np.float32),im.shape),np.array([255,176,108],np.float32),np.exp(-((xx-GX)/.36)**2))
im=mix(im,hz1,pus*.90);im=im+(np.exp(-((xx-GX)/.20)**2)*np.exp(-V*7)*.55)[...,None]*np.array([255,150,80],np.float32)*gor[...,None]
im=np.where(gor[...,None],im,sk);kn=np.exp(-((yy-UFK[None,:])/.010)**2);im=mix(im,hz1*1.08,kn*.55)
im=np.clip(im,0,420);im=255*(1-np.exp(-im/255*1.35))/(1-np.exp(-1.35*1.12));l=im.mean(-1,keepdims=True);im=l+(im-l)*1.16
vg=np.clip(((xx-.5)/.66)**2+((yy-.42)/.80)**2-.40,0,1);im=im*(1-.6*vg[...,None])
Image.fromarray(np.clip(im,0,255).astype(np.uint8)).resize((OW,OH) if ss>=1 else (W,Hh),Image.LANCZOS).save(A[0]+'.png')
def ek(x,y):s=CY-y;return .5+(x-CX)/s*FO,(uf+(CZ-float(al2(hy,np.array([[x]]),np.array([[y]]))[0,0])+DUS(x,s))/s*f)/Hh,s
json.dump(dict(cam=[CX,CY,CZ,FO,V0,RC,GX],uf=uf/Hh),open(A[0]+'.json','w'));print('ufuk',round(UF,3),'süre',round(time.time()-t0,1),{n:[round(v,3) for v in ek(*p)] for n,p in dict(ankara=(455,190),izmir=(110,240),van=(890,235),adana=(560,340),antalya=(330,350)).items()})
