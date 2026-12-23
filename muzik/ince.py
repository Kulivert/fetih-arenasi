# maç müziğindeki kalın nefesli vuruşlarını inceltme: python3 -I ince.py  -> ince1.mp3 (hafif) ince2.mp3 (belirgin) ince3.mp3 (bir oktav ince)
import sys,os;sys.path.insert(0,'.')
from yap import *
y=dongu(19);L=len(y);F=np.fft.rfftfreq(L,1/SR)
def eq(y,p):
    g=np.interp(np.log10(np.maximum(F,1)),np.log10([a for a,_ in p]),[b for _,b in p]);return np.fft.irfft(np.fft.rfft(y,axis=0)*(10**(g/20))[:,None],L,axis=0)
tonla=lambda y:eq(y,[(1,-30),(45,-6),(60,0),(1200,0),(3000,-3),(6000,-7),(11000,-13),(16000,-24),(22050,-60)])
y=tonla(seviye(y))
def alt(y,fc,w=.45):     # yumuşak geçişli alçak bant (toplamı bozmaz: y-alt üst bandı verir)
    h=1/(1+np.exp((np.log2(np.maximum(F,1))-np.log2(fc))/(w*.18)));return np.fft.irfft(np.fft.rfft(y,axis=0)*h[:,None],L,axis=0)
def zarf(e,t):
    k=int(t*SR);w=np.hanning(2*k+1);w/=w.sum();return np.fft.irfft(np.fft.rfft(e)*np.fft.rfft(np.roll(np.pad(w,(0,L-len(w))),-k)),L)
def yatis(b,o,t=.03):    # vuruşları yatıştır: bandın kendi ortancasının üstüne çıkan her vuruş o oranında kısılır
    d=10*np.log10(np.maximum(zarf((b**2).mean(1),t),1e-10));m=np.percentile(d,45);return b*(10**(-np.maximum(d-m,0)*o/20))[:,None]
def oktav(b):            # alçak bandı bir oktav inceltir (süre aynı): çift hızda oku, sonra iki kat uzat
    pay=int(1.0*SR)//2*2;z=np.concatenate([b[-pay:],b,b[:pay]]);open('b.raw','wb').write(z.astype('f4').tobytes())
    f='rubberband=pitch=2:transients=mixed:window=standard' if RB else 'asetrate=%d,aresample=%d,atempo=0.5'%(SR*2,SR)
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','b.raw','-af',f,'-f','f32le','-ar',str(SR),'-ac','2','-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2).astype('f8')
    # hizala: zarfların çapraz ilintisi (en çok 0.3 sn)
    e=lambda q:np.sqrt((q[:len(q)//441*441].reshape(-1,441,2)**2).mean((1,2)));A,B=e(z),e(r);n=min(len(A),len(B));c=[(np.corrcoef(A[40:n-40],B[40+s:n-40+s])[0,1],s) for s in range(-30,31)];s=max(c)[1]*441;print('  oktav kayması',s,'örnek',round(max(c)[0],2))
    r=np.pad(r,((max(0,-s)+pay,pay*2),(0,0)));i=pay+max(0,-s)+s+pay;return r[i:i+L]
RB='rubberband' in subprocess.run(['ffmpeg','-hide_banner','-filters'],capture_output=True,text=True).stdout
def bas(b,g):return b*10**(g/20)
lo=alt(y,250);hi=y-lo
V={'1':bas(yatis(lo,.45),-4)+hi,
   '2':bas(yatis(lo,.60),-9)+eq(hi,[(1,0),(260,-3),(420,-2),(700,0),(1100,1.2),(2600,1.5),(6000,0)]),
   '3':bas(yatis(lo,.60),-16)+hi+bas(eq(yatis(oktav(alt(y,190)),.35),[(1,-40),(120,-12),(160,0),(420,-2),(900,-10),(22050,-40)]),-3)}
if __name__=='__main__':
    ref=lufs(y);print('şimdiki',ref)
    for n,v in list(V.items())+[('0',y)]:
        v=v if n=='0' else seviye(v,tau=1.1);v=v*10**((-22.5-lufs(v)[0])/20);R=2*BAR//4;v=np.roll(v,R,axis=0);print(n,'LUFS LRA tepe',lufs(v))
        P=int(.5*SR);A=int(.15*SR);z=np.concatenate([v[-A:],v,v[:P]]);open('z.raw','wb').write(z.astype('f4').tobytes())
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','z.raw','-c:a','libmp3lame','-b:a','96k','-map_metadata','-1','ince%s.mp3'%n],check=True);subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','z.raw','-c:a','pcm_s16le','ince%s.wav'%n],check=True)
