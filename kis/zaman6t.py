# günün vakitlerine göre karlı menü sahnesi: python3 zaman.py VAKİT ÖLÇEK
import sys,json,numpy as np,time
A=sys.argv[1:];sys.path.insert(0,'/home/user/fetih-arenasi/tools/harita');sys.argv=['x','.']
from harita import *
ad=A[0];ss=float(A[1]) if len(A)>1 else 1;W=int(2048*ss);Hh=W//2;t0=time.time();F=lambda *v:np.array(v,np.float32)
a=lambda n:np.load('k/%s.npy'%n);B=json.load(open('k/b.json'));x0,y0,k=B['x0'],B['y0'],B['k'];EX,M=7.5,1658.
# az: ışığın geldiği yön, alt: yükseklik, g: güneş rengi, o: gökten gelen ışık, gx: ufuktaki güneş, sk: gökyüzü, uf: ufuk pusu, par: parıltı, sis, isik: şehir, yl: yıldız
V=dict(
 safak=dict(az=72,alt=9,g=(.62,.40,.46),o=(.22,.27,.52),gx=.80,gy=None,sk=['#0a1233','#1c2a63','#46417f','#94608f','#e08a86','#ffbd8c'],pus=((104,84,142),(255,164,122)),par=((255,170,130),.55),sis=.55,isik=1.15,yl=.40,bul=('#2c3468','#5c4a82','#c4718a','#ff9f86'),dn=(.42,.44,.68),ko=.07),
 dogus=dict(az=70,alt=12,g=(1.72,1.06,.62),o=(.30,.37,.66),gx=.80,gy=.030,sk=['#1f4488','#4a6fb2','#8f94c4','#dba7ae','#ffc792','#ffe6b0'],pus=((176,150,176),(255,204,140)),par=((255,206,140),1.25),sis=.50,isik=.05,yl=0,bul=('#6d7fb8','#b490b8','#f3a99a','#ffd09a'),dn=(.86,.84,.98),ko=0),
 kusluk=dict(az=66,alt=20,g=(1.36,1.06,.76),o=(.30,.39,.64),gx=.76,gy=.09,sk=['#184c98','#3c7dc0','#84b0d8','#c6d3da','#ecdfc2','#f8ecce'],pus=((186,190,204),(248,226,184)),par=((255,232,186),.95),sis=.30,isik=0,yl=0,bul=('#dfeaf6','#eaf0f7','#f3f4f4','#f7efe2'),dn=(.96,.95,.99),ko=0),
 ikindi=dict(az=292,alt=19,g=(1.42,1.05,.70),o=(.30,.37,.62),gx=.25,gy=.09,sk=['#1a4b92','#4079b8','#86a8cc','#cbc9c6','#efd4a6','#fae2b2'],pus=((184,174,182),(250,214,162)),par=((255,222,160),1.0),sis=.14,isik=0,yl=0,bul=('#dfeaf6','#eaf0f7','#f3f4f4','#f7efe2'),dn=(.96,.92,.93),ko=0),
 gunduz=dict(az=300,alt=30,g=(1.06,.96,.82),o=(.30,.40,.63),gx=.22,gy=None,sk=['#14509c','#2f7ac4','#5f9fd9','#9cc6e6','#cfe0ea','#eef0e6'],pus=((184,200,216),(236,226,206)),par=((235,240,245),.55),sis=.10,isik=0,yl=0,bul=('#dfeaf6','#eaf0f7','#f3f4f4','#f7efe2'),dn=(1,1,1),ko=0),
 batim=dict(az=286,alt=10,g=(1.78,.98,.50),o=(.32,.33,.62),gx=.21,gy=.026,sk=['#1c2f74','#4a4d9a','#8f619f','#dc7072','#ff9a55','#ffd382'],pus=((160,104,136),(255,170,96)),par=((255,170,90),1.45),sis=.22,isik=.32,yl=0,bul=('#4e5296','#9a6298','#ee7a6c','#ffb468'),dn=(.80,.72,.92),ko=0),
 alaca=dict(az=284,alt=9,g=(.52,.29,.33),o=(.145,.185,.39),gx=.21,gy=None,sk=['#070f2e','#142156','#33336f','#6e4a82','#c4647a','#ff9a6a'],pus=((74,66,124),(244,130,104)),par=((255,140,105),.50),sis=.18,isik=1.6,yl=.55,bul=('#1d2656','#453c74','#9c5480','#f08070'),dn=(.32,.34,.56),ko=.03),
 aksam=dict(az=284,alt=9,g=(.27,.21,.34),o=(.088,.122,.275),gx=.21,gy=None,sk=['#050b24','#0b1840','#1a2a5a','#36406c','#6c5876','#a97a78'],pus=((54,62,108),(146,102,114)),par=((225,150,135),.34),sis=.15,isik=1.8,yl=.78,bul=('#16214a','#30335f','#5a4a72','#9a6a78'),dn=(.25,.30,.50),ko=.026),
 seher=dict(az=72,alt=9,g=(.26,.22,.36),o=(.092,.128,.285),gx=.80,gy=None,sk=['#060c26','#0e1c46','#20305f','#404870','#74627c','#b0868a'],pus=((60,68,114),(150,112,124)),par=((225,160,150),.34),sis=.34,isik=1.65,yl=.70,bul=('#16214a','#30335f','#5a4a72','#9a6a78'),dn=(.27,.32,.52),ko=.035),
 gece=dict(az=305,alt=34,g=(.20,.27,.47),o=(.050,.076,.185),gx=.243,gy=None,sk=['#040a20','#081433','#0e2049','#183058','#294669','#3a5a7c'],pus=((38,58,96),(66,92,132)),par=((150,185,235),.42),sis=.12,isik=1.9,yl=1.,bul=('#101c40','#1a2b54','#2b4470','#3f5e88'),dn=(.20,.27,.46),ko=.022))[ad]
