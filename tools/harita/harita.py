# Oyun haritasının zeminini üretir: data/ter.js
#   python3 -I tools/harita/harita.py ÇALIŞMA_KLASÖRÜ      (yaklaşık 2 dakika; numpy, scipy, pillow, fonttools, playwright ister)
# Yükseklik: AWS Terrain Tiles (SRTM ve GMTED2010: USGS, ETOPO1: NOAA; kamu malı). Yazı tipleri: Cinzel, Cormorant Garamond (OFL), yalnızca çizgiye çevrilir.
# Katmanlar: c = deniz ve komşular, t = Türkiye'nin gölgesiz rengi, k = kabartma (oyuncu renginin üstüne biner), v = adlar, sınırlar, gemiler.
# İl çizgileri değişirse HIZA yeniden hesaplanmalıdır: x = HIZA[0] + 1000*HIZA[1]*boylam payı, y = HIZA[2] + HIZA[3]*Mercator.
import math,os,sys,re,json,glob,base64,subprocess,numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
from scipy.ndimage import gaussian_filter as G,distance_transform_edt as EDT,map_coordinates,label,binary_closing,binary_dilation
KOK=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HIZA=[45.51796, 0.91047, 18.19293, 0.91167]
B=(-240,-360,1240,560,1.6);T=(-20,-16,1020,440,2.2)
L0,L1,TA,TB=25.668501,44.834999,42.107613,35.815418
def my(lat):return math.log(math.tan(math.pi/4+math.radians(lat)/2))
Y0,Y1=my(TA),my(TB);K=1000/math.radians(L1-L0)  # Mercator ölçeği
def karo(z,a,b,c,d):
    n=2**z;x0,x1=a,b;R=np.zeros(((d-c+1)*256,(b-a+1)*256),np.float32)
    for x in range(a,b+1):
        for y in range(c,d+1):
            try:t=np.asarray(Image.open(f'dem/{z}_{x}_{y}.png').convert('RGB')).astype(np.float32)
            except Exception as e:print('yok',z,x,y);continue
            R[(y-c)*256:(y-c+1)*256,(x-a)*256:(x-a+1)*256]=t[...,0]*256+t[...,1]+t[...,2]/256-32768
    return R
def al(z):
    v=[tuple(map(int,f[4:-4].split('_')))for f in glob.glob(f'dem/{z}_*.png')];X=[a[1]for a in v];Y=[a[2]for a in v];return karo(z,min(X),max(X),min(Y),max(Y)),min(X),min(Y)
def ornek(z,x0,y0,x1,y1,s):
    R,a,c=al(z);w,h=int(round((x1-x0)*s)),int(round((y1-y0)*s));xs=x0+(np.arange(w)+.5)/s;ys=y0+(np.arange(h)+.5)/s
    X0,SX,YY,SY=HIZA;lon=L0+(xs-X0)/(1000*SX)*(L1-L0);m=Y0-(ys-YY)/(K*SY);n=2**z
    px=((lon+180)/360*n-a)*256-.5;py=((1-m/math.pi)/2*n-c)*256-.5
    PX,PY=np.meshgrid(px,py);return map_coordinates(R,[PY,PX],order=1,mode='nearest').astype(np.float32)
def msk(f):return np.asarray(Image.open(f).convert('L')).astype(np.float32)/255
def ramp(v,st):
    xs=[a for a,_ in st];c=np.array([[int(h[i:i+2],16)for i in(1,3,5)]for _,h in st],np.float32);return np.stack([np.interp(v,xs,c[:,k])for k in range(3)],-1)
def golge(z,pxm,ex,az=315,alt=42):
    gy,gx=np.gradient(z*ex/pxm);n=np.sqrt(gx*gx+gy*gy+1);a,b=np.radians(az),np.radians(alt)
    lx,ly,lz=np.sin(a)*np.cos(b),-np.cos(a)*np.cos(b),np.sin(b);return (-gx*lx-gy*ly+lz)/n/np.sin(b)
def rel(z,pxm,s):
    h=.55*golge(G(z,.8*s),pxm,3.2)+.45*golge(G(z,3.2*s),pxm,6.5)
    h2=golge(G(z,1.6*s),pxm,3,az=275,alt=50);return np.clip(.8*h+.2*h2,.25,1.75)
