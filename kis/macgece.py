# maç haritası için gece: tek ışık resmi (x -240..1240, y -360..560) ve gece kaleleri
import json,base64,io,re,sys,numpy as np;from PIL import Image;from scipy.ndimage import gaussian_filter as G
K='/tmp/claude-0/s/974029130000/scratchpad/';k=2.0;x0,y0,W,H=-240,-360,int(1480*k),int(920*k);F=lambda *v:np.array(v,np.float32)
x,y,gu,sc=np.load(K+'b3d/isiklar2.npy').T;X,Y=(x-x0)*k,(y-y0)*k;ok=(X>2)&(X<W-3)&(Y>2)&(Y<H-3);X,Y,gu,sc=[q[ok] for q in(X,Y,gu,sc)]
b1=np.zeros((H,W),np.float32);b2=b1.copy();i,j=np.floor(Y-.5).astype(int),np.floor(X-.5).astype(int);fy,fx=Y-.5-i,X-.5-j
for di,dj,w in((0,0,(1-fy)*(1-fx)),(0,1,(1-fy)*fx),(1,0,fy*(1-fx)),(1,1,fy*fx)):np.add.at(b1,(i+di,j+dj),gu*w);np.add.at(b2,(i+di,j+dj),gu*w*sc)
e=G(b1,.6)[...,None]*F(1.,.63,.27)*1.5+G(b2,.7)[...,None]*F(1,.80,.50)*.7+G(b1,2.4)[...,None]*F(1,.56,.22)*.9+G(b1,8)[...,None]*F(1,.52,.18)*.75+G(b1,24)[...,None]*F(1,.48,.22)*.45
e=1-np.exp(-e*1.25);A=np.clip(e.max(-1),0,1);C=np.where(A[...,None]>.004,e/np.maximum(A,1e-4)[...,None],F(1,.62,.27));A=np.where(A<.012,0,A)
im=Image.fromarray((np.dstack([C,A])*255).clip(0,255).astype(np.uint8));b=io.BytesIO();im.save(b,'WEBP',quality=40,alpha_quality=55,method=6);print('ışık resmi KB',len(b.getvalue())//1024,im.size);LS=base64.b64encode(b.getvalue()).decode()
src=open(K+'yil/paket4.py').read().replace(".crop((0,0,572,546))","").replace("PEN0=(sum(pen(K+f'yil/g_img3.{c}.0.webp') for c in 'brg')>=2).astype(np.float32)","PEN0=None");ns={};i=src.index("o=Image.new");exec(src[:i],ns);R=json.load(open(K+'yil/R2.json'))
def gece(a,n,P,sz):
    q0=ns['PEN0'];ns['PEN0']=np.pad(P,((0,4),(0,4)))
    try:o=ns['isle'](a,n)
    finally:ns['PEN0']=q0
    c=np.asarray(o).astype(np.float32).copy();g=np.asarray(a.convert('RGBA')).astype(np.float32)
    if n!='gunduz':c[...,:3]=c[...,:3]*.58+g[...,:3]*(.42*(.62 if n=='gece' else .9))*np.array([.92,.95,1.08],np.float32)
    if n!='gunduz':c[...,:3]=c[...,:3]*(1.18 if n=='gece' else 1.08)+4
    o=Image.fromarray(c.clip(0,255).astype(np.uint8)).resize(sz,Image.LANCZOS);b=io.BytesIO();o.save(b,'WEBP',quality=86,method=6);return base64.b64encode(b.getvalue()).decode()
OK='/home/user/fetih-arenasi/data/img2.js';b=open(OK,encoding='utf-8').read();j=b.index('=',b.index('||{})')+5)+1;J0=json.loads(b[j:].rstrip().rstrip(';'));O={};T=0
def pn(s):
    L=[ns['pen'](K+(f'yil/g_yikik.{c}.{s}.webp' if s else f'yil/g_img3.{c}.0.webp')) for c in 'brg'];h=min(q.shape[0] for q in L);w=min(q.shape[1] for q in L);return (sum(q[:h,:w] for q in L)>=2).astype(np.float32)
PN=[pn(s) for s in range(4)]
# sağlam kale (0) maçta temiz görünüm: karlı büyük kaleden
for v in('gunduz','gece','batim'):
    J=json.loads(json.dumps(J0))
    for c in 'brg':
        for s in range(4):
            e=J[c][s];w,h=Image.open(io.BytesIO(base64.b64decode(e['u']))).size;e['u']=gece(Image.open(K+(f'b3d/y{s}_{c}.png' if s else f'b3d/q0_{c}.png')).convert('RGBA'),v,PN[s],(w,h));T+=len(e['u'])
    O[v]={'ter':R['ter'],'img2':b[:j]+json.dumps(J)+';'}
print('kale KB (3 vakit)',T*3//4096)
O['isik']=LS;json.dump(O,open(K+'yil/M.json','w'))