c,ow,e1,e2,et,gl,tr,land,hh,sh=[a(n) for n in('c','ow','e1','e2','et','gl','tr','land','hh','sh')];HH,WW=tr.shape
from scipy.ndimage import distance_transform_edt as _E
_yk=(np.arange(HH)/k+y0)[:,None];_xk=(np.arange(WW)/k+x0)[None];_h=482+9*np.sin(_yk/21.)+5*np.sin(_yk/8.+1);ow=ow.copy();ow[(ow==1)&(_xk<_h)]=0;ow[ow==1]=2
_s=np.zeros(ow.shape,bool);_s[:,1:]|=(ow[:,1:]!=ow[:,:-1])&(ow[:,1:]>=0)&(ow[:,:-1]>=0);_s[1:]|=(ow[1:]!=ow[:-1])&(ow[1:]>=0)&(ow[:-1]>=0);_kiyi=np.exp(-(et/.7)**2)
_o2=np.minimum(_E(~_s)/k,np.where(tr>.5,et,99));e2=_o2.astype(np.float32);e1=np.full_like(e1,99)
# ---- komşu ülkeler: gerçek arazi rengi, belirgin kabartma, nehirler ----
import os
_yk=(np.arange(HH)/k+y0)[:,None].astype(np.float32);_xk=(np.arange(WW)/k+x0)[None].astype(np.float32);ntr=1-tr
if os.path.exists('k/komsu.npz'):_K=np.load('k/komsu.npz');cn,hN,neh,yml=[_K[q].astype(np.float32) for q in('cn','hN','neh','yml')]
else:
    hz=np.maximum(np.load('/tmp/claude-0/s/974029130000/scratchpad/menu2/dunya.npz')['z'],0).astype(np.float32)*land;tp_=hz-G(hz,16);A_=np.load('nehir_a.npy');A_=np.asarray(Image.fromarray(A_).resize((WW,HH),Image.NEAREST));la_=np.log10(A_+1)
    kal=np.clip((la_-3.55)/1.75,0,1);neh=np.zeros((HH,WW),np.float32)
    for e_,g_ in((3.55,.62),(4.1,.85),(4.7,1.15),(5.1,1.5)):q=G((la_>e_).astype(np.float32),g_);neh=np.maximum(neh,np.clip(q*(1.5+g_*1.9),0,1)*(.62+.38*(e_>4)))
    vad=np.clip(G((la_>3.9).astype(np.float32),5)*9,0,1)                                   # büyük nehirlerin yeşil, sulanan kıyısı
    ik=iklim(hz.shape,(x0,y0),k,hz,1-land);kz=np.clip((60-_yk)/260,0,1);ik=np.clip(ik+kz*.55+np.clip(-tp_/90,0,.45)*(1-kz)+vad*.75*(1-kz*.5)+np.clip((hz-900)/900,0,1)*.18,0,1)
    ku=ramp(hz,[(0,'#c9ad74'),(250,'#cdb07a'),(600,'#c4a066'),(1000,'#b48c57'),(1600,'#9c774f'),(2300,'#857062'),(3000,'#a89c94')]);ye=ramp(hz,[(0,'#7f9f5b'),(300,'#6c9150'),(800,'#567d44'),(1400,'#54734a'),(2100,'#737560'),(2800,'#a09a90')])
    cn=mix(ku,ye,ik);yml=np.clip(tp_/70,-1,1)
    e_=np.abs(hz-G(hz,5));rel=G(e_,12);gu=np.clip(95/(rel+22)-.55,0,3.0)*(1+.9*np.clip((20-_yk)/160,0,1));hN=hz+(hz-G(hz,9))*gu                      # alçak yerlerde vadi ve sırtlar da seçilir
    np.savez('k/komsu.npz',cn=cn.astype(np.float16),hN=hN.astype(np.float32),neh=neh.astype(np.float16),yml=yml.astype(np.float16))
