# Zafer müziği plakları: renkli mineli plak zemini + altın çerçeve + altın kabartma amblem. python3 -I ciz.py [ad …]
# Siluetler: game-icons (CC BY 3.0) ve kendi çizimlerim. Kabartma, uzaklık dönüşümünden yükseklik haritası çıkarılıp ışıklandırılarak elde edilir.
import json,sys,os,numpy as np
from scipy.ndimage import distance_transform_edt as EDT,gaussian_filter as G,label
from PIL import Image
from playwright.sync_api import sync_playwright
N=720;C=N/2;I=json.load(open('paket/package/icons.json'))['icons']
ic=lambda ad:I[ad]['body']
AY='<path d="M376.9 151.2A160 160 0 1 0 376.9 360.8A130 130 0 1 1 376.9 151.2Z"/>'
BOLT='<path d="M292 40L150 286H246L196 472L372 212H268L330 40Z"/>'
BULUT='<path d="M128 330a78 78 0 0 1-6-155a104 104 0 0 1 196-34a82 82 0 0 1 92 74a60 60 0 0 1-22 115z"/>'
GUNES='<g>'+''.join(f'<path d="M256 34L276 118H236Z" transform="rotate({a} 256 256)"/>' for a in range(0,360,20))+'<circle cx="256" cy="256" r="126"/></g>'
KUM='<path d="M0 372C84 322 150 338 214 366C284 396 366 390 512 326V512H0Z"/>'
KUM2='<path d="M0 424C110 396 190 420 270 436C360 452 430 432 512 402V512H0Z"/>'
DAVON='<circle cx="256" cy="256" r="186"/>'   # savaş davulu önden
DAVCEM='<path fill-rule="evenodd" d="M256 70a186 186 0 1 0 .1 0ZM256 112a144 144 0 1 1-.1 0Z"/>'
HALKA='<path fill-rule="evenodd" d="M256 150a106 106 0 1 0 .1 0ZM256 172a84 84 0 1 1-.1 0Z"/><circle cx="256" cy="256" r="40"/>'
DAVPER=''.join(f'<circle cx="256" cy="91" r="11.500" transform="rotate({a} 256 256)"/>' for a in range(0,360,24))
TOKMAK='<g transform="rotate(45 256 256)"><rect x="244" y="96" width="24" height="372" rx="12"/><rect x="216" y="30" width="80" height="96" rx="36"/></g><g transform="rotate(-45 256 256)"><rect x="244" y="96" width="24" height="372" rx="12"/><rect x="216" y="30" width="80" height="96" rx="36"/></g>'
# katman: (svg gövdesi, ölçek, x, y, dönüş, malzeme, pah genişliği, yükseklik)
M={
 'mu_klasik':dict(z=('#2d6fc4','#0b2a5c'),k=[(ic('trumpet'),.86,0,0,0,'altin',22,1)]),
 'mu_mehter':dict(z=('#d8383f','#640b17'),k=[(AY,.40,0,-128,-90,'altin',20,1),(ic('drum'),.74,0,62,0,'altin',20,1)]),
 'mu_epik':dict(z=('#8a4be0','#33106e'),k=[(ic('trumpet-flag'),.84,0,4,0,'altin',18,1.05)]),
 'mu_nese':dict(z=('#f0559a','#8b1454'),k=[(ic('party-popper'),.86,0,0,0,'altin',20,1)],konf=1),
 'mu_canlar':dict(z=('#2fae74','#0a4a35'),k=[(ic('ringing-bell'),.90,0,-2,0,'altin',46,1)]),
 'mu_ejder':dict(z=('#cf3a22','#3f0708'),k=[(ic('spiked-dragon-head'),.90,6,2,0,'altin',20,1)],kor=.42),
 'mu_firtina':dict(z=('#4f86c4','#101f42'),k=[(BULUT,.94,0,-62,0,'gumus',46,1),(BOLT,.80,4,74,6,'altin',22,1.15)],simsek=1),
 'mu_deniz':dict(z=('#1fb3c4','#063e58'),k=[(ic('ship-wheel'),.92,0,0,0,'altin',18,1)]),
 'mu_golge':dict(z=('#6a55b8','#110b2a'),k=[(ic('hood'),.90,0,-4,0,'celik',40,1.1)],goz=1),
 'mu_col':dict(z=('#ffe0a0','#b06a22'),k=[(GUNES,.92,0,-26,0,'altin',16,.7),(ic('djembe'),.78,0,34,0,'kizil',22,1.1)]),
 'mu_savas':dict(z=('#8a4038','#260d0e'),k=[(TOKMAK,1.06,0,0,0,'altin',24,.85),(DAVON,.74,0,0,0,'deri',14,1),(DAVCEM,.74,0,0,0,'bronz',16,1.35),(DAVPER,.74,0,0,0,'altin',8,1.6),(HALKA,.74,0,0,0,'kizil',9,.8)]),
 'mu_anka':dict(z=('#ff8a2a','#7a1207'),k=[(ic('eagle-emblem'),.92,0,4,0,'altin',16,1.05)],kor=1),
}
def hx(c):return np.array([int(c[i:i+2],16) for i in(1,3,5)],float)/255
RAMPA={ # koyudan açığa: ışık değeri → renk
 'altin':[(0,'#2b1402'),(.22,'#7a4306'),(.46,'#d08a1c'),(.66,'#ffc63f'),(.84,'#ffe88f'),(1,'#fffdf0')],
 'gumus':[(0,'#1a2634'),(.25,'#5b6c80'),(.5,'#a3b4c6'),(.7,'#dbe6f0'),(.86,'#f7fbff'),(1,'#ffffff')],
 'celik':[(0,'#0c0f1c'),(.25,'#2f3650'),(.5,'#66708f'),(.7,'#a3aecb'),(.86,'#dfe7fb'),(1,'#ffffff')],
 'bronz':[(0,'#2a0f02'),(.25,'#7a3608'),(.5,'#c26a1a'),(.7,'#ee9b3a'),(.86,'#ffc981'),(1,'#fff1d8')],
 'kizil':[(0,'#240503'),(.25,'#6d140c'),(.5,'#b5301c'),(.7,'#e4603a'),(.86,'#ffb08a'),(1,'#fff0e4')],
 'deri':[(0,'#3a1c0c'),(.25,'#8a5a34'),(.5,'#cfa270'),(.7,'#efd2a4'),(.86,'#fdebcb'),(1,'#fffaf0')]}
