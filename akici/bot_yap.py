# açık saçlı kız karakterler + joker uyarısı: python3 -I bot_yap.py KÖK
import sys
R=sys.argv[1]+'/'
def ed(p,L):
    s=open(p,encoding='utf-8').read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
ed(R+'js/rakip.js',[
 ('t ten, b başlık [tür, renk, süs], s saç rengi,','t ten, b başlık [tür, renk, süs], s saç rengi, sc açık saç biçimi (dalga, kuyruk, kut, kivir, topuz; b "yok" ile),'),
 ('const RK=[\n','// 16 kadın karakterin 3\'ü başörtülü (kullanıcı kararı: yaklaşık %20); yeni karakter eklenince oran korunur\nconst RK=[\n'),
 ('z:"#1f6f7a",t:0,b:["kapuson","#2f8f9d","#ffe0a0"],s:"#6b3a1e",y:"genc",','z:"#1f6f7a",t:0,b:["yok","#2f8f9d","#ffe0a0"],s:"#7a4320",sc:"dalga",y:"genc",'),
 ('b:["hotoz","#d9a92f","#e94f8a"],s:"#2a1712",y:"kadin",','b:["hotoz","#d9a92f","#e94f8a"],s:"#2a1712",sc:"dalga",y:"kadin",'),
 ('"Komutan Gökçe"','"Komutan Gökçe"'),
])
s=open(R+'js/rakip.js',encoding='utf-8').read()
import re
j=re.compile(r'\}\s*\];').search(s,s.index('const RK=[')).start()+1
YENI='''
{ad:"Çiçekçi Nergis",kis:"Nergis",la:"Bahçelerin Neşesi",z:"#7a2f5a",t:0,b:["yok","#e94f6a","#ffd54a"],s:"#8f4a22",sc:"kuyruk",y:"genc",g:["cepken","#c23a5e","#ffe0b0"],e:["cicek"],guc:SK,zay:SP,tarz:"bolge",h:1,soz:["Günün çiçek gibi geçsin.","Buraya da bir çiçek dikelim!","Bahçem genişledi.","Bir dal kırıldı, yenisi çıkar."]},
{fr:"gok",ad:"Kâşif Defne",kis:"Defne",la:"Bilinmeyenin Peşinde",z:"#1d5a52",t:1,b:["yok","#2d7a6a","#e0b04a"],s:"#1b1412",sc:"kut",y:"genc",g:["pelerin","#a8662c","#ffe0a0"],e:["gozluk"],guc:BI,zay:SP,tarz:"hazine",h:.95,soz:["Yeni bir yol deneyelim.","Burayı keşfetmek istiyorum!","Notlarım işe yaradı.","Hesapta bir hata yapmışım."]},
{fr:"gumus",ad:"Binici Asya",kis:"Asya",la:"Rüzgârın Yoldaşı",z:"#8a4a1c",t:2,b:["yok","#c9702c","#ffd97a"],s:"#2b1a12",sc:"kivir",y:"genc",g:["zirh","#7a4a2a","#e0b04a"],e:["kupe"],guc:SP,zay:TA,tarz:"atak",h:.8,soz:["Atım hazır, sen de hazır mısın?","Dörtnala geliyorum!","İlk ben vardım!","Nalım düştü."]},
{ad:"Şair Leyla",kis:"Leyla",la:"Dizelerin Efendisi",z:"#3c2f6e",t:0,b:["yok","#b8508f","#ffe0a0"],s:"#a3451f",sc:"topuz",y:"kadin",g:["kaftan","#6a3f8f","#e8c9f0"],e:["kupe"],guc:SK,zay:CO,tarz:"temkin",h:1.1,soz:["Söze seninle başlayalım.","Bu dize senin toprağında biter!","Kafiyeyi tutturdum.","Vezin şaştı."]}'''
s=s[:j]+','+YENI+s[j:]
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
r('''  if(kad&&bt!="kapuson"){if(e.includes("orgu"))''','''  const SC=r.sc,cr=(L,k)=>L.map(c=>`<circle cx="${c[0]}" cy="${c[1]}" r="${c[2]}" fill="${c[0]>32?dk(S,k||.2):S}"/>`).join("");
  if(SC=="dalga")o+=ik("M15 27Q14 9.6 32 9.4Q50 9.6 49 27Q48.4 33 51.4 38Q54.4 44 51 49.4Q53.6 53.6 50 58.4Q45.6 61.4 42 56.6H22Q18.4 61.4 14 58.4Q10.4 53.6 13 49.4Q9.6 44 12.6 38Q15.6 33 15 27Z",S,id,.22);
  else if(SC=="kuyruk")o+=p("M42 13.6Q55 10.6 57.4 23Q59 34.4 53.4 41Q55.6 48 49.4 53.6Q50.4 45.6 47.6 40Q51 31 46 24Z",dk(S,.2))+l("M47 16Q53.4 21 52.6 31Q51.6 38 51.4 46",lt(S,.12),1)+ik("M17 31Q14.6 11 32 10.2Q49.4 11 47 31L46 37H18Z",S,id,.2)+`<path d="M43.4 13.4L48 21.6" stroke="${bc}" stroke-width="3.2" stroke-linecap="round"/>`;
  else if(SC=="kut")o+=ik("M15.4 27Q14 9.8 32 9.6Q50 9.8 48.6 27L50.4 44.6Q45 48.4 40.4 46.4H23.6Q19 48.4 13.6 44.6Z",S,id,.22);
  else if(SC=="kivir")o+=ik("M14 30Q13 9 32 8.4Q51 9 50 30L52 46Q46 52 41 49H23Q18 52 12 46Z",S,id,.2)+cr([[18,15,5.4],[25,10.6,5.2],[32.4,9,5.2],[39.6,10.8,5.2],[46,15.4,5.4],[14,22.4,5.2],[50,22.8,5.2],[12.2,30.4,5.2],[51.8,30.8,5.2],[12,38.6,5.2],[52,38.8,5.2],[14.4,46,4.8],[49.6,46.2,4.8]]);
  else if(SC=="topuz")o+=ik("M24.6 9.4Q23.4 1.6 32 1.2Q40.6 1.6 39.4 9.4Q37 13 32 13T24.6 9.4Z",S,id,.22)+l("M27.4 9Q28 4.6 33.4 4.2M30.6 10.6Q32 7 36.6 7.4",dk(S,.3),1)+ik("M17 31Q14.6 11 32 10.2Q49.4 11 47 31L45.4 38H18.6Z",S,id,.2)+p("M25.6 10.4Q32 13.4 38.4 10.4L38 12.8Q32 15.4 26 12.8Z",bc);
  else if(kad&&bt!="kapuson"){if(e.includes("orgu"))''')
