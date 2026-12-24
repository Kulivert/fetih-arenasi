import json,sys
sys.argv=['x','0'];exec(open('ciz.py',encoding='utf-8').read().split("if __name__=='__main__'")[0])
YR={};exec(open('yerel.py',encoding='utf-8').read().split('def ara(')[0],YR);puan=YR['puan'];IX=YR['IX']
W=dict(T='Edirne,Kırklareli,Tekirdağ,İstanbul/A,Çanakkale/A',GM='Çanakkale/B,Balıkesir,Bursa,Yalova',AN='Antalya,Burdur,Isparta')
B3={**W,'IZ':'İzmir,Manisa,Uşak','AY':'Aydın,Muğla,Denizli','ES':'Kütahya,Bilecik,Eskişehir,Afyonkarahisar','KO':'İstanbul/B,Kocaeli,Sakarya,Düzce,Bolu,Zonguldak,Bartın,Karabük'}
KS=dict(KA='Kastamonu,Sinop,Çankırı',OR='Ordu,Tokat,Sivas',TR='Trabzon,Giresun,Gümüşhane,Bayburt,Erzincan')
M1=dict(AK='Ankara,Kırıkkale',SA='Samsun,Amasya,Çorum',KY='Kayseri,Nevşehir,Yozgat,Kırşehir',KN='Konya,Aksaray',ME='Mersin,Karaman,Niğde',AD='Adana,Osmaniye,Hatay,Kahramanmaraş,Gaziantep,Kilis')
M2=dict(AK='Ankara,Kırıkkale,Kırşehir',SA='Samsun,Amasya,Çorum,Yozgat',KY='Kayseri,Nevşehir,Niğde,Aksaray',KN='Konya',ME='Mersin,Karaman,Adana',AD='Osmaniye,Hatay,Kahramanmaraş,Gaziantep,Kilis')
M3={**M2,'ME':'Mersin,Karaman','AD':M1['AD']}
E1=dict(UR='Şanlıurfa,Adıyaman,Malatya',TU='Tunceli,Elazığ,Bingöl,Diyarbakır',AR='Artvin,Rize,Erzurum',KR='Ardahan,Kars,Iğdır,Ağrı',SI='Şırnak,Mardin,Batman,Siirt,Bitlis,Muş',VA='Van,Hakkari')
E2={**E1,'TU':'Tunceli,Elazığ,Bingöl,Muş','SI':'Şırnak,Mardin,Batman,Siirt,Diyarbakır','VA':'Van,Hakkari,Bitlis'}
if __name__=='__main__':
    for n,(b,m,e) in enumerate([(B3,M1,E1),(B3,M2,E1),(B3,M3,E1),(B3,M3,E2)]):
        G=[v.split(',') for v in {**b,**KS,**m,**e}.values()];assert len(G)==22 and len(sum(G,[]))==len(AD);T=gor(G,'e%d.png'%n);p=puan([frozenset(IX[x] for x in g) for g in G])
        print(n,'puan',round(p,3),'alan',min(t[1] for t in T),max(t[1] for t in T),'başkentsiz',[t[0] for t in T if not t[2]],'kale çarpanı<1',[(t[0],t[2]) for t in T if 0<t[2]<1],'en az sığan',sorted((t[3],t[0]) for t in T)[:4])
