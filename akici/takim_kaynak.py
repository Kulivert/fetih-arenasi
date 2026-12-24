# menü sahnesinde yeşil toprağı mavi ve kırmızıya böler: takım savaşı kartı (akici/z.png -> takim.webp)
import numpy as np,io,base64
from PIL import Image
from scipy import ndimage as N
D='/tmp/claude-0/s/974029130000/scratchpad/akici/'
a=np.asarray(Image.open(D+'z.png')).astype(float);H,W=a.shape[:2];Y,X=np.mgrid[0:H,0:W]
r,g,b=a[...,0],a[...,1],a[...,2]
box=(X>620)&(X<1300)&(Y>400)&(Y<845)
ye=box&(g>b*1.22)&(g>r*1.02)
m=N.binary_closing(ye,iterations=9);l,n=N.label(m);m=l==1+np.argmax(N.sum(m,l,range(1,n+1)));m=N.binary_fill_holes(m)&~((X>1158)&(Y>742))&~((X>1097)&(Y>795+(1162-X)*.6))&~((X<=1097)&(X>1040)&(Y>835-(1097-X)*1.5))
ma=(X>240)&(X<700)&(Y>500)&(Y<740)&(b>g)&(g<200)&(b-r>12);ki=(X>1290)&(X<1720)&(Y>480)&(Y<730)&(r>b*1.5)
L=lambda v:v@np.array([.299,.587,.114])
lu=L(a)
def esle(kay,hed,v):  # yeşilin parlaklık dağılımını hedefin renk skalasına taşır
    q=np.linspace(0,100,65);kq=np.percentile(lu[kay],q);hl=lu[hed];hp=a[hed];hq=np.percentile(hl,q);T=[]
    for x in hq:
        w=np.abs(hl-x)<7;T.append(np.median(hp[w],0))
    T=N.gaussian_filter1d(np.array(T),2,axis=0);p=np.interp(v,kq,q);return np.stack([np.interp(p,q,T[:,c]) for c in range(3)],-1)+(v-np.interp(p,q,kq))[...,None]
hat=960+26*np.sin(Y/37.)+14*np.sin(Y/15.+1)+(Y-600)*-.10
al=N.gaussian_filter(m.astype(float),1.3)[...,None]
cb,cr=esle(m,ma,lu),esle(m,ki,lu)
sag=np.clip((X-hat)/2.2+.5,0,1)[...,None];y=cb*(1-sag)+cr*sag
o=a*(1-al)+y*al
# eski iç sınır izleri (yeşil-mavi, yeşil-kırmızı) yeni toprağa karışsın
ic=N.binary_dilation(m,iterations=9)&~N.binary_erosion(m,iterations=5)
for hd,yan in((ma,X<760),(ki,X>1130)):
    kom=N.binary_dilation((l*0+ (((b>g)&(b-r>12)) if hd is ma else (r>b*1.5)))&~m,iterations=7)
    z=ic&yan&kom&(Y>440)&(Y<810)
    w=N.gaussian_filter(z.astype(float),2.2)[...,None];v=N.gaussian_filter(lu,3)*.45+N.median_filter(lu,9)*.35+lu*.2
    o=o*(1-w)+esle(m,hd,np.minimum(v,np.percentile(lu[m],82)))*w
# yeni sınır: açık krem çizgi ve hafif parıltı
d=np.abs(X-hat)*m;c=np.where(N.binary_erosion(m,iterations=2),np.exp(-(np.abs(X-hat)/2.4)**2),0)[...,None];p=np.where(m,np.exp(-(np.abs(X-hat)/9)**2),0)[...,None]*.35
o=o*(1-p)+np.array([255,240,205])*p;o=o*(1-c)+np.array([255,246,222])*c
im=Image.fromarray(o.clip(0,255).astype('uint8'));im.save(D+'takim.png')
k=im.resize((1100,550),Image.LANCZOS);k.save(D+'takim.webp',quality=80,method=6);import os;print(os.path.getsize(D+'takim.webp')//1024,'KB',m.sum())
