#!/usr/bin/env python3
"""Mağaza dengesi: ölçümlerden fiyat, seviye ve nadirlik üretir.
Çalıştır: python3 -I tools/magaza-denge.py        -> tabloyu docs/magaza-denge.md dosyasına yazar, SQL satırlarını basar
          python3 -I tools/magaza-denge.py --js   -> cevrimici.js içindeki nadirlik tablosunu günceller
          python3 -I tools/magaza-denge.py --json -> {ürün:[fiyat,seviye,nadirlik]}
Yeni ürün eklerken aşağıdaki listeye ölçümüyle birlikte bir satır ekle, sonra SQL dosyasını yenile."""
import math,sys,os,json,re
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AD=["","Sıradan","Nadir","Destansı","Efsanevi"]
# --- Ölçülen gelir (tools/denge-olcum.js): eşit güçte 3 oyuncu, bir maçın ortalaması
MAC_ALTIN,MAC_TP=29.0,50.2
# Düzenli oyuncu: günde 5 maç (yarısı online, online x1,5), görev, giriş ve seri ödülleri
GUN_ALTIN=5*MAC_ALTIN*1.25+35+26.4+39
GUN_TP=5*MAC_TP*1.25+90
def seviye(tp):
    l,n=1,100
    while tp>=n:tp-=n;l+=1;n=100+50*(l-1)
    return l
def altin(gun):  # o güne kadar kazanılan altın (seviye ödülleri dahil)
    l=seviye(GUN_TP*gun);return 200+GUN_ALTIN*gun+sum(100 if i%5==0 else 25 for i in range(2,l+1))
def gunbul(hedef):
    g=0
    while altin(g)<hedef:g+=.25
    return g
yuv=lambda x,k=50:int(round(x/k)*k)
# --- Jokerler: tek jokerin eşit rakiplere karşı kazanma oranına (puan) ve maç puanına katkısı
JOK={"jk4":(4.41,128),"jk5":(5.42,147),"jk7":(.87,28),"jk8":(2.15,60),"jk9":(1.85,59),"jk11":(5.28,120),
 "jk13":(3.0,80),   # botlara karşı 4,30 / 118; online'da yalnızca süre kısalttığı için ortalaması alındı
 "jk16":(2.26,120),"jk17":(.67,101),"jk18":(1.97,51),
 "jks1":((.63+4.84)/2,20),"jks2":((3.38+5.87)/2,83),"jks3":((2.65+6.27)/2,52)}
