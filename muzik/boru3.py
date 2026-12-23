# kalın boru vuruşlarını ("dat dat") müziğin geri kalanından ayırır, sonra ince nefesli olarak geri koyar ya da kaldırır
#   python3 -I boru3.py  -> yeni1.wav (ince boru) yeni2.wav (boru çok hafif) yeni3.wav (boru yok), hepsi oyundaki döngünün aynısı uzunlukta
import sys,time;sys.argv=['x'];exec(open('ince.py',encoding='utf-8').read().split("if __name__=='__main__':")[0].split("V={")[0])
t0=time.time();N=4096;H=1024;w=np.hanning(N+1)[:-1]
z=np.concatenate([y[-2*N:],y,y[:3*N]]);nf=(len(z)-N)//H+1;X=np.stack([np.fft.rfft(z[i*H:i*H+N]*w[:,None],axis=0) for i in range(nf)]);T=(np.arange(nf)*H+N/2-2*N)/SR;F2=np.fft.rfftfreq(N,1/SR);nb=len(F2)
# vuruşlar
m=y.mean(1);n_=2048;h_=256;w_=np.hanning(n_);k_=L//h_;yy=np.concatenate([m[-n_//2:],m,m[:n_]]);A=np.abs(np.stack([np.fft.rfft(w_*yy[i*h_:i*h_+n_]) for i in range(k_)],1));ff=np.fft.rfftfreq(n_,1/SR)
D=np.stack([20*np.log10(np.sqrt((A[(ff>=a)&(ff<b)]**2).sum(0))+1e-6) for a,b in((60,190),(190,500),(500,1200),(1200,3000),(3000,9000))]);q=int(.09*SR/h_);g=D-np.minimum(np.roll(D,q,1),np.roll(D,int(.05*SR/h_),1));s_=np.clip(g,0,20).mean(0)
E=[i*h_/SR for i in range(k_) if s_[i]>=max(s_[(i+j)%k_] for j in range(-20,21)) and s_[i]>4.4];print(len(E),'vuruş',[round(e,2) for e in E])
DU=L/SR;sm=lambda a,b,v:(lambda c:c*c*(3-2*c))(np.clip((v-a)/(b-a),0,1))
def pen(ts,son,kuy):                         # vuruş pencereleri (döngüsel)
    o=np.zeros(nf)
    for e in E:
        for d in(-DU,0,DU):v=ts-e-d;o=np.maximum(o,sm(-.09,-.045,v)*(1-sm(son,son+kuy,v)))
    return o
WH,WL=pen(T,.42,.35),pen(T,1.25,.7)
M=np.sqrt((np.abs(X)**2).mean(2));bos=WH<.05;B=np.zeros((nf,nb),np.float32);cen=np.arange(0,nf,6);C=[]
for c in cen:
    r=int(3.2*SR/H);ix=[(c+j)%nf for j in range(-r,r+1)];ix=[i for i in ix if bos[i]];C.append(np.percentile(M[ix],50,axis=0))
C=np.stack(C);B=np.stack([np.interp(np.arange(nf),cen,C[:,j]) for j in range(nb)],1)
G_=np.clip(1.12*B/np.maximum(M,1e-9),0,1);ker=np.array([.25,.5,.25]);G_=np.apply_along_axis(lambda v:np.convolve(v,ker,'same'),1,G_)
al=1/(1+np.exp((np.log2(np.maximum(F2,1))-np.log2(300))/.12));WW_=WL[:,None]*al[None]+WH[:,None]*(1-al)[None];GT=1-WW_*(1-G_)
def geri(S):
    o=np.zeros_like(z);nrm=np.zeros(len(z))
    for i in range(nf):o[i*H:i*H+N]+=np.fft.irfft(S[i],N,axis=0)*w[:,None];nrm[i*H:i*H+N]+=w**2
    return (o/np.maximum(nrm,1e-3)[:,None])[2*N:2*N+L]
arka=geri(X*GT[...,None]);S=X*(1-GT)[...,None]
from scipy.ndimage import median_filter as MF
P=np.abs(S).mean(2);h1=MF(P,(13,1));p1=MF(P,(1,35));mh=h1**2/(h1**2+p1**2+1e-12);sh=geri(S*mh[...,None]);sp=geri(S*(1-mh)[...,None]);print('ayrıldı',round(time.time()-t0,1))
def suz(y,a,b,d=.35):  # yumuşak bant geçiren
    lo=1/(1+np.exp((np.log2(a)-np.log2(np.maximum(F,1)))/(d*.3)));hi=1/(1+np.exp((np.log2(np.maximum(F,1))-np.log2(b))/(d*.3)));return np.fft.irfft(np.fft.rfft(y,axis=0)*(lo*hi)[:,None],L,axis=0)
ince_=suz(oktav(suz(sh,75,3200)),380,7000);rm=lambda v:20*np.log10(np.sqrt((v**2).mean())+1e-9);print('rms arka %.1f boru %.1f vurma %.1f ince %.1f'%(rm(arka),rm(sh),rm(sp),rm(ince_)))
raf=lambda y,g:eq(y,[(1,g),(140,g),(300,g*.25),(420,0),(22050,0)])
ince_=ince_*10**((rm(sh)-9-rm(ince_))/20)
V={'1':raf(arka,-4)+suz(sp,170,16000)*.55+ince_,'2':raf(arka,-4)+suz(sp,170,16000)*.5+suz(sh,420,9000)*.35,'3':raf(arka,-4)+suz(sp,220,16000)*.32}
import wave
for n,v in list(V.items())+[('0',y)]:
    v=v if n=='0' else seviye(v,tau=1.1);v=v*10**((-22.5-lufs(v)[0])/20);v=np.roll(v,2*BAR//4,axis=0);print(n,'LUFS LRA tepe',lufs(v))
    P_=int(.5*SR);A_=int(.15*SR);k=np.concatenate([v[-A_:],v,v[:P_]]);open('z.raw','wb').write(k.astype('f4').tobytes());subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','z.raw','-c:a','pcm_s16le','yeni%s.wav'%n],check=True)
print(round(time.time()-t0,1),'sn')
