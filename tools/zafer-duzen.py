# Zafer müziği düzenlemeleri (docs/zafer-muzikleri.md, üçüncü tur). S klasöründe indirilmiş kayıtlar gerekir:
#   zafer/tur3/on/<freesound no>.mp3, ses/firtina.wav (534023), ses/deniz.wav (384359). Çıktı: dinle/*.mp3
import subprocess,numpy as np,os
SR=44100;import sys
S=sys.argv[1].rstrip('/')+'/'
os.makedirs('dinle',exist_ok=True)
def oku(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ar','44100','-ac','2','-'],capture_output=True).stdout,'f4').reshape(-1,2).astype('f8')
def fan(k):
    x=oku(S+f'zafer/tur3/on/{k}.mp3');n=len(x)//441;e=np.sqrt((x[:n*441].reshape(n,441,2)**2).mean((1,2))+1e-12);db=20*np.log10(e/e.max());i=np.where(db>-38)[0];y=x[max(0,i[0]*441-441):min(len(x),i[-1]*441+4410)].copy();return y/np.sqrt((y**2).mean())*.12
def vurus(y,adet=None):
    m=y.mean(1);h=441;N=2048;n=(len(m)-N)//h;F=np.log1p(30*np.abs(np.fft.rfft(np.stack([m[i*h:i*h+N] for i in range(n)])*np.hanning(N),axis=1)));o=np.r_[0,np.maximum(0,np.diff(F,axis=0)).sum(1)];L=[]
    for i in np.argsort(-o):
        if o[i]<o.max()*.28:break
        if all(abs(i-j)>9 for j in L):L.append(i)
    return sorted((round(i*.01+.03,2),round(float(o[i]/o.max()),2)) for i in L)
def akor(y,a,b):
    m=y.mean(1)[int(a*SR):int(b*SR)];X=np.abs(np.fft.rfft(m*np.hanning(len(m)),1<<17));f=np.fft.rfftfreq(1<<17,1/SR);c=np.zeros(12);ok=(f>60)&(f<2000);np.add.at(c,(np.round(12*np.log2(f[ok]/440)+69).astype(int)%12),X[ok]**2);c/=c.max();T={(r,q):c[r]*1.2+c[(r+(4 if q=='M' else 3))%12]+c[(r+7)%12] for r in range(12) for q in 'Mm'};r=max(T,key=T.get);return r,'C C# D D# E F F# G G# A A# B'.split()[r[0]]+r[1]
import json
rng=np.random.default_rng(4);N=lambda s:int(s*SR)
def ekle(z,y,t,g=1.):
    a=N(t);b=min(len(z),a+len(y));z[a:b]+=y[:b-a]*g
def norm(y):return y/np.abs(y).max()
def hiz(y,r): # perde/hız değiştirme
    i=np.arange(0,len(y)-1,r);return np.stack([np.interp(i,np.arange(len(y)),y[:,c]) for c in(0,1)],1)
def yanki(z,sn=1.8,g=.22,ton=5000):
    t=np.arange(N(sn))/SR;ir=rng.standard_normal((len(t),2))*np.exp(-t*6.9/sn)[:,None];ir[:N(.015)]=0;L=len(z);M=L+len(ir);F=np.fft.rfft(ir,M,axis=0);f=np.fft.rfftfreq(M,1/SR);F*=(1/(1+(f/ton)**2))[:,None]*(f>150)[:,None];w=np.fft.irfft(np.fft.rfft(z,M,axis=0)*F,M,axis=0)[:L];w*=np.sqrt((z**2).mean()/((w**2).mean()+1e-12))*g*2;return z+w
def can(f,sn=3.2,p=0.):
    t=np.arange(N(sn))/SR;y=np.zeros(len(t))
    for r,a,d in((.5,.18,.9),(1,.55,1.1),(1.5,.12,1.6),(2,1,1.3),(3.01,.6,1.9),(4.17,.42,2.7),(5.43,.25,3.8),(6.79,.14,5.5),(8.21,.08,8)):
        if f*r<16000:y+=a*np.sin(2*np.pi*f*r*t+rng.uniform(0,6))*np.exp(-t*d)
    y[:N(.002)]*=np.linspace(0,1,N(.002));return np.stack([y*(1-p*.4),y*(1+p*.4)],1)/3
nota=lambda m:440*2**((m-69)/12)
O=S+'zafer/tur3/on/';tim=norm(oku(O+'369394.mp3'));tai=norm(oku(O+'584131.mp3'));bas=norm(oku(O+'84337.mp3'))
def suz(y,al,us=None):
    X=np.fft.rfft(y,axis=0);f=np.fft.rfftfreq(len(y),1/SR);H=1/(1+(al/np.maximum(f,1))**4)
    if us:H=H/(1+(f/us)**2)
    return np.fft.irfft(X*H[:,None],len(y),axis=0)
# telefonda duyulan davul: örnek inceltilir, doyurulur, tokmak vuruşu eklenir
def davul(y,r,k=5):
    a=hiz(y,r);b=suz(np.tanh(a*k),110,1600);t=np.arange(len(a))/SR;n=suz(rng.standard_normal((len(a),2))*np.exp(-t*38)[:,None],250,2600);return norm(norm(b)*np.exp(-t*2.2)[:,None]+.55*norm(n)+.5*a)
TAI=norm(tai);tai=davul(TAI,1.9);bas=davul(bas,1.7)
gok=norm(oku(S+'ses/firtina.wav'));dz=oku(S+'ses/deniz.wav')
i=np.argmax(np.abs(gok).mean(1));gok=gok[max(0,i-N(.12)):];e=np.convolve((dz.mean(1)**2)[::441],np.ones(60)/60,'same');k=np.argsort(-e);k=[q for q in k if 200<q<len(e)-700][0];dal=norm(dz[(k-150)*441:(k+650)*441])
def zarf(y,a,b):
    y=y.copy();m=min(N(a),len(y));y[:m]*=np.linspace(0,1,m)[:,None]**1.5;m=min(N(b),len(y));y[-m:]*=np.linspace(1,0,m)[:,None]**1.5;return y
timp=lambda m:hiz(tim,2**((m-36)/12)) # örnek C2
def rulo(z,m,a,b,g0,g1,ad=.075):
    n=int((b-a)/ad)
    for j in range(n):ekle(z,timp(m)[:N(1.2)],a+j*ad+rng.uniform(-.006,.006),g0+(g1-g0)*(j/n)**1.6)
P={}
def par(ad,sn):z=np.zeros((N(sn),2));P[ad]=z;return z
f=fan
# FIRTINA
z=par('firtina-7',7.6);L=1.15;ekle(z,zarf(gok[:N(4.5)],.01,2.5),0,1.5);rulo(z,36,.55,L+.28,.05,.34);ekle(z,f('470083'),L,1.5)
for t,g in((.3,.5),(1.15,.45),(1.44,.45),(2.29,.4),(2.57,.45),(2.85,.7)):ekle(z,timp(36),L+t,g*.7)
ekle(z,zarf(gok[:N(3.4)],.01,2.4),L+2.85,.9);P['firtina-7']=yanki(z,1.6,.13)
z=par('firtina-8',7.8);L=1.1;ekle(z,zarf(gok[:N(4)],.01,2.4),0,1.5);ekle(z,f('26197'),L,1.35)
for t,g in((.04,.5),(.59,.25),(1.68,.6),(2.57,.3)):ekle(z,bas,L+t,g)
ekle(z,zarf(gok[:N(3.4)],.01,2.4),L+3.3,.95);P['firtina-8']=yanki(z,1.6,.13)
# SAVAŞ DAVULLARI
z=par('savas-7',7.);u=.345;L=8*u-.37+.02
for j,g in((0,.6),(1,.35),(1.5,.35),(2,.6),(3,.35),(3.5,.4),(4,.7),(5,.4),(5.5,.45),(6,.75),(6.5,.55),(7,.65),(7.25,.5),(7.5,.6),(7.75,.65)):ekle(z,hiz(tai,1.35 if j%2 else 1.1)[:N(1.6)],.02+j*u,g*.8);ekle(z,bas[:N(1)],.02+j*u,g*.22)
ekle(z,f('400163'),L,1.7)
for t,g in((.37,.7),(1.07,.6),(1.4,1.)):ekle(z,tai,L+t,g*.8);ekle(z,bas,L+t,g*.35)
for j,g in enumerate((.35,.4,.5)):ekle(z,hiz(tai,1.2),L+1.4+.9+j*u/2,g*.6)
ekle(z,tai,L+1.4+.9+3*u/2,.95);ekle(z,bas,L+1.4+.9+3*u/2,.45);P['savas-7']=yanki(z,1.5,.14)
z=par('savas-8',7.4);u=.33
for r in range(2):
    for j,g in((0,.8),(1,.4),(1.5,.45),(2,.7),(3,.45),(3.5,.55)):ekle(z,hiz(tai,1.1 if j%2==0 else 1.4)[:N(1.5)],.02+(r*4+j)*u,g*.75);ekle(z,timp(36)[:N(1)],.02+(r*4+j)*u,g*.2)
L=.02+8*u-.43;rulo(z,36,L-.35,L+.43,.06,.3);ekle(z,f('690264'),L,1.5)
for t,g in((.43,.9),(.76,.4),(1.21,.9)):ekle(z,tai,L+t,g*.8);ekle(z,bas,L+t,g*.35)
for j in range(4):ekle(z,hiz(tai,1.2),L+1.21+u*3+j*u/2,.3+.08*j)
ekle(z,tai,L+1.21+u*5,.95);ekle(z,bas,L+1.21+u*5,.5);P['savas-8']=yanki(z,1.5,.14)
# ZAFER ÇANLARI (Fa majör)
z=par('canlar-7',7.);L=.05;ekle(z,f('524849'),L,1.15);u=.305
for t,m,g in((.34,72,.5),(.94,69,.5),(1.56,72,.55),(1.86,77,.9),(1.86,65,.6)):ekle(z,can(nota(m),3.5,(m-71)/8),L+t,g*.6)
for j,m in enumerate((81,79,77,72,69,65)):ekle(z,can(nota(m),3.6,(m-73)/9),L+1.86+u*(2+j),.5-.02*j)
ekle(z,can(nota(77),4),L+1.86+u*9,.5);ekle(z,can(nota(53),4),L+1.86+u*9,.55);P['canlar-7']=yanki(z,2.4,.2)
z=par('canlar-8',7.6);u=.1525
for r in range(2):
    for j,m in enumerate((84,82,81,79,77,76,74,72)[:8 if r else 8]):ekle(z,can(nota(m),1.8,(m-78)/7),.03+(r*8+j)*u*(1 if r else 1),.22+.012*(r*8+j))
L=.03+16*u-.34;ekle(z,f('524849'),L,1.2)
for t,m,g in((.34,65,.7),(.94,72,.5),(1.56,69,.5),(1.86,77,.8),(1.86,53,.8),(1.86,72,.5)):ekle(z,can(nota(m),4,(m-68)/12),L+t,g*.6)
P['canlar-8']=yanki(z,2.4,.2)
# KAPTANIN ZAFERİ
gemi=lambda:can(1318,1.6)*.8+can(1975,1.6)*.3
z=par('kaptan-8',7.8);L=1.25;ekle(z,zarf(dal[:N(7.6)],.35,2.6),0,.34)
for t in(.3,.52):ekle(z,gemi(),t,.42)
ekle(z,f('690264'),L,1.6)
for t,g in((.43,.6),(.76,.3),(1.21,.7)):ekle(z,timp(36),L+t,g*.75);ekle(z,bas,L+t,g*.4)
for t in(2.6,2.82):ekle(z,gemi(),L+t,.4)
P['kaptan-8']=yanki(z,1.7,.14)
z=par('kaptan-9',8.4);L=1.2;ekle(z,zarf(dal[:N(8)],.35,2.4),0,.34)
for t in(.3,.52):ekle(z,gemi(),t,.42)
ekle(z,zarf(f('623287'),.005,.35),L,1.25);ekle(z,bas,L+.08,.35);ekle(z,bas,L+4.45,.45);P['kaptan-9']=yanki(z,1.7,.14)
# GÖLGE ADIMLARI
z=par('golge-7',7.)
for j in range(4):ekle(z,hiz(tai,.95)[:N(.9)],.05+j*.4,.28+.05*j)
L=1.6-.08;ekle(z,f('879275'),L,1.3);ekle(z,tai,1.6,.55);ekle(z,can(nota(42),4.5),1.6+3.3,.7);ekle(z,bas,1.6+3.3,.4);P['golge-7']=yanki(z,2.4,.2)
z=par('golge-8',7.2);y=f('117133');y=y[N(1.3):];ekle(z,zarf(y,.3,.3),.0,1.4)
for t,g in((.25,.25),(.45,.18),(1.05,.3),(1.25,.2),(1.85,.38),(2.05,.25)):ekle(z,hiz(tai,.9)[:N(.7)],t,g*1.3)
ekle(z,bas,2.4,.7);ekle(z,tai,2.4,.7);ekle(z,can(nota(38),4.6),2.42,.8);ekle(z,can(nota(50),4),2.42,.35);P['golge-8']=yanki(z,2.4,.2)
R=[]
for ad,z in P.items():
    z=suz(z,55);z=np.tanh(z*1.1)/1.1;n=len(z)//441;e=np.sqrt((z[:n*441].reshape(n,441,2)**2).mean((1,2)))+1e-9;db=20*np.log10(e/e.max());b=np.where(db>-42)[0][-1]*441+4410;z=z[:b];m=N(.7);z[-m:]*=np.linspace(1,0,m)[:,None]**1.5
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar','44100','-ac','2','-i','-','-af','ebur128','-f','null','-'],input=z.astype('f4').tobytes(),capture_output=True).stderr.decode();I=float(r.split('Integrated loudness')[1].split('I:')[1].split()[0]);q=min(10**((-15-I)/20),.95/np.abs(z).max())
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','44100','-ac','2','-i','-','-b:a','160k',f'dinle/{ad}.mp3'],input=(z*q).astype('f4').tobytes());n=len(z)//22050;print(ad,round(len(z)/SR,1),'sn',round(I+20*np.log10(q),1),'LUFS |',' '.join('%d'%max(-60,20*np.log10(np.sqrt((z[i*22050:(i+1)*22050]**2).mean())/e.max()+1e-6)) for i in range(n)))
