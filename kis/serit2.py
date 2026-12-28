# düğme / kart karı: orta parçası uç uca eklenebilen (periyodik) şerit
import sys;sys.path.insert(0,'/tmp/claude-0/s/974029130000/scratchpad/b3d')
from ortak import *;from skimage.measure import marching_cubes;from scipy.ndimage import gaussian_filter as G
L=float(sys.argv[5]);U=1.2;P=L-2*U;KAL=float(sys.argv[6]) if len(sys.argv)>6 else 1. # orta 12 birim (periyodik), uçlar 2.2 birim; şerit kalınlığı ~1
d=.045;x=np.arange(-.5,L+.5,d);y=np.arange(-.75,.75,d);z=np.arange(-1.15,.95,d);X=x[:,None,None];Y=y[None,:,None];Z=z[None,None,:]
r=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 5)
def per(n0,n1,g,us=1.):  # periyodik 1B gürültü
    s=0
    for k in range(n0,n1):s=s+np.cos(2*np.pi*k*(x-U)/P+r.uniform(0,6.28))*r.normal()/k**us
    return s/np.std(s)*g
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
ust=.36+per(1,6,.055,.7)+per(6,16,.014,.3);  # üst sırt yüksekliği
uc=np.clip(np.minimum(x-0.02,L-.02-x)/.80,0,1);uc=np.sqrt(np.clip(1-(1-uc)**2,0,1)) # uçlarda yuvarlak incelme
alt=-.16+per(3,14,.045,.3)
T=(ust-alt)*uc;M=(ust+alt)/2*uc+(1-uc)*-.20-.10*np.exp(-np.minimum(x,L-x)/.55)
hz=np.maximum(T/2,.05)[:,None,None];q=np.sqrt(((Z-M[:,None,None])/hz)**2+(np.abs(Y)/.50)**2.4+1e-6);f=(q-1)*np.minimum(hz,.5)
f=np.where((x>0.02)[:,None,None]&(x<L-.02)[:,None,None],f,.4)
# sarkan kar: farklı boy ve genişlikte damlalar
D=[];p=U+.3
while p<U+P-.5:
    g=r.uniform(.42,1.25);D.append((p+g/2,g,(r.uniform(.10,.28) if r.random()<.6 else r.uniform(.32,.54))*KAL));p+=g*r.uniform(.70,1.15)
D+=[(.62,.72,.40*KAL),(L-.66,.78,.46*KAL),(1.0,.5,.16),(L-1.05,.5,.14)]
for c,g,b in D:
    for k in((0,) if c<U or c>U+P else(-P,0,P)):
        xx=(X-c-k)/(g*.62);zz=(Z+.13)/(b+.10);w=np.sqrt(xx**2+np.where(zz<0,zz,zz*(b+.10)/.24)**2+((Y+.20)/.30)**2+1e-6)-1
        if abs(k)>0 and (c+k<U-1 or c+k>U+P+1):continue
        f=smin(f,w*min(g*.55,.26),.13)
n3=G(r.standard_normal(f.shape).astype(np.float32),2.6);i0=int(round((U+.5)/d));ip=int(round(P/d));n3/=n3.std();f=f+n3*.011
kb=G(r.standard_normal(f.shape).astype(np.float32),(9,7,6));f=f+kb/kb.std()*.022
V,F,_,_=marching_cubes(f.astype(np.float32),0,spacing=(d,)*3);V+=[x[0],y[0],z[0]];print('üçgen',len(F),flush=True)
temiz();o=mesh('kar',V,F);o.data.materials.append(kar_malzeme(1.,.30));m=o.modifiers.new('s','SMOOTH');m.factor=.6;m.iterations=3
O=int(sys.argv[3]) if len(sys.argv)>3 else 100
isik(3.15,(.30,.50,1.0),.66,(50,0,-52));W=int(L*O);kamera(L,W,int(2.2*O),(L/2,-10,2.35),(77,0,0));ciz(sys.argv[1],int(sys.argv[4]) if len(sys.argv)>4 else 40,1)
