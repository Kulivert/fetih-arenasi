import numpy as np,json,sys
from PIL import Image
exec(open('yer.py').read().split("R={}")[0].replace("CAP=float(sys.argv[1]) if len(sys.argv)>1 else .95","CAP=.95"))
F=[float(x) for x in sys.argv[1].split(',')]
for n in('18','22'):
    m=np.array(Image.open(f'mask{n}.png').convert('RGB'))[:,:,0];print(n)
    for k,ad in enumerate(o[n]['ad']):
        M=(m==k+1).astype(np.int64);I=integ(M);ys,xs=np.where(M);cx,cy=xs.mean(),ys.mean();al=len(xs)
        Y,X=np.mgrid[ys.min():ys.max():2,xs.min():xs.max():2];Y=Y.ravel();X=X.ravel();d=np.hypot(X-cx,Y-cy)/np.sqrt(al);t=[]
        for f in F:
            G,H=grup(f);S=lambda x,y:sum(g[4]*kutu(I,x,y,*[int(round(v*2)) for v in g[:4]]) for g in G)/sum(g[4] for g in G)
            s=S(X,Y);j=np.argmax(np.minimum(s,.985)-1.6*d**1.6);t.append(f'f{f}: ortada {float(S(np.array([int(cx)]),np.array([int(cy)]))[0]):.2f} → ({X[j]/2:.0f},{Y[j]/2:.0f}) içeride {s[j]:.2f} uzak {d[j]:.2f}')
        print('  ',k,ad,f'({cx/2:.0f},{cy/2:.0f})',' | '.join(t))