def renk(m,v):
    r=RAMPA[m];x=[a for a,_ in r];c=np.array([hx(b) for _,b in r]);return np.stack([np.interp(v,x,c[:,i]) for i in range(3)],-1)
yy,xx=np.mgrid[0:N,0:N].astype(float);X=(xx-C+.5)/C;Y=(yy-C+.5)/C;R=np.hypot(X,Y);T=np.arctan2(Y,X)
def isik(h,k=1.0):
    # yükseklik → yüzey yönü → stüdyo ışığı (sol üstte yumuşak kutu, altta sıcak yansıma, ufukta koyu şerit)
    gy,gx=np.gradient(h);n=1/np.sqrt((k*gx)**2+(k*gy)**2+1);nx,ny=-k*gx*n,-k*gy*n
    a=np.clip(-(nx*.55+ny*.83),-1,1);rz=2*n*n-1;rx,ry=2*n*nx,2*n*ny
    yum=np.exp(-(((rx+.52)/.42)**2+((ry+.66)/.34)**2));alt=np.exp(-(((rx-.45)/.5)**2+((ry-.7)/.28)**2));ufuk=np.exp(-((ry-.18)/.16)**2)*(1-n)
    return np.clip(.47+.36*a+.55*yum+.20*alt-.42*ufuk-.06*(1-rz),0,1)
