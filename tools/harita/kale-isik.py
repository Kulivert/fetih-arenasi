# Maçtaki akşam ve gece kalelerine alttan vuran sıcak ışık (v7.19, kullanıcı istedi: gece kaleler arazide kaybolmasın).
# data/mac_gece.js ve data/mac_aksam.js yeniden üretildikten sonra BİR KEZ çalıştırılır (iki kez çalışırsa ışık iki kat olur).
# Gündüz kalesinin (data/img2.js) renkleri, dipte güçlü tepede zayıf bir ışıkla gece kalesinin üstüne eklenir.
# Kullanım: python3 tools/harita/kale-isik.py
import json,base64,io,os,re,numpy as np
from PIL import Image
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','data','')
def oku(n):
    s=open(D+n+'.js',encoding='utf-8').read();i=re.search(r'\)\.\w+=',s).end();return s[:i],json.loads(s[i:].rstrip().rstrip(';'))
ac=lambda e:np.asarray(Image.open(io.BytesIO(base64.b64decode(e['u']))).convert('RGBA')).astype(np.float32)
UST,ALT=np.array([.26,.25,.24],np.float32),np.array([.66,.50,.24],np.float32) # tepedeki ve dipteki ışık
DURUM=(1,.85,.7,.3) # sağlam, hasarlı, ağır hasarlı, yıkık
_,G=oku('img2')
for ad,g in(('mac_gece',1),('mac_aksam',.45)):
    b,J=oku(ad)
    for c in 'rbg':
        for s in range(4):
            n,d=ac(J[c][s]),ac(G[c][s]);assert n.shape==d.shape,(ad,c,s)
            y=np.linspace(0,1,n.shape[0],dtype=np.float32)[:,None,None];q=np.clip((y-.25)/.7,0,1);q=q*q*(3-2*q)
            n[...,:3]+=d[...,:3]*(UST+(ALT-UST)*q)*g*DURUM[s]
            o=io.BytesIO();Image.fromarray(n.clip(0,255).astype(np.uint8)).save(o,'WEBP',quality=86,method=6);J[c][s]['u']=base64.b64encode(o.getvalue()).decode()
    open(D+ad+'.js','w',encoding='utf-8').write(b+json.dumps(J,separators=(',',':'))+';');print(ad,os.path.getsize(D+ad+'.js')//1024,'KB')