_g=cn.mean(-1,keepdims=True);cn=(cn*.80+_g*.20)*F(.80,.85,.87)+F(4,8,14);cn=cn*(1+.16*yml[...,None]);c=mix(c,cn,ntr*land)
RN={'b':((22,52,120),(58,128,228),(176,214,250)),'g':((22,70,34),(92,166,74),(214,232,160)),'r':((104,22,26),(212,62,54),(250,178,148))}
tint=np.zeros(c.shape,np.float32);q=np.clip(c.mean(-1)/255,0,1)[...,None]
for j,n in enumerate('bgr'):
    a_,b_,c_=[np.array(v,np.float32) for v in RN[n]];v=np.where(q<.55,a_+(b_-a_)*(q/.55),b_+(c_-b_)*((q-.55)/.45));tint[ow==j]=v[ow==j]
c=mix(c,tint,np.where(ow>=0,.60+.26*np.exp(-e2/9),0)*tr*(1-gl*.9))
# kar
rk=np.random.default_rng(5);nn=lambda s:(lambda q:q/q.std())(G(rk.standard_normal(tr.shape).astype(np.float32),s));xk=(np.arange(WW)/k+x0)[None];yk=(np.arange(HH)/k+y0)[:,None]
v=hh+(hh-G(hh,11))*1.15-(1330+yk*.55+np.clip((xk-560)/300,0,1)*430)+(nn(1.1)*.35+nn(3)*.4+nn(24)*.6)*110;v=v+ntr*(np.clip(-yk,0,700)*1.05+170+np.clip(yml,0,1)*120);KAR=G(np.clip(1/(1+np.exp(-v/70)),0,1)*(1-gl)*(land>.5),.6)*(1-np.exp(-(e2/1.0)**2)*tr*.9)
_o=np.clip((-yk-70)/190,0,1)*np.clip(.66+nn(16)*.30+nn(4)*.14+yml*.34,0,1)*ntr*land*(1-gl);KAR=np.maximum(KAR,_o*.80);sn=F(240,245,255);ht=np.zeros(c.shape,np.float32)+1
for j,t_ in enumerate(((.86,.94,1.10),(.95,1.04,.95),(1.09,.96,.93))):ht[ow==j]=t_
c=mix(c,sn*(1+(ht-1)*.8),KAR*.96);c=mix(c,F(38,96,132),neh*ntr*land*.86)
# ışık ve düşen gölge
AZ,ALT=np.radians(V['az']),np.radians(V['alt']);L=np.array([np.sin(AZ)*np.cos(ALT),-np.cos(AZ)*np.cos(ALT),np.sin(ALT)])
def lam(q,ex):gy,gx=np.gradient(q*ex/(M/k));n=np.sqrt(gx*gx+gy*gy+1);return (-gx*L[0]-gy*L[1]+L[2])/n
s1=(.5*lam(G(hh,.7),3.4)+.5*lam(G(hh,2.6),6.5))/np.sin(max(ALT,np.radians(17)));sN=(.5*lam(G(hN,.7),4.6)+.5*lam(G(hN,2.4),8.2))/np.sin(max(ALT,np.radians(17)));s1=s1*tr+sN*ntr
dx,dy=np.sin(AZ),-np.cos(AZ);q=(G(hh,1.0)*EX/M*k)[::2,::2];tp=np.full_like(q,-1e9)
for n in range(1,46):tp=np.maximum(tp,np.roll(q,(-int(round(dy*n)),-int(round(dx*n))),(0,1))-np.tan(ALT)*2*n)
gol=G(np.clip((tp-q)/2.2,0,1),.8);gol=np.asarray(Image.fromarray(gol.astype(np.float32)).resize((WW,HH),Image.BILINEAR))
isk=np.clip(s1,0,2.1)*(1-gol*.70);isk=np.where(tr>.5,isk,1+(isk-1)*.98);oy=np.clip(1+(G(hh,1.2)-G(hh,7))/420,.72,1.18)   # vadiler gökten daha az ışık alır
g_,o_=F(*V['g']),F(*V['o']);la=c*(g_*np.clip(isk,0,1.75)[...,None]*(.80-.20*KAR[...,None])+(o_*(.92+.22*KAR[...,None])+V['ko'])*oy[...,None])
cz=F(1,1,1) if ad in('gunduz','dogus') else F(*V['dn'])*.5+.5;pr_=.55 if ad in('gece','alaca','safak','aksam','seher') else 1.
li=np.exp(-(e1/.75)**2)*.62*tr*np.clip((e2-3)/6,0,1)*(1-KAR*.5)*pr_;lo=np.exp(-(e2/.9)**2)*tr*(.9 if pr_<1 else 1);ha=np.exp(-e2/2.6)*tr
la=mix(la,F(255,236,178)*cz,np.clip(li,0,1));la=la+ha[...,None]*F(120,88,34)*.8*pr_;la=mix(la,F(255,240,190)*cz,np.clip(lo,0,1)*.95);la=mix(la,F(255,244,206)*cz,np.exp(-(et/.7)**2)*tr*.65*pr_);la=la*(1-.5*sh[...,None])
# vadi sisi: alçak ve düz yerde, ince
if V['sis']>.15:
    fg=(1-.45*ntr)*np.clip((520-G(hh,9))/520,0,1)*np.clip(.55+nn(20)*.32+nn(60)*.25,0,1)*land*V['sis']*.42;la=mix(la,F(*V['pus'][1])*.42+F(*V['pus'][0])*.58,fg)
