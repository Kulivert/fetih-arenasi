# 3. adım: kamera uçuşunun kareleri. python3 kare2.py KLASÖR GEN SS N i0 i1 …   (i: 0..N-1 ya da N=1 ise i doğrudan zamandır, 0..1)
# v6.29: bulutlar iki yandan süzülerek gelir, durmadan iki yana süzülerek açılır (eskiden olduğu yerde belirip eriyordu)
import sys,json,os,numpy as np,time
A=sys.argv[1:];sys.path.insert(0,'/home/user/fetih-arenasi/tools/harita');sys.argv=['x','.']
from harita import *
OUT=A[0];GEN=int(A[1]);ss=float(A[2]);N=int(A[3]);IS=[float(q) for q in A[4:]];W=int(GEN*ss);W-=W%2;Hh=W//2
a=lambda n:np.load('k/%s.npy'%n,mmap_mode='r');B=json.load(open('k/b.json'));x0,y0,k=B['x0'],B['y0'],B['k']
hy,land=np.array(a('hy')),np.array(a('land'));DUN=[a('dun%d'%i) for i in range(5)]
al2=lambda q,X,Y:map_coordinates(q,[(Y-y0)*k-.5,(X-x0)*k-.5],order=1,mode='nearest')
F=lambda *v:np.array(v,np.float32)
yy,xx=np.mgrid[0:Hh,0:W].astype(np.float32);xx=(xx+.5)/W;yy=(yy+.5)/Hh
sm=lambda e0,e1,x:(lambda q:q*q*(3-2*q))(np.clip((x-e0)/(e1-e0),0,1))
# giriş ve menü kameraları: yer (x,y), yükseklik, odak, dikey kaydırma, eğrilik (uzak, yan, başlangıç)
KA,KB=F(500,640,170,.62,.17765,1500,5200,700),F(508,1090,520,.80,-.39,1500,6500,900)
Hd=int(Hh*1.6)
# deniz ışıltısı ve ince bulut dokusu: duran sahnelerin çizildiği boyda (4096) bir kez üretilir, sonra küçültülür. Böylece filmin uçları sahnelerle birebir aynı olur
W4=4096;H4=W4//2;Hd4=int(H4*1.6)
def desen(ad,uret):
    y='k/%s.npy'%ad
    if not os.path.exists(y):np.save(y+'.%d.npy'%os.getpid(),uret().astype(np.float32));os.replace(y+'.%d.npy'%os.getpid(),y)
    o=np.load(y,mmap_mode='r');return np.array(o) if W==W4 else np.asarray(Image.fromarray(np.array(o)).resize((W,Hd),Image.BOX if W4%W==0 else Image.LANCZOS))
def dalga(p):
    r=np.random.default_rng(p[0]);o=np.zeros((Hd4,W4),np.float32)
    for s_,w_ in p[1]:q=G(r.standard_normal((Hd4,W4)).astype(np.float32),(s_*p[2]*W4/2048,s_*p[3]*W4/2048));o+=w_*q/q.std()
    return o
DA=desen('dalga_a',lambda:dalga((3,((.8,.5),(2.0,.5)),.5,3.2)));DB=desen('dalga_b',lambda:dalga((4,((.9,.6),(2.2,.4)),.55,2.6)))
def fb(sx,sy,sd):
    r=np.random.default_rng(sd);o=np.zeros((Hd4,W4),np.float32)
    for q_,w in((1,.5),(.5,.28),(.25,.14),(.12,.08)):q=G(r.standard_normal((Hd4,W4)).astype(np.float32),(sy*q_*H4,sx*q_*H4));o+=w*q/q.std()
    return o/np.sqrt(.5**2+.28**2+.14**2+.08**2)
BUL=desen('incebulut',lambda:fb(.16,.020,11)+.25*fb(.5,.05,5))
def cek(o,dy):   # ufka bağlı doku: dy oranında kaydırılmış satırlar
    j=np.clip((yy[:,0]*Hh-.5+dy*Hh+Hh*.3),0,Hd-1.001);i=j.astype(int);f=(j-i)[:,None];return o[i]*(1-f)+o[i+1]*f
