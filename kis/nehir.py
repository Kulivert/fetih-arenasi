# yükseklik verisinden nehirler: çukurları doldur (öncelikli taşkın), suyu aşağı akıt, biriken alan büyükse nehir
import numpy as np,heapq,time
from scipy.ndimage import gaussian_filter as G
z=np.load('/tmp/claude-0/s/974029130000/scratchpad/menu2/dunya.npz')['z'].astype(np.float32);land=np.load('k/land.npy')
H,W=z.shape;s=2;zz=z[:H//s*s,:W//s*s].reshape(H//s,s,W//s,s);zz=(zz.min((1,3))*.7+zz.mean((1,3))*.3).astype(np.float32);ld=land[:H//s*s,:W//s*s].reshape(H//s,s,W//s,s).mean((1,3))>.5;h,w=zz.shape;t0=time.time()
Z=np.where(ld,np.maximum(zz,0),-5).ravel().tolist();don=bytearray(h*w);par=np.full(h*w,-1,np.int64);par_=par.tolist();q=[];L=ld.ravel()
kiyi=np.zeros((h,w),bool);kiyi[0]=kiyi[-1]=kiyi[:,0]=kiyi[:,-1]=True
d=~ld;kn=d.copy();kn[1:]|=d[:-1];kn[:-1]|=d[1:];kn[:,1:]|=d[:,:-1];kn[:,:-1]|=d[:,1:]
for i in np.nonzero((kn|kiyi).ravel())[0].tolist():
    don[i]=1;q.append((Z[i],i))
heapq.heapify(q);sira=[];r=np.random.default_rng(3).random(h*w).tolist();N=[(-w,1.),(w,1.),(-1,1.),(1,1.),(-w-1,1.41),(-w+1,1.41),(w-1,1.41),(w+1,1.41)]
pop,push=heapq.heappop,heapq.heappush
while q:
    e,i=pop(q);sira.append(i);c=i%w
    for dn,_ in N:
        j=i+dn
        if j<0 or j>=h*w or abs(j%w-c)>1:continue
        if not don[j]:
            don[j]=1;par_[j]=i;zj=Z[j];push(q,(zj if zj>e else e+.0004+r[j]*.003,j))
print('taşkın',round(time.time()-t0,1),len(sira))
A=[1.]*(h*w)
for i in reversed(sira):
    p=par_[i]
    if p>=0:A[p]+=A[i]
A=np.array(A,np.float32).reshape(h,w);A[~ld]=0;np.save('nehir_a.npy',A);print('en büyük',np.sort(A.ravel())[-5:],round(time.time()-t0,1))
from PIL import Image
v=np.clip((np.log10(A+1)-3.2)/2.2,0,1);Image.fromarray((v*255).astype(np.uint8)).resize((1500,int(1500*h/w)),Image.BOX).point(lambda x:min(255,x*3)).save('s.png')
