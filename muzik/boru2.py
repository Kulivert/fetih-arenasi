# yarım ses başına zarf: hangi notalar "dat dat" diye vuruyor
import numpy as np,sys
sys.argv=['x'];exec(open('ince.py',encoding='utf-8').read().split("if __name__=='__main__':")[0].split("V={")[0])
m=y.mean(1);BT=60/105.;FF=np.fft.rfft(m);F_=np.fft.rfftfreq(L,1/SR);NN='C C# D D# E F F# G G# A A# B'.split()
R=[]
for p in range(28,97):
    f0=440*2**((p-69)/12);bw=f0*(2**(1/24)-2**(-1/24))*.9
    g=np.exp(-((F_-f0)/(bw*.62))**2);z=np.fft.ifft(np.concatenate([FF*g,np.zeros(L-len(FF))])*2);e=np.abs(z)
    k=SR//100;e=e[:L//k*k].reshape(-1,k).mean(1)  # 100 Hz
    E=np.abs(np.fft.rfft(e))/len(e);ff=np.fft.rfftfreq(len(e),.01);o=lambda q:E[np.abs(ff-q)<.03].max()/E[0]*2
    R.append((p,f0,20*np.log10(e.mean()+1e-9),o(1/BT/2),o(1/BT),o(2/BT),o(4/BT),e))
print('nota  Hz   dB  | modülasyon: ikilik dörtlük sekizlik onaltılık')
for p,f0,d,a,b,c,dd,e in sorted(R,key=lambda r:-r[2])[:34]:print('%3s%d %6.1f %5.1f  %.2f %.2f %.2f %.2f'%(NN[p%12],p//12-1,f0,d,a,b,c,dd))
np.save('nota.npy',np.stack([r[7] for r in R]).astype('f4'))
