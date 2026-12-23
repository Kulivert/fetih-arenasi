# maç müziği: hangi bantta ne kadar enerji ve ne kadar "vuruş" (kesik kesik çalan kalın ses) var
import sys;sys.path.insert(0,'.')
from yap import *
import wave
w=wave.open('game_yeni.wav');x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).mean(1)/32768.;x=x[int(.15*SR):int(43.5*SR)]
V=60/105
print('bant Hz      seviye dB   vuruş gücü (sekizlik)  zaman içi oynama dB')
for a,b in((30,60),(60,90),(90,130),(130,180),(180,250),(250,350),(350,500),(500,800),(800,1300),(1300,2200),(2200,4000),(4000,8000)):
    s=butter(4,[a,b],'bandpass',fs=SR,output='sos');y=sosfiltfilt(s,x);h=int(.01*SR);e=np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1))+1e-7;d=20*np.log10(e)
    z=np.diff(d);z=np.maximum(z,0);z-=z.mean();ac=np.correlate(z,z,'full')[len(z)-1:];ac/=ac[0];g=lambda t:ac[max(1,int(round(t/.01))-1):int(round(t/.01))+2].max()
    print(f'{a:5}-{b:<5} {20*np.log10(np.sqrt((y**2).mean())):8.1f}   1/2:{g(V/2):.2f} 1/4:{g(V/4):.2f} 1/3:{g(V/3):.2f} 1:{g(V):.2f}   {np.percentile(d,90)-np.percentile(d,10):5.1f}')
# bölümler: kalın sesin öne çıktığı ölçüler
s=butter(4,[80,260],'bandpass',fs=SR,output='sos');y=sosfiltfilt(s,x);s2=butter(4,[400,3000],'bandpass',fs=SR,output='sos');y2=sosfiltfilt(s2,x);B=int(4*60/105*SR)
print('ölçü: kalın/orta oranı dB');print(' '.join(f'{i}:{20*np.log10(np.sqrt((y[i*B:(i+1)*B]**2).mean())/np.sqrt((y2[i*B:(i+1)*B]**2).mean())):.0f}' for i in range(19)))
