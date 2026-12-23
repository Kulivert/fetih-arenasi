# 19 ölçülük döngü, şimdiki müziğin sesi ve tonu. 0.5 sn ön/arka pay: çözücü gecikmesi ne olursa olsun döngü boyu tam kalır
import sys;sys.path.insert(0,'.')
from yap import *
from scipy.signal import firwin2
y=dongu(19);L=len(y)
def tonla(y):   # tizleri şimdiki müziğe yaklaştır (soru okurken yormasın); döngüsel süzgeç
    f=np.fft.rfftfreq(L,1/SR);g=np.interp(np.log10(np.maximum(f,1)),np.log10([1,45,60,1200,3000,6000,11000,16000,22050]),[-30,-6,0,0,-3,-7,-13,-24,-60]);return np.fft.irfft(np.fft.rfft(y,axis=0)*(10**(g/20))[:,None],L,axis=0)
y=tonla(seviye(y));I=lufs(y);y*=10**((-22.5-I[0])/20);print('LUFS, LRA, tepe:',lufs(y))
R=2*BAR//4;y=np.roll(y,R,axis=0)          # yükselişle (2 vuruş) başla, açılış sesi onun üstünde yumuşakça açılsın
P=int(.5*SR);A=int(.15*SR);z=np.concatenate([y[-A:],y,y[:P]])
open('z.raw','wb').write(z.astype('f4').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','z.raw','-c:a','libmp3lame','-b:a','96k','-map_metadata','-1','game_yeni.mp3'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','z.raw','-c:a','pcm_s16le','game_yeni.wav'],check=True)
import os;print('ML',L/SR,'boyut',os.path.getsize('game_yeni.mp3'))