dun=mix(a('sea')*F(*V['dn'])*F(.92,.92,.98),la,land).astype(np.float32);print('dünya',round(time.time()-t0,1),flush=True)
# kamera: menü sahnesiyle aynı
CX,CY,CZ,FO,V0,RC,RX,DC=508.,1090.,520.,.80,-.39,1500.,6500.,900.;f=FO*W;uf=V0*Hh;hy=a('hy');hy=hy*(1+.30*(1-G(tr,14*k)));DUS=lambda X,s:np.maximum(s-DC,0)**2/(2*RC)+(X-CX)**2/(2*RX)*np.clip((s-600)/600,0,1.4)
al2=lambda q,X,Y:map_coordinates(q,[(Y-y0)*k-.5,(X-x0)*k-.5],order=1,mode='nearest')
SN=max(60.,CZ*FO*2/(1-V0)*.5);SF=1700.;st=(1/np.linspace(1/SN,1/SF,int(2600*max(ss,.7)))).astype(np.float32);u=(np.arange(W)+.5-W/2)/f;X=CX+u[None]*st[:,None];Y=np.repeat((CY-st)[:,None],W,1)
mn=np.minimum.accumulate(uf+(CZ-al2(hy,X,Y).astype(np.float32)+DUS(X,st[:,None]))/st[:,None]*f,0);rows=np.arange(Hh)+.5;DI=np.full((Hh,W),np.nan,np.float32);ns=len(st)
for i in range(W):
    q=-mn[:,i];j=np.searchsorted(q,-rows);ok=(j<ns)&(j>0);jj=j[ok];a0,a1=q[jj-1],q[jj];fr=np.clip((-rows[ok]-a0)/np.maximum(a1-a0,1e-6),0,1);col=np.full(Hh,np.nan);col[ok]=st[jj-1]*(1-fr)+st[jj]*fr;col[j==0]=st[0];DI[:,i]=col
