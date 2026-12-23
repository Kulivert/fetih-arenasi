# Destansı orkestra: dikişsiz döngü + şimdiki müziğin seviyesi. Çıktı dongu.wav (kesin döngü), dongu.mp3 (başta ve sonda döngünün devamı)
import subprocess,sys,numpy as np
from scipy.signal import butter,sosfiltfilt
SR=44100
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','on/250856hq.mp3','-f','f32le','-ar',str(SR),'-ac','2','-'],capture_output=True).stdout,'f4').reshape(-1,2).astype('f8')
BAR=int(round(4*60/105*SR))
def dongu(nb):                      # nb ölçü sonra başa dön: kalan kuyruk baştaki ölçülerin altına karışır
    L=nb*BAR;y=x[:L].copy();t=x[L:];n=min(len(t),L);y[:n]+=t[:n];return y
def seviye(y,hedef=-24.,tau=.9):    # yavaş seviye dengeleme: sessiz yerler kaybolmasın, gürültülü yerler öne fırlamasın (döngüsel)
    e=(y**2).mean(1);k=int(tau*SR);w=np.hanning(2*k+1);w/=w.sum();N=len(e)
    f=np.fft.irfft(np.fft.rfft(e)*np.fft.rfft(np.roll(np.pad(w,(0,N-len(w))),-k)),N);d=10*np.log10(np.maximum(f,1e-9))
    m=np.median(d);g=-(d-m);g=np.where(g<0,g*.45,np.minimum(g*.35,4));return y*(10**(g/20))[:,None]
def lufs(y):
    open('t.raw','wb').write(np.concatenate([y,y]).astype('f4').tobytes());r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','2','-i','t.raw','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    import re;t=r[r.rindex('Summary'):];return[float(re.search(k+r':\s+(-?[\d.]+)',t).group(1)) for k in('I','LRA','Peak')]
def ek(y,s=.15):                     # dikiş çevresinde ses sıçraması: 60 ms pencerelerle
    z=np.concatenate([y[-int(3*SR):],y[:int(3*SR)]]).mean(1);n=int(.06*SR);return 20*np.log10(np.sqrt((z[:len(z)//n*n].reshape(-1,n)**2).mean(1))+1e-7)
if __name__=='__main__':
    for nb in(16,17,18,19):
        y=dongu(nb);L=ek(y);print(nb,'ölçü',round(nb*BAR/SR,2),'sn | dikişten önceki 1.2 sn:',L[30:50].round().astype(int).tolist(),'| sonraki 1.2 sn:',L[50:70].round().astype(int).tolist())