JAD={"jk4":"Doğru Cevap","jk5":"Tam Cevap","jk7":"Kategori","jk8":"Casus","jk9":"Soru Değiştir","jk11":"Çifte Saldırı","jk13":"Sabotaj","jk16":"Kalkan","jk17":"Köprü","jk18":"İki Deneme","jks1":"Şıklı Joker Slotu","jks2":"Tahmin Joker Slotu","jks3":"Harita Joker Slotu"}
# --- Görsel ürünler. etki: ekran görüntüsünden ölçülen alan, hareket, renk (0-10'a çevrilir)
cer=lambda alan,har,renk:4*min(1,max(0,alan-5606)/3400)+3*min(1,math.sqrt(har/2))+3*min(1,renk/100)
# kullanıcı kararı (22 Aralık 2026): Ateş Çerçevesi düz halka olduğu için Destansı sayılmaz, parıltının ölçülen etkisi bu katsayıyla azaltılır
DUZ=.6
ava=lambda renk:min(10,renk/12.2)
efe=lambda sure,alan,isik:5*min(1,isik/6.69)+3*min(1,sure/2.45)+2*min(1,alan/27.6)
muz=lambda sure,guc,vur:4*min(1,sure/10)+3*min(1,guc/.17)+3*min(1,vur/29)
# (ürün, ad, tür, görünürlük, etki, tema). görünürlük: başkaları ürünü maçta ne kadar görür. tema: konunun çekiciliği (yargı)
G=[("fr_gumus","Gümüş Çerçeve",10,cer(5628,0,57.8),2),("fr_altin","Altın Çerçeve",10,cer(7272,0,73.2),4),("fr_ates","Ateş Çerçevesi",10,DUZ*cer(8473,1.34,87.1),6),("fr_gok","Gökkuşağı Çerçeve",10,cer(5681,4.18,85.7),5.5),("fr_elmas","Elmas Çerçeve",10,cer(10435,.16,71.8),9.5),("fr_kor","Kor Halkası",10,cer(8839,.43,98.1),9),
 ("av_kurt","Kurt",9,ava(27.5),7),("av_kaplan","Kaplan",9,ava(91.8),6),("av_boga","Boğa",9,ava(35.5),5),("av_ejder","Ejderha",9,ava(78.4),9),("av_anka","Anka",9,ava(121.8),10),
 ("fx_konfeti","Konfeti",6,efe(1.59,24.1,.85),3),("fx_alev","Alev Fethi",6,efe(1.16,25.5,1.07),6),("fx_yildiz","Yıldız Yağmuru",6,efe(1.16,25.8,1.89),5),("fx_simsek","Şimşek",6,efe(.68,27.6,1.23),7),("fx_altin","Altın Yağmuru",6,efe(2.45,25.8,2.85),6),("fx_kilic","Kılıç Darbesi",6,efe(1.41,24.6,2.63),8),("fx_buz","Buz Patlaması",6,efe(2.4,25.8,4.7),7.5),("fx_anka","Anka Yükselişi",6,efe(2.26,26.5,6.69),10),
 ("mu_nese","Neşeli Kutlama",3,muz(4.8,.082,14),4),("mu_canlar","Zafer Çanları",3,muz(6.9,.129,8),5),("mu_epik","Epik Fanfar",3,muz(5.2,.169,8),7),("mu_mehter","Mehter Marşı",3,muz(10,.16,29),9),
 # setler (v5.77)
 ("av_aslan","Aslan Kral",9,ava(96.2),8.5),("av_sahin","Şahin",9,ava(60.5),7),("av_kopek","Köpek Balığı",9,ava(52.4),7),("av_panter","Panter",9,ava(39.3),7.5),("av_kobra","Kobra",9,ava(79.5),7),
 ("fr_celik","Çelik Çerçeve",10,cer(8187,.27,53.2),5),("fr_yildirim","Yıldırım Çerçevesi",10,cer(8203,.42,88.9),7),("fr_dalga","Dalga Çerçevesi",10,cer(8447,.24,88.7),6),("fr_golge","Gölge Çerçevesi",10,cer(8442,.49,68.6),7.5),("fr_kum","Kum Çerçevesi",10,cer(8591,.25,83.8),6.5),("fr_demir","Demir Çerçeve",10,cer(8622,.22,56.9),6),
 ("fx_dalga","Dev Dalga",6,efe(1.9,28.1,4.22),7),("fx_pence","Gölge Pençesi",6,efe(1.85,30.3,3.19),8.5),("fx_kum","Kum Fırtınası",6,efe(2.44,26.4,4.45),6.5),("fx_sarsinti","Deprem",6,efe(2.02,26.3,2.63),8),
 ("mu_ejder","Ejder Kükreyişi",3,muz(8.4,.115,17),8),("mu_firtina","Fırtına Marşı",3,muz(7,.116,20),7),("mu_deniz","Kaptanın Zaferi",3,muz(9.1,.092,24),7),("mu_golge","Gölge Adımları",3,muz(6.4,.082,8),6.5),("mu_col","Çöl Rüzgârı",3,muz(9.7,.119,24),7),("mu_savas","Savaş Davulları",3,muz(9.6,.107,27),8),("mu_anka","Küllerden Doğuş",3,muz(11.6,.127,15),10),
 ("un_firtina","Fırtına Habercisi",9,5,6),("un_deniz","Deniz Kurdu",9,5,6.5),("un_golge","Gölge Avcısı",9,7,7),("un_col","Çöl Hükümdarı",9,7,7.5),("un_demir","Sarsılmaz",9,7,6.5),
 # v300: setlerin gösterişli çerçeveleri (tema yargıdır)
 ("fr_sultan","Altın Taç",10,cer(8905,.38,94.7),8),("fr_kutup","Kutup Tacı",10,cer(8617,.59,80.2),8),("fr_firtina","Fırtına Kanatları",10,cer(8526,.47,79.1),8),("fr_okyanus","Okyanus Tacı",10,cer(8798,.39,91.2),7.5),("fr_ay","Ay Tacı",10,cer(8723,.49,67.8),8),("fr_firavun","Firavun Tacı",10,cer(8786,.2,98.7),8),("fr_boynuz","Arena Boynuzları",10,cer(9504,.22,88.3),7),("fr_ejder","Ejder Çerçevesi",10,cer(8594,.21,88.5),8.5),("fr_fatih","Büyük Fetih Çerçevesi",10,cer(9022,.32,100.7),8.5),("fr_anka","Anka Kanatları",10,cer(9030,.5,93.4),10),
 # unvan: yazı biçiminin etkisi nadirlikle artar (düz, renkli, parlayan mor, parlayan altın)
 ("un_akinci","Akıncı",9,3,2),("un_muhafiz","Muhafız",9,3,3),("un_sancak","Sancaktar",9,5,4),("un_bilge","Bilge",9,5,5),("un_hazine","Hazinedar",9,5,5.5),("un_kuzey","Kuzey Bekçisi",9,5,6),("un_strateji","Strateji Ustası",9,7,6.5),("un_ejder","Ejder Süvarisi",9,7,7.5),("un_serdar","Serdar",9,7,8),("un_efendi","Arenanın Efendisi",9,9,9),("un_fatih","Fatih",9,9,9.5),("un_cihan","Cihan Hakimi",9,9,10),("un_anka","Küllerinden Doğan",9,9,10),
 ("rc_mor","Mor",10,4,4),("rc_turuncu","Turuncu",10,4,4),("rc_turkuaz","Turkuaz",10,4,4),("rc_pembe","Pembe",10,4,4),("rc_altin","Altın",10,6,7),("rc_gece","Gece",10,6,7),
 ("sp1","Nazik Oyuncu",4,3,3),("sp6","Dostluk",4,3,3),("sp2","Rekabet",4,3,5),("sp3","Esprili",4,3,5),("sp4","Stratejist",4,3,5),("sp5","Zafer Nidaları",4,3,7),("em1","Havalı Yüzler",5,6,6),("em2","Muzip Yüzler",5,6,6)]
