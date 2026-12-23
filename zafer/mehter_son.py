import numpy as np
exec(open('mehter_an.py').read().split("x=oku(10,16)")[0])
from scipy.signal import stft
x=oku(0,302);m=x.mean(1);h=4410;n=len(m)//h;r=20*np.log10(np.sqrt((m[:n*h].reshape(n,h)**2).mean(1))+1e-9)
print('dB (1 sn ort):');print(' '.join(f'{i}:{r[i*10:i*10+10].mean():.0f}' for i in range(0,302,2)))
f,t,Z=stft(m[int(255*SR):],SR,nperseg=4096,noverlap=4096-441);A=np.abs(Z)
AD='C C# D D# E F F# G G# A A# B'.split()
for s in np.arange(262,290,.25):
    i=(t+255>=s)&(t+255<s+.25);P=A[:,i].mean(1);c=np.zeros(12)
    for k,q in enumerate(f):
        if 110<q<2000:c[int(round(12*np.log2(q/440)))%12]+=P[k]**2
    c=np.roll(c,-3);c/=c.max()+1e-12;hf=A[(f>5000)&(f<12000)][:,i].mean()*1e4
    print(f'{s:.2f} {r[int(s*10):int(s*10)+3].mean():.0f}dB tiz{hf:.1f}',' '.join(f'{AD[j]}{c[j]:.1f}' for j in np.argsort(-c)[:4]),end=' | ' if (s*4)%2==0 else '\n')
