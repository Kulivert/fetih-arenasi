# şu anki maç müziği ile yeni parçanın ses özellikleri
import json,base64,subprocess,re,numpy as np
s=open('/home/user/fetih-arenasi/data/mus.js',encoding='utf-8').read()
print(s[:80].replace('\n',' '),'...',len(s))
i=s.index('.mus=')+5;d=json.JSONDecoder().raw_decode(s[i:])[0];print({k:len(v)*3//4 for k,v in d.items()})
open('simdiki.mp3','wb').write(base64.b64decode(d['game']))
def m(f):
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    t=r[r.rindex('Summary'):];print(f,re.findall(r'(I|LRA|Peak):\s+(-?[\d.]+)',t))
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ar','44100','-ac','1','-'],capture_output=True).stdout,'f4')
    n=44100//2;L=20*np.log10(np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1))+1e-7);print('  yarım sn seviyeleri %5/%50/%95:',np.percentile(L,[5,50,95]).round(1))
    X=np.abs(np.fft.rfft(x))**2;fr=np.fft.rfftfreq(len(x),1/44100);tot=X.sum();print('  bantlar dB:',{f'{a}-{b}':round(float(10*np.log10(X[(fr>=a)&(fr<b)].sum()/tot)),1) for a,b in((20,120),(120,400),(400,1500),(1500,5000),(5000,16000))})
m('simdiki.mp3');m('on/250856hq.mp3')