def pah(m,w):
    d=EDT(m>.5);t=np.clip(d/w,0,1);return np.sqrt(1-(1-t)**2)*w
def maskeler():
    S={}
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':N,'height':N})
        for ad,o in M.items():
            for i,(sv,s,x,y,r,*_) in enumerate(o['k']):
                g.set_content(f'<body style="margin:0;background:#000"><svg viewBox="0 0 512 512" width="{N}" height="{N}" style="display:block;color:#fff" fill="#fff"><g transform="translate({256+x} {256+y}) rotate({r}) scale({s*.72}) translate(-256 -256)">{sv}</g></svg>')
                q=f'ara/{ad}_{i}.png';g.screenshot(path=q);S[ad,i]=np.asarray(Image.open(q).convert('L'),float)/255
        b.close()
    return S
def ciz(ad,S):
    o=M[ad];a,z=hx(o['z'][0]),hx(o['z'][1]);im=np.zeros((N,N,3));DR=.985;HR=.835   # çerçeve dış/iç yarıçap
    # plak zemini: ortası açık, kenarı koyu mine; ince oluklar ve plağın çapraz ışığı
    t=np.clip(R/HR,0,1);b=a+(z-a)*(t**1.35)[...,None];rs=np.random.RandomState(7);ol=np.interp(R*N,np.arange(N*2),G(rs.randn(N*2),1.1));isn=np.cos(2*(T+.80))
    pl=np.clip(isn,0,1)**7;b=b*(1+.10*ol*(R>.16))[...,None]+(np.array([1,1,1])*.30*(pl*np.clip((R-.08)/.2,0,1)*(1+.55*ol))[...,None])*(a*.65+.35)
    b=b*(1-.55*np.clip((R-HR+.13)/.13,0,1)**2)[...,None];im=b
    if o.get('kor'):   # yükselen kor ışığı
        im=im+hx('#ffcf4a')*(.75*o['kor']*np.exp(-((X/.42)**2+((Y-.45)/.62)**2)))[...,None]
    # amblem katmanları
    H=np.zeros((N,N))
    for i,(sv,s,x,y,r,m,w,yk) in enumerate(o['k']):
        k=S[ad,i]; g=np.roll(np.roll(k,11,0),7,1);im=im*(1-.62*G(g,9)*(1-k))[...,None];im=im*(1-.5*G(k,3.2)*(1-k))[...,None]
        h=G(pah(k,w),1.15);v=isik(h,1.15*yk)+.13*np.clip(-(X*.45+Y*.9),-1,1)*k+.05*G(rs.randn(N,N),(.7,6));ka=np.clip(EDT(k>.5)/3.2,0,1);v=np.clip(v*(.72+.28*ka),0,1)
        if m=='deri':v=np.clip(.62+.18*(-(X*.6+Y*.8))+.10*G(rs.randn(N,N),2.2)*2,0,1)*(.8+.2*ka)
        rk=renk(m,v)
        if o.get('konf') or o.get('goz'):
            lb,n=label(k>.35);al=[(int((lb==q).sum()),q) for q in range(1,n+1)];buy=max(al)[1]
            if o.get('konf'):
                sr=sorted((q for a_,q in al if q!=buy),key=lambda q:np.argwhere(lb==q).mean(0)[1])
                for u,q in enumerate(sr):
                    cy,cx=np.argwhere(lb==q).mean(0)
                    if cx-cy*-.0<N*.52 and cy>N*.44 and cx<N*.5:continue   # külahın şeritleri altın kalır
                    c=hx(['#5fe0ff','#fff27a','#b4ff70','#ffffff','#ffd0ea'][u%5]);w_=G((lb==q).astype(float),.8)>.3;rk[w_]=((.50+.62*np.clip(v,0,1))[...,None]*c+.35*np.clip(v-.55,0,1)[...,None])[w_]
            else:
                gz=np.zeros((N,N))
                for a_,q in al:
                    if q!=buy and a_<max(al)[0]*.2 and np.argwhere(lb==q).mean(0)[0]<N*.62:gz=np.maximum(gz,(lb==q)*1.)
                GZ=G(gz,.9);rk=rk*(1-GZ[...,None])+hx('#d9fbff')*GZ[...,None];ISI=GZ
        im=im*(1-k[...,None])+rk*k[...,None]
    if o.get('goz'):   # kukuletanın altında parlayan gözler
        im=im+hx('#4fd8ff')*(1.5*G(ISI,9)+2.2*G(ISI,26))[...,None]
    if o.get('simsek'):
        k=S[ad,1];im=im+hx('#ffd65a')*((.55*G(k,12)+.55*G(k,34))*(1-k))[...,None]
    # çerçeve: yuvarlak kesitli altın halka, iç kenarda boncuk dizisi
    d=np.minimum(DR-R,R-HR)*C;w=(DR-HR)*C/2;hh=np.sqrt(np.clip(1-(1-np.clip(d/w,0,1))**2,0,1))*w;kr=np.clip((np.minimum(DR-R,R-HR))*C+.5,0,1);v=isik(G(hh,.8),.92)
    im=im*(1-.6*(G((R>HR).astype(float),9)*(R<=HR)))[...,None];im=im*(1-kr[...,None])+renk('altin',v)*kr[...,None]
    nb=44;br=(DR+HR)/2;th=(T+np.pi)*nb/(2*np.pi);dt=(th-np.floor(th)-.5)*2*np.pi/nb*br;db=np.hypot(dt,R-br)*C;rb=11.5;hb=np.sqrt(np.clip(rb*rb-db*db,0,None));kb=np.clip(rb-db+.5,0,1);vb=isik(G(hb,.6),1.0)
    im=im*(1-.55*np.clip(1-(db-rb)/5,0,1)*(1-kb)*kr)[...,None];im=im*(1-kb[...,None])+renk('altin',np.clip(vb*1.05,0,1))*kb[...,None]
    # cam parlaklığı (üstte yumuşak hilal)
    cam=np.clip(1-np.hypot(X*.92,(Y+1.02)*.82)/1.02,0,1)**.8*(R<HR-.02)*(1-np.clip((R-HR+.08)/.06,0,1));im=im+(1-im)*(.20*cam)[...,None]
    al=np.clip((DR-R)*C+.5,0,1);return np.dstack([np.clip(im,0,1),al])
