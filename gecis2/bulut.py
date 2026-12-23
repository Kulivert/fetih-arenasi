# bulut denizi dokusu (döşenebilir, kabarık): k/bulut.npy ; 4096 örnek = 1500 dünya birimi
import numpy as np
N=4096;r=np.random.default_rng(12);fy=np.fft.fftfreq(N)[:,None]*N;fx=np.fft.rfftfreq(N)[None,:]*N;F=np.hypot(fy,fx)
def bant(d):   # d: dalga boyu (dünya birimi); bant geçiren gürültü
    f0=1500/d;W=np.fft.rfft2(r.standard_normal((N,N)).astype(np.float32));g=np.exp(-(np.log2(np.maximum(F,1e-3)/f0)/.55)**2);n=np.fft.irfft2(W*g,s=(N,N)).astype(np.float32);return n/n.std()
H=np.zeros((N,N),np.float32)
for d,w in((420,.55),(190,.62),(92,.42),(46,.25),(23,.145),(11,.08)):n=bant(d);H+=w*(np.abs(n) if d<400 else n*.8)
q=np.quantile(H[::8,::8],np.linspace(0,1,257));H=np.interp(H,q,np.linspace(0,1,257)).astype(np.float32)
np.save('k/bulut.npy',H);print(H.shape,H.min(),H.max())
