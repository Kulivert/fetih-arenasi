import numpy as np,subprocess
from scipy.signal import fftconvolve,butter,sosfilt,sosfiltfilt
F='/mnt/user-data/uploads/efcb7aad-1c4f-4321-aca0-85f5873683f7/653810__kevp888__voc_220925-2127-2_fr_officialmarchingband.wav'
SR=44100
def oku(a,s,af='afftdn=nr=9:nf=-44:tn=1'):
    # gürültü azaltıcının ısınması için 3 sn önceden başla
    p=3.0;h=subprocess.run(['ffmpeg','-v','error','-ss',str(a-p),'-t',str(s+p+.5),'-i',F,'-af',af+f',aresample={SR}','-f','f32le','-ar',str(SR),'-ac','2','-'],capture_output=True).stdout
    x=np.frombuffer(h,'f4').reshape(-1,2).astype('f8');return x[int(p*SR):int((p+s)*SR)]
A0=14.0;x=oku(A0,10.6);T=lambda s:int(round((s-A0)*SR))
def vurus(s0,s1):
    # 60-6000 Hz enerjisinin, vuruş öncesi en alçak ile tepe arasının (dB) yarısını geçtiği an
    y=sosfiltfilt(butter(3,[60,6000],'band',fs=SR,output='sos'),x[T(s0):T(s1)].mean(1));h=32;e=np.convolve(np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1)),np.ones(9)/9,'same');d=20*np.log10(e+1e-6)
    p=int(np.argmax(d[4:-4]))+4;q=max(0,p-int(.09*SR/h));m=d[q:p+1].min();i=p
    while i>q and d[i]>(d[p]+m)/2:i-=1
    return s0+i*h/SR
v1=vurus(22.1,22.4);v2=vurus(23.25,23.52);b2=vurus(17.88,18.15);b1=vurus(14.78,15.02);print('ölçü',round((b2-b1)/6,4),'beklenen son vuruş',round(b1+14*(b2-b1)/6,3));print('son vuruş',round(v1,3),'tam akor',round(v2,3),'ikinci yarı',round(b2,3),'baş',round(b1,3))
def ir(rt,pre,seed):
    r=np.random.default_rng(seed);n=int(SR*rt*1.25);t=np.arange(n)/SR;o=np.zeros((n+int(pre*SR),2))
    for c in range(2):
        w=r.standard_normal(n);y=np.zeros(n)
        for lo,hi,k in((90,350,1.12),(350,1400,1.0),(1400,4200,.78),(4200,11000,.46)):
            y+=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),w)*10**(-3*t/(rt*k))*(1 if lo<4000 else .55)
        y*=np.minimum(1,t/.012+.15)
        for d,g in((.011+.004*c,.9),(.019+.003*c,.7),(.029-.004*c,.55),(.041+.002*c,.42)):y[int(d*SR)]+=g*6
        o[int(pre*SR):,c]=y
    return o/np.sqrt((o**2).sum(0)).mean()
def gec(a,b,n):
    k=np.linspace(0,np.pi/2,n)[:,None];return np.concatenate([a[:-n],a[-n:]*np.cos(k)+b[:n]*np.sin(k),b[n:]])
def yap(bas,ad,kuy=1.25):
    n=int(.012*SR);g=x[T(bas):T(v1)-int(.004*SR)+n].copy()          # ezgi, son vuruşun hemen öncesine kadar
    h=x[T(v2)-int(.004*SR):T(v2)+int(.46*SR)].copy();m=int(.16*SR);h[-m:]*=np.linspace(1,0,m)[:,None]**1.4   # davullu tam akor
    h=h*.92;y=gec(g,h,n);k=int(.02*SR);y[:k]*=np.linspace(0,1,k)[:,None]
    v=len(g)-n;y=np.concatenate([y,np.zeros((int(kuy*SR),2))])
    # kuru gövdeye hafif, son vuruşa belirgin salon yankısı
    son=np.zeros_like(y);son[v:]=y[v:]
    I1,I2=ir(1.1,.012,3),ir(1.9,.016,7)
    R1=np.stack([fftconvolve(y[:,c],I1[:,c])[:len(y)] for c in(0,1)],1);R2=np.stack([fftconvolve(son[:,c],I2[:,c])[:len(y)] for c in(0,1)],1)
    z=y+.16*R1+.62*R2
    b=sosfilt(butter(2,130,'low',fs=SR,output='sos'),z,axis=0);z=z+.38*b                              # davula biraz ağırlık
    z=sosfilt(butter(2,38,'high',fs=SR,output='sos'),z,axis=0)
    q=int(.6*SR);z[-q:]*=np.cos(np.linspace(0,np.pi/2,q))[:,None]
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128','-f','null','-'],input=z.astype('f4').tobytes(),capture_output=True).stderr.decode();I=float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])
    z*=10**((-15.5-I)/20)
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-21dB:ratio=2.2:attack=12:release=140:makeup=1.35,alimiter=limit=0.74:attack=1:release=80:level=0:asc=1','-b:a','192k',f'dinle2/{ad}.mp3'],input=z.astype('f4').tobytes())
    w=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'dinle2/{ad}.mp3','-f','f32le','-ar','44100','-ac','1','-'],capture_output=True).stdout,'f4');k=4410;e=20*np.log10(np.sqrt((w[:len(w)//k*k].reshape(-1,k)**2).mean(1))+1e-6)
    print(ad,round(len(w)/SR,2),'sn, tepe',round(float(abs(w).max()),2),'| son vuruş',round(v/SR,2),'| son 3 sn dB:',' '.join(f'{q:.0f}' for q in e[-30:]))
yap(b1-.27,'01-mehter-secim-tam')
yap(b2-.05,'01-mehter-secim-kisa')