def mix(a,b,t):t=t[...,None] if t.ndim==2 else t;return a*(1-t)+b*t
def shade(c,h,g=.95):  # ışık: gölge laciverte, aydınlık sıcak beyaza
    d=np.clip(1-h,0,1)*g;l=np.clip(h-1,0,1)*g;return mix(mix(c,np.array([18,26,52],np.float32),np.clip(d*.92,0,.85)),np.array([255,246,220],np.float32),np.clip(l*.62,0,.6))
rng=np.random.default_rng(7)
def nz(sh,sc):
    o=np.zeros(sh,np.float32);
    for s,w in sc:
        q=G(rng.standard_normal(sh).astype(np.float32),s);o+=w*q/q.std()
    return o
M=1658.
def deniz(z,kara,k,sh):
    d=EDT(kara<.5)/k; dep=np.clip(-G(z,3*k),0,2600)
    t=np.clip(.55*(1-np.exp(-d/26))+.45*(dep/2200)**.7,0,1)
    c=ramp(t,[(0,'#46b9c2'),(.10,'#2a98b0'),(.30,'#176f95'),(.6,'#0f4c79'),(1,'#0b3159')])
    c=shade(c,1+(golge(G(z,5*k),M/k,2.2)-1)*.45,.8)
    r=nz(sh,[(1.2*k,.4),(3*k,.6)]);c=c+(r*2.2)[...,None]
    for a,w,o in((2.4,.7,.34),(6.2,.8,.20),(11.2,.9,.12),(17.5,1.0,.07)):  # kıyı çizgileri (eski harita)
        l=np.exp(-((d-a)/w)**2)*o;c=mix(c,np.array([196,240,238],np.float32),l)
    return c
def iklim(sh,b,k,z,den):  # 0 kuru, 1 yeşil: denize yakınlık ve kuzey nemi
    d=EDT(den<.5)/k;y=(b[1]+(np.arange(sh[0])+.5)/k)[:,None]*np.ones((1,sh[1]))
    n=np.exp(-d/42)*.85+np.clip((150-y)/170,0,1)*.45*np.exp(-d/90);return np.clip(G(n.astype(np.float32),4*k)+nz(sh,[(9*k,.05),(3*k,.05)]),0,1)
def kara(z,h,ik,nt=0):
    e=np.clip(z,0,5200);kuru=ramp(e,[(0,'#c9b77c'),(500,'#d2bd84'),(1000,'#cfb176'),(1600,'#bd9861'),(2300,'#a37f58'),(3000,'#b8a690'),(3500,'#f4f1ea')])
    yes=ramp(e,[(0,'#8db260'),(500,'#79a452'),(1100,'#5f8f49'),(1700,'#6f8d50'),(2300,'#8d8a5c'),(2900,'#b8ab93'),(3400,'#f4f1ea')])
    return shade(mix(kuru,yes,ik),h)