gor=~np.isnan(DI);dd=np.where(gor,DI,SF);UFS=mn[-1];UFK=UFS/Hh;UF=float(UFK[W//2]);PX=CX+u[None]*dd;PY=CY-dd
im=np.stack([al2(dun[...,q],PX,PY) for q in range(3)],-1);denz=al2(1-land,PX,PY).astype(np.float32);yy,xx=np.mgrid[0:Hh,0:W].astype(np.float32);xx=(xx+.5)/W;yy=(yy+.5)/Hh
# deniz: ışık yolu
GX=V['gx'];U=np.clip(yy-UF,0,1);r2=np.random.default_rng(4);da=np.zeros((Hh,W),np.float32)
for s_,w_ in((.9,.6),(2.2,.4)):q=G(r2.standard_normal((Hh,W)).astype(np.float32),(s_*.55*ss,s_*2.6*ss));da+=w_*q/q.std()
pc,pg=F(*V['par'][0]),V['par'][1];gk=lambda w0,w1,e:np.exp(-((xx-GX)/(w0+w1*U))**2)*np.exp(-U*e)
im=im+(denz*np.clip(da*.55-.22,0,1.6)*gk(.09,.34,3.0))[...,None]*pc*pg*1.15;im=mix(im,pc,denz*gk(.13,.42,3.4)*min(.42,.30*pg));im=im+(denz*np.clip(da-1.1,0,1)*.16)[...,None]*F(200,230,240)*F(*V['dn'])
# gökyüzü
yv=np.clip(yy/UF,0,1);sk=ramp(yv,list(zip((0,.30,.52,.72,.88,1),V['sk'])));ya=np.abs(xx-GX)
if ad not in('gunduz','gece'):   # güneşin karşı yanı daha serin ve koyu
    k2=np.clip((ya-.25)/.65,0,1)[...,None]*np.clip((yv-.25)/.5,0,1)[...,None];sk=sk*(1-k2*.52)+F(*V['pus'][0])*k2*.46
    sk=mix(sk,F(*V['pus'][1]),np.exp(-((xx-GX)/.34)**2-((yy-UF)/.13)**2)*.62)
def fb(sx,sy,sd):
    r=np.random.default_rng(sd);o=np.zeros((Hh,W),np.float32)
    for q_,w in((1,.5),(.5,.28),(.25,.15),(.12,.09),(.06,.05)):q=G(r.standard_normal((Hh,W)).astype(np.float32),(sy*q_*Hh,sx*q_*Hh));o+=w*q/q.std()
    return o/.61
if V['yl']>0:
    r=np.random.default_rng(11);S=np.zeros((Hh,W),np.float32);S3=np.zeros((Hh,W,3),np.float32);mw=np.exp(-((yy-.02-.30*(xx-.55))/.075)**2)*(yy<UF);n=int(2600)
    X_=r.random(n);Y_=r.random(n)**1.1*UF;pm=.35+.65*np.exp(-((Y_-.02-.30*(X_-.55))/.08)**2);kp=r.random(n)<pm;X_,Y_=X_[kp],Y_[kp]
    for x,y in zip(X_,Y_):
        m=.10+.95*r.random()**7;i,j=int(y*Hh),int(x*W);t_=r.random();S3[i,j]+=m*(F(.78,.88,1.15) if t_<.55 else F(1.1,1.0,.82) if t_>.85 else F(1,1,1))
    st3=np.stack([G(S3[...,q],.62*ss)*3.6*ss*ss+G(S3[...,q],1.9*ss)*3.2*ss*ss for q in range(3)],-1);so=np.clip((1-yv)/.55,0,1)[...,None]*V['yl'];sk=sk+st3*so*235
    sk=sk+(mw*np.clip(.55+.5*fb(.05,.035,9),0,1.4)*np.clip((1-yv)/.6,0,1)*V['yl']**2*26)[...,None]*F(.72,.82,1.15)
b=fb(.20,.022,11)+.35*fb(.5,.05,5);bo=np.clip((b-.42)*.80,0,1)*np.clip((yv-.12)/.35,0,1)*np.clip((1-yv)/.08,0,1);alt=np.clip((np.roll(b,-int(.012*Hh),0)-b)*1.7+.45,0,1);bu=ramp(yv,list(zip((0,.45,.75,1),V['bul'])));yk_=np.exp(-(ya/.40)**2)[...,None]
pass
if V['gy']:
    gy=UF-V['gy'];ds=lambda p,q:((xx-GX)/p)**2+((yy-gy)/q)**2;sk=mix(sk,F(255,222,150) if ad=='dogus' else F(255,186,104),np.exp(-ds(.13,.13))*(.42 if V['gy']<.05 else .0));pass
if ad=='gece':   # ay
    mx,my,R=.243*W,.182*Hh,25*ss;q=np.hypot(xx*W-mx,yy*Hh-my);le=G(np.random.default_rng(6).standard_normal((Hh,W)).astype(np.float32),6*ss);le/=le.std();ku=np.clip(1-.10*np.clip(le-.1,0,2)-.16*np.clip(q/R,0,1)**5,0,1)
    sk=sk+(np.exp(-(q/(95*ss))**1.0)*0+np.exp(-(q/(34*ss))**1.4)*0)[...,None]*F(.70,.84,1.08);sk=mix(sk,F(1,1,1),np.clip(R+.6-q,0,1)*0);pass
# pus
p=np.clip((dd-1060)/640,0,1)**1.35*.80;hz_=mix(np.broadcast_to(F(*V['pus'][0]),im.shape),F(*V['pus'][1]),np.exp(-((xx-GX)/.34)**2)*.9);im=mix(im,hz_,p*.90);ka=np.clip(rows[:,None]-UFS[None]+.5,0,1).astype(np.float32)[...,None]*gor[...,None]
if V['gy']:im=im+(np.exp(-((xx-GX)/.26)**2)*np.exp(-U*6)*.34)[...,None]*F(*V['pus'][1])*ka
im=im*ka+sk*(1-ka);kn=np.exp(-((yy-UFK[None])/.012)**2);im=mix(im,hz_*1.04,kn*.55)
# ton
im=np.clip(im,0,420);im=255*(1-np.exp(-im/255*1.32))/(1-np.exp(-1.32*1.10));l=im.mean(-1,keepdims=True);im=l+(im-l)*1.14;vg=np.clip(((xx-.5)/.62)**2+((yy-.45)/.80)**2-.42,0,1);im=np.clip(im*(1-.5*vg[...,None]),0,255)
np.savez('z6/yok_takim.npz',im=im.astype(np.float16),dd=dd.astype(np.float32),ka=ka[...,0].astype(np.float16),UF=UF,i=V['isik']);print(ad,round(time.time()-t0,1))
