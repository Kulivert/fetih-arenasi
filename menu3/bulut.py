# yumuşak, gün batımı ışıklı bulutlar
import numpy as np,sys
from PIL import Image
def noise(h,w,f,rng):
    gy,gx=int(f*h/w)+3,int(f)+3;g=rng.random((gy,gx));y=np.linspace(0,f*h/w,h,endpoint=False);x=np.linspace(0,f,w,endpoint=False)
    yi,xi=y.astype(int),x.astype(int);fy,fx=y-yi,x-xi;fy=fy**3*(fy*(fy*6-15)+10);fx=fx**3*(fx*(fx*6-15)+10)
    a=g[yi][:,xi];b=g[yi][:,xi+1];c=g[yi+1][:,xi];d=g[yi+1][:,xi+1];fx=fx[None];fy=fy[:,None]
    return (a*(1-fx)+b*fx)*(1-fy)+(c*(1-fx)+d*fx)*fy
def fbm(h,w,f,o,rng):
    r=0;a=1;t=0
    for i in range(o):r=r+a*noise(h,w,f*2**i,rng);t+=a;a*=.52
    return r/t
def bulut(seed,W,H,top,ad):
    rng=np.random.default_rng(seed);h,w=H,W;Y,X=np.mgrid[0:h,0:w].astype('f4');u=X/w+(fbm(h,w,8,4,rng)-.5)*.07;v=Y/h+(fbm(h,w,8,4,rng)-.5)*.13
    env=np.zeros((h,w))
    for cx,cy,rx,ry in top:
        e=1-((u-cx)/rx)**2-(np.where(v<cy,(v-cy)/ry,(v-cy)/(ry*.4)))**2;env=1-(1-env)*(1-np.clip(e,0,1)**.8*.9)
    n=fbm(h,w,6,6,rng);n3=fbm(h,w,11,5,rng)
    d=np.clip(env*1.3+(n-.5)*2.1+(n3-.5)*1.2-.45,0,None)*np.clip(env*4,0,1)
    from scipy.ndimage import gaussian_filter as gf
    ls=np.zeros_like(d);dx,dy=-.5,-.86
    for k in range(1,30):
        s=k*h/130;sx=np.clip((X+dx*s).astype(int),0,w-1);sy=np.clip((Y+dy*s).astype(int),0,h-1);ls+=d[sy,sx]*(1-k/34)
    hy=gf(n*1.1+n3*.7,3.5)*150;gy,gx=np.gradient(hy);lam=np.clip((gx*.5+gy*.75+.62)/np.sqrt(gx*gx+gy*gy+1),0,1.2)
    sh=np.clip(.62*np.exp(-ls*.14)+.5*lam-.02,0,1);a=1-np.exp(-d*3.4)
    k=np.array([255,247,230.]);g=np.array([150,164,202.]);kn=np.array([255,212,158.])
    c=g+(k-g)*sh[...,None];c=c+(kn-c)*(np.clip(1-a,0,1)*sh*.4)[...,None]
    U=X/w;V=Y/h;a=a*np.clip(np.minimum(np.minimum(U,1-U)*9,np.minimum(V,1-V)*7),0,1)
    im=Image.fromarray(np.dstack([np.clip(c,0,255),a*255]).astype('u1'),'RGBA').resize((W*2//3,H*2//3),Image.LANCZOS);im.save(ad,quality=76,method=6);return im
A=bulut(7,1500,480,[(.3,.66,.17,.36),(.5,.68,.2,.52),(.71,.7,.17,.3),(.5,.74,.42,.13)],'b0.webp')
B=bulut(21,1500,420,[(.27,.68,.15,.28),(.56,.66,.19,.5),(.78,.7,.13,.26),(.5,.75,.43,.12)],'b1.webp')
import os;print(os.path.getsize('b0.webp'),os.path.getsize('b1.webp'))
o=Image.new('RGB',(2020,340),(60,115,175));o.paste(A,(0,0),A);o.paste(B,(1010,0),B);o.save('s2.png')
