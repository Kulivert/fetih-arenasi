# 24 saatlik gün, menünün kendi katmanlarıyla. python3 gun24.py resim SAAT... | video BAŞ SON KARE DOSYA İLKKARE
import sys,math,subprocess,numpy as np;from PIL import Image,ImageDraw,ImageFont;from scipy.ndimage import gaussian_filter as G
from datetime import datetime,timezone,timedelta
K='/tmp/claude-0/s/974029130000/scratchpad/yil/kat/';F=lambda *v:np.array(v,np.float32);oku=lambda f:np.asarray(Image.open(f).convert('RGB')).astype(np.float32)
Z=['gece','seher','safak','dogus','kusluk','gunduz','ikindi','batim','alaca','aksam'];S={v:oku(K+v+'.png') for v in Z};Hv,W,_=S['gece'].shape;SH=932;OY=98.875;B=W/1280
UI={}
for t in('gunduz','gece'):k,b=oku(K+f'ui_{t}_000.png'),oku(K+f'ui_{t}_fff.png');UI[t]=(k,1-np.clip((b-k)/255,0,1))
KA=[np.asarray(Image.open(K+f'kar{i}.png').convert('RGBA')).astype(np.float32)[...,3]/255 for i in(0,1)];KH=[(8,16),(15,30)]   # ekranda px/sn (x, y)
ka=np.load('z/yok_gunduz.npz')['ka'].astype(np.float32);HF=ka.shape[0];uf=G(np.argmax(ka>.5,0).astype(np.float32),30)/HF;uf=np.interp((np.arange(W)+.5)/W,(np.arange(ka.shape[1])+.5)/ka.shape[1],uf).astype(np.float32)
kv=np.asarray(Image.fromarray(ka).resize((W,SH),Image.LANCZOS)).clip(0,1);YS=int(uf.max()*SH-OY)+6;y=(np.arange(YS)+.5+OY)/SH;gk=1-np.vstack([kv,np.ones((40,W),np.float32)])[int(OY):int(OY)+YS]
HR=np.load('z/harita_s.npy').astype(np.float32);HM,WM,_=HR.shape;EM=.36;FOV=.80;SE=2.3
E=uf[None]-y[:,None];MK=(E>.012)&(gk>.01);e=E[MK];ax=np.broadcast_to((np.arange(W)+.5)/W-.5,E.shape)[MK]/FOV;ey=np.tan(e*.5/FOV*SE).astype(np.float32);zk=1.12/ey;GKM=gk[MK]
vv=(1-e/EM)*HM-.5;v0=np.clip(np.floor(vv).astype(int),0,HM-2);fv=np.clip(vv-v0,0,1).astype(np.float32)[:,None];pus=np.clip((zk-4.5)/9,0,.62)[:,None].astype(np.float32);un=np.sqrt(ax*ax+ey*ey+1);kose=ax/un,ey/un,1/un
# bulut renkleri: g güneş yanında, g2 uzağında, a gökten, z yerden; k: ışığın geldiği kanal ağırlıkları
P=dict(safak=((232,108,96),(118,62,112),(34,40,88),(52,42,82),(0,1,0)),dogus=((372,238,142),(226,150,150),(88,104,156),(112,104,138),(0,1,0)),kusluk=((318,270,200),(206,196,196),(104,124,166),(122,130,150),(0,.35,.65)),gunduz=((236,232,222),(196,202,212),(112,132,168),(122,136,158),(0,0,1)),
 ikindi=((326,258,170),(212,186,172),(98,114,156),(124,122,136),(.35,0,.65)),batim=((430,196,82),(214,92,96),(54,54,112),(84,58,98),(1,0,0)),alaca=((206,78,74),(92,44,88),(19,23,58),(32,27,58),(1,0,0)),aksam=((112,70,92),(54,46,82),(15,22,49),(23,25,50),(.7,0,.3)),seher=((116,78,96),(58,52,88),(17,25,54),(26,29,55),(0,.7,.3)),gece=((84,112,162),(44,60,96),(12,18,40),(17,24,44),(0,0,1)))