SEZON={"av_anka","fr_anka","fx_anka","mu_anka","un_anka"}  # kullanıcı kuralı: sezon koleksiyonunun bütün ürünleri Efsanevi (fiyat ve seviye ölçümden gelir)
TUR=lambda i:"jk" if i.startswith("jk") else i.split("_")[0] if "_" in i else i[:2]
def tablo():
    T=[]
    for i,(w,p) in JOK.items():
        g=.5*w+.5*p/27;n=4 if g>=4.5 else 3 if g>=2.6 else 2 if g>=1.5 else 1
        # Jokerler oyuna güç kattığı için fiyatı ölçülü artar; slotlarda seviye şartı yok
        T.append(dict(id=i,ad=JAD[i],puan=g,fiyat=yuv(300+190*g),sev=0 if i.startswith("jks") else max(2,round(2+(g-.99)/(5.43-.99)*16)),nad=n,kaz=w,mp=p))
    for i,ad,g,e,t in G:
        s=.3*g+.4*e+.3*t;f=yuv(150*math.exp(.418*(s-3)),10 if s<4.9 else 50);n=1 if f<330 else 2 if f<800 else 3 if f<1700 else 4
        k=(1,2,2.5,3.5)[n-1];T.append(dict(id=i,ad=ad,puan=s,fiyat=f,sev=seviye(GUN_TP*gunbul(k*f)),nad=4 if i in SEZON else n,g=g,e=e,t=t))
    return T
