import subprocess,numpy as np
SR=44100
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','on/250856hq.mp3','-f','f32le','-ar',str(SR),'-ac','2','-'],capture_output=True).stdout,'f4').reshape(-1,2);m=x.mean(1)
B=60/105;print('vuruş',len(m)/SR/B)
lv=[20*np.log10(np.sqrt((m[int(i*B*SR):int((i+1)*B*SR)]**2).mean())+1e-7) for i in range(80)]
for b in range(20):print(b+1,round(b*4*B,2),[int(v) for v in lv[b*4:b*4+4]])
def chroma(a):
    X=np.abs(np.fft.rfft(a*np.hanning(len(a)),2**17));f=np.fft.rfftfreq(2**17,1/SR);c=np.zeros(12);k=(f>60)&(f<2000);np.add.at(c,(np.round(12*np.log2(f[k]/440))%12).astype(int),X[k]**2);return c/np.linalg.norm(c)
C=[chroma(m[int(b*4*B*SR):int((b+1)*4*B*SR)]) for b in range(20)];N='A A# B C C# D D# E F F# G G#'.split()
print([''.join(N[i]+' ' for i in np.argsort(-c)[:3]) for c in C]);print('1. ölçüyle benzerlik',[round(float(C[0]@c),2) for c in C])
# ince seviye: son iki ölçü ve ilk ölçü
for a,b in((38.6,45.7),(0,2.4)):print([(round(t,2),int(20*np.log10(np.sqrt((m[int(t*SR):int((t+.12)*SR)]**2).mean())+1e-7))) for t in np.arange(a,b-.12,.12)])
