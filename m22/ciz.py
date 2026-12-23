# bölünmeyi çizer, alan ve kale sığma ölçer: ciz.gor(listeler, dosya)
import json,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
D=np.load('iller.npz');AD=json.load(open('iller.json'));L=D['L'];A=D['A']
sys.path.insert(0,'/home/user/fetih-arenasi/tools/harita')
import importlib.util,re
src=open('/home/user/fetih-arenasi/tools/harita/orta.py',encoding='utf-8').read();src=src[:src.index('if __name__')].replace('from playwright.sync_api import sync_playwright','').replace('os.path.abspath(__file__)','"/home/user/fetih-arenasi/tools/harita/orta.py"');exec(src)
FT=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
def gor(G,f,ad=None):
    m=np.full(len(AD),-1);[m.__setitem__(AD.index(x),k) for k,v in enumerate(G) for x in v];assert (m>=0).all(),[AD[i] for i in range(len(AD)) if m[i]<0]
    R=np.where(L>=0,m[L],-1);im=np.full(R.shape+(3,),(38,66,96),np.uint8);r=np.random.default_rng(5)
    import colorsys
    for k in range(len(G)):im[R==k]=[int(255*c) for c in colorsys.hsv_to_rgb((k*.618)%1,.45,.82)]
    e=np.zeros(R.shape,bool);e[:-1]|=R[:-1]!=R[1:];e[:,:-1]|=R[:,:-1]!=R[:,1:]
    from scipy.ndimage import binary_dilation as bd
    im[bd(e,iterations=2)]=255;I=Image.fromarray(im).resize((1500,636),Image.LANCZOS);d=ImageDraw.Draw(I);S2=Image.fromarray((R+1).astype(np.uint8)).resize((2000,848),Image.NEAREST);M2=np.asarray(S2);T=[]
    for k,v in enumerate(G):
        n=(ad[k] if ad else v[0]);a=A[[AD.index(x) for x in v]].sum();b=bolge(M2==k+1,n);x,y=b[0]*1.5,b[1]*1.5;w=26*1.5*max(b[2],0)
        if b[2]:d.rectangle((x-w,y-35*1.5*b[2],x+w,y+15*1.5*b[2]),outline=(20,20,20),width=2)
        d.text((x,y+22),'%s\n%d'%(n,a),fill=(0,0,0),font=FT,anchor='mm',align='center');T.append((n,round(a),b[2],round(b[3],2),','.join(v)))
    I.save(f);return T
if __name__=='__main__':
    U=[]
    for f in sys.argv[2:]:
        for E,G in json.load(open(f)):
            q=sorted(map(sorted,G))
            if q not in [u[1] for u in U]:U.append((E,q,G))
    U.sort(key=lambda u:u[0])
    for n,(E,_,G) in enumerate(U[:int(sys.argv[1])]):
        print('=====',n,round(E,3));[print('  ',*t) for t in gor(G,'g%d.png'%n)]
