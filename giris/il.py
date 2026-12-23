# illerin sahipliği: python3 il.py -> il.npz (ow: 0 mavi 1 yeşil 2 kırmızı -1 dışarısı), denetim görüntüsü g/il.png
import json,re,numpy as np
from PIL import Image,ImageDraw
b=json.load(open('bolge.json'));D=np.load('dunya.npz');B=D['B'];k=float(D['k']);HH,WW=D['z'].shape;rg=D['rg']
def nokta(d):
    P=[];c=[];x=y=sx=sy=0
    for m in re.finditer(r'([MmLlHhVvZz])([^MmLlHhVvZz]*)',d):
        t=m[1];v=[float(q) for q in re.findall(r'-?\d*\.?\d+(?:e-?\d+)?',m[2])]
        if t in'zZ':
            if len(c)>2:P.append(c)
            c=[];x,y=sx,sy;continue
        if t in'mM':
            if len(c)>2:P.append(c)
            c=[]
        i=0
        while i<len(v):
            if t in'hH':x=v[i] if t=='H' else x+v[i];i+=1
            elif t in'vV':y=v[i] if t=='V' else y+v[i];i+=1
            else:
                if t in'ml':x+=v[i];y+=v[i+1]
                else:x,y=v[i],v[i+1]
                i+=2
                if t in'mM' and not c:sx,sy=x,y
            c.append((x,y))
    if len(c)>2:P.append(c)
    return P
MAVI={'Eskişehir','Bilecik','Afyonkarahisar','Kütahya','Uşak'};YESIL={'Sivas','Tokat','Kahramanmaraş','Ordu','Osmaniye','Hatay','Adana'};KIR=set()
S=2;im=Image.new('L',(WW*S,HH*S),0);dr=ImageDraw.Draw(im);say={}
for n,d,r in zip(b['n'],b['d'],b['rg']):
    P=nokta(d);a=np.array([q for c in P for q in c]);cx=(a[:,0].min()+a[:,0].max())/2;say[n]=[round(float(cx)),b['R'][r]['n']]
    s=0 if n in MAVI else 1 if n in YESIL else (0 if r in(0,1,2,3,7,8,9) else 2 if r in(6,13,14,15,16,17) else 1)
    say[n].append('byk'[s])
    for c in P:dr.polygon([((x-B[0])*k*S,(y-B[1])*k*S) for x,y in c],fill=(s+1)*60,outline=(s+1)*60)
for n,v in sorted(say.items(),key=lambda q:q[1][0]):
    if 540<v[0]<800:print(n,*v,end=' | ')
q=np.asarray(im)[S//2::S,S//2::S];ow=np.rint(q/60).astype(int)-1
# bölge haritasında olup ilde boş kalan ince aralıkları en yakın sahiple doldur
from scipy.ndimage import distance_transform_edt as E
m=ow<0;i=E(m,return_distances=False,return_indices=True);ow=np.where((rg>=0),ow[i[0],i[1]],-1).astype(np.int8);np.savez_compressed('il.npz',ow=ow)
C=np.array([[40,60,90],[70,120,230],[90,190,90],[220,80,70]],np.uint8);v=C[ow+1];y0,x0=int((0-B[1])*k),int((0-B[0])*k);Image.fromarray(v[y0:y0+844,x0:x0+2000]).save('g/il.png')
