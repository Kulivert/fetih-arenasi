exec(open('mehter_an.py').read().split("x=oku(10,16)")[0])
import sys
AD='C C# D D# E F F# G G# A A# B'.split()
def dok(a,b,ad=.1):
    m=oku(a-1,b-a+2).mean(1);f,t,Z=stft(m,SR,nperseg=4096,noverlap=4096-441);A=np.abs(Z);t=t+a-1
    for s in np.arange(a,b,ad):
        i=(t>=s)&(t<s+ad);P=A[:,i].mean(1);c=np.zeros(12)
        for k,q in enumerate(f):
            if 110<q<2000:c[int(round(12*np.log2(q/440)))%12]+=P[k]**2
        c=np.roll(c,-3);c/=c.max()+1e-12;j0=int((s-a+1)*SR);r=20*np.log10(np.sqrt((m[j0:j0+int(ad*SR)]**2).mean())+1e-9)
        bs=P[(f>40)&(f<160)].mean()*1e3;hf=P[(f>5000)&(f<12000)].mean()*1e4;sa=np.exp(np.log(P[(f>400)&(f<6000)]+1e-9).mean())/P[(f>400)&(f<6000)].mean()
        print(f'{s:.1f} {r:.0f}dB bas{bs:.1f} tiz{hf:.1f} gürültü{sa:.2f}',' '.join(f'{AD[j]}{c[j]:.1f}' for j in np.argsort(-c)[:4]))
dok(float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]))
