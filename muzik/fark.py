import numpy as np
from scipy.io import wavfile
E=[1.22,1.81,5.52,9.18,9.82,10.36,10.93,12.65,14.36,14.92,17.21,18.34,35.37,37.22,38.32,40.32,41.78]
for n in'0123':
    sr,y=wavfile.read('yeni%s.wav'%n);y=y.astype('f8').mean(1)/32768;o=[]
    for a,b in((60,250),(250,1000),(1000,4000)):
        d=[]
        for e in E:
            e+=.15;f=lambda t0,t1:(lambda s:20*np.log10(np.sqrt((np.abs(np.fft.rfft(s*np.hanning(len(s)))[int(a*len(s)/sr):int(b*len(s)/sr)])**2).sum()/len(s))+1e-9))(y[int(t0*sr):int(t1*sr)]);d.append(f(e,e+.22)-f(e-.30,e-.08))
        o.append(np.median(d))
    print(n,'vuruşun önceki ana göre yükselişi (dB): bas %.1f  orta %.1f  tiz %.1f'%tuple(o))
