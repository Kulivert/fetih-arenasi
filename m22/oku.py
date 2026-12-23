# il çokgenleri -> maske, alan, moment, ortak sınır uzunluğu (iller.npz, iller.json)
import re,json,numpy as np
from PIL import Image,ImageDraw
s=open('/home/user/fetih-arenasi/js/oyun.js',encoding='utf-8').read();i=s.index('const P=[');j=s.index('];',i)
P=re.findall(r'n:"([^"]+)",d:"([^"]+)"',s[i:s.index(chr(10),i)]);print(len(P))
def coz(d):
    o=[];x=y=sx=sy=0;c=[];t='M'
    for m in re.finditer(r'([MmLlz])([^MmLlz]*)',d):
        t=m[1];v=[float(q) for q in re.findall(r'-?\d*\.?\d+',m[2])]
        if t=='z':
            if len(c)>2:o.append(c)
            c=[];x,y=sx,sy;continue
        k=0
        if t in'Mm':
            if len(c)>2:o.append(c)
            x,y=(v[0],v[1]) if t=='M' else (x+v[0],y+v[1]);sx,sy=x,y;c=[(x,y)];k=2;t='L' if t=='M' else 'l'
        while k<len(v):
            x,y=(v[k],v[k+1]) if t=='L' else (x+v[k],y+v[k+1]);c.append((x,y));k+=2
    if len(c)>2:o.append(c)
    return o
# boğazların iki yakası ayrı parça: İstanbul/A Avrupa, İstanbul/B Anadolu, Çanakkale/A Gelibolu
YENI=[]
for ad,d in P:
    c=coz(d)
    if ad=='İstanbul':YENI+=[('İstanbul/A',c[:1]),('İstanbul/B',c[1:])]
    elif ad=='Çanakkale':YENI+=[('Çanakkale/A',c[:1]),('Çanakkale/B',c[1:])]
    else:YENI.append((ad,c))
P=YENI
S=3;W,H=1000*S,424*S;L=np.zeros((H,W),np.int16)-1
for n,(ad,d) in enumerate(P):
    im=Image.new('1',(W,H),0);dr=ImageDraw.Draw(im)
    for c in d:dr.polygon([(a*S,b*S) for a,b in c],fill=1)
    m=np.asarray(im);L[m&(L<0)]=n
A=np.array([(L==n).sum() for n in range(len(P))])/S/S
Y,X=np.mgrid[0:H,0:W]/S;mx=np.array([X[L==n].sum() for n in range(len(P))])/S/S;my=np.array([Y[L==n].sum() for n in range(len(P))])/S/S;mr=np.array([(X[L==n]**2+Y[L==n]**2).sum() for n in range(len(P))])/S/S
B=np.zeros((len(P)+1,len(P)+1))
for ax in(0,1):
    a=L if ax==0 else L.T;p,q=a[:-1].ravel(),a[1:].ravel();k=p!=q;np.add.at(B,(p[k],q[k]),1/S);np.add.at(B,(q[k],p[k]),1/S)
B*=.80   # basamaklı sınırın gerçek uzunluğa yaklaşımı; son satır/sütun (-1) dışarısı
np.savez('iller.npz',L=L,A=A,mx=mx,my=my,mr=mr,B=B);json.dump([p[0] for p in P],open('iller.json','w'),ensure_ascii=False);print('toplam alan',A.sum(),'ortalama/22',A.sum()/22)
o=np.argsort(-A);print([(P[i][0],int(A[i])) for i in o[:14]],[(P[i][0],int(A[i])) for i in o[-14:]])
