# elle kurulan bölünmeden başlayıp göze göre (daire sığması, çıkıntı, denge) yerel iyileştirme: python3 yerel.py [tohum]
import json,sys,math,random,time,numpy as np
from scipy.ndimage import distance_transform_edt as EDT
D=np.load('iller.npz');AD=json.load(open('iller.json'));L=D['L'][::4,::4];BR=4/3;A,B=D['A'],D['B'];IX={a:i for i,a in enumerate(AD)};N=len(AD);AO=A.sum()/22
YK=[{j for j in range(N) if j!=i and B[i,j]>7} for i in range(N)];KU={}
bb=[(np.where(L==i)[0].min(),np.where(L==i)[0].max()+1,np.where(L==i)[1].min(),np.where(L==i)[1].max()+1) for i in range(N)]
def bolge(f):
    """alan, içe sığan daire yarıçapı, dar kısımların oranı, çevre derli topluluğu"""
    if f in KU:return KU[f]
    q=list(f);y0,y1,x0,x1=min(bb[i][0] for i in q),max(bb[i][1] for i in q),min(bb[i][2] for i in q),max(bb[i][3] for i in q)
    m=np.pad(np.isin(L[y0:y1,x0:x1],q),12);d=EDT(m)*BR;r=d.max();ac=EDT(~(d>=20))*BR<20 if r>20 else np.zeros_like(m);dar=1-(ac&m).sum()/m.sum()
    a=A[q].sum();p=B[q].sum()-B[np.ix_(q,q)].sum();o=(a,r,dar,4*math.pi*a/p**2);KU[f]=o;return o
def bagli(f):
    f=set(f);s=[next(iter(f))];g=set(s)
    while s:
        for j in YK[s.pop()]&f:
            if j not in g:g.add(j);s.append(j)
    return g==f
def puan(S):
    v=[bolge(f) for f in S];a=np.array([x[0] for x in v])/AO;r=np.array([x[1] for x in v]);d=np.array([x[2] for x in v]);p=np.array([x[3] for x in v])
    return float(-1.6*a.std()-2.2*np.clip(.76-a,0,9).sum()-1.5*np.clip(a-1.27,0,9).sum()+.035*np.sort(r)[:6].mean()+.03*r.min()+.012*r.mean()-2.0*d.mean()-.6*np.sort(d)[-4:].mean()+1.4*p.mean()+.5*np.sort(p)[:5].mean())
def ara(S,sn,rn):
    S=[frozenset(f) for f in S];E=puan(S);en=(E,S[:]);t0=time.time()
    while time.time()-t0<sn:
        T=.035*(1-(time.time()-t0)/sn)**2+1e-4;W={i:k for k,f in enumerate(S) for i in f};i=rn.randrange(N);s=W[i];h=[W[j] for j in YK[i] if W[j]!=s]
        if not h:continue
        d=rn.choice(h);Y=S[:];Y[s]=S[s]-{i};Y[d]=S[d]|{i}
        if rn.random()<.45:   # takas ya da zincir
            c=[j for j in Y[d] if j!=i and any(W.get(q)!=d for q in YK[j])]
            if c:
                j=rn.choice(c);e=rn.choice([W[q] for q in YK[j] if W[q]!=d] or [s]);Y[d]=Y[d]-{j};Y[e]=Y[e]|{j}
        if any(not f for f in Y) or not all(bagli(f) for f,g in zip(Y,S) if f is not g):continue
        e2=puan(Y)
        if e2>=E or rn.random()<math.exp((e2-E)/T):
            S,E=Y,e2
            if E>en[0]:en=(E,S[:])
    return en
EL='''Edirne,Kırklareli,Tekirdağ,İstanbul/A,Çanakkale/A|Çanakkale/B,Balıkesir,Bursa,Yalova|İzmir,Manisa|Aydın,Muğla,Denizli|Kütahya,Uşak,Afyonkarahisar|Antalya,Burdur,Isparta|İstanbul/B,Kocaeli,Sakarya,Düzce,Bolu,Bilecik,Eskişehir|Ankara,Kırıkkale|Kastamonu,Bartın,Zonguldak,Karabük,Çankırı|Samsun,Sinop,Çorum,Amasya|Ordu,Tokat,Sivas|Trabzon,Giresun,Gümüşhane,Bayburt,Erzincan|Konya,Aksaray|Kayseri,Nevşehir,Yozgat,Kırşehir|Mersin,Karaman,Niğde|Adana,Osmaniye,Hatay,Kahramanmaraş,Gaziantep,Kilis|Şanlıurfa,Adıyaman,Malatya|Tunceli,Elazığ,Bingöl,Diyarbakır|Artvin,Rize,Erzurum|Ardahan,Kars,Iğdır,Ağrı|Şırnak,Mardin,Batman,Siirt,Bitlis,Muş|Van,Hakkari'''
if __name__=='__main__':
    sd=int(sys.argv[1]);rn=random.Random(sd);T=[[IX[x] for x in g.split(',')] for g in EL.split('|')];assert sorted(sum(T,[]))==list(range(N)),'eksik il'
    B0=[('el',T)]+[('en%d'%i,[[IX[x] for x in g] for g in G]) for i,(n,G) in enumerate(json.load(open('en.json'))[:7])]
    R=[]
    for ad,s in B0[sd::4]:
        s=[frozenset(f) for f in s];p0=puan(s);E,Y=ara(s,11,rn);R.append((E,[[AD[i] for i in sorted(f)] for f in Y]));print(ad,'baş',round(p0,3),'son',round(E,3),flush=True)
    json.dump(R,open('y%d.json'%sd,'w'),ensure_ascii=False)