P={k:[np.array(q,np.float32) for q in v] for k,v in P.items()}
GEC=dict(gece=1,seher=1,aksam=1,alaca=.8,safak=.8,batim=.35,dogus=.15)
AKS=[(24,'gunduz'),(12,'ikindi'),(3.5,'batim'),(-5,'alaca'),(-9.5,'aksam'),(-15,'gece')];SAB=[(24,'gunduz'),(12,'kusluk'),(3,'dogus'),(-4,'safak'),(-10,'seher'),(-16.5,'gece')]
def gunY(t):
    r=math.pi/180;d=t/86400+2440587.5-2451545;g=(357.529+.98560028*d)*r;q=280.459+.98564736*d;L=(q+1.915*math.sin(g)+.02*math.sin(2*g))*r;ee=(23.439-3.6e-7*d)*r;ra=math.atan2(math.cos(ee)*math.sin(L),math.cos(L));de=math.asin(math.sin(ee)*math.sin(L));h=((18.697374558+24.06570982441908*d)*15+32.86)*r-ra;f=39.93*r
    return math.asin(math.sin(f)*math.sin(de)+math.cos(f)*math.cos(de)*math.cos(h))/r
G0=datetime(2026,12,28,tzinfo=timezone(timedelta(hours=3))).timestamp();_a=[gunY(G0+m*60) for m in range(1440)];DG,BT=[m/60 for m in range(1,1440) if (_a[m]>-.833)!=(_a[m-1]>-.833)];OG=(DG+BT)/2
yy,xx=np.mgrid[0:YS,0:W].astype(np.float32);yN=((np.arange(Hv)+.5)/Hv).astype(np.float32)
AG,AB=[F(*[int(h[i:i+2],16) for i in(0,2,4)]) for h in('0a254a','06182e')];NG,NB=[F(*[int(h[i:i+2],16) for i in(0,2,4)]) for h in('050d24','04101f')]
hg=lambda c,g:(1-g*g)/(1+g*g-2*g*c)**1.5
# Güneşin yolu: doğudan batıya tek parça yay, yol boyunca eşit hız. Tepe noktası ekranın kendi gökyüzü payına göre.
import os
yum=lambda t:(lambda q:q*q*(3-2*q))(min(1,max(0,t)))
YN=float(os.environ.get('YN','2.3'));TEPE=float(os.environ.get('TEPE','8'));UFO=float(uf[W//2-40:W//2+40].mean()*SH-OY)/B
_t=np.linspace(0,math.pi/2,4001);_yx=.298*1280*np.cos(_t)**(2/YN);_yh=-9+(UFO-TEPE+9)*np.sin(_t)**(2/YN);_yl=np.r_[0,np.cumsum(np.hypot(np.diff(_yx),np.diff(_yh)))]
def yer(p,sag,top):   # güneşin ekrandaki yeri; p: -1 doğuş, 0 öğle, 1 batış
    ap=abs(p);l=(1-min(ap,1))*_yl[-1];x=.5+np.interp(l,_yl,_yx)/1280*(1 if sag else -1);h=np.interp(l,_yl,_yh)-max(0,ap-1)*_yl[-1]
    return x*W,(uf[min(W-1,int(x*W))]*SH-OY)*(1-yum(l/_yl[-1]))+UFO*B*yum(l/_yl[-1])+.004*SH-h*B
YT=max(YS,int(Hv*.27)+1)
KP=[]   # kar: yalnız dolu noktalar, ara konumlara da çizilir (akıcı)
for ks,(hx,hy_) in zip(KA,KH):
    h_,w_=ks.shape;iy,ix=np.nonzero(ks>.01);KP.append((iy.astype(np.float32),ix.astype(np.float32),ks[iy,ix],h_,w_,hx*2,hy_*2))
def karyag(im,sn):
    I=[];Q=[]
    for iy,ix,v,h_,w_,hx,hy_ in KP:
        y=(iy+sn*hy_)%h_;x=(ix+sn*hx)%w_
        for r in range(-1,Hv//h_+1):
            for c in range(-1,W//w_+1):
                Y=y+r*h_;X=x+c*w_;m=(Y>-1)&(Y<Hv)&(X>-1)&(X<W)
                if not m.any():continue
                Y,X,q=Y[m]+1,X[m]+1,v[m];y0,x0=Y.astype(int),X.astype(int);fy,fx=Y-y0,X-x0;t=y0*(W+2)+x0
                for dy,dx,w in((0,0,(1-fy)*(1-fx)),(0,1,(1-fy)*fx),(1,0,fy*(1-fx)),(1,1,fy*fx)):I.append(t+dy*(W+2)+dx);Q.append(q*w)
    I,k=np.unique(np.concatenate(I),return_inverse=True);q=np.minimum(np.bincount(k,np.concatenate(Q)),1).astype(np.float32);iy,ix=I//(W+2)-1,I%(W+2)-1;o=(iy>=0)&(iy<Hv)&(ix>=0)&(ix<W)&(q>.004);iy,ix,q=iy[o],ix[o],q[o][:,None];im[iy,ix]+=(252-im[iy,ix])*q;return im
OB={}
def durum(sa):
    al=gunY(G0+sa*3600);A=AKS if sa>OG else SAB;i=max(0,min(4,sum(al<k for k,_ in A)-1));w=min(1,max(0,(A[i][0]-al)/(A[i][0]-A[i+1][0])));a,b=A[i][1],A[i+1][1];return al,a,b,w,GEC.get(a,0)*(1-w)+GEC.get(b,0)*w
def yerki(sa):   # yer bölümü: yavaş değişir, birkaç karede bir yenilenir
    n=round(sa*900)
    if OB.get('n')!=n:
        al,a,b,w,g=durum(sa);im=S[a][YT:]*(1-w)+S[b][YT:]*w;sb=(np.interp(yN,[.60,.88,1],[0,.75,1])*(1-g)+np.interp(yN,[.64,.84,1],[0,.5,.85])*g).astype(np.float32)[YT:,None,None];im+=(AB*(1-g)+NB*g-im)*sb
        OB.update(n=n,im=im*(1-UI['gunduz'][1][YT:])+UI['gunduz'][0][YT:]*(1-g)+UI['gece'][0][YT:]*g)
    return OB['im']
def kare(sa,sn):   # sa: saat, sn: gerçek geçen saniye (bulut ve kar hızı)
    al,a,b,w,g=durum(sa);kr=lambda D:D[a]*(1-w)+D[b]*w;im=S[a][:YT]*(1-w)+S[b][:YT]*w;ust=im[:YS]
    u=((ax*zk-sn*.0125+3.1)/10*WM)%WM;u0=np.floor(u).astype(int);fu=(u-u0).astype(np.float32)[:,None];u1=(u0+1)%WM;u0%=WM;Bq=(HR[v0,u0]*(1-fu)+HR[v0,u1]*fu)*(1-fv)+(HR[v0+1,u0]*(1-fu)+HR[v0+1,u1]*fu)*fv
    ab=np.clip(Bq[:,5:6]*1.04-.02,0,1);T=np.ones((YS,W),np.float32);T[MK]=1-ab[:,0]*GKM;ay=0;cis=[];p=(sa-OG)/((BT-DG)/2)
    if al>-5:
        cx,cy=yer(p,sa<OG,0);k=min(1,max(0,al/11));cis.append((cx,cy,B*(12.5+3.*max(0,1-al/8)),F(255,214,140)*(1-k)+F(255,246,222)*k,F(255,249,222)*(1-k)+F(255,253,244)*k,yum((al+5)/3.5),.38+.22*(1-k),.30,.24,1))
    if al<-1:
        m=((sa-BT)%24)/(24-BT+DG);ay=min(1,(-1-al)/9);x=.258-.045*m;cx,cy=x*W,uf[int(x*W)]*SH-OY-(116-113*m)*B;l=min(1,max(0,(m-.8)/.2));cis.append((cx,cy,B*13.5,F(178,206,255),F(250,246,232)*(1-l)+F(255,226,180)*l,ay,.20,.10,.10,0))
    hal=np.zeros((YS,W),np.float32);cs2=[]
    for cx,cy,R,rn,cz,g_,h1,h0,h2,gu in cis:
        q=np.hypot(xx-cx,yy-cy);d=np.clip((R-q)/(1.6*B)+.5,0,1)
        dk=np.clip((R-np.hypot(xx-cx,yy-max(cy,R)))/(1.6*B)+.5,0,1);sd=float(dk.sum());Tm=float((T*dk).sum()/sd) if sd>1 else 0.;gr=float((gk*dk).sum()/sd) if sd>1 else 0.   # kadraja girmeden önce de ölçülür: sıçramaz
        ust+=(cz-ust)*(d*gk*g_)[...,None];hv=(np.exp(-(q/(R*3.2))**1.2)*(h0+h1*Tm)*gr**.45+np.exp(-(q/(R*9))**1.25)*(h2+.14*Tm*gu)*max(gr,.35)+np.exp(-(q/(R*1.9))**2)*.30*(1-Tm)*gu*gr)*g_;hal=np.maximum(hal,np.exp(-(q/(R*2.4))**2)*max(Tm,.8*gu)*gr*g_);cs2.append((hv,rn,q,R,cz,d,g_))
    # ışığın geldiği yer günün akışıyla sağdan sola kesintisiz kayar; gece ayın yanına geçer
    gun_=yer(max(-1,min(1,p)),sa<OG,0)[0]/W;aw=yum(ay);gx=gun_*(1-aw)+.243*aw;gax=(gx-.5)/FOV;yk=np.exp(-((ax-gax)/.34)**2-(ey/.55)**2)[:,None];g1,g2,aa,zz,kk=[kr({n:P[n][j] for n in(a,b)}) for j in range(5)]
    eh=math.radians(max(-3.,min(34.,al*1.6))*(1-aw)+22.*aw);sn_,cs_=math.sin(math.atan(gax)),math.cos(math.atan(gax));ca=kose[0]*sn_*math.cos(eh)+kose[1]*math.sin(eh)+kose[2]*cs_*math.cos(eh);fz=(.55*hg(ca,.62)*.55+.45*hg(ca,-.12))[:,None]
    C=(g1*yk+g2*(1-yk))*(Bq[:,:3]@kk)[:,None]*fz*.95+aa*Bq[:,3:4]+zz*Bq[:,4:5];C=C/np.maximum(Bq[:,5:6],1e-3);C=np.minimum(255*(1-np.exp(-C/255*1.15))/(1-math.exp(-1.15*1.12)),255)
    zem=ust[MK];C=C+(zem-C)*pus;ust[MK]=zem+(C-zem)*ab*GKM[:,None]
    for hv,rn,q,R,cz,d,g_ in cs2:   # ışıma bulutun da üstüne taşar; bulutun içinden sönük leke seçilir
        ust+=(255-ust)*(hv*gk)[...,None]*rn/255;ust+=(cz-ust)*(np.exp(-(q/(R*1.12))**3.2)*np.clip(1-T,0,1)*gk*.42*g_*np.clip(T*2+.35,0,1))[...,None]
    st=(np.interp(yN[:YT],[0,.13,.26],[.18,.08,0])*(1-g)+np.interp(yN[:YT],[0,.2],[.27,0])*g).astype(np.float32);s2=np.broadcast_to(st[:,None],(YT,W)).copy();s2[:YS]*=1-.92*hal;im+=(AG*(1-g)+NG*g-im)*s2[...,None]
    im=im*(1-UI['gunduz'][1][:YT])+UI['gunduz'][0][:YT]*(1-g)+UI['gece'][0][:YT]*g
    return karyag(np.vstack([im,yerki(sa)]),sn).clip(0,255),al
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',34)
ET={}
def yaz(sa,sn):
    o=kare(sa,sn)[0].astype(np.uint8);m=int(sa*60+.5)
    if ET.get('m')!=m:
        e=Image.new('RGBA',(200,80),(0,0,0,0));d=ImageDraw.Draw(e);d.rounded_rectangle((10,8,192,72),32,fill=(8,24,52,225),outline=(226,184,92,255),width=3);d.text((101,40),'%02d:%02d'%(m//60%24,m%60),font=ft,fill='#fff',anchor='mm');ET.update(m=m,e=np.asarray(e).astype(np.float32))
    e=ET['e'];r=o[632:712,1640:1840].astype(np.float32);q=e[...,3:]/255;o[632:712,1640:1840]=(r*(1-q)+e[...,:3]*q).astype(np.uint8);return Image.fromarray(o)
if __name__=='__main__':
    if sys.argv[1]=='resim':
        q=[float(x) for x in sys.argv[2:]];o=Image.new('RGB',(1868,435*((len(q)+1)//2)))
        for n,sa in enumerate(q):o.paste(yaz(sa,sa*4).resize((930,430),Image.LANCZOS),((n%2)*936,(n//2)*435))
        o.save('s.png')
    else:
        top,n,ilk,son,f=float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6];p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(W,Hv),'-r','60','-i','-','-c:v','libx264','-crf','22','-preset','fast','-pix_fmt','yuv420p',f],stdin=subprocess.PIPE)
        for i in range(ilk,son):p.stdin.write(np.asarray(yaz(top*i/n,i/60)).tobytes())
        p.stdin.close();p.wait()
