# kale görseline kar: çatılarda tek parça kalın örtü (altından çatı rengi görünür), burç ve duvar üstlerinde yastık. Bayrak, sancak ve armalar temiz kalır.
import numpy as np,sys;from PIL import Image
from scipy.ndimage import gaussian_filter as G,label,binary_fill_holes,distance_transform_edt as EDT
def catM(im,PAD=10,W=1144):
    im=im.convert('RGBA');s=W/im.size[0];H=round(im.size[1]*s);I=Image.new('RGBA',(W+2*PAD,H+2*PAD));I.paste(im.resize((W,H),Image.LANCZOS),(PAD,PAD));a=np.asarray(I).astype(np.float32);C=a[...,:3];mx,mn=C.max(-1),C.min(-1);sat=(mx-mn)/np.maximum(mx,1);rr,gg,bb=C[...,0],C[...,1],C[...,2];ahs=(rr>gg*1.12)&(gg>bb*1.12)&(rr<gg*2.0);return G(((a[...,3]>150)&(sat>.36)&~ahs).astype(np.float32),2.2)>.5
YIK=-1
def kar(im,cat=None,kalin=1.0,mask=False):
    im=im.convert('RGBA');W0,H0=im.size;PAD=10;W=1144;s=W/W0;H=round(H0*s);I=Image.new('RGBA',(W+2*PAD,H+2*PAD));I.paste(im.resize((W,H),Image.LANCZOS),(PAD,PAD));a=np.asarray(I).astype(np.float32);H,W=a.shape[:2]
    A=a[...,3]/255;C=a[...,:3];L=C@np.array([.3,.59,.11],np.float32);mx,mn=C.max(-1),C.min(-1);sat=(mx-mn)/np.maximum(mx,1);ic=A>.6;YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
    rr,gg,bb=C[...,0],C[...,1],C[...,2];ahs=(rr>gg*1.12)&(gg>bb*1.12)&(rr<gg*2.0);cat0=G((ic&(sat>.36)&~ahs).astype(np.float32),2.2)>.5
    if cat is None:cat=cat0
    else:
        q=np.zeros_like(cat0);h=min(H,cat.shape[0]);q[:h]=cat[:h];cat=q
    BY=np.zeros((H,W),bool);cat1=cat;cat=G(cat.astype(np.float32),5)>.34   # kırık çatının parçaları birleşir
    lb,k=label(cat);cn=np.bincount(lb.ravel());S=np.zeros((H,W),bool);CT=np.zeros((H,W),bool);r=np.random.default_rng(4)
    for i in range(1,k+1):
        if cn[i]<700:continue
        m=lb==i;yy,xx=np.nonzero(m);y0,y1,x0,x1=yy.min(),yy.max(),xx.min(),xx.max();h,w=y1-y0+1,x1-x0+1
        if (y0+y1)/2>H*.70:continue                      # sancak, arma, kapı üstü
        kon=h>w*.62 and m[y1-h//4:y1+1].sum()>m[y0:y0+h//4+1].sum()*(1.12 if YIK<0 else .9) and h>60
        if YIK>=0 and __import__('os').environ.get('BAK'):print(i,cn[i],x0,x1,y0,y1,kon)
        yas=w>h*1.7 and w>95 and (y0+y1)/2>H*.40          # yassı çatı
        if not(kon or yas):
            if (y0+y1)/2<H*.40:BY|=m
            continue
        f=r.random()*3;ph=r.uniform(0,6.28,8);am=r.uniform(.5,1,8);gur=lambda t:np.clip(.5+.5*sum(am[j]*np.sin((1.7+1.35*j)*t+ph[j])/(1+.45*j) for j in range(5))/1.35,0,1)
        if kon:
            q=np.arange(y0,y1+1);sol=np.array([np.nonzero(m[y])[0].min() if m[y].any() else x0 for y in q]);sag=np.array([np.nonzero(m[y])[0].max() if m[y].any() else x1 for y in q])
            t=np.linspace(0,1,len(q));o=np.polyfit(t,(sol+sag)/2,1);g=np.maximum(np.polyval(np.polyfit(t,(sag-sol)/2,2),t),2)
            c=np.interp(YY[:,0],q,np.polyval(o,t))[:,None];hw=np.interp(YY[:,0],q,g)[:,None];sx=(XX-c)/hw;u=(YY-y0)/h
            lob=gur(sx*2.2);al=.50+.30*lob-.05*np.abs(sx)
            ust=(u>-.02)&(u<al*kalin)&(np.abs(sx)<1.0+5/np.maximum(hw,8))
            sak=(u>.90-.06*gur(sx*3+4))&(u<.99+.05*gur(sx*3.4+9))&(np.abs(sx)<1.04)
            mm=G((m&cat1).astype(np.float32),4);S|=(ust&(mm>.20))|(sak&(mm>.10));CT|=m
        else:
            sx=(XX-x0)/46;top=np.full(W,np.nan);cl=np.nonzero(m.any(0))[0];top[cl]=np.argmax(m[:,cl],0);tp=np.interp(np.arange(W),cl,top[cl]);u=(YY-tp[None])/h
            S|=(u>-.10)&(u<.40+.42*gur(sx*1.6))&(G(m.astype(np.float32),4)>.25);CT|=m
    # burç ve duvar üstleri: her dişin üstüne yuvarlak yastık
    sh=lambda z,d:np.roll(z,d,0);tas=ic&(sat<.40)&(L>105)&~G(CT.astype(np.float32),3).astype(bool)
    byk=G(BY.astype(np.float32),5)>.02;e1=(sh(A,4)<.35)&ic&~cat&~byk&(sat<.45);e2=(L-sh(L,5)>42)&tas&(sh(L,-6)>112);e2&=~sh(e2,1);T=np.zeros((H,W),np.float32)
    for y in range(6,H-8):
        satr=e2[y]|e2[y-1]|(e1[y]&~e1[y-1])
        if not satr.any():continue
        d=np.diff(np.r_[0,satr.astype(np.int8),0]);b,e=np.nonzero(d==1)[0],np.nonzero(d==-1)[0]
        for p,q in zip(b,e):
            n=q-p
            if n>78 or n<(9 if e1[y,(p+q)//2] else 27):continue
            if y>H*.80 and not e1[y,(p+q)//2]:continue
            cx,hw=(p+q-1)/2,n/2+3;x=np.arange(max(0,int(cx-hw)),min(W,int(cx+hw)+1));z=np.sqrt(np.clip(1-((x-cx)/hw)**2,0,1));ust=8.5*z**.6;alt=3.5+4.5*np.clip(.5+.5*np.sin((x-cx)*.13+y*1.7)+.3*np.sin((x-cx)*.31+y),0,1)*z
            for xi,uu,aa in zip(x,ust,alt):T[max(0,int(round(y-uu))):int(round(y+aa*min(1,kalin))),xi]=1
    S|=T>0
    S=G(S.astype(np.float32),2.4)>.5                       # köşeleri yumuşat
    lb,k=label(S);cn=np.bincount(lb.ravel());S&=~np.isin(lb,np.nonzero(cn<(150 if YIK<0 else 620))[0])
    if YIK>=2:   # moloz: yığının üst sırtında kesik kesik örtü
        t=np.argmax(ic,0).astype(np.float32);t[~ic.any(0)]=H;t=G(np.minimum(t,H*.97),2.);xx=np.arange(W)/70.;p=np.clip(np.sin(xx*1.3+.6)+.6*np.sin(xx*2.9+2)+.35*np.sin(xx*6.1),-.2,1.4)+.2;kl=(9+15*p/1.6)*(p>.42);yer=(YY>t[None]-4)&(YY<(t+kl)[None])&(t[None]>H*(.30 if YIK==3 else .72))&(kl[None]>0)&(G(A,1.5)>.5);S|=G(yer.astype(np.float32),2.2)>.5;lb,k=label(S);cn=np.bincount(lb.ravel());S&=~np.isin(lb,np.nonzero(cn<620)[0])
    ka=np.clip((G(S.astype(np.float32),.9)-.25)*2,0,1)
    if mask:return Image.fromarray((ka*255).astype(np.uint8))
    de=EDT(S);da=np.zeros((H,W),np.float32);B=~S
    for d in range(1,15):da+=sh(S,-d)&S                     # altındaki kar kalınlığı: alt kenar mavi gölge
    isk=np.clip(da/11,0,1);sagg=np.clip((np.roll(S,-6,1)&S).astype(np.float32),0,1);isk=G(isk*.85+.15*sagg,1.3)
    kr=np.stack([np.interp(isk,[0,.45,1],v) for v in([150,205,250],[182,226,253],[226,246,255])],-1)
    kn=(np.clip(1-(de-.2)/2.2,0,1)*S)[...,None]*.50;kr=kr*(1-kn)+np.array([74,96,136],np.float32)*kn
    gl=np.clip(np.maximum(G(sh(S,6).astype(np.float32),1.6)-ka,0),0,1)*ic;C=C*(1-gl[...,None]*np.array([.52,.44,.28],np.float32))
    al=ka[...,None];o=C*(1-al)+kr*al;N=np.maximum(a[...,3],ka*255)
    return Image.fromarray(np.dstack([o.clip(0,255),N]).astype(np.uint8)).crop((PAD,PAD,W-PAD,H-PAD)).resize((W0,H0),Image.LANCZOS)
def ort(L):
    M=[catM(x) for x in L];h=min(m.shape[0] for m in M);return sum(m[:h].astype(int) for m in M)>=2
if __name__=='__main__':
    o=Image.new('RGB',(1720,1130),'#5b6f8a');P=lambda f:Image.open('g_'+f+'.webp')
    for i,(a,c,b) in enumerate([('img3','b','0'),('img3','r','0'),('img3','g','0'),('yikik','b','0'),('yikik','r','1'),('yikik','g','2')]):
        k=kar(P(f'{a}.{c}.{b}'),ort([P(f'{a}.{q}.{b}') for q in 'brg']));k.thumbnail((560,550));o.paste(k,(i%3*573,i//3*565),k)
    o.save('kale.png')
