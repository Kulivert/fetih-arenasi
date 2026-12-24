# bütün adayları tek ölçüyle sıralar: python3 sirala.py KAÇ dosya...
import json,sys,math,numpy as np
from scipy.ndimage import distance_transform_edt as EDT
D=np.load('iller.npz');AD=json.load(open('iller.json'));L=D['L'][::3,::3];A,B=D['A'],D['B'];IX={a:i for i,a in enumerate(AD)}
def olc(G):
    m=np.full(len(AD),-1)
    for k,v in enumerate(G):
        for x in v:m[IX[x]]=k
    R=np.where(L>=0,m[L],-1);al=np.array([A[[IX[x] for x in v]].sum() for v in G]);ic=[];pp=[]
    for k in range(len(G)):
        q=np.pad(R==k,1);ic.append(EDT(q).max())   # içine sığan en büyük dairenin yarıçapı
        i=[IX[x] for x in G[k]];p=B[i].sum()-B[np.ix_(i,i)].sum();pp.append(4*math.pi*al[k]/p**2)
    ic=np.array(ic);pp=np.array(pp)
    # her düşey çizgide kaç bölge var, en ince dilim kaç birim
    say=[];ince=[]
    for x in range(70,930,10):
        c=R[:,x];u,n=np.unique(c[c>=0],return_counts=True);n=n[n>6];say.append(len(n));ince.append(n.min() if len(n) else 99)
    # komşuluk derecesi
    N=[len({m[j] for i in range(len(AD)) if m[i]==k for j in range(len(AD)) if B[i,j]>7 and m[j]!=k}) for k in range(len(G))]
    return dict(cv=al.std()/al.mean(),enk=al.min(),enb=al.max(),ic=ic.min(),ic5=np.sort(ic)[:5].mean(),pp=pp.mean(),ppk=np.sort(pp)[:4].mean(),dus=max(say),ort=np.mean(say),kom=min(N))
def not_(o):return -2.2*o['cv']+.030*o['ic5']+.022*o['ic']+2.2*o['pp']+1.6*o['ppk']-.10*max(0,o['dus']-4)
if __name__=='__main__':
    U={}
    for f in sys.argv[2:]:
        for E,G in json.load(open(f)):U.setdefault(tuple(sorted(tuple(sorted(g)) for g in G)),G)
    S=[]
    for G in U.values():o=olc(G);S.append((not_(o),o,G))
    S.sort(key=lambda s:-s[0]);print(len(S),'farklı aday')
    for n,o,G in S[:int(sys.argv[1])]:print(round(n,3),{k:round(float(v),2) for k,v in o.items()})
    json.dump([(n,G) for n,o,G in S[:int(sys.argv[1])]],open('en.json','w'),ensure_ascii=False)
