# data/isaret.js: her resim webp; boyananlar için ikinci resim (b): gri ton + maske
import io,base64,json,os,numpy as np;from PIL import Image
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','data','isaret.js')
def w(i,q,aq=90):b=io.BytesIO();i.save(b,'WEBP',quality=q,alpha_quality=aq,method=6);return base64.b64encode(b.getvalue()).decode()
AD={'kilic':'kilic2','cekic':'cekic5','kalkan':'kalkan4','sancak':'bayrak2','flama':'bayrak3'}  # seçilen modeller
def ac(a):k,*q=a.split('_');return Image.open('r/%s.png'%'_'.join([AD.get(k,k)]+q)).convert('RGBA')
def gri(ad):
    a=np.asarray(ac(ad)).astype(np.float32)/255;m=np.asarray(ac(ad+'_m')).astype(np.float32)[...,0]/255;L=a[...,:3].mean(-1)
    if ad.split('_')[0] in('sancak','flama'):L=np.clip(.5+(L-.52)*1.7,.12,1)*.96
    else:L=L*1.28
    p=np.clip((a[...,:3].mean(-1)-.72)*1.6,0,.45);t=np.clip(L,0,1);m=np.minimum(m,a[...,3])*(1-p);return Image.fromarray((np.dstack([t,t,t,m])*255).clip(0,255).astype(np.uint8))
O={k:w(ac(k),84) for k in('kilic','cekic','kalkan','kivilcim','toz')};O.update({k+'_b':w(gri(k),82) for k in('kilic','cekic','kalkan')})
N=12
for ad in('sancak','flama'):
    f=[ac(ad+'_%d'%k) for k in range(N)];g=[gri(ad+'_%d'%k) for k in range(N)];W,H=f[0].size;A=Image.new('RGBA',(W*N,H));B=A.copy()
    for k in range(N):A.paste(f[k],(k*W,0));B.paste(g[k],(k*W,0))
    O[ad]=w(A,78,80);O[ad+'_b']=w(B,74,75)
s='(self.FA_D=self.FA_D||{}).isaret='+json.dumps(O,separators=(',',':'))+';';open(D,'w').write(s);print({k:len(v)*3//4096 for k,v in O.items()},len(s)//1024,'KB',(W,H))