if __name__=="__main__":
    T=tablo()
    if "--json" in sys.argv:print(json.dumps({x["id"]:[x["fiyat"],x["sev"],x["nad"]] for x in T}));sys.exit()
    if "--js" in sys.argv:
        p=KOK+"/js/cevrimici.js";s=open(p,encoding="utf-8").read();v="/*RAR*/{"+",".join(f'{x["id"]}:{x["nad"]}' for x in T)+"}/*RAR*/"
        s,n=re.subn(r"/\*RAR\*/.*?/\*RAR\*/",lambda m:v,s,flags=re.S);assert n==1;open(p,"w",encoding="utf-8").write(s);print("nadirlik yazıldı");sys.exit()
    say=lambda x:f"{x:.1f}".replace(".",",")
    M=["# Mağaza dengesi","","`tools/magaza-denge.py` üretir, elle düzenleme. Ölçümler `tools/denge-olcum.js` (yüz binlerce benzetim maçı) ve ekran görüntülerinden.","",
     f"- Düzenli oyuncu (günde 5 maç) günde yaklaşık {round(GUN_ALTIN)} altın ve {round(GUN_TP)} TP kazanır: seviye 10 yaklaşık {round(2700/GUN_TP)}, seviye 20 yaklaşık {round(10450/GUN_TP)} gün.",
     "- **Joker puanı** = kazanma oranına katkının yarısı + maç puanına katkının yarısı (27 puan = 1). Fiyat = 300 + 190 x puan.",
     "- **Görsel puanı** = 0,3 x görünürlük + 0,4 x ölçülen etki + 0,3 x tema. Fiyat puanla katlanarak artar.",
     "- **Seviye:** ürünün fiyatının 1 katı (Sıradan), 2 katı (Nadir), 2,5 katı (Destansı) ya da 3,5 katı (Efsanevi) altını kazanana kadar ulaşılan seviye.",
     "- Sezon koleksiyonunun bütün ürünleri Efsanevi sayılır (kullanıcı kuralı). Fiyat ve seviyeleri yine puandan gelir.",
     "- Görünürlük ve tema puanları yargıdır, ölçüm değildir. Etki, kazanma oranı, gelir ölçülmüştür.","",
     "## Jokerler","","| Ürün | Kazanmaya katkı | Maç puanı | Puan | Nadirlik | Fiyat | Seviye |","|---|---|---|---|---|---|---|"]
    J=[x for x in T if "kaz" in x]
    for x in sorted(J,key=lambda x:-x["puan"]):M.append(f'| {x["ad"]} | +%{say(x["kaz"])} | +{x["mp"]} | {say(x["puan"])} | {AD[x["nad"]]} | {x["fiyat"]} | {x["sev"] or "-"} |')
    M+=["","## Görsel ürünler","","| Ürün | Tür | Görünürlük | Etki | Tema | Puan | Nadirlik | Fiyat | Seviye |","|---|---|---|---|---|---|---|---|---|"]
    A={"fr":"Çerçeve","av":"Avatar","fx":"Efekt","mu":"Müzik","un":"Unvan","rc":"Takım rengi","sp":"Konuşma","em":"Emoji"}
    for x in sorted((x for x in T if "g" in x),key=lambda x:-x["puan"]):M.append(f'| {x["ad"]}{" (Sezon 1)" if x["id"] in SEZON else ""} | {A[TUR(x["id"])]} | {say(x["g"])} | {say(x["e"])} | {say(x["t"])} | {say(x["puan"])} | {AD[x["nad"]]} | {x["fiyat"]} | {x["sev"]} |')
    M+=["",f'Jokerlerin toplamı {sum(x["fiyat"] for x in J)}, satıştaki görsellerin toplamı {sum(x["fiyat"] for x in T if "g" in x and TUR(x["id"])!="rc")} altın.',""]
    open(KOK+"/docs/magaza-denge.md","w",encoding="utf-8").write("\n".join(M))
    for x in T:
        z=", timestamptz '2027-01-01 00:00:00+03', timestamptz '2027-03-01 00:00:00+03'" if x["id"] in SEZON else ", null, null"
        print(f"  ('{x['id']}', {x['fiyat']}, '{TUR(x['id'])}', {x['sev']}, {x['nad']}{z}),")
