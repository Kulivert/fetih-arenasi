# açılış (yükleme) ekranı: giriş ekranının gün batımı, altın yazı, kılıçlar. Yazı FCz yazı tipinden çizgiye çevrilir, dosya beklemez.  python3 -I yap.py KÖK
import sys,re,json,base64,io,urllib.parse
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
R=sys.argv[1]+'/'
s=open(R+'data/ferman.js',encoding='utf-8').read();F=dict(re.findall(r'[{,](\w+):"([^"]*)"',s))
fs=[TTFont(io.BytesIO(base64.b64decode(v))) for k,v in F.items() if k in('cz','cx')]
def ciz(t,ls=.045):
    x=0;o=[]
    for c in t:
        f=next(f for f in fs if ord(c) in f.getBestCmap() or c==' ');g=f.getGlyphSet();cm=f.getBestCmap();n=cm.get(ord(c));u=f['head'].unitsPerEm
        if n is None:x+=280;continue
        if 'fvar' in f:pass
        p=SVGPathPen(g,ntos=lambda v:str(round(v)));g[n].draw(TransformPen(p,(1000/u,0,0,-1000/u,x,0)));o.append(p.getCommands());x+=g[n].width*1000/u+ls*1000
    return ''.join(o),x
d,w=ciz('FETİH ARENASI');print('yazı',round(w),len(d))
js=open(R+'js/oyun.js',encoding='utf-8').read();K=re.search(r"const GCK='([^']+)'",js)[1];D=re.search(r"GCD='([^']+)'",js)[1]
W=1000;k=(W-60)/w;H=330
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{D}<defs><linearGradient id="a" x2="0" y2="1"><stop offset=".1" stop-color="#fffbe6"/><stop offset=".45" stop-color="#fbe19a"/><stop offset=".66" stop-color="#cf9133"/><stop offset=".9" stop-color="#f9d988"/></linearGradient><linearGradient id="c"><stop stop-color="#f7d98c" stop-opacity="0"/><stop offset=".25" stop-color="#f7d98c"/><stop offset=".5" stop-color="#fff6d6"/><stop offset=".75" stop-color="#f7d98c"/><stop offset="1" stop-color="#f7d98c" stop-opacity="0"/></linearGradient></defs><g transform="translate(500 84) scale(2.35)"><g transform="rotate(-38) scale(-1 1)">{K}</g><g transform="rotate(38)">{K}</g></g><g transform="translate({30+.0225*1000*k:.1f} 272) scale({k:.4f})"><path d="{d}" fill="#3d2208" fill-opacity=".85" transform="translate(0 34)"/><path d="{d}" fill="url(#a)"/></g></svg>'
u='data:image/svg+xml,'+urllib.parse.quote(svg,safe=" =:/'(),;-.").replace('"',"'")
open('/tmp/claude-0/s/974029130000/scratchpad/acilis/logo.svg','w').write(svg);print('logo',len(u))
# alacakaranlık bulutu: menü bulutundan küçük kesit
from PIL import Image,ImageFilter
import numpy as np
M=open(R+'data/menu.js',encoding='utf-8').read();b=re.search(r'"b1":"([^"]+)"',M)[1].split(',')[-1];c=Image.open(io.BytesIO(base64.b64decode(b))).convert('RGBA').resize((520,146),Image.LANCZOS);a=np.asarray(c).astype(float);l=a[...,:3].mean(-1)/255
q=np.linspace(0,1,146)[:,None];ust=np.array([246,196,170.]);alt=np.array([74,84,140.]);r=alt+(ust-alt)*np.clip((l*1.5-.45)*(1.1-.75*q),0,1)[...,None]
b=io.BytesIO();Image.fromarray(np.dstack([r,a[...,3]*.92]).clip(0,255).astype('uint8')).save(b,'webp',quality=46,alpha_quality=60,method=6);B='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode();print('bulut',len(B))
p=R+'index.html';s=open(p,encoding='utf-8').read();i=s.index('html::before{content:"";position:fixed;z-index:2147483001');j=s.index('@keyframes spl{');
css=('/* açılış ekranı: giriş ekranıyla aynı gökyüzü ve ufuk; logo index içinde çizili, dosya beklemez */'
 'html::before{content:"";position:fixed;z-index:2147483001;--lw:min(calc(76*var(--vw)),calc(128*var(--vh)),760px);left:50%;top:50%;width:var(--lw);height:calc(var(--lw)*.33);margin:calc(var(--lw)*-.2) 0 0 calc(var(--lw)/-2);background:url("'+u+'") center/contain no-repeat;transition:opacity .35s,visibility 0s .35s}'
 'html::after{content:"";position:fixed;inset:0;z-index:2147483000;background:url("'+B+'") calc(50% - 47*var(--vw)) calc(100% - 6*var(--vh))/calc(70*var(--vw)) auto no-repeat,url("'+B+'") calc(50% + 62*var(--vw)) calc(100% + 1*var(--vh))/calc(78*var(--vw)) auto no-repeat,radial-gradient(circle calc(46*var(--vh)) at 50% 43%,#fff3d0e6 0,#ffd394a8 22%,#ffab6645 52%,#ff9a5a00 100%),linear-gradient(180deg,#0b1a3c 0,#33427f 20%,#a95f80 34%,#ffb877 43%,#33406b 44%,#0a1730 100%);transition:opacity .35s,visibility 0s .35s}'
 '#vsp::before,#vsp::after{content:"";position:fixed;--lw:min(calc(76*var(--vw)),calc(128*var(--vh)),760px);left:50%;top:calc(50% + var(--lw)*.175);width:calc(var(--lw)*.42);margin-left:calc(var(--lw)*-.21);height:max(4px,calc(1.200*var(--vh)));border-radius:9px;background:linear-gradient(90deg,#f0a624,#ffd257 55%,#fff0b4);transform-origin:0 50%;animation:spl 3s cubic-bezier(.1,.7,.3,1) forwards}#vsp::before{background:#06152ba6;box-shadow:0 0 0 1.200px #e2b35a;animation:none}')
s=s[:i]+css+s[j:]
s=s.replace('font:600 13px/1 system-ui,sans-serif;letter-spacing:.06em;transition:opacity .35s','font:600 12px/1 system-ui,sans-serif;letter-spacing:.06em;transition:opacity .35s',1)
s=s.replace('<meta name="theme-color" content="#103b5c">','<meta name="theme-color" content="#0b1a3c">')
open(p,'w',encoding='utf-8').write(s)
m=open(R+'manifest.webmanifest',encoding='utf-8').read().replace('#103b5c','#0b1a3c');open(R+'manifest.webmanifest','w',encoding='utf-8').write(m)
