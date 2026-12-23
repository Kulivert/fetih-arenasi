# borunun duyulan sesi nerede: vuruş hizasına göre bant enerjileri ve sesli harmonikler
import numpy as np,sys
sys.argv=['x'];exec(open('ince.py',encoding='utf-8').read().split("if __name__=='__main__':")[0].split("V={")[0])
m=y.mean(1);BT=60/105.;print('uzunluk',L/SR,'BAR',BAR/SR)
N=4096;H=441;w=np.hanning(N);n=(L)//H;mm=np.concatenate([m,m[:N]]);X=np.stack([np.fft.rfft(w*mm[i*H:i*H+N]) for i in range(n)],1);A=np.abs(X);f=np.fft.rfftfreq(N,1/SR)
ed=[60,120,190,250,350,500,700,1000,1400,2000,3000,4500,8000]
# sekizlik ızgarada iniş çıkış: 1/8 başına zarfın kabarması
sp=int(round(BT/4*SR/H*1));print('16lık = %.1f kare'%(BT/4*SR/H))
T=np.arange(n)*H/SR
for a,b in zip(ed[:-1],ed[1:]):
    e=np.sqrt((A[(f>=a)&(f<b)]**2).sum(0));e=e/e.mean()
    # ölçü (4 vuruş) üstüne katla, 32 dilim
    ph=((T%(4*BT))/(4*BT)*32).astype(int);g=np.array([e[ph==i].mean() for i in range(32)]);print('%5d-%5d'%(a,b),'genlik %.1f'%(20*np.log10(np.sqrt((A[(f>=a)&(f<b)]**2).sum(0)).mean())),' '.join('%3d'%(q*100) for q in g))
