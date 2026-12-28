# gece ışıkları 2: yayılan şehir dokusu + binlerce yerleşim + sönük yollar. Çıktı: x,y,güç,sıcaklık
import re,math,numpy as np
s=open('isik1.py',encoding='utf-8').read();s=s.replace("N=oku('komsu.txt')","N=oku('komsu.txt')+[(n,la,lo,-p) for n,la,lo,p in oku('ek.txt')]")
i=s.index("C=[(n,wx(lo)");exec(s[:i])
C=[(n,wx(lo),wy(la),p,1) for n,la,lo,p in T]+[(n,wx(lo),wy(la),abs(p),0) for n,la,lo,p in N];H,W=z.shape;C=[c for c in C if bx+3<c[1]<bx+W/k-3 and by+3<c[2]<by+H/k-3];_e=[(c[1],c[2]) for c in C];Y_=[(n,wx(lo),wy(la),p,0) for n,la,lo,p in oku('kuzey.txt')]
Y_=[c for c in Y_ if bx+3<c[1]<bx+W/k-3 and by+3<c[2]<by+H/k-3 and min(math.hypot(c[1]-a,c[2]-b) for a,b in _e)>9];HEP=C+Y_;C=Y_;print('yeni şehir',len(C),[(c[0],round(c[1]),round(c[2])) for c in C][:80])
r=np.random.default_rng(21);land_=G(land,1.0);gy,gx=np.gradient(G(np.maximum(z,0),1.2));eg=np.hypot(gx,gy)
at=lambda q,X,Y:q[np.clip(((Y-by)*k).astype(int),0,H-1),np.clip(((X-bx)*k).astype(int),0,W-1)]
OUT=[]
def ekle(X,Y,g,w):OUT.append(np.stack([X,Y,g,w],1).astype(np.float32))
# 1) şehirler: sokak parçaları. Yayılma gerçek boyutlu (1 birim ~1,7 km), deniz ve dik yamaç ışık almaz
for n,x,y,p,c in C:
    R=.86*(p/100)**.46;ns=int(66*(p/100)**.90)+14;a0=r.uniform(0,math.pi);m=4   # m: çekirdek ve uydu mahalleler
    od=[(x,y,1.,R)]+[(x+R*r.uniform(1.1,2.6)*math.cos(t),y+R*r.uniform(.9,2.2)*math.sin(t),r.uniform(.12,.38),R*r.uniform(.25,.55)) for t in r.uniform(0,6.28,int(min(9,2+p/220)))]
    wg=np.array([o[2] for o in od]);j=r.choice(len(od),ns,p=wg/wg.sum());oc=np.array(od)[j];d=np.minimum(r.exponential(.62,ns),3.2)*oc[:,3];t=r.uniform(0,6.28,ns);cx,cy=oc[:,0]+d*np.cos(t)*1.15,oc[:,1]+d*np.sin(t)*.95
    yon=a0+r.integers(0,2,ns)*math.pi/2+r.normal(0,.16,ns);ln=r.uniform(.25,1.1,ns)*(.6+R*.16);q=r.uniform(-.5,.5,(ns,7));X=(cx[:,None]+q*(ln*np.cos(yon))[:,None]).ravel();Y=(cy[:,None]+q*(ln*np.sin(yon))[:,None]).ravel()
    u=np.hypot(X-x,Y-y)/R;yk=np.exp(-u*.95);g=(.060+.125*yk)*r.uniform(.35,1.5,len(X))*(.80+.20*min(1,p/1500));ok=(at(land_,X,Y)>.55)&(r.random(len(X))<np.exp(-at(eg,X,Y)/60));ekle(X[ok],Y[ok],g[ok],(yk*min(1,.25+p/1800))[ok])
print('şehir',sum(map(len,OUT)))
C=HEP
# 2) kasaba ve köyler: şehirlerin çevresinde, alçak ve düz yerde sık; güç yasasıyla küçük
yo=np.zeros((H//4,W//4),np.float32)
for n,x,y,p,c in C:yo[int((y-by)*k/4),int((x-bx)*k/4)]+=(p/100)**.62
ag=G(yo,3)*6+G(yo,9)*26+G(yo,24)*60;ag/=np.percentile(ag,99.5);lo_=land_[::4,::4][:H//4,:W//4];z4=G(np.maximum(z,0),2)[::4,::4][:H//4,:W//4];e4=G(eg,2)[::4,::4][:H//4,:W//4];kv=np.exp(-((EDT:=__import__('scipy.ndimage',fromlist=['x']).distance_transform_edt)(lo_>.5)/3.5)**1.0)*.55
P_=(np.clip(ag,0,1)**.85+.035+kv*np.clip(ag*2,0,1))*(lo_>.6)*np.exp(-z4/1500)*np.exp(-e4/38);tr4=tr[::4,::4][:H//4,:W//4];yy_=(by+(np.arange(P_.shape[0])+.5)*4/k)[:,None];P_*=np.where(tr4>.5,0.,1.)*np.clip((130-yy_)/60,0,1)*(1+np.clip(-yy_/150,0,2));P_=np.maximum(P_,0);P_/=P_.sum()
n=22000;ix=r.choice(P_.size,n,p=P_.ravel());Y0_,X0_=np.divmod(ix,P_.shape[1]);X=bx+(X0_+r.random(n))*4/k;Y=by+(Y0_+r.random(n))*4/k;b=np.minimum(r.pareto(1.35,n)*.10+.07,.95)
for q in range(4):ekle(X+r.normal(0,.16+.30*b,n),Y+r.normal(0,.13+.24*b,n),b*r.uniform(.25,1.1,n)*.62,b*.35)
print('yerleşim',sum(map(len,OUT)))
# 3) kuzey ovalarının ana yolları: komşu şehirler arasında ince, sönük çizgi
from scipy.spatial import cKDTree
KZ=[c for c in HEP if c[2]<70 and not c[4]];pp=np.array([(c[1],c[2]) for c in KZ]);tt=cKDTree(pp);gor=set()
for i,c in enumerate(KZ):
    for d_,j in zip(*tt.query(pp[i],k=4)):
        if j==i or d_>150 or (min(i,j),max(i,j)) in gor:continue
        gor.add((min(i,j),max(i,j)));m=int(d_/.38);u=np.linspace(0,1,m);eg_=d_*.05*r.normal();dx,dy=(pp[j]-pp[i])/d_;X=pp[i][0]+(pp[j]-pp[i])[0]*u-dy*eg_*np.sin(u*math.pi)+G(r.normal(0,3.2,m),7);Y=pp[i][1]+(pp[j]-pp[i])[1]*u+dx*eg_*np.sin(u*math.pi)+G(r.normal(0,3.2,m),7)
        L_=at(land_,X,Y)>.6
        if L_.mean()<.9:continue
        ekle(X[L_],Y[L_],(.11*r.gamma(.8,1.,m))[L_],np.zeros(L_.sum()))
A=np.concatenate([np.load('isiklar2.npy')]+OUT);np.save('isiklar3.npy',A);print('toplam',len(A))