KL={n:np.asarray(Image.open('../menu2/kale_%s.png'%n).convert('RGBA')).astype(np.float32) for n in'bgr'}
BU=[np.asarray(Image.open('../menu3/b%d.webp'%i).convert('RGBA')).astype(np.float32) for i in(0,1)]
def yapis(im,sp,cx,by,w,al=1.,ton=None,taban=.91):   # görüntüyü (cx: orta, by: taban çizgisi oranı, w: genişlik oranı) yerleştirir
    h,ww=sp.shape[:2];pw=w*W;s=pw/ww;ph=h*s;x1=cx*W-pw/2;y1=by*Hh-ph*taban;i0,i1=max(0,int(y1)),min(Hh,int(y1+ph)+1);j0,j1=max(0,int(x1)),min(W,int(x1+pw)+1)
    if i0>=i1 or j0>=j1:return im
    Y=(np.arange(i0,i1)+.5-y1)/s-.5;X=(np.arange(j0,j1)+.5-x1)/s-.5
    q=sp;A_=q[...,3:]/255;P=np.concatenate([q[...,:3]*A_,A_],-1)
    if s<1:   # v6.34: kale boyu tam piksele yuvarlanmaz (yavaş yaklaşırken kenarlar atlıyordu); önce süzülür, sonra gerçek ölçekle örneklenir
        sg=.40*np.sqrt(1/s**2-1);P=np.stack([G(P[...,c],sg) for c in range(4)],-1)
    g=np.meshgrid(Y,X,indexing='ij');v=np.stack([map_coordinates(P[...,c],g,order=1,mode='constant') for c in range(4)],-1)
    al_=v[...,3:]*al;rgb=v[...,:3]*al
    if ton is not None:rgb=ton(rgb,al_)
    im[i0:i1,j0:j1]=im[i0:i1,j0:j1]*(1-al_)+rgb;return im
# --- bulut denizi: kabarık yükseklik alanı, üst üste dilimlerle çizilir. Kamera içinden yükselir, kalelerin yer değiştirmesi tam örtülüyken olur
_b=np.array(np.load('k/bulut.npy',mmap_mode='r'));_k=lambda q,g:np.fft.irfft2(np.fft.rfft2(q)*np.exp(-2*(np.pi*g)**2*(np.fft.fftfreq(q.shape[0])[:,None]**2+np.fft.rfftfreq(q.shape[1])[None,:]**2)),s=q.shape).astype(np.float32)
MIP=[_b,_k(_b,4.5)[::2,::2],_k(_b,14.)[::4,::4],_k(_b,40.)[::8,::8]];Z0,KAL0=92.,50.   # Z0: bulut tabanı, KAL: kabarıklık
def buo(X,Y,T,d=None,kb=0.):   # d: kameraya uzaklık (uzakta kaba doku, titreşme olmaz)
    def al(m):
        n=MIP[m];b=n.shape[0]/1500.;return map_coordinates(n,[(Y*b-.5+.5/2**m)%n.shape[0],(X*b-.5+.5/2**m)%n.shape[0]],order=1,mode='grid-wrap').astype(np.float32)
    if d is None:return al(1)
    q=np.clip(np.log2(np.maximum(d,1)/330.)*1.15+kb,0,2.999);o=np.zeros(d.shape,np.float32)
    for m in range(4):
        w=np.clip(1-np.abs(q-m),0,1);k_=w>0
        if k_.any():
            n=MIP[m];b=n.shape[0]/1500.;o[k_]+=w[k_]*map_coordinates(n,[(Y[k_]*b-.5+.5/2**m)%n.shape[0],(X[k_]*b-.5+.5/2**m)%n.shape[0]],order=1,mode='grid-wrap')
    return o
# --- bulut hareketi (t: 0..1 zaman). AC: iki yarının ortadan uzaklığı (ekran genişliği oranı), + açık, - tam örtülü
YU=lambda x:(lambda q:q*q*q*(q*(q*6-15)+10))(float(np.clip(x,0,1)))
P=dict(k0=-.07,k1=.43,a0=.262,a1=1.0,mx=.95,mn=-.25,w=.22,fy=1150.,fx=120.)
def AC(t):   # kapanış hızlı girip yumuşar, açılış uzun süzülür; ikisi üst üste biner, hareket hiç durmaz
    return P['mn']+(P['mx']-P['mn'])*(1-hiz(float(np.clip((t-P['k0'])/(P['k1']-P['k0']),0,1)),.35,.65)+hiz(float(np.clip((t-P['a0'])/(P['a1']-P['a0']),0,1)),.40,.60))
