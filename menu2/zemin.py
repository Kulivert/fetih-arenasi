# 1. adım: dünya katmanları (yükseklik, renk, bölge) -> npz.  python3 zemin.py
import sys,json,numpy as np,time
sys.path.insert(0,'/home/user/fetih-arenasi/tools/harita');sys.argv=['x','.']
import harita as H
from harita import *
t0=time.time()
B2=(-520,-620,1540,560);k=2.0;W,Hh=int((B2[2]-B2[0])*k),int((B2[3]-B2[1])*k)
z7=ornek(7,*B2,k);T8=(-20,-16,1020,440);z8=ornek(8,*T8,k)
z=z7.copy();i0,j0=int((T8[1]-B2[1])*k),int((T8[0]-B2[0])*k);h,w=z8.shape
yy,xx=np.mgrid[0:h,0:w];kn=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy));a=np.clip(kn/30,0,1)
z[i0:i0+h,j0:j0+w]=z[i0:i0+h,j0:j0+w]*(1-a)+z8*a
print('yükseklik',z.shape,z.min(),z.max(),round(time.time()-t0,1))
# maskeler: il şekilleri ve bölge numarası
d=json.load(open('bolge.json'))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']);pg=b.new_page(viewport={'width':W,'height':Hh})
    def ciz(ic,f):
        pg.set_content(f'<body style="margin:0;background:#000"><svg width="{W}" height="{Hh}" viewBox="{B2[0]} {B2[1]} {B2[2]-B2[0]} {B2[3]-B2[1]}" style="display:block">{ic}</svg>');pg.screenshot(path=f)
    ciz(''.join(f'<path d="{x}" fill="#fff" stroke="#fff" stroke-width=".6"/>' for x in d['d']),'m_tr.png')
    ciz(''.join(f'<path d="{x}" fill="rgb({(r+1)*12},0,0)" stroke="rgb({(r+1)*12},0,0)" stroke-width=".7" shape-rendering="crispEdges"/>' for x,r in zip(d['d'],d['rg'])),'m_rg.png');b.close()
tr=msk('m_tr.png');rg=np.round(np.asarray(Image.open('m_rg.png').convert('RGB'))[...,0]/12).astype(np.int16)-1
# kara: Türkiye çizgisi + dışarıda deniz düzeyi
den=(z<=.5);l,n=label(den);c=np.bincount(l.ravel());buyuk=np.isin(l,np.where(c>1200)[0])&den
land=1-buyuk.astype(np.float32);land=np.clip((G(land,.9)-.5)*2.4+.5,0,1);dt=EDT(tr<.5)/k;land=np.where(dt<4,np.maximum(tr,land*np.clip((dt-1.5)/2.5,0,1)),land)
np.savez('dunya.npz',z=z.astype(np.float32),tr=tr.astype(np.float32),rg=rg,land=land.astype(np.float32),B=np.array(B2),k=k);print('bitti',round(time.time()-t0,1),np.unique(rg))
