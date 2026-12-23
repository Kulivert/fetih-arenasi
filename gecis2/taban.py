# 1. adım: ışıktan bağımsız dünya katmanları -> k/*.npy.  python3 taban.py
import sys,json,numpy as np,time
sys.path.insert(0,'/home/user/fetih-arenasi/tools/harita');sys.argv=['x','.']
from harita import *
t0=time.time();D=np.load('dunya.npz');z,tr,rg,land0,B,k=[D[a] for a in('z','tr','rg','land','B','k')];k=float(k);x0,y0=B[0],B[1];HH,WW=z.shape;EX,M=7.5,1658.
land=np.where((EDT(tr<.5)/k<5)&(G(z,1.5)>6),1,land0).astype(np.float32);ow=np.load('il.npz')['ow'].astype(np.int16)
# renk sınırları: il sınırının girintileri yumuşatılır (kimse kimsenin içine girmez), ince bölge çizgileri de buna uydurulur
_g=np.stack([G((ow==i).astype(np.float32),15*k) for i in range(3)]);_n=np.argmax(_g,0).astype(np.int16)
_g=np.stack([G((_n==i).astype(np.float32),6*k) for i in range(3)]);ow=np.where(ow>=0,np.argmax(_g,0),-1).astype(np.int16)
_maj=np.array([np.bincount(ow[(rg==r)&(ow>=0)],minlength=3).argmax() if ((rg==r)&(ow>=0)).any() else -1 for r in range(int(rg.max())+1)]);rg=rg.copy()
for i in range(3):
    ok=(ow==i)&(rg>=0);ok[ok]=_maj[rg[ok]]==i;ix=EDT(~ok,return_distances=False,return_indices=True);q=(ow==i)&~ok;rg[q]=rg[ix[0][q],ix[1][q]]

hz=np.maximum(z,0)*land;deniz_=1-land
d=EDT(land<.5)/k;dep=np.clip(-G(z,3*k),0,2600);t=np.clip(.5*(1-np.exp(-d/24))+.5*(dep/2200)**.7,0,1)
sea=ramp(t,[(0,'#4fc3c0'),(.08,'#2ba0b2'),(.28,'#17749b'),(.6,'#0f5080'),(1,'#0a3560')])
for a,w,o in((1.6,.55,.42),(4.6,.7,.20)):sea=mix(sea,np.array([214,244,240],np.float32),np.exp(-((d-a)/w)**2)*o)
ik=iklim(z.shape,(x0,y0),k,z,deniz_)
kuru=ramp(hz,[(0,'#d3b872'),(500,'#d9ba74'),(1000,'#d2aa68'),(1600,'#bf9058'),(2300,'#9f7a57'),(2900,'#b7a594'),(3300,'#fbf8f2')])
yes=ramp(hz,[(0,'#86b552'),(500,'#6fa047'),(1100,'#548a41'),(1700,'#64864b'),(2300,'#878660'),(2800,'#b9ae99'),(3200,'#fbf8f2')])
c=mix(kuru,yes,ik);c=c+(nz(z.shape,[(1.1,.5),(3.5,.5)])*4.5)[...,None]
gl=goller(z,k,120)*land;c=golciz(c,gl,k)
g=c.mean(-1,keepdims=True);nb=(c*.5+g*.5)*np.array([.56,.62,.64],np.float32)+np.array([10,18,26],np.float32);c=mix(nb,c,tr)
rr=np.pad(rg,1,mode='edge');oo=np.pad(ow,1,mode='edge');sin=np.zeros(rg.shape,bool);osin=np.zeros(rg.shape,bool)
for a,b in((0,1),(1,0),(0,-1),(-1,0)):
    q=rr[1+a:HH+1+a,1+b:WW+1+b];sin|=(q!=rg)&(q>=0)&(rg>=0);p=oo[1+a:HH+1+a,1+b:WW+1+b];osin|=(p!=ow)&(ow>=0)
e1=EDT(~sin)/k;e2=EDT(~osin)/k;et=EDT(tr>.5)/k
sh=G(np.roll(tr,(int(5*k),int(4*k)),(0,1)),5*k)*(1-tr);sea=sea*(1-.55*sh[...,None])
hy=np.where(land>.5,np.maximum(hz,0)*EX/M,0);hy=.45*G(hy,1.2)+.55*G(hy,3.2);hh=np.where(gl>.5,G(hz,2),hz)
for n,v in dict(c=c,sea=sea,ow=ow.astype(np.int8),e1=e1,e2=e2,et=et,sh=sh,hy=hy,hh=hh,gl=gl,tr=tr,land=land).items():np.save('k/%s.npy'%n,v if n=='ow' else v.astype(np.float32))
json.dump(dict(x0=int(x0),y0=int(y0),k=k),open('k/b.json','w'));print('taban',round(time.time()-t0,1))