def kaydet(a,f,al=None,q=80):
    a=np.clip(a,0,255).astype(np.uint8)
    if al is not None:a=np.dstack([a,np.clip(al*255,0,255).astype(np.uint8)])
    im=Image.fromarray(a);im.save(f+'.png');im.save(f+'.webp',quality=q,method=6,alpha_quality=85);import os;print(f,im.size,os.path.getsize(f+'.webp')//1024,'KB')
def goller(z,k,mn_):
    from scipy.ndimage import maximum_filter as mx,minimum_filter as mn,binary_opening,binary_dilation,label
    f=(mx(z,5)-mn(z,5)<.6)&(z>3);f=binary_opening(f,iterations=2);l,n=label(f);c=np.bincount(l.ravel());f=np.isin(l,np.where(c>mn_)[0])&(l>0);return np.clip((G(binary_dilation(f,iterations=2).astype(np.float32),1.1)-.5)*2.2+.5,0,1)
def golciz(c,g,k):
    d=EDT(g>.5)/k;w=ramp(1-np.exp(-d/5),[(0,'#5cc4cc'),(.4,'#2f93b4'),(1,'#1c6a96')]);c=mix(c,w,g);return mix(c,np.array([38,58,60],np.float32),np.exp(-((EDT(g<.5)/k-.5)/.6)**2)*.35*(1-g))
KIS=1  # 1: yüksek dağlarda kar. Kış bitince 0 yapılıp dosya yeniden üretilir.
def kar(z,k,x0,bat=1480,dog=2180):
    # Kar yalnızca gerçek yüksekliğe göre durur; sınır doğuda daha yüksektir, çünkü orada ovalar da yüksektir. Kenarı yumuşaktır, küçük parçalar atılır.
    x=(x0+(np.arange(z.shape[1])+.5)/k)[None];L=bat+(dog-bat)*np.clip((x-430)/330,0,1);y=G(z,.62*k);q=np.clip((y-L+(y-G(z,9*k))*.30)/820,0,1)**.8
    l,n=label(q>.2);c=np.bincount(l.ravel());b=np.isin(l,np.where(c>26*k*k)[0])&(l>0);return G(q*np.clip(G(b.astype(np.float32),1.3*k)*2.2,0,1),.42*k)
def cevre():
    z=np.load('b2.npy');tr=msk('m2_tr.png');nd=np.load('nd2.npy');k=1.6;bos=binary_closing(np.pad(tr+nd>.5,9),iterations=int(4*k))[9:-9,9:-9]&(tr+nd<=.5)&(z>4);nd=np.maximum(nd,np.clip(G(binary_dilation(bos,iterations=2).astype(np.float32),.8)*1.6,0,1)*(1-tr))  # kara sınırında arada deniz kalmasın
    land=np.clip(tr+nd,0,1)
    s=deniz(z,land,k,z.shape);h=rel(np.maximum(z,0),M/k,1.25);h=1+(h-1)*1.25;ik=iklim(z.shape,B,k,z,1-land)
    n=kara(np.maximum(z,0),h,ik);n=n+(nz(z.shape,[(1.4,.5),(5,.5)])*3.2)[...,None];n=golciz(n,goller(z,k,90)*nd,k)
    g=n.mean(-1,keepdims=True);n=n*.66+g*.34;n=n*np.array([.60,.64,.62],np.float32)+np.array([8,14,18],np.float32)
    if KIS:q=kar(z,k,B[0])*(1-goller(z,k,90));n=mix(n,ramp(np.clip(h,.3,1.35),[(.3,'#566479'),(.85,'#8d9db3'),(1.35,'#c3cedd')]),np.clip(q*1.25,0,.8))  # komşularda soluk
    ed=EDT(nd>.5)/k;dd=EDT(land<.5)/k;n=mix(n,np.array([214,206,170],np.float32),np.exp(-(EDT(land>.5)/k/.8)**2)*.30)
    c=mix(s,n,nd);t2=G(np.roll(tr,(16,6),(0,1)),13);c=mix(c,np.array([3,12,26],np.float32),np.clip(t2*.85,0,.72))
    # dışa doğru koyulaşma
    yy,xx=np.mgrid[0:z.shape[0],0:z.shape[1]];xx=xx/k+B[0];yy=yy/k+B[1];r=np.sqrt(((xx-500)/760)**2+((yy-200)/470)**2);c=mix(c,np.array([6,18,34],np.float32),np.clip((r-.62)*1.1,0,.62))
    Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save('g/cevre.webp',quality=72,method=6)
def turkiye():
    z=np.load('t.npy');tr=msk('m_t_tr.png');k=2.2;nd=msk('m_t_nd.png')
    h=rel(np.maximum(z,0),M/k,1.4);h=1+(h-1)*1.12;ik=iklim(z.shape,T,k,z,1-np.clip(tr+nd,0,1));c=kara(z,np.ones_like(h),ik)
    c=c+(nz(z.shape,[(1.2,.5),(4,.5)])*2.6)[...,None];gl=goller(z,k,150)*tr;c=golciz(c,gl,k)
    ed=EDT(tr>.5)/k;c=mix(c,np.array([255,250,228],np.float32),np.exp(-(ed/.8)**2)*.5);c=mix(c,np.array([40,34,30],np.float32),np.exp(-ed/5)*.24*(ed>1.2))
    kal=int(7*k);yan=np.zeros_like(tr);der=np.zeros_like(tr)
    for i in range(kal,0,-1):
        q=np.roll(tr,i,0);q[:i]=0;yan=np.maximum(yan,q);der=np.where(q>.5,i/kal,der)
    sc=ramp(der,[(0,'#94734c'),(.3,'#644a33'),(1,'#241a16')]);c=np.where((tr>.5)[...,None],c,sc);kaydet(c,'g/turkiye',np.maximum(tr,yan),q=84)
    # kabartma: renklerin üstüne binen gölge ve ışık
    h=1+(h-1)*(1-gl*.9);d=np.clip(1-h,0,1);l=np.clip(h-1,0,1);A=np.where(d>0,np.clip(d*1.02,0,.8),np.clip(l*.62,0,.55))*tr
    R=np.where((d>0)[...,None],np.array([14,20,44],np.float32),np.array([255,247,224],np.float32))
    if KIS:
        o=kar(z,k,T[0])*(1-gl)*np.clip(G(tr,1.2)*2-1,0,1)*1.25;o=np.clip(o,0,.9);b=G(h,.6);kr=ramp(np.clip(b,.3,1.6),[(.3,'#6f8bbd'),(.75,'#a9bfe0'),(1,'#d6e2f3'),(1.3,'#f4f8fe'),(1.6,'#ffffff')]);n=o+A*(1-o);R=(kr*o[...,None]+R*(A*(1-o))[...,None])/np.maximum(n,1e-3)[...,None];A=n
    im=np.dstack([R,A*255]).clip(0,255).astype(np.uint8);im=Image.fromarray(im);im.resize((int(im.width*.8),int(im.height*.8)),Image.LANCZOS).save('g/kabartma.webp',quality=36,alpha_quality=36,method=6)
def indir():
    os.makedirs('dem',exist_ok=True);os.makedirs('font',exist_ok=True);os.makedirs('g',exist_ok=True);L=[]
    tx=lambda lon,z:(lon+180)/360*2**z
    ty=lambda lat,z:(1-math.log(math.tan(math.radians(lat))+1/math.cos(math.radians(lat)))/math.pi)/2*2**z
    for z,(a,b,c,d) in {8:(24.6,45.8,35.2,42.8),7:(15,55,27,50)}.items():
        for x in range(int(tx(a,z)),int(tx(b,z))+1):
            for y in range(int(ty(d,z)),int(ty(c,z))+1):
                f=f'dem/{z}_{x}_{y}.png'
                if not os.path.exists(f):L.append(f'url="https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"\noutput="{f}"')
    for f,u in(('Cinzel','cinzel/Cinzel'),('CormorantGaramond-Italic','cormorantgaramond/CormorantGaramond-Italic')):
        if not os.path.exists(f'font/{f}.ttf'):L.append(f'url="https://raw.githubusercontent.com/google/fonts/main/ofl/{u}%5Bwght%5D.ttf"\noutput="font/{f}.ttf"')
    if L:open('l.txt','w').write('\n'.join(L));subprocess.run(['curl','-sSL','--globoff','--parallel','--parallel-max','16','-K','l.txt'],check=True)
def maske():
    s=open(KOK+'/js/oyun.js',encoding='utf-8').read();i=s.index('const P=[');ps=re.findall(r'\{n:"([^"]+)",d:"([^"]+)"',s[i:])[:83];y=json.load(open(KOK+'/tools/harita/komsu.json'));SP=''.join(d for _,d in ps);ND=y['ND']
    json.dump({'NBB':y['NBB'],'KBR':y['KBR'],'ND':ND},open('yol.json','w'))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
        for f,bx,d in(('m2_tr',B,SP),('m2_nd',B,ND),('m_t_tr',T,SP),('m_t_nd',T,ND)):
            x0,y0,x1,y1,k=bx;W,H=round((x1-x0)*k),round((y1-y0)*k);pg=b.new_page(viewport={'width':W,'height':H})
            pg.set_content(f'<body style="margin:0;background:#000"><svg width="{W}" height="{H}" viewBox="{x0} {y0} {x1-x0} {y1-y0}" style="display:block"><path d="{d}" fill="#fff" stroke="#fff" stroke-width="{.5 if f=="m_t_tr" else 0}"/></svg>');pg.screenshot(path=f+'.png');pg.close()
        b.close()
    v=ornek(7,*B);np.save('b2.npy',v);np.save('t.npy',ornek(8,*T));k=B[4];tr,nd=msk('m2_tr.png'),msk('m2_nd.png');d=EDT(tr<.5)/k
    de=np.clip((G((v>.5).astype(np.float32),1.0)-.5)*2.6+.5,0,1);l,n=label(de>.5);c=np.bincount(l.ravel());kk=np.isin(l,np.where(c>60)[0])&(l>0);de*=G(kk.astype(np.float32),.7)>.2
    w=np.clip((d-3)/3,0,1);np.save('nd2.npy',np.clip(nd*(1-w)+de*w,0,1).astype(np.float32))
def adlar():
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont as IV
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    CZ=IV(TTFont('font/Cinzel.ttf'),{'wght':700});CG=IV(TTFont('font/CormorantGaramond-Italic.ttf'),{'wght':700})
    Y=json.load(open('yol.json'))
    def yaz(F,t,s,ls,yer):  # yer(u) -> x,y,açı ; u = ortadan uzaklık
        gs,cm,k=F.getGlyphSet(),F.getBestCmap(),s/F['head'].unitsPerEm;w=[gs[cm[ord(c)]].width*k for c in t];W=sum(w)+ls*(len(t)-1);u=-W/2;o=[]
        for c,a in zip(t,w):
            x,y,r=yer(u+a/2);cs,sn=math.cos(r),math.sin(r);p=SVGPathPen(gs,ntos=lambda v:('%.2f'%v).rstrip('0').rstrip('.'))
            gs[cm[ord(c)]].draw(TransformPen(p,(k*cs,k*sn,k*sn,-k*cs,x-a/2*cs,y-a/2*sn)));o.append(p.getCommands());u+=a+ls
        return ''.join(o)
    def duz(x,y,r):r=math.radians(r);return lambda u:(x+u*math.cos(r),y+u*math.sin(r),r)
    def egri(x0,y0,cx,cy,x1,y1):
        P=[((1-t)**2*x0+2*t*(1-t)*cx+t*t*x1,(1-t)**2*y0+2*t*(1-t)*cy+t*t*y1)for t in[i/200 for i in range(201)]];L=[0]
        for a,b in zip(P,P[1:]):L.append(L[-1]+math.dist(a,b))
        def f(u):
            q=min(max(L[-1]/2+u,0),L[-1]*.9999);i=next(i for i in range(200)if L[i+1]>q);t=(q-L[i])/(L[i+1]-L[i]);a,b=P[i],P[i+1];return a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,math.atan2(b[1]-a[1],b[0]-a[0])
        return f
    # yerler hesaplanmıştır: her ad kendi ülkesinin sınırları içindedir (ulke.json, tests/harita-testi.py denetler)
    ul=[('BULGARİSTAN',55.6,-3.1,10.5,0,2.1),('KOSOVA',-174.6,-8.6,7.5,0,0.9),('KKTC',426,438.4,6.4,0,0.6),('GÜNEY KIBRIS',392.8,457,6,0,0.55),('ROMANYA',30.8,-146,13,0,4.5),('RUSYA',945,-35,12.5,0,6.2),('GÜRCİSTAN',908.6,36.9,10,0,2),('AZERBAYCAN',1070,111.5,10,0,1.3),('İRAN',970,238,12,0,5.4),('IRAK',878.1,341.1,12,0,5.4),('SURİYE',616.5,377.1,12,0,4.2),('LÜBNAN',541.6,490.2,6,0,0.6),('YUNANİSTAN',30,80.5,8,0,2.4),('UKRAYNA',444,-300,14,0,5.6),('SIRBİSTAN',-136,-50.5,10,0,2.2),('KUZEY',-121.7,41.7,7.5,0,0.9),('MAKEDONYA',-121.7,50.9,7.5,0,0.9),('ARNAVUTLUK',-207,112,6.5,0,0.8),('ERMENİSTAN',943.6,112.3,8,5,0.8)]
    A,AK=[''.join(yaz(CZ,t,s,ls,duz(x,y,r))for t,x,y,s,r,ls in ul if(s<8.1)==k)for k in(0,1)]
    D=yaz(CG,'Karadeniz',26,13,egri(330,30,482,-10,634,30))+yaz(CG,'Akdeniz',16,3.2,egri(236,404,296,396,352,384))+yaz(CG,'Ege Denizi',14,2.4,egri(52,330,30,262,44,186))
    def pus(x,y,r):
        o=f'<g transform="translate({x},{y})" stroke="#0b2c49" stroke-width=".5" opacity=".9"><circle r="{r*.74}" fill="none" stroke="#f3e3b4" stroke-opacity=".55" stroke-width=".9"/><circle r="{r*.62}" fill="none" stroke="#f3e3b4" stroke-opacity=".35" stroke-width=".5" stroke-dasharray="1.2 2.2"/>'
        for q,(l,w,a,b) in(((45),(r*.62,r*.13,'#cdb67c','#7d6a3e')),((0),(r,r*.17,'#fff3cf','#b9964e'))):
            for i in range(4):
                t=q+90*i;o+=f'<g transform="rotate({t})"><path d="M0 {-l}L{w} {-w}L0 0Z" fill="{b}"/><path d="M0 {-l}L{-w} {-w}L0 0Z" fill="{a}"/></g>'
        return o+f'<circle r="{r*.09}" fill="#fff3cf"/><text y="{-r-3}" text-anchor="middle" font-family="Cz" font-weight="800" font-size="{r*.36}" fill="#fff3cf" stroke="none">K</text></g>'
    def gemi(x,y,s,f=1):
        return f'''<g transform="translate({x},{y}) scale({s*f},{s})"><path d="M-20 13Q-10 17 0 13T20 13" fill="none" stroke="#d9f3f5" stroke-opacity=".55" stroke-width="1.1"/><path d="M-15 17Q-6 20 3 17T17 17" fill="none" stroke="#d9f3f5" stroke-opacity=".3" stroke-width="1"/>
    <path d="M-15 5L15 4Q16 1 19 0Q18 10 10 12.500L-9 12.500Q-14 11 -15 5Z" fill="#6b4425"/><path d="M-15 5L15 4L14.500 6.500L-14.300 7.500Z" fill="#a8713d"/><path d="M-1 4V-22M-10 5V-13M9 4V-14" stroke="#4a2f1a" stroke-width="1.1"/>
    <path d="M-1 -20Q10 -12 -1 1Q3 -9 -1 -20Z" fill="#fff4d8"/><path d="M-1 -20Q10 -12 -1 1L-1 -20Z" fill="#efe0b8"/><path d="M-10 -12Q-1 -6 -10 2Z" fill="#f7e8c4"/><path d="M9 -13Q17 -7 9 2Z" fill="#f7e8c4"/><path d="M-1 -22L-8 -24.500L-1 -26Z" fill="#d8412f"/></g>'''
    P=pus(176,448,20).replace(re.search(r'<text y=.*?</text>',pus(176,448,20))[0],'');K=yaz(CZ,'K',8.5,0,duz(176,426,0))
    v=f'''<g fill="none" stroke-linejoin="round" stroke-linecap="round"><path id="nbb" d="{Y['NBB']}" stroke="#10181a" stroke-opacity=".38" stroke-width="2.4"/><path d="{Y['NBB']}" stroke="#efe6c8" stroke-opacity=".5" stroke-width=".9" stroke-dasharray="5 3"/><path d="{Y['KBR']}" stroke="#10181a" stroke-opacity=".38" stroke-width="1.7"/><path d="{Y['KBR']}" stroke="#efe6c8" stroke-opacity=".6" stroke-width=".7" stroke-dasharray="3 1.8"/></g><g class="ad"><g paint-order="stroke"><path d="{A}" fill="#f4ead0" fill-opacity=".62" stroke="#0d1a1c" stroke-opacity=".34" stroke-width="1.4"/><path d="{AK}" fill="#f8f0da" fill-opacity=".82" stroke="#0d1a1c" stroke-opacity=".42" stroke-width="1.2"/><path d="{D}" fill="#e4f6f7" fill-opacity=".8" stroke="#08243f" stroke-opacity=".45" stroke-width="1.4"/></g><g class="pus"><path paint-order="stroke" d="{K}" fill="#fff3cf" stroke="#0b2c49" stroke-width="1.2"/>{P}</g>{gemi(612,56,.62)}{gemi(745,66,.46,-1)}{gemi(500,384,.5)}{gemi(74,258,.40,-1)}</g>'''
    v=re.sub(r'\s*\n\s*','',v);v=re.sub(r'(\d+\.\d{2})\d+',r'\1',v);open('vek.svg','w').write(v)
if __name__=='__main__':
    os.makedirs(sys.argv[1],exist_ok=True);os.chdir(sys.argv[1]);indir();maske()
    with ProcessPoolExecutor(3) as x:[f.result() for f in(x.submit(cevre),x.submit(turkiye),x.submit(adlar))]
    b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
    o='(self.FA_D=self.FA_D||{}).ter='+json.dumps({'c':b('g/cevre.webp'),'t':b('g/turkiye.webp'),'k':b('g/kabartma.webp'),'v':open('vek.svg').read()})+';\n';open(KOK+'/data/ter.js','w').write(o);print('data/ter.js',len(o)//1024,'KB')
