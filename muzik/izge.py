import sys;sys.path.insert(0,'.')
from yap import *
import wave
from scipy.signal import stft
from PIL import Image,ImageDraw
def oku(p):
    w=wave.open(p);x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)/32768.;return x[int(.15*SR):int(.15*SR)+int(round(43.428571*SR))]
def ciz(x,t0,t1,yol,W=1500,H=620):
    x=x[int(t0*SR):int(t1*SR)].mean(1);n=8192;f,t,Z=stft(x,SR,nperseg=n,noverlap=n-256,window='hann');D=20*np.log10(np.abs(Z)+1e-7)
    lf=np.linspace(np.log2(45),np.log2(1600),H);i=np.interp(2**lf,f,np.arange(len(f)));a=np.floor(i).astype(int);fr=(i-a)[:,None];M=D[a]*(1-fr)+D[a+1]*fr
    M=M[::-1];j=(np.linspace(0,M.shape[1]-1,W)).astype(int);M=np.clip((M[:,j]+92)/55,0,1);im=np.stack([M**.7*255,M**1.6*235,M**4*200+(1-M)*30*M],-1).astype('u1');I=Image.fromarray(im);d=ImageDraw.Draw(I)
    for q in(55,65.4,73.4,82.4,98,110,130.8,146.8,164.8,196,220,261.6,293.7,392,440,523,587,784,880,1174):
        y=H-1-(np.log2(q)-np.log2(45))/(np.log2(1600)-np.log2(45))*H;d.line((0,y,8,y),fill=(120,220,255));d.text((10,y-6),f'{q:.0f}',fill=(120,220,255))
    V=60/105
    for k in range(int(t0/V),int(t1/V)+1):
        X=(k*V-t0)/(t1-t0)*W;d.line((X,H-14,X,H),fill=(255,255,255) if k%4 else (255,90,90),width=2)
    I.save(yol)
if __name__=='__main__':
    x=oku('game_yeni.wav');ciz(x,0,9.2,'izge1.png');ciz(x,14,23.2,'izge2.png')
