# log-frekanslı spektrogram: python3 -I spek.py dosya.wav bas sure cikti.png
import sys,numpy as np,subprocess
from PIL import Image,ImageDraw
f,t0,du,o=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4];SR=44100
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(du),'-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,'f4').astype('f8')
W=1900;H=900;f0,f1=55.,5000.;ro=np.geomspace(f1,f0,H);IM=np.zeros((H,W))
for N,a,b in((16384,55,220),(8192,220,700),(4096,700,2000),(2048,2000,5000)):
    w=np.hanning(N);p=np.pad(y,(N//2,N));X=np.stack([20*np.log10(np.abs(np.fft.rfft(w*p[int(i*len(y)/W):int(i*len(y)/W)+N]))/w.sum()*2+1e-7) for i in range(W)],1);fr=np.fft.rfftfreq(N,1/SR);m=(ro>=a)&(ro<=b)
    k=ro[m]/fr[1];i0=k.astype(int);d=(k-i0)[:,None];IM[m]=X[i0]*(1-d)+X[i0+1]*d
IM=IM+np.maximum(0,np.log2(ro/220))[:,None]*3
v=np.clip((IM+72)/52,0,1);C=np.stack([np.clip(v*2.2-.5,0,1),np.clip(v*1.9-.75,0,1),np.clip(np.where(v<.5,v*1.6,1.6-v*1.6)+np.maximum(0,v-.8)*4,0,1)],-1);im=Image.fromarray((C*255).astype('u1'));d=ImageDraw.Draw(im)
for h in(82.4,110,164.8,220,329.6,440,659,880,1319,1760,2637):
    q=int(np.interp(np.log(h),np.log(ro[::-1]),np.arange(H)[::-1]));d.line((0,q,14,q),fill=(255,255,255));d.text((16,q-6),str(int(h)),fill=(255,255,255))
B=60/105.
for i in range(int(du/B)+1):
    x=int(i*B/du*W);d.line((x,H-(16 if i%4 else 34),x,H),fill=(255,255,255))
im.save(o)
