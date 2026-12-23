# 2. adım: üç boyutlu sahne. python3 sahne.py ÇIKTI [ölçek]
import sys,json,numpy as np,time
sys.path.insert(0,'/home/user/fetih-arenasi/tools/harita');A=sys.argv[1:];sys.argv=['x','.']
from harita import *
t0=time.time();D=np.load('dunya.npz');z,tr,rg,land,B,k=[D[a] for a in('z','tr','rg','land','B','k')];k=float(k);x0,y0=B[0],B[1];land=np.where((EDT(tr<.5)/k<5)&(G(z,1.5)>6),1,land).astype(np.float32);HH,WW=z.shape
OW,OH=2048,1024;
# ---- renk katmanı (dünya) ----
hz=np.maximum(z,0)*land;deniz_=1-land
d=EDT(land<.5)/k;dep=np.clip(-G(z,3*k),0,2600);t=np.clip(.5*(1-np.exp(-d/24))+.5*(dep/2200)**.7,0,1)
sea=ramp(t,[(0,'#4fc3c0'),(.08,'#2ba0b2'),(.28,'#17749b'),(.6,'#0f5080'),(1,'#0a3560')])
ds=EDT(land>.5)/k
for a,w,o in((1.6,.55,.42),(4.6,.7,.20)):sea=mix(sea,np.array([214,244,240],np.float32),np.exp(-((d-a)/w)**2)*o)
ik=iklim(z.shape,(x0,y0),k,z,deniz_)
kuru=ramp(hz,[(0,'#d3b872'),(500,'#d9ba74'),(1000,'#d2aa68'),(1600,'#bf9058'),(2300,'#9f7a57'),(2900,'#b7a594'),(3300,'#fbf8f2')])
yes=ramp(hz,[(0,'#86b552'),(500,'#6fa047'),(1100,'#548a41'),(1700,'#64864b'),(2300,'#878660'),(2800,'#b9ae99'),(3200,'#fbf8f2')])
c=mix(kuru,yes,ik);c=c+(nz(z.shape,[(1.1,.5),(3.5,.5)])*4.5)[...,None]
gl=goller(z,k,120)*land;c=golciz(c,gl,k)
# komşu ülkeler soluk ve soğuk
g=c.mean(-1,keepdims=True);nb=(c*.5+g*.5)*np.array([.56,.62,.64],np.float32)+np.array([10,18,26],np.float32);c=mix(nb,c,tr)
# ---- bölge renkleri ve sınırları (Türkiye) ----
R=json.load(open('bolge.json'));cx={}
for r in range(18):
    m=rg==r;yy,xx=np.nonzero(m[::4,::4]);cx[r]=(xx.mean()*4/k+x0,yy.mean()*4/k+y0)
RENK={'b':((16,40,104),(50,112,214),(170,206,250)),'g':((10,58,40),(48,146,84),(176,220,160)),'r':((84,18,28),(196,58,56),(246,176,150))}
sah={r:('b' if cx[r][0]<330 else 'g' if cx[r][0]<655 else 'r') for r in cx};sah[15]='r'  # DA Batı: kırmızı kalenin altı
print({R['R'][r]['n']:(sah[r],[int(v) for v in cx[r]]) for r in cx})
rr=np.pad(rg,1,mode='edge');sin=np.zeros(rg.shape,bool);osin=np.zeros(rg.shape,bool);LUT=np.array([{'b':0,'g':1,'r':2}[sah[r]] for r in range(18)]+[-1]);ow=LUT[rg];oo=np.pad(ow,1,mode='edge')
for a,b in((0,1),(1,0),(0,-1),(-1,0)):
    q=rr[1+a:HH+1+a,1+b:WW+1+b];sin|=(q!=rg)&(q>=0)&(rg>=0);p=oo[1+a:HH+1+a,1+b:WW+1+b];osin|=(p!=ow)&(ow>=0)