def AKIS(t):q=YU((t+.02)/.80);return P['fy']*q,P['fx']*q   # izleyene doğru ve yana sürekli akış; en hızlı olduğu an tam örtünün ortası
ykn=lambda d:np.clip((np.maximum(d,60.)/420.)**-.28,.80,1.5)   # yakın bulut daha hızlı kayar
def tasi(sx,X,Y,d,t,FO):   # ekran sütunu + yer -> doku yeri ve örtü eşiği
    a=AC(t);fy,fx=AKIS(t);y=ykn(d);u=sx-.5;s_=np.tanh(u/.03);kay=a*a/(a+.08) if a>0 else 0.   # doku yalnız açılırken kayar
    U=np.abs(u)-a*np.where(a>0,y,1.)-.30*float(np.clip(a/.06,0,1))*np.exp(-(u/.035)**2);es=1.03-1.42*np.clip((U+P['w'])/(2*P['w']),0,1)   # orta çizgi açıkken boş kalır (dikiş görünmez)
    return (X-s_*kay*y*d/FO-fx).astype(np.float32),(Y-fy).astype(np.float32),es.astype(np.float32)
def deniz_bulut(im,T,t,CX,CY,CZ,f,uf,V0,FO,DUS,UFK,gx,L_):
    yk=float(sm(.05,.45,np.float32(T)));KAL=KAL0*(.62+.38*yk);Z0=globals()['Z0']-26*(1-yk);KB=1.25+.75*(1-yk)   # alçak kamerada bulut denizi daha aşağıda ve yumuşak
    if AC(t)*.80>.5+P['w']:return im
    SF=4300.;SN=22.;st=(1/np.linspace(1/SN,1/SF,int(2400*max(W/2048,.6)))).astype(np.float32);g0=st[:,None];u=(np.arange(W)+.5-W/2)/f;X=CX+u[None,:]*g0;Y=np.repeat(CY-g0,W,1);DU=DUS(X,g0);D0=np.repeat(g0,W,1)
    Xc,Yc,es=tasi(np.repeat((((np.arange(W)+.5)/W)[None,:]).astype(np.float32),len(st),0),X,Y,D0,t,FO)
    n=buo(Xc,Yc,T,D0,KB);h=Z0+KAL*np.maximum((n-es)*1.15,-1.2);h=np.minimum(h,Z0+KAL*(.55+.55*n))   # tam örtüde de kabartı kalsın
    mn=np.minimum.accumulate(uf+(CZ-h+DU)/g0*f,0);rows=np.arange(Hh)+.5;DI=np.full((Hh,W),np.nan,np.float32);ns=len(st)
    for i in range(W):
        q=-mn[:,i];j=np.searchsorted(q,-rows);ok=(j<ns)&(j>0);jj=j[ok];a0,a1=q[jj-1],q[jj];fr=np.clip((-rows[ok]-a0)/np.maximum(a1-a0,1e-6),0,1);col=np.full(Hh,np.nan);col[ok]=st[jj-1]*(1-fr)+st[jj]*fr;DI[:,i]=col
    ok=~np.isnan(DI);d=np.where(ok,DI,SF);X=CX+u[None,:]*d;Y=CY-d
    X,Y,es=tasi(xx,X,Y,d,t,FO);n=buo(X,Y,T,d,KB);nf=buo(X,Y,T,d,.1);kl=n+(nf-n)*.55-es;al=np.clip((kl+.03)/.26,0,1);al=al*al*(3-2*al)*ok*np.clip((d-26)/50,0,1)
    # ışık: kabartının güneşe bakan yüzü aydınlık, çukurlar ve arka yüz mor-mavi
    GXs=(gx-.5)*1.5;nr=1/np.hypot(GXs,1);lx,ly=GXs*nr,-nr
    def isi(kb,e0,e1):
        e=np.clip(d*.012,e0,e1);m=buo(X,Y,T,d,kb);eg=(m-buo(X+lx*e,Y+ly*e,T,d,kb))/e*KAL;ed=(m-buo(X-ly*e,Y+lx*e,T,d,kb))/e*KAL;return eg/np.sqrt(1+(1.5*eg)**2+(1.1*ed)**2)
    lam=.40+.98*isi(KB,6.,30.)+.36*isi(.1,3.,18.);yuk=np.clip(h_(n,es),0,1);oy=np.clip((n-buo(X,Y,T,d,2.2))*1.6,-.35,.25)   # oy: çukurlar koyu, tepeler açık
    gs=np.exp(-((xx-gx)/.30)**2);isk=np.clip(.16+.60*np.clip(lam,0,1.1)+.30*(yuk-.35)+oy*.55+.10*gs,0,1);isk=isk*isk*(3-2*isk)*.55+isk*.45
    lit=ramp(np.array([[T]],np.float32),[(0,'#ffcf9e'),(.3,'#ffe2bd'),(.5,'#fff4e4'),(.8,'#ffffff')])[0,0];gol=ramp(np.array([[T]],np.float32),[(0,'#6a5a8c'),(.3,'#9c86ac'),(.5,'#a3a7cb'),(.8,'#a2bfe0')])[0,0]
    c=gol+(lit-gol)*isk[...,None];c=c+(gs*(.35+isk))[...,None]*np.array([30,17,-4],np.float32)*(1-.7*T)
    sat=np.clip(np.argmax(ok,0)-int(.010*Hh),0,Hh-1);ufr=im[sat,np.arange(W)];k_=max(3,int(W*.03));ufr=np.stack([np.convolve(np.pad(ufr[:,q],(k_,k_),mode='edge'),np.ones(2*k_+1)/(2*k_+1),'valid') for q in range(3)],-1)[None]
    p=np.clip((d-700)/2300,0,1)**.7;c=c*(1-p[...,None])+ufr*p[...,None]
    al=np.maximum(al,ok*np.clip((-.18-es)/.15,0,1))
    ust=np.argmax(ok,0)[None,:];al=al*np.clip((np.arange(Hh)[:,None]+1-ust)/3.,0,1)
    sg=.95*W/900;c=np.clip(c,0,255)*al[...,None];c=np.stack([G(c[...,q],sg) for q in range(3)],-1);al=G(al,sg)[...,None];return im*(1-al)+c
