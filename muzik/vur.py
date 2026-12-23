# geniş bantlı vuruşlar ("dat dat"): zaman, vuruş sırası, bant artışı
import sys,numpy as np
from scipy.io import wavfile
sr,y=wavfile.read('ince0.wav');y=y.astype('f8').mean(1)/32768;P=int(.15*sr);L=int(round(43.428571*sr));y=y[P:P+L];B=60/105.
N=2048;H=256;w=np.hanning(N);n=L//H;yy=np.concatenate([y[-N//2:],y,y[:N]]);X=np.abs(np.stack([np.fft.rfft(w*yy[i*H:i*H+N]) for i in range(n)],1));f=np.fft.rfftfreq(N,1/sr)
def bd(a,b):return 20*np.log10(np.sqrt((X[(f>=a)&(f<b)]**2).sum(0))+1e-6)
D=np.stack([bd(60,190),bd(190,500),bd(500,1200),bd(1200,3000),bd(3000,9000)])
k=int(.09*sr/H);g=D-np.minimum(np.roll(D,k,1),np.roll(D,int(.05*sr/H),1));s=np.clip(g,0,20).mean(0);pk=[i for i in range(n) if s[i]==s[max(0,i-20):i+21].max() and s[i]>4.5]
for i in pk:
    t=i*H/sr;print('%6.2f sn  ölçü %4.1f vuruş %.2f  artış %4.1f | %s | düzey %s'%(t,t/(4*B)+1,t/B%4+1,s[i],' '.join('%4.1f'%q for q in g[:,i]),' '.join('%4.0f'%q for q in D[:,min(n-1,i+6)])))
