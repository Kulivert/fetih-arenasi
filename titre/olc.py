# titreme ölçümü: noktaları kareler boyunca izler, yumuşak yoldan sapmayı (px, 1440 genişlikte) verir: python3 -I olc.py KLASÖR ilk son başlangıç_no
import sys;sys.path.insert(0,'/tmp/claude-0/s/974029130000/scratchpad/titre/venv')
import cv2,numpy as np
K,a,b,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
def oku(i):return cv2.cvtColor(cv2.imread(f'{K}/{i+o:04d}.png'),cv2.COLOR_BGR2GRAY)
ter=a>60   # sondan başa izle: bulut açıldıktan sonraki bölüm
idx=list(range(a,b+1));idx=idx[::-1] if ter else idx
g=oku(idx[0]);p=cv2.goodFeaturesToTrack(g,900,.004,9);P=[p[:,0]];ok=np.ones(len(p),bool)
for i in idx[1:]:
    h=oku(i);q,s,_=cv2.calcOpticalFlowPyrLK(g,h,p,None,winSize=(21,21),maxLevel=3,criteria=(3,60,1e-4));r,s2,_=cv2.calcOpticalFlowPyrLK(h,g,q,None,winSize=(21,21),maxLevel=3,criteria=(3,60,1e-4))
    ok&=(s[:,0]==1)&(s2[:,0]==1)&(np.abs(r-p).max(axis=(1,2))<.25);P.append(q[:,0]);g=h;p=q
P=np.array(P)[:,ok];n=len(P);t=np.linspace(-1,1,n);A=np.polynomial.legendre.legvander(t,7)
f=np.linalg.pinv(A);R=np.stack([P[...,c]-A@(f@P[...,c]) for c in(0,1)],-1)[2:-2]
s=np.sqrt((R**2).mean(0));u=P[0]
def yaz(ad,m):
    if m.sum()>2:print(f'{ad:14s} {m.sum():4d} nokta  yatay {np.median(s[m,0]):.3f} dikey {np.median(s[m,1]):.3f}  en kötü %90: {np.percentile(np.hypot(*s[m].T),90):.3f} px  ortak kayma {np.sqrt((np.median(R[:,m],1)**2).mean()):.3f}')
print(K,f'kare {a}-{b}');W=1440
yaz('hepsi',s[:,0]>-1)
if a<60:kal=[(.5,.42,.07),(.12,.50,.09),(.885,.49,.09)]
else:kal=[(.2442,.52,.055),(.7522,.51,.055),(.4632,.50,.075)]
km=np.zeros(len(u),bool)
for i,(x,y,w) in enumerate(kal):
    m=(np.abs(u[:,0]/W-x)<w)&(np.abs(u[:,1]/720-y)<w*1.7);km|=m;yaz('kale %d'%i,m)
yy=u[:,1]/720
yaz('uzak arazi',~km&(yy>.42)&(yy<.55));yaz('yakın arazi',~km&(yy>=.55));yaz('gök',~km&(yy<.36))
