# her bölge için: kale+yazı grubunun bölgenin göz ortasına en yakın ve içeride kalan yeri, sığan en büyük kale çarpanı
import numpy as np,json,sys
from PIL import Image
o=json.load(open('harita.json'));CAP=float(sys.argv[1]) if len(sys.argv)>1 else .95
def integ(a):return np.pad(a.cumsum(0).cumsum(1),((1,0),(1,0)))
def kutu(I,cx,cy,x0,x1,y0,y1):
    # merkezleri cx,cy (2x piksel) olan kutuda bölge içi piksel sayısı
    H,W=I.shape[0]-1,I.shape[1]-1
    a=np.clip(cx+x0,0,W);b=np.clip(cx+x1,0,W);c=np.clip(cy+y0,0,H);d=np.clip(cy+y1,0,H)
    return (I[d,b]-I[c,b]-I[d,a]+I[c,a])/((x1-x0)*(y1-y0))
def grup(f,yz=54,yh=17):
    w,h=52*f,49.5*f;H=h+3+yh  # kale + boşluk + yazı
    t=-H/2
    # kale silueti: üst yarı dar, alt yarı tam genişlik; yazı kutusu
    return [(-w*.30,w*.30,t,t+h*.45,.6),(-w*.5,w*.5,t+h*.45,t+h,1.3),(-yz/2,yz/2,t+h+3,t+H,1.0)],H
R={}
for n in('18','22'):
    m=np.array(Image.open(f'mask{n}.png').convert('RGB'))[:,:,0];L=[]
    for k,ad in enumerate(o[n]['ad']):
        M=(m==k+1).astype(np.int64);I=integ(M);ys,xs=np.where(M);cx,cy=xs.mean(),ys.mean();al=len(xs)
        # göz ortası: ağırlık merkezi ile her yönde kenar paylarının ortası arasında ağırlıklı
        Y,X=np.mgrid[ys.min():ys.max():3,xs.min():xs.max():3];Y=Y.ravel();X=X.ravel()
        d=np.hypot(X-cx,Y-cy)/np.sqrt(al)
        en=None
        for f in np.arange(CAP,.44,-.01):
            G,H=grup(f);s=sum(g[4]*kutu(I,X,Y,*[int(round(v*2)) for v in g[:4]]) for g in G)/sum(g[4] for g in G)
            sk=s-1.1*d**1.35; ok=(s>=.965)&(d<.24)
            if ok.any():
                i=np.where(ok)[0][np.argmin(d[ok])];en=(round(f,2),X[i]/2,Y[i]/2,s[i],d[i]);break
        # düz yazı (400) için en iyi yer
        s2=kutu(I,X,Y,-40,40,-17,17);j=np.argmax(s2-1.4*d**1.3)
        L.append((k,ad,al//4,(round(cx/2),round(cy/2)),tuple(o[n]['LP'][k]),en,(X[j]/2,Y[j]/2,round(float(s2[j]),2))))
    R[n]=L
    print(n);[print('  ',k,ad,al,'ağırlık',c,'eski',e,'KALE',None if en is None else (en[0],en[1],en[2],round(float(en[3]),2),round(float(en[4]),2)),'YAZI',y) for k,ad,al,c,e,en,y in L]
