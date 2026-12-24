# kare atlaması: yumuşak harekette komşu karelerin ortalamasından sapma. python3 -I sic.py KLASÖR başlangıç_no ilk son
import sys;sys.path.insert(0,'/tmp/claude-0/s/974029130000/scratchpad/titre/venv')
import cv2,numpy as np
K,o,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
L=[cv2.cvtColor(cv2.imread(f'{K}/{i+o:04d}.png'),cv2.COLOR_BGR2GRAY).astype(np.float32) for i in range(a,b+1)];h,w=L[0].shape
if a>60:B={'mavi':(.2442,.50,.05),'kırmızı':(.7522,.50,.05),'yeşil':(.4632,.48,.06)};uf=(.18,.30)
else:B={'mavi':(.13,.50,.07),'kırmızı':(.86,.49,.07),'yeşil':(.5,.45,.05)};uf=(.36,.46)
R={n:(int((y-c*1.6)*h),int((y+c*1.6)*h),int((x-c)*w),int((x+c)*w)) for n,(x,y,c) in B.items()};R['arazi']=(int(.62*h),int(.85*h),int(.3*w),int(.7*w));R['ufuk']=(int(uf[0]*h),int(uf[1]*h),0,w)
D=[np.abs(L[i]-(L[i-1]+L[i+1])/2) for i in range(1,len(L)-1)]
for n,(p,q,r,s) in R.items():
    v=np.array([d[p:q,r:s].mean() for d in D]);t=np.array([np.percentile(d[p:q,r:s],99) for d in D]);print(f'{K[-6:]} {n:8s} ort {v.mean():.3f} en çok {v.max():.3f} (kare {a+1+v.argmax()})  %99 nokta ort {t.mean():.2f} en çok {t.max():.2f}')
