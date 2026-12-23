# giriş sahnesi kamerası. python3 kam.py ÇIKTI olcek CX CY CZ FO UFUK RC GX [dunya.npz]
import sys,json,numpy as np,time
A=sys.argv[1:];sys.argv=['x','.'];sys.path.insert(0,'/home/user/fetih-arenasi/tools/harita')
from harita import *
from PIL import ImageFilter
t0=time.time();D=np.load(A[9] if len(A)>9 else 'd1.npz');dun,land,hy,ow=D['dun'],D['land'],D['hy'],D['ow'];x0,y0,k=float(D['x0']),float(D['y0']),float(D['k'])
ss=float(A[1]);OW,OH=2048,1024;W,Hh=int(OW*ss),int(OH*ss);CX,CY,CZ,FO,V0,RC,GX=map(float,A[2:9]);RX,DC=5200.,700.
f=FO*W;DUS=lambda X,s:np.maximum(s-DC,0)**2/(2*RC)+(X-CX)**2/(2*RX)*np.clip((s-600)/600,0,1.4)
SN,SF=90.,1750.;st=1/np.linspace(1/SN,1/SF,int(3600*max(ss,.6)));u=(np.arange(W)+.5-W/2)/f;X=CX+u[None,:]*st[:,None];Y=np.repeat((CY-st)[:,None],W,1)
al2=lambda a,X,Y,o=1:map_coordinates(a,[(Y-y0)*k-.5,(X-x0)*k-.5],order=o,mode='nearest')
h=al2(hy,X,Y).astype(np.float32);rel=(CZ-h+DUS(X,st[:,None]))/st[:,None]*f;mn=np.minimum.accumulate(rel,0)
# ufuk V0 oranına otursun
uf=V0*Hh-float(np.median(mn[-1]));mn=mn+uf
rows=np.arange(Hh)+.5;DI=np.full((Hh,W),np.nan,np.float32);nstep=len(st)
for i in range(W):
    a=-mn[:,i];j=np.searchsorted(a,-rows);ok=(j<nstep)&(j>0);jj=j[ok];a0,a1=a[jj-1],a[jj];fr=np.clip((-rows[ok]-a0)/np.maximum(a1-a0,1e-6),0,1)
    col=np.full(Hh,np.nan);col[ok]=st[jj-1]*(1-fr)+st[jj]*fr;col[j==0]=st[0];DI[:,i]=col
gor=~np.isnan(DI);dd=np.where(gor,DI,SF);UFK=np.argmax(gor,0)/Hh;UF=float(np.median(UFK))
PX=CX+u[None,:]*dd;PY=CY-dd
E=np.load('dunya.npz');rg=E['rg'];rk=float(E['k'])
r=np.rint(map_coordinates(rg.astype(np.float32),[(PY-y0)*k-.5,(PX-x0)*k-.5],order=0,mode='nearest')).astype(int);r[~gor]=-1
R=json.load(open('bolge.json'))['R'];sah={}
print('harita',Hh,W)
for q in range(18):
    yy,xx=np.nonzero(r==q)
    if len(yy):print(q,R[q]['n'],'x %.2f-%.2f y %.2f-%.2f'%(xx.min()/W,xx.max()/W,yy.min()/Hh,yy.max()/Hh),'alan',len(yy))
np.save('rmap.npy',r.astype(np.int8))
