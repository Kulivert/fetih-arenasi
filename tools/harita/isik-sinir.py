# Gece ışıkları iki yakanın sınırını boğmasın: data/mac_isik.js içinde İstanbul Boğazı boyunca ışığı kısar.
#   python3 -I tools/harita/isik-sinir.py      (ışık dosyası yeniden üretilirse bir kez çalıştırılır; sonra tools/surum.py)
# Görsel haritaya x=-240, y=-360, 1480x920 olarak yerleşir (js/gok.js macVakit).
import base64,io,os,re,numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt as EDT
from playwright.sync_api import sync_playwright
KOK=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));DOS=KOK+'/data/mac_isik.js'
IC,DIS=3.0,7.5  # harita birimi: IC'e kadar ışık yok, DIS'ten sonra tam
s=open(DOS,encoding='utf-8').read();v=re.search(r'"([A-Za-z0-9+/=]{1000,})"',s).group(1)
im=np.asarray(Image.open(io.BytesIO(base64.b64decode(v))).convert('RGBA')).copy();k=im.shape[1]/1480
o=open(KOK+'/js/oyun.js',encoding='utf-8').read();P=dict(re.findall(r'\{n:"([^"]+)",d:"([^"]+)"',o[o.index('const P=['):]))
x0,y0,w,h=140,40,130,90;a,b=int((x0+240)*k),int((y0+360)*k);W,H=int(w*k),int(h*k)
def maske(d):
    g.set_content(f'<body style="margin:0;background:#000"><svg width="{W}" height="{H}" viewBox="{x0} {y0} {w} {h}" style="display:block"><path d="{d}" fill="#fff"/></svg>')
    return np.asarray(Image.open(io.BytesIO(g.screenshot())).convert('L'))>127
with sync_playwright() as p:
    t=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');g=t.new_page(viewport={'width':W,'height':H})
    A,B=maske(P['İstanbul']),maske(P['İstanbul Anadolu']);t.close()
d=np.maximum(EDT(~A),EDT(~B))/k;q=np.clip((d-IC)/(DIS-IC),0,1);q=q*q*(3-2*q)
im[b:b+H,a:a+W,3]=(im[b:b+H,a:a+W,3]*q).astype(np.uint8)
u=io.BytesIO();Image.fromarray(im).save(u,'WEBP',quality=70,alpha_quality=70,method=6)
open(DOS,'w',encoding='utf-8').write(s.replace(v,base64.b64encode(u.getvalue()).decode()));print('data/mac_isik.js',len(v)*3//4//1024,'->',len(u.getvalue())//1024,'KB')
