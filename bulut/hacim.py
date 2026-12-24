# maça geçiş bulutları: hacimsel (ışık geçiren) kabarık bulut kümesi, tepeden. python3 hacim.py NO OLCEK -> bNO.webp / d_bNO.png
import sys,os,time,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G,shift as SH,map_coordinates as MC
from scipy.fft import rfftn,irfftn
no=int(sys.argv[1]);Q=float(sys.argv[2]) if len(sys.argv)>2 else .5   # Q: hacim çözünürlüğü (1200'e göre)
W,Hh=1200,900;w,h=int(W*Q),int(Hh*Q);ZT=190.;nz=int(ZT*Q/1.1);dz=ZT/nz;r=np.random.default_rng(70+no);t0=time.time()
sm=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
fz,fy,fx=[f(n)*n for f,n in((np.fft.fftfreq,nz),(np.fft.fftfreq,h),(np.fft.rfftfreq,w))]
fr=np.sqrt((fz[:,None,None]/ZT)**2+(fy[None,:,None]/Hh)**2+(fx[None,None,:]/W)**2).astype(np.float32)
def kab(d):   # d: dalga boyu (px); kabarık (|gürültü|) 3B doku, 0 çukur .. ~1 tepe
    F=rfftn(r.standard_normal((nz,h,w)).astype(np.float32),workers=2);F*=np.exp(-(np.log2(np.maximum(fr,1e-6)*d)/.6)**2);n=irfftn(F,s=(nz,h,w),workers=2).astype(np.float32);n/=n.std();return np.sqrt(n*n+.02)
yy,xx=np.mgrid[0:h,0:w].astype(np.float32);xx=(xx+.5)/Q;yy=(yy+.5)/Q
# büyük tümsekler
ky=np.interp(np.arange(-200,Hh+200),np.linspace(-200,Hh+200,8),r.uniform(660,940,8));ky=G(ky,40)
B=np.full((h,w),0,np.float32)
for n,R0,R1 in((90,130,210),(160,70,120)):
    y=r.uniform(-120,Hh+120,n);R=r.uniform(R0,R1,n);kk=ky[(y+200).astype(int)];x=r.uniform(-160,1,n)*0+np.array([r.uniform(-160,k_-q*.75) for k_,q in zip(kk,R)])
    for i in range(n):
        q=1-((xx-x[i])**2+(yy-y[i])**2)/R[i]**2;t=np.sqrt(np.maximum(q,0))*R[i]*.62+np.clip((kk[i]-x[i])/500,0,1)*26;B=np.where(q>0,np.maximum(B,t),B)
B=G(B,15*Q)
def g2(s_):q=G(r.standard_normal((h,w)).astype(np.float32),s_*Q,mode='wrap');return q/q.std()
def yama(q,L):   # kıyıyı kabarık yap: alanı büker
    dy=sum(a_*(np.abs(g2(s_))-.8) for s_,a_ in L);dx=sum(a_*(np.abs(g2(s_))-.8) for s_,a_ in L);j,i=np.mgrid[0:h,0:w].astype(np.float32);return MC(q,[j+dy*Q,i+dx*Q],order=1,mode='nearest')
B=yama(B,((44,34),(20,17),(9,7)));B=G(B,5*Q);tum=np.abs(g2(95));B=B+34*(tum-.9)*sm(10,70,B);ic=sm(6,44,B)
k1,k2,k3,k4=kab(210),kab(105),kab(50),kab(23)
z=((np.arange(nz)+.5)*dz)[:,None,None].astype(np.float32)
f=B[None]*.95-58+k1*46+k2*27+k3*11+k4*4.2-z;f-=(1-ic)[None]*190
sf=17+15*sm(30,120,z);D=np.clip(f/sf+.5,0,1)**1.4*.060*dz;del k1,k2,k3,k4,f
# güneş: sol üstten, ~45 derece; ışık yolu boyunca birikim
S=np.zeros_like(D);sx,sy=.62,.78;kay=dz*Q*1.05
for i in range(nz-2,-1,-1):S[i]=SH(S[i+1]+D[i+1],(sy*kay,sx*kay),order=1,mode='nearest')
isk=.74*np.exp(-S*.52)+.26*np.exp(-S*.13);tepe=np.cumsum(D[::-1],0)[::-1]-D;ort=np.exp(-tepe*.05)*(.30+.70*sm(0,150,z))
L=.86*isk+.30*ort
A=1-np.exp(-D);T=np.ones((h,w),np.float32);C=np.zeros((h,w),np.float32)
for i in range(nz-1,-1,-1):C+=T*A[i]*L[i];T*=1-A[i]
al=1-T;L=C/np.maximum(al,1e-3)
R_=[(0,(98,124,178)),(.26,(128,155,203)),(.50,(172,194,228)),(.70,(209,223,243)),(.85,(238,244,252)),(.97,(255,255,255))]
c=np.stack([np.interp(L,[q[0] for q in R_],[q[1][i] for q in R_]) for i in range(3)],-1).astype(np.float32)
al=np.clip(al*1.06,0,1)
ince=G(sm(4,40,yama(G(B,26*Q),((60,40),(26,24),(11,10)))),8*Q)*(.15+.85*sm(.3,1.7,np.abs(g2(30))))*.42;ince*=(1-al);c=(c*al[...,None]+np.array([232,240,251],np.float32)*ince[...,None])/np.maximum(al+ince,1e-3)[...,None];al=al+ince   # kenarda ince tüller
g=G(al,17*Q,mode='nearest');g=SH(g,(24*Q,14*Q),order=1,mode='nearest')*.36
A=al+g*(1-al);P=np.concatenate([c*al[...,None]+np.array([10,26,54],np.float32)*(g*(1-al))[...,None],A[...,None]*255],-1)*sm(1.,.96,xx/W)[...,None]
P=np.stack([np.asarray(Image.fromarray(P[...,i]).resize((W,Hh),Image.BICUBIC)) for i in range(4)],-1);A=np.clip(P[...,3:]/255,0,1);P[...,:3]/=np.maximum(A,1e-3);P[...,3:]=A*255
im=Image.fromarray(np.clip(P,0,255).astype(np.uint8),'RGBA');im.save(f'b{no}.webp',quality=66,alpha_quality=82,method=6);print(no,os.path.getsize(f'b{no}.webp'),'ort.',round(float(A.mean()),3),'L',np.percentile(L[al>.9],[2,25,50,75,98]).round(2),round(time.time()-t0,1),'sn')