e1=EDT(~sin)/k;e2=EDT(~osin)/k
tint=np.zeros(c.shape,np.float32)
lm=np.clip(c.mean(-1),0,255)
for i,n in enumerate('bgr'):
    a_,b_,c_=[np.array(v,np.float32) for v in RENK[n]];q=np.clip(lm/255,0,1)[...,None];v=np.where(q<.55,a_+(b_-a_)*(q/.55),b_+(c_-b_)*((q-.55)/.45));tint[ow==i]=v[ow==i]
ic=.60+.26*np.exp(-e2/9);lum=c.mean(-1,keepdims=True)/158
c=mix(c,tint,np.where(ow>=0,ic,0)*tr*(1-gl*.9))
# ---- ışık: sol arkadan alçak güneş, yumuşak gölge ----
AZ,ALT=np.radians(float(A[1])),np.radians(float(A[2]));EX=7.5;M=1658.
def nrm(q,ex):
    gy,gx=np.gradient(q*ex/(M/k));n=np.sqrt(gx*gx+gy*gy+1);return -gx/n,-gy/n,1/n
L=np.array([np.sin(AZ)*np.cos(ALT),-np.cos(AZ)*np.cos(ALT),np.sin(ALT)])
def lam(q,ex):a,b,cc=nrm(q,ex);return a*L[0]+b*L[1]+cc*L[2]
hh=np.where(gl>.5,G(hz,2),hz);s1=.5*lam(G(hh,.7),3.4)+.5*lam(G(hh,2.6),6.5);s1=s1/np.sin(ALT)
# gölge düşürme: ışığa doğru adımla
hs=G(hh,1.0)*EX/M*k;top=np.full_like(hs,-1e9);dx,dy=np.sin(AZ),-np.cos(AZ)
from scipy.ndimage import shift as SH
q=hs[::2,::2];tp=np.full_like(q,-1e9)
for i in range(1,46):
    sx,sy=int(round(dx*i)),int(round(dy*i));w=np.roll(q,(-sy,-sx),(0,1))-np.tan(ALT)*2*np.hypot(sx,sy);tp=np.maximum(tp,w)
gol=np.clip((tp-q)/2.2,0,1);gol=G(gol,.8);gol=np.asarray(Image.fromarray(gol).resize((WW,HH),Image.BILINEAR))
isik=np.clip(s1,.0,2.1)*(1-gol*.62);isik=np.where(tr>.5,isik,1+(isik-1)*.8)
gun=np.array([1.32,.98,.66],np.float32);gok=np.array([.32,.40,.68],np.float32)
la=c*(gun*np.clip(isik,0,1.75)[...,None]*.80+gok*.42)
# sınır çizgileri: ince altın, sahipler arasında parlak
li=np.exp(-(e1/.75)**2)*.72*tr;lo=np.exp(-(e2/.9)**2)*tr;ha=np.exp(-e2/2.6)*tr
la=mix(la,np.array([255,214,128],np.float32),np.clip(li,0,1)*.8);la=la+ha[...,None]*np.array([120,88,34],np.float32)*.8;la=mix(la,np.array([255,222,140],np.float32),np.clip(lo,0,1)*.95)
# Türkiye'nin kıyı ve sınır kenarı
et=EDT(tr>.5)/k;la=mix(la,np.array([255,244,206],np.float32),np.exp(-(et/.7)**2)*tr*.65)
sh=G(np.roll(tr,(int(5*k),int(4*k)),(0,1)),5*k)*(1-tr);la=la*(1-.5*sh[...,None]);sea=sea*(1-.55*sh[...,None])
dun=mix(sea*np.array([.92,.92,.98],np.float32),la,land)
hy=np.where(land>.5,np.maximum(hz,0)*EX/M,0);hy=.45*G(hy,1.2)+.55*G(hy,3.2)
np.savez(A[0],dun=np.clip(dun,0,600).astype(np.float32),land=land.astype(np.float32),hy=hy.astype(np.float32),ow=ow.astype(np.int8),x0=x0,y0=y0,k=k);print('dünya',round(time.time()-t0,1))
