# seçilen maç müziğini (yeni3.wav: boru vuruşları ayıklanmış) oyuna koyar: python3 -I koy.py KÖK
import sys,json,base64,subprocess,numpy as np
from scipy.io import wavfile
K=sys.argv[1];subprocess.run(['ffmpeg','-v','error','-y','-i','yeni3.wav','-c:a','libmp3lame','-b:a','96k','-map_metadata','-1','yeni3.mp3'],check=True)
p=K+'/data/mus.js';s=open(p,encoding='utf-8').read();i=s.index('.mus=')+5;j=s.rindex('}')+1;D=json.loads(s[i:j]);e=base64.b64decode(D['game']);b=open('yeni3.mp3','rb').read();print('anahtarlar',{k:len(v)*3//4 for k,v in D.items()},'eski',len(e),'yeni',len(b),'son:',repr(s[j:][:20]))
D['game']=base64.b64encode(b).decode();open(p,'w',encoding='utf-8').write(s[:i]+json.dumps(D,ensure_ascii=False)+s[j:])
open('eski_oyun.mp3','wb').write(e)
sure=lambda f:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout);print('süre eski %.3f yeni %.3f'%(sure('eski_oyun.mp3'),sure('yeni3.mp3')))
# dikiş: döngünün sonu ile başı arasındaki sıçrama, rastgele yerlerdekiyle karşılaştırılır
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','yeni3.mp3','-f','f32le','-ac','1','-ar','44100','-'],capture_output=True,check=True).stdout,'f4').astype('f8');P=int(.15*44100);L=int(round(43.428571*44100))
def yan(a,b):
    n=2048;w=np.hanning(n);A,B=np.abs(np.fft.rfft(a[-n:]*w)),np.abs(np.fft.rfft(b[:n]*w));return float(np.abs(20*np.log10((A[2:400]+1e-3)/(B[2:400]+1e-3))).mean())
r=np.random.default_rng(1);R=[yan(y[t-2048:t],y[t:t+2048]) for t in r.integers(P+4000,P+L-4000,200)]
print('dikişte bant farkı %.1f dB, başka yerlerde ortanca %.1f, %%90 %.1f'%(yan(y[P+L-2048:P+L],y[P:P+2048]),np.median(R),np.percentile(R,90)),'| örnek farkı',round(abs(y[P+L]-y[P]),4),'| pre-roll eşliği',round(float(np.corrcoef(y[P+200:P+8000],y[P+L+200:P+L+8000])[0,1]),4))