if __name__=='__main__':
    os.makedirs('ara',exist_ok=True);os.makedirs('cik',exist_ok=True);sec=sys.argv[1:]
    if sec:
        for k in list(M):
            if k not in sec:del M[k]
    S=maskeler()
    for ad in M:
        f=ciz(ad,S);p=f.copy();p[...,:3]*=p[...,3:];im=Image.fromarray((np.clip(p,0,1)*255).astype('uint8'),'RGBA').resize((168,168),Image.LANCZOS);q=np.asarray(im,float)/255;q[...,:3]=np.where(q[...,3:]>0,q[...,:3]/np.maximum(q[...,3:],1e-3),0);im=Image.fromarray((np.clip(q,0,1)*255).astype('uint8'),'RGBA');im.save(f'cik/{ad}.png');im.save(f'cik/{ad}.webp',quality=82,method=6,alpha_quality=80)
    L=[k for k in M];s=Image.new('RGB',(6*212+20,((len(L)+5)//6)*(212+70)+10),'#12304a')
    for i,k in enumerate(L):
        m=Image.open(f'cik/{k}.png');x=20+i%6*212;y=10+i//6*282;s.paste(m,(x,y),m);q=m.resize((56,56),Image.LANCZOS);s.paste(q,(x+20,y+202),q);q=m.resize((40,40),Image.LANCZOS);s.paste(q,(x+100,y+210),q)
    s.save('s.png');print({k:os.path.getsize(f'cik/{k}.webp') for k in M})