def doku(pr,Y,X,ad):   # ad: bir ekran pikseline düşen doku pikseli; kaba katmanlar arasında yumuşak geçiş
    o=np.zeros(Y.shape+(3,),np.float32);q=np.clip(np.log2(np.maximum(ad,1e-3)*1.15),0,2.999)
    for m in range(4):
        w=np.clip(1-np.abs(q-m),0,1);k_=w>0
        if not k_.any():continue
        a_=2**m
        for c in range(3):
            n=np.asarray(pr[...,c],np.float32)
            if m:n=G(n,.42*np.sqrt(a_*a_-1))
            o[k_,c]+=w[k_]*map_coordinates(n,[Y[k_],X[k_]],order=1,mode='nearest')
    return o
h_=lambda n,es:np.minimum((n-es)*1.15,.55+.55*n)
def kare(zt,kale=True,bulut=True):
    T=hiz(zt)
    L_=lambda p,q:p*(1-T)+q*T;Lc=lambda p,q:F(*p)*(1-T)+F(*q)*T
    CX,CY,CZ,FO,V0,RC,RX,DC=[float(v) for v in KA*(1-T)+KB*T];f=FO*W;uf=V0*Hh
    DUS=lambda X,s:np.maximum(s-DC,0)**2/(2*RC)+(X-CX)**2/(2*RX)*np.clip((s-600)/600,0,1.4)
    SN=max(60.,CZ*FO*2/(1-V0)*.5);SF=L_(1750.,1700.);st=(1/np.linspace(1/SN,1/SF,int(2600*max(W/2048,.7)))).astype(np.float32);u=(np.arange(W)+.5-W/2)/f;X=CX+u[None,:]*st[:,None];Y=np.repeat((CY-st)[:,None],W,1)
    h=al2(hy,X,Y).astype(np.float32);mn=np.minimum.accumulate(uf+(CZ-h+DUS(X,st[:,None]))/st[:,None]*f,0);rows=np.arange(Hh)+.5;DI=np.full((Hh,W),np.nan,np.float32);ns=len(st)
    for i in range(W):
        q=-mn[:,i];j=np.searchsorted(q,-rows);ok=(j<ns)&(j>0);jj=j[ok];a0,a1=q[jj-1],q[jj];fr=np.clip((-rows[ok]-a0)/np.maximum(a1-a0,1e-6),0,1)
        col=np.full(Hh,np.nan);col[ok]=st[jj-1]*(1-fr)+st[jj]*fr;col[j==0]=st[0];DI[:,i]=col
    gor=~np.isnan(DI);dd=np.where(gor,DI,SF);UFS=mn[-1].astype(np.float32);UFK=UFS/Hh;UF=float(L_(np.median(UFK),UFK[W//2]));PX=CX+u[None,:]*dd;PY=CY-dd
    q=T*4;i=min(3,int(q));fr=q-i;Y_,X_=(PY-y0)*k-.5,(PX-x0)*k-.5;iy0,iy1=max(0,int(Y_.min())-2),int(min(land.shape[0],Y_.max()+3));ix0,ix1=max(0,int(X_.min())-2),int(min(land.shape[1],X_.max()+3))
    pr=DUN[i][iy0:iy1,ix0:ix1]*(1-fr)+(DUN[i+1][iy0:iy1,ix0:ix1]*fr if fr>0 else 0);im=doku(pr,Y_-iy0,X_-ix0,dd*k/f);denz=al2(1-land,PX,PY).astype(np.float32)
    GX=L_(.5,.22);V=np.clip(yy-UF,0,1);im=im*Lc((.80,.74,.90),(1,1,1))
    d_=cek(DA,.435-UF)*np.sqrt(1-T)+cek(DB,.21-UF)*np.sqrt(T);gk=lambda w0,w1,e:np.exp(-((xx-GX)/(w0+w1*V))**2)*np.exp(-V*e)
    im=im+(denz*np.clip(d_*.55-L_(.2,.25),0,1.6)*gk(L_(.05,.10),L_(.42,.30),L_(3.4,3.2)))[...,None]*Lc((255,176,96),(255,216,150))*L_(1.5,1.)
    im=mix(im,Lc((255,158,92),(255,205,140)),denz*gk(.10,L_(.7,.30),L_(3.6,3.2))*L_(.42,.34));im=im+(denz*np.clip(d_-1.1,0,1)*.18*T)[...,None]*F(200,230,240)
    # gökyüzü (ufka göre ölçekli)
    yv=np.clip(yy/UF,0,1);sk=ramp(yv,[(0,'#0a1838'),(.28,'#1d2f66'),(.52,'#5a4683'),(.70,'#a95f80'),(.84,'#ee8f62'),(.95,'#ffc37a'),(1,'#ffe0a4')])*(1-T)+ramp(yv,[(0,'#174a88'),(.42,'#3d76b2'),(.70,'#82a8cd'),(.88,'#cdd3cf'),(1,'#f7e8c6')])*T
    b=cek(BUL,.435-UF);ka=np.clip((b-.35)*.85,0,1)*np.clip((yv-.18)/.3,0,1)*np.clip((1.0-yv)/.10,0,1)*(1-T)**.7;alt=np.clip((np.roll(b,-int(.012*Hh),0)-b)*1.6+.45,0,1)
    bu=ramp(yv,[(0,'#33417a'),(.5,'#7a5590'),(.75,'#c06a78'),(1,'#ffb271')])*(1-T)+F(236,228,222)*T;sk=mix(sk,bu*(.72+.62*alt[...,None]),ka*.82)
    # güneş: ufuktan yükselir, sola kayar, tepede çerçeveden çıkar
    el=.022+.62*T**1.25;gx,gy=L_(.5,.20),UF-el;ds=lambda a_,b_:((xx-gx)/a_)**2+((yy-gy)/b_)**2
    sk=mix(sk,Lc((255,150,84),(255,206,132)),np.exp(-(((xx-L_(.5,GX))/L_(.42,.32))**2+((yy-UF)/L_(.30,.18))**2))*L_(.45,.50))
    sk=mix(sk,Lc((255,214,140),(255,246,220)),np.exp(-ds(L_(.13,.17),L_(.13,.34)))*.75);sk=mix(sk,F(255,250,232),np.exp(-ds(L_(.030,.022),L_(.052,.044))**2))
    # pus ve ufuk
    pus=np.clip((dd-L_(620,980))/L_(900,560),0,1)**L_(1.05,1.15);hzr=mix(np.broadcast_to(Lc((146,92,128),(188,176,176)),im.shape),Lc((255,176,108),(255,216,164)),np.exp(-((xx-GX)/L_(.36,.34))**2)*L_(1,.85))
    im=mix(im,hzr,pus*L_(.90,.93));im=im+(np.exp(-((xx-GX)/.20)**2)*np.exp(-V*7)*.55*(1-T))[...,None]*F(255,150,80)*gor[...,None]
    ka_=np.clip(rows[:,None]-UFS[None,:]+.5,0,1).astype(np.float32)[...,None]*gor[...,None];im=im*ka_+sk*(1-ka_);kn=np.exp(-((yy-UFK[None,:])/L_(.010,.016))**2);im=mix(im,hzr*L_(1.08,1.05),kn*L_(.55,.6))
    # güneş yükselirken bütün görüntüye yayılan ışık
    pr=np.sin(np.pi*np.clip(T,0,1))**1.5;im=im+(pr*.55*np.exp(-ds(.34,.62)))[...,None]*F(255,222,168)
    im=np.clip(im,0,420);e0,e1=L_(1.35,1.32),L_(1.12,1.10);im=255*(1-np.exp(-im/255*e0))/(1-np.exp(-e0*e1));l=im.mean(-1,keepdims=True);im=l+(im-l)*L_(1.16,1.14)
    vg=np.clip(((xx-.5)/L_(.66,.62))**2+((yy-L_(.42,.45))/.80)**2-L_(.40,.42),0,1);im=im*(1-L_(.6,.55)*vg[...,None]);im=np.clip(im,0,255).astype(np.float32)
    if bulut and AC(zt)*.80<.5+P['w']:   # bulutların yere düşen gölgesi
        _x,_y,_e=tasi(xx,PX+26,PY+20,dd,zt,FO);g=np.clip((buo(_x,_y,T)-_e-.04)/.22,0,1);im=im*(1-(.34*g*gor)[...,None]*F(1.05,1,.86))
    def yer(x,y,z=None):
        s=CY-y;g=float(al2(hy,np.array([[x]]),np.array([[y]]))[0,0]) if z is None else z;return .5+(x-CX)/s*FO,V0+(CZ-g+float(DUS(x,s)))/s*FO*2,s
    dik=dict(yer=yer,UF=UF,FO=FO,CY=CY)
    if kale:
        for n,(x,y),w in KALE(T):
            sx,sy,s=yer(x,y);w=w*FO/s;t=lambda c,al,T=T:c  # gölge + kale
            e=np.clip(1-np.sqrt(((xx-sx)/(w*.62))**2+((yy-sy-w*2*.0)/(w*2*.14))**2),0,1);im=im*(1-np.minimum(e*1.7,1)[...,None]*L_(.85,.72))+F(5,11,24)*(np.minimum(e*1.7,1)[...,None]*L_(.85,.72))
            br=L_(.86,1.);yapis(im,KL[n],sx,sy+w*2*.0,w,1.,lambda c,al:np.clip((c*br)*(1-.16*(1-T))+(c*br)@F(.393,.349,.272,.769,.686,.534,.189,.168,.131).reshape(3,3)*.16*(1-T),0,255*al))
    if bulut:im=deniz_bulut(im,T,zt,CX,CY,CZ,f,uf,V0,FO,DUS,UFK,gx,L_)
    return np.clip(im,0,255).astype(np.uint8),dik
KG,KM=[('g',(500,123),71.7),('b',(241,205),84.0),('r',(756,199),85.4)],[('b',(240,252),90.0),('r',(776,240),91.6),('g',(470,264),117.7)]
KES=None   # kalelerin yer değiştirdiği yol değeri: bulutlar tam örtülüyken (t=.385)
KALE=lambda T:KG if T<hiz(.385) else KM
def hiz(t,a=.42,b=.58):   # zaman -> yol: yumuşak kalkış, sabit hız, uzun yumuşak iniş (hız sürekli). JS'teki UCH ile aynı olmalı
    v=1/(1-a/2-b/2)
    r=lambda x:x*x*x-x**4/2   # 0..1 arası smoothstep hızının tümlevi (0 -> .5)
    if t<a:return v*a*r(t/a)
    if t>1-b:return 1-v*b*r((1-t)/b)
    return v*a/2+v*(t-a)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    for i in IS:
        t0=time.time();T=i if N==1 else i/(N-1);im,_=kare(T);n='%05.3f'%i if N==1 else '%04d'%int(i);Image.fromarray(im).resize((GEN,GEN//2),Image.LANCZOS).save(OUT+'/%s.png'%n);print(n,round(time.time()-t0,1),flush=True)
