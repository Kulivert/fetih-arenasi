import subprocess,numpy as np
SR=44100
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','on/250856hq.mp3','-f','f32le','-ar',str(SR),'-ac','2','-'],capture_output=True).stdout,'f4').reshape(-1,2)
m=x.mean(1);print('süre',len(x)/SR)
n=1024;h=256;w=np.hanning(n);K=(len(m)-n)//h;X=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(m,n)[::h][:K]*w,axis=1));f=np.clip(np.diff(np.log1p(X*30),axis=0),0,None).sum(1);fps=SR/h
e=20*np.log10(np.sqrt(np.convolve(m**2,np.ones(2205)/2205,'same'))+1e-7)
print('ses dB (sn):',[(round(t,1),int(e[min(len(e)-1,int(t*SR))])) for t in list(np.arange(0,2,.25))+list(np.arange(36,45.7,.4))])
g=f-f.mean();ac=np.correlate(g,g,'full')[len(g)-1:];ac/=ac[0]
L=np.arange(int(.25*fps),int(8*fps));pk=[l for l in L[1:-1] if ac[l]>ac[l-1] and ac[l]>=ac[l+1]];pk=sorted(pk,key=lambda l:-ac[l])[:12];print('tekrar aralığı sn:',[(round(l/fps,3),round(float(ac[l]),2)) for l in pk])
o=[i for i in range(2,len(f)-2) if f[i]>f.mean()+2.2*f.std() and f[i]==f[i-2:i+3].max()];print('vuruşlar:',[round(i/fps,2) for i in o])
