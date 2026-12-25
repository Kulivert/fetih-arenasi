"""Maç müziği döngülerini üretir: python3 -I tools/mac-muzik.py KAYIT CIKTI
KAYIT: Freesound <no>.mp3 dosyaları. CIKTI: mac_<ad>.mp3 ve süreler (r.json, js/oyun.js içindeki ML). Dosyalar data/mac_<ad>.js içine {"mac_<ad>": base64} olarak konur.
Seçimler docs/mac-muzikleri.md'de."""
import sys,subprocess,re,json,numpy as np
SR=44100;KAYIT,O=(sys.argv[1:3]+['',''])[:2]
def oku(k,sr,ch):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{KAYIT}/{k}.mp3','-ac',str(ch),'-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4').astype('f8').reshape(-1,ch)
def ham(y,f):open(f,'wb').write(y.astype('f4').tobytes())
def ff(*a):subprocess.run(['ffmpeg','-y','-v','error',*a],check=True)
def lufs(y):
    ham(y,O+'/l.raw');e=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar','44100','-ac','2','-i',O+'/l.raw','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-[\d.]+) LUFS',e)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1])
def bas(y,t,w=.05):   # t yakınındaki vuruşun başı
    m=np.abs(y.mean(1));i=int((t-w)*SR);z=m[i:int((t+w)*SR)];q=np.convolve(z,np.ones(64)/64,'same');return i+int(np.argmax(np.diff(q,prepend=q[0])*1.0))
def tekrarli(y,s,a,L):          # parça kendini tekrar ediyor: a'daki müzik a+L'dekinin aynısı
    A=int(a*SR);B=A+int(round(L*SR));X=int(.06*SR);w=np.sin(np.linspace(0,np.pi/2,X))[:,None]**2
    z=y[:B].copy();z[B-X:B]=z[B-X:B]*(1-w)+y[A-X:A]*w;return np.concatenate([z[int(s*SR):],y[A:A+int(.6*SR)]]),a-s,L
def kapanisli(y,d0,L,T):        # kapanış vuruşu yeni başlangıcın ilk vuruşuna biner, T sonra yalnız başlangıç kalır
    D=int(d0*SR);N=int(round(L*SR));t=int(T*SR);k=y[D+N:D+N+t].copy();f=np.ones(t);q=int(.6*SR);f[-q:]=np.cos(np.linspace(0,np.pi/2,q))**2
    k=np.pad(k,((0,t-len(k)),(0,0)))*f[:,None];return np.concatenate([y[D:D+N],y[D:D+t]+k,y[D+t:D+t+int(.6*SR)]]),T,L
R={}
def yaz(ad,z,a,L):
    i,p=lufs(z[int(a*SR):int((a+L)*SR)]);g=-22.5-i;z=z*10**(g/20);z[:200]*=np.linspace(0,1,200)[:,None];ham(z,O+'/z.raw')
    ff('-f','f32le','-ar','44100','-ac','2','-i',O+'/z.raw','-c:a','libmp3lame','-b:a','96k','-map_metadata','-1',f'{O}/mac_{ad}.mp3');R[ad]=[round(a,6),round(L,6)];import os;print(ad,'başa dönüş',a,'boy',L,'kazanç %.1f tepe %.1f'%(g,p+g),'süre %.2f'%(len(z)/SR),os.path.getsize(f'{O}/mac_{ad}.mp3')//1024,'KB')
if __name__=='__main__':
    y=oku('559485',SR,2);m=np.abs(y).max(1);s=max(0,np.argmax(m>.02)/SR-.02);print('fetih ilk ses',s);yaz('fetih',*tekrarli(y,s,11.8,34.909091))
    y=oku('521374',SR,2);m=np.abs(y).max(1);s=max(0,np.argmax(m>.01)/SR-.02);print('izleme ilk ses',s);yaz('izleme',*tekrarli(y,s,5.78,22.588235))
    y=oku('689177',SR,2)
    for t in(.42,55.975):print('genişleme vuruş',t,bas(y,t)/SR)
    d=bas(y,.42)/SR-.03;yaz('genisleme',*kapanisli(y,d,25*2.222222,3.2))
    y=oku('641750',SR,2)
    for t in(.92,36.94):print('son tur vuruş',t,bas(y,t)/SR)
    d=bas(y,.92)/SR-.03;z,a,L=kapanisli(y,d,36,3.4);ham(z[:int((a+L+.55)*SR)],O+'/h.raw')
    ff('-f','f32le','-ar','44100','-ac','2','-i',O+'/h.raw','-af','atempo=1.12','-f','f32le',O+'/h2.raw');z=np.fromfile(O+'/h2.raw','f4').reshape(-1,2).astype('f8');
    a/=1.12;L/=1.12;m=z.mean(1);A=int(a*SR);B=int((a+L)*SR);W=int(.5*SR);Q=int(.02*SR);x=m[A-W//2:A+W//2]      # hızlandırma tekrarı birkaç ms kaydırır: dalga üstünden hizala
    c=[float(np.dot(x,m[B-W//2+j:B-W//2+j+W])/np.sqrt((x**2).sum()*(m[B-W//2+j:B-W//2+j+W]**2).sum())) for j in range(-Q,Q)];j=int(np.argmax(c))-Q;L=(B+j-A)/SR;print('hizalama %.1f ms eşlik %.3f'%(j/SR*1000,max(c)));yaz('son',*tekrarli(z,0,a,L))
    json.dump(R,open(O+'/r.json','w'));print(R)
