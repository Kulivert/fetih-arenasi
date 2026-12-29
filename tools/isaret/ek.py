# kıvılcım patlaması ve toz halkası
import numpy as np;from PIL import Image;from scipy.ndimage import gaussian_filter as G
r=np.random.default_rng(5);n=520;yy,xx=np.mgrid[0:n,0:n].astype(np.float32);x,y=(xx-n/2)/(n/2),(yy-n/2)/(n/2);R=np.hypot(x,y);T=np.arctan2(y,x);I=np.zeros((n,n),np.float32)
for i in range(34): # ince ışınlar
    a=r.uniform(-np.pi,np.pi);L=r.uniform(.35,.97)*(1 if i%3 else .7);d=np.abs(np.angle(np.exp(1j*(T-a))));w=.030*r.uniform(.5,1.2);I=np.maximum(I,np.exp(-(d*R/(w*(1-np.clip(R/L,0,1))+1e-3)*1.0)**2)*np.clip(1-R/L,0,1)**.55*np.clip(R*9,0,1))
for i in range(60): # sıçrayan taneler
    a,q=r.uniform(-np.pi,np.pi),r.uniform(.35,.93);px,py=q*np.cos(a),q*np.sin(a);u=(x-px)*np.cos(a)+(y-py)*np.sin(a);v=-(x-px)*np.sin(a)+(y-py)*np.cos(a);s=r.uniform(.5,1.2);I=np.maximum(I,np.exp(-(u/(.040*s))**2-(v/(.010*s))**2))
I=np.clip(I+.55*np.exp(-(R/.13)**2)+.35*np.exp(-(R/.34)**2)+.8*G(I,9),0,1)*np.clip((1-R)*7,0,1)
C=np.stack([np.interp(I,[0,.3,.65,1],v) for v in([1,1,1,1],[.45,.66,.90,1],[.08,.22,.55,.96])],-1);Image.fromarray((np.dstack([C,np.clip(I*1.15,0,1)])*255).astype(np.uint8)).resize((260,260),Image.LANCZOS).save('r/kivilcim.png')
W,H=420,190;N=sum(G(r.standard_normal((H*2,W*2)),s)*s for s in(6,12,24,44));N=(N-N.mean())/N.std();yy,xx=np.mgrid[0:H*2,0:W*2];x,y=(xx-W)/W,(yy-H)/H;R=np.hypot(x,y);A=np.exp(-((R-.62)/.20)**2)*np.clip(.62+.42*N,0,1.25)*np.clip((1-R)*5,0,1);A=np.clip(G(A,7),0,1)*.95
L=np.clip(.80-.16*y+.10*N,0,1);C=np.stack([L*.98,L*.90,L*.76],-1);Image.fromarray((np.dstack([C,A])*255).clip(0,255).astype(np.uint8)).resize((W,H),Image.LANCZOS).resize((300,136),Image.LANCZOS).save('r/toz.png')
