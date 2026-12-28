# şehir ışıklarını sahneye işler: python3 isikla.py VAKİT
import sys,json,numpy as np;from PIL import Image;from scipy.ndimage import gaussian_filter as G,map_coordinates
ad=sys.argv[1];D=np.load('z6/yok_%s.npz'%ad);im=D['im'].astype(np.float32);dd=D['dd'];ka=D['ka'].astype(np.float32)[...,None];gc=float(D['i']);Hh,W=dd.shape;ss=W/2048;F=lambda *v:np.array(v,np.float32)
if gc>0:
    B=json.load(open('k/b.json'));x0,y0,k=B['x0'],B['y0'],B['k'];tr=np.load('k/tr.npy');hy=np.load('k/hy.npy')*(1+.30*(1-G(tr,14*k)));CX,CY,CZ,FO,V0,RC,RX,DC=508.,1090.,520.,.80,-.39,1500.,6500.,900.;f=FO*W;uf=V0*Hh
    x,y,gu,sc=np.load('isiklar3.npy').T;kt=map_coordinates(tr,[(y-y0)*k-.5,(x-x0)*k-.5],order=1,mode='nearest');gu=gu*(1+.95*(1-kt));s=CY-y;ok=(s>520)&(s<1640);x,y,gu,sc,s=[q[ok] for q in(x,y,gu,sc,s)];h=map_coordinates(hy,[(y-y0)*k-.5,(x-x0)*k-.5],order=1,mode='nearest');du=np.maximum(s-DC,0)**2/(2*RC)+(x-CX)**2/(2*RX)*np.clip((s-600)/600,0,1.4)
    X=(.5+(x-CX)/s*FO)*W;Y=uf+(CZ-h+du)/s*f;ok=(X>2)&(X<W-3)&(Y>2)&(Y<Hh-3);X,Y,gu,sc,s=[q[ok] for q in(X,Y,gu,sc,s)];gu=gu*(s<dd[Y.astype(int),X.astype(int)]+12)
    yk=700./s;gu=gu*yk**1.35*np.exp(-np.maximum(s-960,0)/430)   # uzaktaki ışık küçülür ve pusta söner
    e=np.zeros((Hh,W,3),np.float32);SN=[0,760,900,1080,2000]
    for n in range(4):
        m=(s>=SN[n])&(s<SN[n+1])
        if not m.any():continue
        b1=np.zeros((Hh,W),np.float32);b2=b1.copy();i,j=np.floor(Y[m]-.5).astype(int),np.floor(X[m]-.5).astype(int);fy,fx=Y[m]-.5-i,X[m]-.5-j;g,c=gu[m],sc[m]
        for di,dj,w in((0,0,(1-fy)*(1-fx)),(0,1,(1-fy)*fx),(1,0,fy*(1-fx)),(1,1,fy*fx)):np.add.at(b1,(i+di,j+dj),g*w);np.add.at(b2,(i+di,j+dj),g*w*c)
        b1*=ss*ss;b2*=ss*ss;o=float(np.average(yk[m]));K=(F(1.,.63,.27),F(1.,.60,.27),F(1.,.55,.27),F(.95,.50,.30))[n]
        e+=G(b1,.46*ss)[...,None]*K*.86+G(b2,.50*ss)[...,None]*F(1,.80,.50)*.36
        e+=G(b1,1.7*ss*o)[...,None]*K*F(1,.88,.74)*.40+G(b1,5.5*ss*o)[...,None]*F(1,.52,.18)*.30+G(b2,13*ss*o)[...,None]*F(1,.50,.20)*.24+G(b1,24*ss*o)[...,None]*F(1,.48,.22)*.16
    e=1-np.exp(-e*gc*.85);l=im.mean(-1,keepdims=True)/255
    im=255-(255-im)*(1-np.clip(e*(.80+.35*np.clip(l*3,0,1)),0,1)*ka)   # aydınlanan arazi dokusu görünür
Image.fromarray(im.clip(0,255).astype(np.uint8)).resize((2048,1024),Image.LANCZOS).save('z6/c_%s.png'%ad)
