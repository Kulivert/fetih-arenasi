"""Küllerden Doğuş müziğinin sonuna tek Anka ötüşü ekler: python3 -I tools/anka-otus.py 456968.mp3 ANKA.mp3 anka-otus.mp3   (ANKA: Pixabay 519421)"""
import subprocess,sys,numpy as np
SR=44100
def oku(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar','44100','-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2).astype('f8')
y=oku(sys.argv[1]);k=oku(sys.argv[2])[int(.12*SR):int(2.3*SR)]
n=len(k);t=np.arange(n)/SR;k*=np.interp(t,[0,.06,1.15,2.18],[0,1,1,0])[:,None]**1.6
rng=np.random.default_rng(3);R=int(1.3*SR);ir=rng.standard_normal((R,2))*np.exp(-np.arange(R)/SR*5)[:,None];ir[:int(.02*SR)]=0
f=np.fft.rfftfreq(n+R,1/SR);H=np.fft.rfft(ir,n+R,axis=0)*np.where(f<4500,1,(4500/np.maximum(f,1))**2)[:,None];w=np.fft.irfft(np.fft.rfft(k,n+R,axis=0)*H,n+R,axis=0);w*=np.sqrt((k**2).mean())/np.sqrt((w[:n]**2).mean())
z=np.pad(k,((0,R),(0,0)))+.3*w;b=int(5.05*SR);o=np.zeros((b+len(z),2));o[:min(len(y),len(o))]+=y[:len(o)]
r=lambda q:np.sqrt((q**2).mean());g=r(y[int(4.7*SR):int(5.0*SR)])*.5/r(k[int(.3*SR):int(1.2*SR)]);o[b:]+=z*g;o=o[:int(8.0*SR)];o*=.89/np.abs(o).max()
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','44100','-ac','2','-i','-','-b:a','256k',sys.argv[3]],input=o.astype('f4').tobytes(),check=True)
