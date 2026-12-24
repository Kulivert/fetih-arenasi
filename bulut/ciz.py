# maça geçiş bulutları: tepeden görünen kabarık bulut kümeleri (saydam webp). python3 ciz.py NO -> bNO.webp
import sys,os,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G,map_coordinates
W,Hh,SS=1200,900,1.5;sm=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def kume(no):
    r=np.random.default_rng(40+no);w,h=int(W*SS),int(Hh*SS)
    kiyi=np.interp(np.arange(-300,Hh+300),np.linspace(-300,Hh+300,10),r.uniform(640,900,10));kiyi=G(kiyi,46)   # sağ kenar: kabaran koylar ve burunlar
    kx=lambda y:kiyi[np.clip((y+300).astype(int),0,len(kiyi)-1)]
    T=np.full((h,w),-1e3,np.float32)
    def top(x,y,R,z):   # küreyi yükseklik alanına ekle
        nonlocal T
        x,y,R=x*SS,y*SS,R*SS;z=z*SS
        i0,i1=max(0,int(y-R)),min(h,int(y+R)+2);j0,j1=max(0,int(x-R)),min(w,int(x+R)+2)
        if i0>=i1 or j0>=j1:return
        yy,xx=np.ogrid[i0:i1,j0:j1];q=R*R-(xx-x)**2-(yy-y)**2;s=np.where(q>0,z+np.sqrt(np.maximum(q,0))*.92,-1e3);T[i0:i1,j0:j1]=np.maximum(T[i0:i1,j0:j1],s)
    for n,R0,R1,sac,dz in((150,120,185,0,0),(420,62,112,26,62),(1300,30,60,40,108),(3000,13,30,34,136)):
        y=r.uniform(-120,Hh+120,n);R=r.uniform(R0,R1,n);k=kx(y);x=r.uniform(-120,1.,n)*0+r.uniform(-140,k-R*.55+sac)
        ic=np.clip((k-x)/360,0,1)   # içeri doğru yükselir
        o=np.argsort(r.random(n))
        for i in o:
            zz=(ic[i]**.6)*70+dz*(.35+.65*ic[i]**.5)+r.normal(0,15);top(x[i],y[i],R[i],zz-R[i]*.35)
    a=(T>-500).astype(np.float32);T=np.where(T>-500,T,np.nan);b=np.nanmin(T);T=np.where(np.isnan(T),b,T).astype(np.float32)
    # kenar ve yüzey pürüzü: alan bükme
    def g_(s,z):q=G(r.standard_normal((h,w)).astype(np.float32),s*SS);return q/q.std()*z*SS
    dx=g_(16,5.)+g_(5,2.2);dy=g_(16,5.)+g_(5,2.2);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);c_=[yy+dy,xx+dx]
    T=map_coordinates(G(T,1.6*SS),c_,order=1,mode='nearest');a=map_coordinates(G(a,2.6*SS),c_,order=1,mode='nearest')
    al=sm(.22,.86,a)
    def nor(q,k):gy,gx=np.gradient(q);n=1/np.sqrt((gx*k)**2+(gy*k)**2+1);return -gx*k*n,-gy*k*n,n
    lx,ly,lz=-.48,-.62,.62;d=0
    for s,k,p in((2.2,1.0,.34),(7,1.15,.36),(20,1.5,.30)):nx,ny,nz=nor(G(T,s*SS),k);d=d+p*np.clip(nx*lx+ny*ly+nz*lz,0,1)
    ao=np.tanh((T-G(T,11*SS))/(13*SS))*.5+np.tanh((T-G(T,34*SS))/(30*SS))*.5
    L=np.clip(.10+.98*d+.30*ao,0,1)
    R_=[(0,(118,143,190)),(.35,(163,186,222)),(.58,(212,225,243)),(.78,(243,248,254)),(1,(255,255,255))]
    c=np.stack([np.interp(L,[q[0] for q in R_],[q[1][i] for q in R_]) for i in range(3)],-1).astype(np.float32)
    g=np.roll(G(al,16*SS),(int(22*SS),int(12*SS)),(0,1))*.40
    A=al+g*(1-al);P=np.concatenate([c*al[...,None]+np.array([10,26,54],np.float32)*(g*(1-al))[...,None],A[...,None]*255],-1);P[...,3]*=1;P=P*np.concatenate([np.repeat(sm(1.,.965,(xx+.5)/w)[...,None],4,-1)],-1)
    P=np.stack([np.asarray(Image.fromarray(P[...,i]).resize((W,Hh),Image.BOX)) for i in range(4)],-1);A=P[...,3:]/255;P[...,:3]/=np.maximum(A,1e-3)
    im=Image.fromarray(np.clip(P,0,255).astype(np.uint8),'RGBA');im.save(f'b{no}.webp',quality=60,alpha_quality=60,method=6);print(no,os.path.getsize(f'b{no}.webp'),'ort.',round(float(A.mean()),3))
kume(int(sys.argv[1]))
