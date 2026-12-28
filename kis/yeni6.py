# yeni arazili sahneler (b3d/z6) -> oyunun data/*.js dosyaları
import numpy as np,json,base64,io,re
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as T
K='/tmp/claude-0/s/974029130000/scratchpad/';Z=K+'b3d/z6/';D='/home/user/fetih-arenasi/data/';V=['gece','seher','safak','dogus','kusluk','gunduz','ikindi','batim','alaca','aksam']
def oku(ad):s=open(D+ad+'.js',encoding='utf-8').read();return json.loads(s[s.index('=',s.index('.'+ad))+1:].rstrip().rstrip(';'))
def yaz(ad,v):s='(self.FA_D=self.FA_D||{}).'+ad+'='+json.dumps(v,separators=(',',':'),ensure_ascii=False)+';';open(D+ad+'.js','w',encoding='utf-8').write(s);print(ad,len(s)//1024,'KB')
def web(im,q):b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6);return b.getvalue()
def cw(v):
    im=Image.open(Z+'c_%s.png'%v).convert('RGB');assert im.size==(2048,1024),im.size;d=web(im,80);open(Z+'cw_%s.webp'%v,'wb').write(d);return v,base64.b64encode(d).decode()
R=dict(T(4).map(cw,V))
for v in V:
    if v!='gunduz':yaz('gk_'+v,R[v])
t=Image.fromarray(np.load(Z+'yok_takim.npz')['im'].astype(np.float32).clip(0,255).astype(np.uint8));t.save(Z+'takim.png')
m=oku('menu');m={k:x for k,x in m.items() if k in('c0','c1')};m['z']=R['gunduz'];m['t']=base64.b64encode(web(t.resize((1100,550),Image.LANCZOS),80)).decode();yaz('menu',m)
g=oku('gok');ka=np.load(Z+'yok_gunduz.npz')['ka'].astype(np.float32);H,W=ka.shape;uf=H-ka.sum(0);uf=uf.reshape(512,-1).mean(1)/H;print('ufuk eski',min(g['u']),max(g['u']),'yeni',uf.min(),uf.max());g['u']=[round(float(x),5) for x in uf];yaz('gok',g)
o=Image.new('RGB',(1860,5*470))
for i,v in enumerate(V):o.paste(Image.open(Z+'c_%s.png'%v).convert('RGB').resize((925,462),Image.LANCZOS),((i%2)*932,(i//2)*470))
o.save(K+'yil/s.png')
