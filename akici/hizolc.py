# kareler arası görsel hız: küçük bloklarda kayma araması (piksel/kare -> ekran genişliği/sn): python3 -I hizolc.py KLASÖR FPS
import sys,glob,numpy as np
from PIL import Image
K,FPS=sys.argv[1],float(sys.argv[2]);F=sorted(glob.glob(K+'/*.png'));W=320;A=[np.asarray(Image.open(f).convert('L').resize((W,W//2),Image.BILINEAR)).astype(np.float32) for f in F];B=16;R=9;v=[]
for i in range(len(A)-1):
    a,b=A[i],A[i+1];m=[]
    for y in range(R,W//2-B-R,B):
        for x in range(R,W-B-R,B):
            p=a[y:y+B,x:x+B]
            if p.std()<5:continue
            w=np.lib.stride_tricks.sliding_window_view(b[y-R:y+B+R,x-R:x+B+R],(B,B));e=np.abs(w-p).mean((2,3));e0=e[R,R];j=np.unravel_index(e.argmin(),e.shape);dy,dx=j[0]-R,j[1]-R
            def alt(c0,c1,c2):q=c0-2*c1+c2;return 0 if q<=1e-6 else np.clip(.5*(c0-c2)/q,-.5,.5)
            if 0<j[0]<2*R:dy=dy+alt(e[j[0]-1,j[1]],e[j],e[j[0]+1,j[1]])
            if 0<j[1]<2*R:dx=dx+alt(e[j[0],j[1]-1],e[j],e[j[0],j[1]+1])
            m.append(np.hypot(dx,dy))
    v.append(np.mean(m) if m else 0)
v=np.array(v)/W*FPS;n=int(FPS/10)
print('0,1 sn ortalama hız (ekran genişliği/sn):',' '.join('%.2f'%v[i:i+n].mean() for i in range(0,len(v),n)))
print('kare başına en büyük sıçrama: %%%.1f ekran'%(v.max()/FPS*100),' en büyük hız %.2f'%v.max())
