# Sancak: kıvrımlı kadife kumaş, dokuma desen, altın işleme kenar, püskül. Renk CSS'ten gelir.
# çıktı: ort.webp (gölge+ışık+desen+altın) ve mask.webp (kumaşın biçimi)
import numpy as np
from PIL import Image,ImageFilter
rng=np.random.default_rng(7);S=2
W,H=440*S,600*S;PX,PT=36*S,0;w=W-2*PX;tip=500*S;omuz=430*S
Y,X=np.mgrid[0:H,0:W].astype(np.float32);v=np.clip(Y/tip,0,1)
def gur(sh,k):
    a=Image.fromarray((rng.random(sh)*255).astype('u1')).filter(ImageFilter.GaussianBlur(k));a=np.asarray(a,dtype=np.float32);return (a-a.mean())/(a.std()+1e-6)
# kıvrım: aşağı indikçe belirginleşir
salin=(np.sin(v*5.1+.6)*5+np.sin(v*9.3)*2)*S*v
u=(X-PX-salin)/w
amp=.30+.70*v**.8;ph=.55*np.sin(v*3.0+.4)
def z(u):return amp*(.80*np.sin(2*np.pi*(1.75*u)+ph+3.3)+.24*np.sin(2*np.pi*3.7*u+1.7-ph*1.4)+.04*np.sin(2*np.pi*8.1*u+.8+2*v))
e=1e-3;zz=z(u);dz=(z(u+e)-z(u-e))/(2*e)
isik=-dz*.030+zz*.09
ub=u+.010*zz  # desen kıvrımla kayar
yb=omuz+(tip-omuz)*(1-np.abs(2*ub-1))**1.0+np.sin(u*2*np.pi*1.75+3.3)*4*S
d=np.minimum(np.minimum(ub*w,(1-ub)*w),(yb-Y)*.93)
ic=np.clip(d/1.3+.5,0,1)
# dokuma desen: sivri kemerli (çatma) örgü ve içinde palmet
p,q=112*S,150*S;xx=(ub*w-w/2);yy=Y+20*S
def orgu(xx,yy,k):
    c=np.cos(2*np.pi*yy/q);t=xx/p
    a=np.abs(((t-.25*c+.5)%1)-.5);b=np.abs(((t+.25*c+.5)%1)-.5)
    return np.clip(1-(np.minimum(a,b)*p-k)/1.6,0,1)
L1=np.maximum(orgu(xx,yy,2.2*S),0)
def motif(xx,yy):
    m=np.zeros_like(xx)
    for ox,oy in((0,0),(.5,.5)):
        gx=((xx/p+ox+.5)%1-.5)*p;gy=((yy/q+oy+.25+.0)%1-.5)*q
        gx/=S;gy/=S
        r=np.hypot(gx,gy*.82+3);th=np.arctan2(gx,-(gy*.82+3))
        lob=17+5.5*np.cos(5*th)*np.where(np.abs(th)<2.4,1,.25)+4*np.cos(th)
        m=np.maximum(m,np.clip((lob-r)/1.2+.5,0,1)*(1-np.clip((3-np.abs(r-lob*.62))/1.2+.5,0,1)*.9))
    return m
des=np.zeros_like(xx)
# altın işleme: kalın + ince çizgi, köşe
def cizgi(a,b):return np.clip((d-a*S)/1.2+.5,0,1)*np.clip((b*S-d)/1.2+.5,0,1)
al1=cizgi(9,17);al2=cizgi(22,24.4)
zin=(np.sin((ub*w+Y)*2*np.pi/(9*S))>.1)*cizgi(10.6,15.4)
sirma=np.maximum(al1,al2)
# püskül
tel=rng.random(W);boy=(24+6*tel)*S;dalt=(Y-yb)*.93
pus=np.clip(dalt/1.2+.5,0,1)*np.clip((boy[None,:]-dalt)/2+.5,0,1)*np.clip(np.minimum(ub,1-ub)*w/1.3+.5,0,1)
telg=.55+.45*np.sin(X*2*np.pi/(4.6*S)+tel[None,:]*1.2)
# renk katmanları
doku=gur((H,W),.7*S)*.006+gur((H,W),9*S)*.014
iplik=.5+.5*np.sin(Y*2*np.pi/(1.55*S));isk=isik+doku+(iplik-.5)*.03
ust=np.clip(1-Y/(70*S),0,1)**1.6*.42            # tepeden düşen gölge
rgb=np.zeros((H,W,3),np.float32);a=np.zeros((H,W),np.float32)
def ust_koy(c,al):
    global rgb,a
    c=np.broadcast_to(np.asarray(c,np.float32),(H,W,3));o=al+a*(1-al);rgb=np.where(o[...,None]>1e-6,(c*al[...,None]+rgb*(a*(1-al))[...,None])/np.maximum(o,1e-6)[...,None],0);a=o
sek=np.maximum(ic,pus)
g=Image.fromarray((sek*255).astype('u1')).filter(ImageFilter.GaussianBlur(13*S));g=np.asarray(g,dtype=np.float32)/255;g=np.vstack([np.repeat(g[:1],10*S,0),g[:-10*S]])
ust_koy([0,0,0],np.clip(g*.62,0,1)*(1-ic))
kar=np.clip(-isk*1.30+.08+ust+.14*v,0,.74)*ic;aci=np.clip(isk*.80-.06,0,.36)*ic
ust_koy([10,4,8],kar);ust_koy([255,226,196],aci)
ust_koy([0,0,0],des*.17*ic);ust_koy([255,240,220],des*np.clip(isk+.10,0,1)*.16*ic)
gd=np.array([[58,33,10],[150,98,34],[222,172,84],[255,236,178]],np.float32)
def altin(t):
    t=np.clip(t,0,.999)*3;i=t.astype(int);f=(t-i)[...,None];return gd[i]*(1-f)+gd[i+1]*f
G=altin(.52+isk*.95+zin*.17-(1-iplik)*.05-ust*.6-.05*v)
gol=np.clip((d-7*S)/1.5,0,1)*np.clip((27.5*S-d)/2.5,0,1)
ust_koy([20,6,4],gol*.30*ic);ust_koy(G,sirma*ic)
ust_koy(altin(.36+telg*.36+isk*.5-np.clip(dalt/(30*S),0,1)*.2),pus*(1-ic))
im=Image.fromarray(np.dstack([rgb,a*255]).clip(0,255).astype('u1'),'RGBA').resize((W//S*2//2*1,H//S),Image.LANCZOS) if 0 else Image.fromarray(np.dstack([rgb,a*255]).clip(0,255).astype('u1'),'RGBA')
im=im.resize((528,720),Image.LANCZOS);im.save('ort.webp',quality=66,method=6,alpha_quality=72)
m=Image.fromarray((ic*255).astype('u1')).resize((330,450),Image.LANCZOS);z0=Image.new('L',m.size,0);Image.merge('RGBA',(z0,z0,z0,m)).save('mask.webp',quality=60,method=6,alpha_quality=70)
# deneme: üç renk yan yana
o=Image.new('RGB',(660*3,900),(40,60,70));M=Image.fromarray((ic*255).astype('u1')).resize((660,900),Image.LANCZOS)
for k,c in enumerate([(168,34,38),(30,72,160),(26,112,58)]):
    o.paste(Image.new('RGB',(660,900),c),(k*660,0),M);o.paste(im.resize((660,900)),(k*660,0),im.resize((660,900)))
o.save('sancak-deneme.png')
import os;print(os.path.getsize('ort.webp'),os.path.getsize('mask.webp'))
