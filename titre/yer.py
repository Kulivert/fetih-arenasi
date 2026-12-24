import sys;sys.path.insert(0,'venv')
import cv2,numpy as np
def oku(i):return cv2.cvtColor(cv2.imread(f'k/{i+1:04d}.png'),cv2.COLOR_BGR2GRAY)
for ad,ix,kal in(('baş',list(range(0,49)),[(.5,.42,.05),(.12,.50,.07),(.885,.49,.07)]),('son',list(range(167,119,-1)),[(.2442,.52,.05),(.7522,.51,.05),(.4632,.50,.06)])):
    g=oku(ix[0]);h0,w0=g.shape
    for x,y,w in kal:
        m=np.zeros_like(g);m[int((y-w*1.4)*h0):int((y+w*1.4)*h0),int((x-w)*w0):int((x+w)*w0)]=255
        p=cv2.goodFeaturesToTrack(g,60,.01,5,mask=m);p0=p.copy();a=g;o=[]
        for i in ix[1:]:
            b=oku(i);p,s,_=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(21,21),maxLevel=3);a=b
            d=np.median((p-p0)[:,0],0)*932/1440
            if abs(i-ix[0]) in(6,12,18,24,30,36,42,48):o.append('%d:(%.1f,%.1f)'%(abs(i-ix[0]),*d))
        print(ad,(x,y),' '.join(o))
