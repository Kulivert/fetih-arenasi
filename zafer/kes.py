# her adaydan 8-12 sn'lik en uygun bölüm: doğal bitişi olan parçada son bölüm, döngüde en güçlü bölüm; vuruşta başlar, yumuşak biter, sesler eşit
import subprocess,numpy as np,json,re,os
G=dict(mehter="568857 193328 316790",epik="404025 468924 505426",nese="270402 688273 830500",canlar="477596 477594 706753",ejder="492563 398067 521781",firtina="474993 382250 575930",deniz="449939 516076 321024",golge="508144 431330 748408",col="353544 511198 545155",savas="491278 341743 209546",anka="120091 568867 704399")
SR=44100
def oku(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ar',str(SR),'-ac','2','-'],capture_output=True).stdout,'f4').reshape(-1,2)
def env(x,h=441):
    m=(x**2).mean(1);n=len(m)//h;return np.sqrt(m[:n*h].reshape(n,h).mean(1)+1e-12)
O={}
for g,v in G.items():
    for j,k in enumerate(v.split(),1):
        x=oku(f'on/{k}.mp3');e=env(x);db=20*np.log10(e/e.max());a=np.where(db>-45)[0];x=x[a[0]*441:min(len(x),(a[-1]+1)*441)];e=env(x);db=20*np.log10(e/e.max());D=len(e)/100
        d=np.maximum(0,np.diff(np.convolve(e,np.ones(3)/3,'same'),prepend=0));on=[i for i in range(3,len(d)-3) if d[i]>d.mean()+1.5*d.std() and d[i]==d[i-3:i+4].max()] or [0]
        tail=db[-30:].mean()<-22 and D>4   # doğal bitiş
        if D<=12.5:s,f_,yol=0,D,'tümü'
        elif tail:
            s=min((i/100 for i in on),key=lambda t:abs(D-t-11));f_=D-s;yol='son bölüm'
        else:
            L=1050;c=np.cumsum(np.r_[0,e**2]);cand=[i for i in on if i+L<len(e)] or [0];s=max(cand,key=lambda i:(c[i+L]-c[i]))/100;f_=10.5;yol='en güçlü bölüm'
        if D<6 and not tail:   # kısa döngü: iki kez
            x=np.concatenate([x,x]);f_=2*D;yol='döngü x2'
        y=x[int(s*SR):int((s+f_)*SR)].copy();n=len(y);fi=int(.008*SR);y[:fi]*=np.linspace(0,1,fi)[:,None]
        fo=int((.25 if tail else 2.4)*SR);y[-fo:]*=(np.cos(np.linspace(0,np.pi/2,fo))**1.6)[:,None]
        w=f'dinle/{g}-{j}.mp3';p=subprocess.run(['ffmpeg','-hide_banner','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.2:LRA=14:linear=true','-ar','44100','-b:a','160k',w],input=y.tobytes(),capture_output=True)
        O[f'{g}-{j}']=(k,round(s,2),round(f_,2),yol);print(g,j,k,'uzunluk',round(D,1),'kesit',round(s,1),'→',round(f_,1),yol,os.path.getsize(w)//1024,'KB')
json.dump(O,open('kesit.json','w'))