r('''  if(bt=="hotoz")o+=ik("M15 26''','''  if(bt=="hotoz"&&!SC)o+=ik("M15 26''')
r('''  if(kad&&!nine&&/bag|yok|''','''  // açık saçın önü: yandan ayrılmış kâkül; kısa ve kıvırcık saçta düz ya da bukleli
  const YA="M19 33Q17 12.6 33 12.2Q47 12.6 45 33Q44.4 25.4 38.6 21.4Q33.4 20.4 29.4 16.6Q27.6 22.4 22.6 24.4Q19.8 27.6 19 33Z";
  if(SC=="dalga"||SC=="kuyruk"||SC=="topuz")o+=ik(YA,S,id,.2)+l("M29.8 16.4Q31.4 13.6 35 13M24 19Q26.6 16.6 28.4 15.4M41.6 20.4Q39 17 35.4 15.6",lt(S,.16),.9);
  if(SC=="topuz")o+=l("M19.6 31Q18.4 37 20 41.4M44.4 31Q45.6 37 44 41.4",S,1.3);
  if(SC=="kut")o+=ik("M18.4 35Q16.6 12.6 32 12.2Q47.4 12.6 45.6 35Q44.8 29.4 43.8 25.4Q38 23.4 32 24.2Q26 23.4 20.2 25.4Q19.2 29.4 18.4 35Z",S,id,.2)+l("M26 14.6Q24.4 18.6 24.2 23M32 13.4V23.4M38 14.6Q39.6 18.6 39.8 23",dk(S,.35),.8);
  if(SC=="kivir")o+=ik("M19 31Q18 13 32 12.4Q46 13 45 31Q43.6 24 38 20.8Q32 19.4 26 20.8Q20.4 24 19 31Z",S,id,.2)+cr([[22,20.6,3.4],[27,17.8,3.4],[32.2,17,3.4],[37.2,17.8,3.4],[42.2,20.8,3.4]],.14);
  if(!SC&&kad&&!nine&&/bag|yok|''')
r('''  if(e.includes("yildiz"))''','''  if(e.includes("cicek"))o+=[0,1,2,3,4].map(i=>{const a=i*1.2566-1.57;return`<circle cx="${(20.6+Math.cos(a)*2.7).toFixed(1)}" cy="${(20.4+Math.sin(a)*2.7).toFixed(1)}" r="2.1" fill="${bc}" stroke="${dk(bc,.35)}" stroke-width=".5"/>`}).join("")+`<circle cx="20.6" cy="20.4" r="1.6" fill="${bs}"/>`;
  if(e.includes("yildiz"))''')
open(R+'js/rakip.js','w',encoding='utf-8').write(s)
ed(R+'js/oyun.js',[('jsNote("",bad.map(k=>JKD[k].n).join(" ve ")+" bu oyunda kilitli","Önceki seçiminde bulunan bu joker eklenmedi. "+ojWhen())','{const N=bad.map(k=>JKD[k].n),n=N.length,M=N.slice(0,-1).join(", ")+" ve "+N[n-1];jsNote("",n==1?N[0]+" bu oyunda kilitli":n==2?M+" bu oyunda kilitli":n+" joker bu oyunda kilitli",n==1?"Önceki seçiminde bulunan bu joker eklenmedi. "+ojWhen():n==2?"Önceki seçiminde bulunan bu jokerler eklenmedi. "+ojWhen():M+" eklenmedi. "+ojWhen())}')])
