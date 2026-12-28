# gerçek şehirler + arazinin izin verdiği yollar -> dünya koordinatında ışık noktaları
import sys,re,math,numpy as np
from skimage.graph import MCP_Geometric;from scipy.ndimage import gaussian_filter as G,map_coordinates
from scipy.spatial import cKDTree
src=open('/home/user/fetih-arenasi/tools/harita/harita.py',encoding='utf-8').read();ns={'math':math,'np':np}
for l in src.split('\n'):
    if re.match(r"(L0|HIZA|Y0|K|def my)\b",l) or l.startswith('L0'):
        try:exec(l,ns)
        except Exception as e:print('?',l[:120],e)
print({k:ns.get(k) for k in('L0','L1','Y0','K','HIZA')})
X0,SX,YY,SY=ns['HIZA'];wx=lambda lo:X0+1000*SX*(lo-ns['L0'])/(ns['L1']-ns['L0']);wy=lambda la:YY+ns['K']*SY*(ns['Y0']-ns['my'](la))
def oku(f):return [(a.rsplit(' ',3)[0].strip(),*map(float,a.rsplit(' ',3)[1:])) for a in open(f,encoding='utf-8').read().strip().split(';')]
T=oku('sehir.txt');N=oku('komsu.txt');D=np.load('/tmp/claude-0/s/974029130000/scratchpad/menu2/dunya.npz');z,land,tr,B,k=D['z'],D['land'],D['tr'],D['B'],float(D['k']);bx,by=B[0],B[1]
C=[(n,wx(lo),wy(la),p,1) for n,la,lo,p in T]+[(n,wx(lo),wy(la),p,0) for n,la,lo,p in N];H,W=z.shape
C=[c for c in C if bx+3<c[1]<bx+W/k-3 and by+3<c[2]<by+H/k-3];print(len(C),[(c[0],round(c[1]),round(c[2])) for c in C if c[0] in('İstanbul','Van','Ankara','Antalya','Atina')])
s=2;zz=G(np.maximum(z,0),1.5)[::s,::s];ln=land[::s,::s];gy,gx=np.gradient(zz);cost=1+np.hypot(gx,gy)/22+(zz/2600)**2+np.where(ln>.5,0,60)
P=np.array([[c[1],c[2]] for c in C]);pop=np.array([c[3] for c in C]);ic=np.array([c[4] for c in C]);px=lambda q:(int(np.clip((q[1]-by)*k/s,0,zz.shape[0]-1)),int(np.clip((q[0]-bx)*k/s,0,zz.shape[1]-1)))
r=np.random.default_rng(8);L=[]   # x,y,güç,sıcaklık
tree=cKDTree(P);kul=np.zeros(zz.shape,np.float32);say=0;done=set()
for i in range(len(C)):
    kom=[j for d,j in zip(*tree.query(P[i],k=6)) if j!=i and d<150][:4 if ic[i] else 2];kom=[j for j in kom if (min(i,j),max(i,j)) not in done]
    if not kom:continue
    a=px(P[i]);R=130;y0,x0=max(0,a[0]-R),max(0,a[1]-R);sub=cost[y0:a[0]+R,x0:a[1]+R];kk=kul[y0:a[0]+R,x0:a[1]+R];m=MCP_Geometric(sub*np.where(kk>0,.45,1.));m.find_costs([(a[0]-y0,a[1]-x0)])
    for j in kom:
        b=px(P[j]);e=(b[0]-y0,b[1]-x0)
        if not(0<=e[0]<sub.shape[0] and 0<=e[1]<sub.shape[1]):continue
        yol=np.array(m.traceback(e))+[y0,x0];done.add((min(i,j),max(i,j)));say+=1
        if (ln[yol[:,0],yol[:,1]]<.3).mean()>.12:continue
        kul[yol[:,0],yol[:,1]]+=1;g=math.sqrt(min(pop[i],pop[j]));q=np.stack([yol[:,1]*s/k+bx,yol[:,0]*s/k+by],1);n=len(q);q=np.stack([G(q[:,0],1.6,mode='nearest'),G(q[:,1],1.6,mode='nearest')],1)
        for t in np.arange(0,n-1,.42):
            u=int(t);f=t-u;x,y=q[u]*(1-f)+q[u+1]*f;ko=(.030+.0032*g)*(1 if ic[i] else .55)
            L.append((x+r.normal(0,.10),y+r.normal(0,.10),ko*r.uniform(.35,1.3),0))
            if r.random()<.035:  # yol üstü kasaba
                w=r.gamma(1.4,1.)*.5
                for _ in range(int(3+w*7)):L.append((x+r.normal(0,.55),y+r.normal(0,.45),(.10+.16*r.random())*(1 if ic[i] else .6),r.random()*.5))
print('yol',say,len(L))
for (n,x,y,p,c) in C:   # şehir: yoğun merkez, sokak dokusu, dışa uzanan kollar
    R=.55*(p/100)**.44;m=int(26*(p/100)**.72)+10;kol=r.uniform(0,6.28,r.integers(4,8))
    for _ in range(m):
        if r.random()<.62:d=abs(r.normal(0,R*.52));a=r.uniform(0,6.28)
        else:d=r.exponential(R*.85);a=r.choice(kol)+r.normal(0,.10)
        X,Y=x+d*math.cos(a)*1.2,y+d*math.sin(a);yy,xx=(Y-by)*k,(X-bx)*k
        if not(0<yy<H-1 and 0<xx<W-1) or land[int(yy),int(xx)]<.5:continue
        g=math.exp(-d/(R*1.1));L.append((X,Y,(.22+.85*g*r.uniform(.5,1.4))*(1 if c else .62),g*min(1,.35+p/2500)))
A=np.array(L,np.float32);print('ışık',len(A));np.save('isiklar.npy',A);np.save('kentler.npy',np.array([(c[1],c[2],c[3],c[4]) for c in C],np.float32))
