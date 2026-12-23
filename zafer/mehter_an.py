import numpy as np,subprocess
from scipy.signal import stft
F='/mnt/user-data/uploads/efcb7aad-1c4f-4321-aca0-85f5873683f7/653810__kevp888__voc_220925-2127-2_fr_officialmarchingband.wav'
SR=44100
def oku(a,s):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(s),'-i',F,'-f','f32le','-ar',str(SR),'-ac','2','-'],capture_output=True).stdout,'f4').reshape(-1,2)
x=oku(10,16);m=x.mean(1)
h=441;f,t,Z=stft(m,SR,nperseg=4096,noverlap=4096-h);A=np.abs(Z);L=np.log1p(200*A);fl=np.maximum(0,np.diff(L,axis=1)).sum(0)
# vuruş gücü ayrı bantlarda
def bant(a,b):i=(f>=a)&(f<b);return np.maximum(0,np.diff(L[i],axis=1)).sum(0)
al=bant(40,160);or_=bant(300,3000);us=bant(4000,12000)
n=len(m)//h;r=20*np.log10(np.sqrt((m[:n*h].reshape(n,h)**2).mean(1))+1e-9)
o=(fl-fl.min())/fl.std();pk=[i for i in range(3,len(o)-3) if o[i]==o[i-3:i+4].max() and o[i]>np.median(o)+1.3]
print('vuruş anları (sn, güç, alçak, tiz, dB):');print(' '.join(f'{10+t[i+1]:.2f}({o[i]:.1f},{al[i]/al.std():.1f},{us[i]/us.std():.1f},{r[min(i,n-1)]:.0f})' for i in pk))
# tempo
ac=np.correlate(o-o.mean(),o-o.mean(),'full')[len(o)-1:];l=np.arange(25,120);print('tempo adayları',sorted([(round(ac[i]/ac[0],2),round(60/(i*h/SR),1),round(i*h/SR,3)) for i in l if ac[i]==ac[max(0,i-4):i+5].max()],reverse=True)[:6])
# yarım saniyelik nota tahmini
AD='C C# D D# E F F# G G# A A# B'.split()
for s in np.arange(12.5,24.5,.25):
    i=(t+10>=s)&(t+10<s+.25);P=A[:,i].mean(1);c=np.zeros(12)
    for k,q in enumerate(f):
        if 110<q<2000:c[int(round(12*np.log2(q/440)))%12]+=P[k]**2
    c=np.roll(c,-3);c/=c.max();mel=f[(f>250)&(f<1800)][P[(f>250)&(f<1800)].argmax()];mn=int(round(12*np.log2(mel/440)))+69
    print(f'{s:.2f} {r[int((s-10)*100):int((s-10)*100)+25].mean():.0f}dB',AD[mn%12]+str(mn//12-1),' '.join(f'{AD[j]}{c[j]:.1f}' for j in np.argsort(-c)[:4]))
