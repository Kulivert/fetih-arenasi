# 2. adım: güneşin i. konumunda dünyanın rengi -> k/dun<i>.npy.  python3 isik.py i N
import sys,json,numpy as np,time
i,N=int(sys.argv[1]),int(sys.argv[2]);sys.path.insert(0,'/home/user/fetih-arenasi/tools/harita');sys.argv=['x','.']
from harita import *
t0=time.time();a=lambda n:np.load('k/%s.npy'%n);k=json.load(open('k/b.json'))['k'];EX,M=7.5,1658.;T=i/(N-1)
L_=lambda p,q,t=T:np.array(p,np.float32)*(1-t)+np.array(q,np.float32)*t
c,ow,e1,e2,et,gl,tr,land,hh=[a(n) for n in('c','ow','e1','e2','et','gl','tr','land','hh')];HH,WW=tr.shape
RD={'b':((16,40,104),(50,112,214),(170,206,250)),'g':((10,58,40),(48,146,84),(176,220,160)),'r':((84,18,28),(196,58,56),(246,176,150))}
RN={'b':((22,52,120),(58,128,228),(176,214,250)),'g':((22,70,34),(92,166,74),(214,232,160)),'r':((104,22,26),(212,62,54),(250,178,148))}
tint=np.zeros(c.shape,np.float32);q=np.clip(np.clip(c.mean(-1),0,255)/255,0,1)[...,None]
for j,n in enumerate('bgr'):
    a_,b_,c_=[L_(u,v) for u,v in zip(RD[n],RN[n])];v=np.where(q<.55,a_+(b_-a_)*(q/.55),b_+(c_-b_)*((q-.55)/.45));tint[ow==j]=v[ow==j]
ic=.60+.26*np.exp(-e2/9);c=mix(c,tint,np.where(ow>=0,ic,0)*tr*(1-gl*.9))
AZ,ALT=np.radians(322+(292-322)*T),np.radians(17+(24-17)*T)
def lam(q,ex):
    gy,gx=np.gradient(q*ex/(M/k));n=np.sqrt(gx*gx+gy*gy+1);return -gx/n*L[0]-gy/n*L[1]+L[2]/n
L=np.array([np.sin(AZ)*np.cos(ALT),-np.cos(AZ)*np.cos(ALT),np.sin(ALT)])
s1=(.5*lam(G(hh,.7),3.4)+.5*lam(G(hh,2.6),6.5))/np.sin(ALT)
hs=G(hh,1.0)*EX/M*k;dx,dy=np.sin(AZ),-np.cos(AZ);q=hs[::2,::2]
def kay(sx,sy):   # tam sayı yerine kesirli kaydırma: gölge güneşle birlikte akıcı döner
    ix,iy=int(np.floor(sx)),int(np.floor(sy));fx,fy=sx-ix,sy-iy;r=lambda a,b:np.roll(q,(-b,-a),(0,1))
    return r(ix,iy)*(1-fx)*(1-fy)+r(ix+1,iy)*fx*(1-fy)+r(ix,iy+1)*(1-fx)*fy+r(ix+1,iy+1)*fx*fy
tp=np.full_like(q,-1e9)
for n in range(1,46):tp=np.maximum(tp,kay(dx*n,dy*n)-np.tan(ALT)*2*n)
gol=G(np.clip((tp-q)/2.2,0,1),.8);gol=np.asarray(Image.fromarray(gol.astype(np.float32)).resize((WW,HH),Image.BILINEAR))
isik=np.clip(s1,.0,2.1)*(1-gol*.62);isik=np.where(tr>.5,isik,1+(isik-1)*.8)
la=c*(L_((1.32,.98,.66),(1.16,1.0,.76))*np.clip(isik,0,1.75)[...,None]*.80+L_((.32,.40,.68),(.36,.47,.72))*.42)
li=np.exp(-(e1/.75)**2)*.62*tr*np.clip((e2-3)/6,0,1);lo=np.exp(-(e2/.9)**2)*tr;ha=np.exp(-e2/2.6)*tr
la=mix(la,L_((255,214,128),(255,236,178)),np.clip(li,0,1)*(.8+.2*T));la=la+ha[...,None]*np.array([120,88,34],np.float32)*.8;la=mix(la,L_((255,222,140),(255,240,190)),np.clip(lo,0,1)*.95)
la=mix(la,np.array([255,244,206],np.float32),np.exp(-(et/.7)**2)*tr*.65);la=la*(1-.5*a('sh')[...,None])
np.save('k/dun%d.npy'%i,np.clip(mix(a('sea')*np.array([.92,.92,.98],np.float32),la,land),0,600).astype(np.float32));print('ışık',i,round(time.time()-t0,1))
