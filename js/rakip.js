/* Botların oynadığı karakterler. Karakter adından tanınır: online oyunda da ad gider, portre ve özellik her cihazda buradan bulunur.
   Alanlar: ad, lakap, z zemin, t ten, b başlık [tür, renk, süs], s saç rengi, sc açık saç biçimi (dalga, kuyruk, kut, kivir, topuz; b "yok" ile), k yüz kılı, g giysi [tür, renk, süs], e ekler, y yaşlı/kadın,
   guc güçlü konu, zay zayıf konu, tarz (RKT), h hız çarpanı, soz [selam, saldırı, sevinç, üzüntü] */
const RKT={atak:["Atılgan","Bulduğu her açığa saldırır"],kale:["Kale avcısı","Başkentleri hedef alır"],hazine:["Hazineci","Sandığın peşini bırakmaz"],bolge:["Birleştirici","Topraklarını birbirine bağlamaya çalışır"],lider:["Rakip kollayan","En çok puanı olana saldırır"],zayif:["Fırsatçı","En zayıf rakibe yüklenir"],temkin:["Temkinli","Kolay ve güvenli hedefleri seçer"]};
const GK="Genel Kültür",SK="Sanat ve Kültür",TA="Tarih",CO="Coğrafya",BI="Bilim",SP="Spor";
// 15 kadın karakterin 3'ü başörtülü (%20, kullanıcı kararı); yeni karakter eklenince oran korunur
const RK=[
{fr:"gumus",ad:"Demir Usta",kis:"Demir",la:"Örsün Efendisi",z:"#8a3b12",t:2,b:["kel"],s:"#2a1c14",k:"pala",g:["onluk","#5b3a22","#c98a3c"],guc:BI,zay:SK,tarz:"temkin",h:1.15,soz:["Demir tavında dövülür.","Çekicim ağırdır, dikkat et!","Sağlam iş oldu.","Bu sefer örs kaydı."]},
{fr:"gok",ad:"Kaptan Rüzgâr",la:"Yedi Denizin Kurdu",z:"#0e5a78",t:2,b:["bandana","#c0392b","#f6d9a8"],s:"#1d1512",k:"sakal",g:["kaftan","#17324a","#e0b04a"],e:["bant","kupe"],guc:CO,zay:TA,tarz:"atak",h:.85,soz:["Yelkenler açıldı!","Rüzgâr benden yana!","Limanı aldık!","Fırtınaya yakalandık."]},
{ad:"Bilge Nine",la:"Bin Masalın Sahibi",z:"#5a3f86",t:0,b:["ortu","#7b4fb0","#ffd97a"],s:"#d9d9de",y:"nine",g:["kaftan","#4a3470","#c9a86a"],e:["gozluk"],guc:GK,zay:SP,tarz:"temkin",h:1.3,soz:["Gel bakalım evladım.","Acele etme, düşün.","Gördün mü, sabır kazandırır.","Olsun, canın sağ olsun."]},
{ad:"Kâtip Sabri",la:"Defterdarın Kalemi",z:"#2c5d4b",t:0,b:["kavuk","#f2ead8","#2f7a5c"],s:"#4a3423",k:"ince",g:["kaftan","#2f7a5c","#e8d9a8"],e:["gozluk"],guc:TA,zay:SP,tarz:"bolge",h:1.1,soz:["Kayıtlara geçsin.","Bunu da deftere yazdım.","Hesap tuttu.","Mürekkep döküldü."]},
{ad:"Okçu Aybüke",la:"Yayın Sesi",z:"#2f6b2f",t:1,b:["bag","#b8372e","#ffd54a"],s:"#3a2114",y:"genc",g:["zirh","#4d6b35","#c9a35a"],e:["orgu"],guc:SP,zay:BI,tarz:"zayif",h:.7,soz:["Nişan aldım bile.","Okum yaydan çıktı!","Tam on ikiden!","Rüzgârı hesaba katmadım."]},
{fr:"gumus",ad:"Bozkır Alpi",kis:"Bozkır",la:"Kurt Bakışlı",z:"#4b5563",t:1,b:["kalpak","#8b7b6b","#a33226"],s:"#241a14",k:"sarkik",g:["kurk","#5d4a3a","#b9a48c"],guc:TA,zay:SK,tarz:"atak",h:.9,soz:["Bozkır geniştir.","At sırtında konuşalım!","Tuğ dikildi!","Atlar yoruldu."]},
{fr:"gumus",ad:"Şahbaz Bey",kis:"Şahbaz",la:"Sipahi Başı",z:"#7a1f2b",t:1,b:["migfer","#aeb9c6","#e0b04a"],s:"#2b1d15",k:"biyik",g:["zirh","#8b97a6","#e0b04a"],guc:SP,zay:CO,tarz:"kale",h:.95,soz:["Kalene iyi bak.","Kapıya dayandım!","Sancak dikildi!","Kapı sağlammış."]},
{fr:"gok",ad:"Seyyah Nilüfer",la:"Yolların Yıldızı",z:"#1f6f7a",t:0,b:["yok","#2f8f9d","#ffe0a0"],s:"#7a4320",sc:"dalga",y:"genc",g:["pelerin","#2f8f9d","#ffe0a0"],guc:CO,zay:SP,tarz:"hazine",h:1,soz:["Haritam hazır.","Bu yolu bilirim!","Aradığımı buldum.","Yanlış sapağa girmişim."]},
{fr:"gumus",ad:"Müneccim Yıldırım",la:"Göğü Okuyan",z:"#1c2466",t:0,b:["kavuk","#3b4bc0","#ffd54a"],s:"#e4e4ea",k:"uzun",g:["kaftan","#2b358f","#ffd54a"],e:["yildiz"],guc:BI,zay:SP,tarz:"bolge",h:1.2,soz:["Yıldızlar bugün parlak.","Bunu gökte gördüm!","Hesap doğru çıktı.","Bulut girdi araya."]},
{ad:"Kemancı Cemre",la:"Nağmelerin Ustası",z:"#8f2f63",t:0,b:["tuylu","#c23a7a","#ffd97a"],s:"#a2461f",y:"genc",g:["kaftan","#7a2352","#ffd97a"],guc:SK,zay:BI,tarz:"zayif",h:1,soz:["Bu maçın türküsü yazılır.","Nakarat geliyor!","Alkış isterim!","Telim koptu."]},
{fr:"gumus",ad:"Gölge",la:"Gecenin Sessizi",z:"#2a1f45",t:1,b:["kapuson","#241c38","#7d5bd0"],s:"#111",g:["pelerin","#1d1730","#7d5bd0"],e:["pece"],guc:GK,zay:SK,tarz:"lider",h:.75,soz:["Beni görmedin.","Arkandayım.","İz bırakmam.","Işık yandı."]},
{fr:"altin",ad:"Hanzade Hatun",kis:"Hanzade",la:"Sarayın Sesi",z:"#7a2a5a",t:0,b:["hotoz","#d9a92f","#e94f8a"],s:"#2a1712",sc:"dalga",y:"kadin",g:["kaftan","#9c2f62","#ffd97a"],e:["kupe"],guc:SK,zay:SP,tarz:"bolge",h:1.05,soz:["Hoş geldiniz.","Bu bölge saraya yakışır.","Zarif bir hamleydi.","Hoş olmadı."]},
{fr:"ates",ad:"Topçu Bahadır",la:"Barut Kokusu",z:"#5a3a1a",t:2,b:["bork","#efe7d6","#c0392b"],s:"#1f1712",k:"pala",g:["kaftan","#a33226","#e0b04a"],guc:BI,zay:SK,tarz:"kale",h:1.05,soz:["Toplar hazır.","Ateş!","Sur düştü!","Barut ıslanmış."]},
{ad:"Yörük Ece",la:"Yaylanın Kızı",z:"#a5531c",t:1,b:["ortu","#d2442f","#ffd54a"],s:"#4a2614",y:"genc",g:["kaftan","#2f7a5c","#ffd54a"],guc:CO,zay:BI,tarz:"temkin",h:.95,soz:["Yayladan selam!","Göç yola çıktı!","Çadırı kurduk.","Sürü dağıldı."]},
{ad:"Hekim Selvi",la:"Şifa Veren",z:"#1f6b57",t:0,b:["ortu","#e9f1ec","#3aa07f"],s:"#5a3822",y:"kadin",g:["pelerin","#3aa07f","#e9f1ec"],guc:BI,zay:TA,tarz:"temkin",h:1.1,soz:["Geçmiş olsun.","Reçeten hazır.","İlaç tuttu.","Doz az gelmiş."]},
{fr:"gumus",ad:"Pehlivan Dursun",la:"Er Meydanının Dağı",z:"#7b5a18",t:2,b:["kel"],s:"#3a2a1c",k:"biyik",g:["cepken","#3d2a18","#c98a3c"],e:["yara"],guc:SP,zay:SK,tarz:"atak",h:.9,soz:["Er meydanına hoş geldin.","Elense geliyor!","Sırtın yerde!","Ayağım kaydı."]},
{ad:"Nakkaş Behram",la:"Bin Bir Renk",z:"#2d4f8a",t:1,b:["kavuk","#b5622a","#ffd97a"],s:"#2f1f16",k:"keci",g:["kaftan","#29538f","#ffb347"],guc:SK,zay:CO,tarz:"hazine",h:1.15,soz:["Boyalarım taze.","Haritayı boyuyorum!","Eser tamamlandı.","Boya aktı."]},
{fr:"altin",ad:"Tüccar Kasım",la:"İpek Yolunun Kurdu",z:"#6b4a10",t:1,b:["kavuk","#c9971f","#9c2f2f"],s:"#40301f",k:"dolgun",g:["kurk","#8a5a1a","#ffe0a0"],guc:GK,zay:SP,tarz:"hazine",h:1,soz:["Pazarlık edelim.","Bu malı almam lazım!","Kârlı iş oldu.","Zarar yazdık."]},
{fr:"altin",ad:"Kervancı Tahir",la:"Kumların Kılavuzu",z:"#a8742a",t:3,b:["posu","#e8d6b0","#a5492f"],s:"#1a120d",k:"sakal",g:["pelerin","#c9a86a","#8a4a2a"],guc:CO,zay:SK,tarz:"zayif",h:1.1,soz:["Kervan yola düzüldü.","Kestirmeden gidiyorum!","Vahaya vardık.","Seraba kandım."]},
{ad:"Avcı Tuna",la:"İz Süren",z:"#33502a",t:0,b:["tuylu","#4d6b35","#d2442f"],s:"#5a3a20",k:"kirli",g:["kurk","#4d5a35","#8b7355"],guc:SP,zay:TA,tarz:"zayif",h:.8,soz:["İzler taze.","Av başladı!","Pusu tuttu.","Dal kırıldı, ses çıktı."]},
{fr:"gok",ad:"Haberci Poyraz",la:"Rüzgârdan Hızlı",z:"#1f5d8f",t:0,b:["tuylu","#2f81c7","#ffd54a"],s:"#7a4a22",y:"cocuk",g:["cepken","#2f6fa8","#ffd54a"],guc:GK,zay:BI,tarz:"atak",h:.6,soz:["Haber getirdim!","Yetiştim bile!","İlk ben söyledim!","Nefesim kesildi."]},
{ad:"Mimar İnci",la:"Taşa Söz Geçiren",z:"#6a5a48",t:2,b:["bag","#3f6f8f","#ffe0a0"],s:"#1f1512",y:"kadin",g:["cepken","#6b7a86","#ffe0a0"],e:["gozluk"],guc:TA,zay:SP,tarz:"bolge",h:1.15,soz:["Temel sağlam olmalı.","Köşe taşını koydum!","Kubbe tamam.","Ölçü kaçmış."]},
{ad:"Değirmenci Hızır",la:"Buğdayın Sırrı",z:"#8a6a3a",t:0,b:["kulah","#efe3c8","#b5622a"],s:"#dcdce0",k:"dolgun",g:["onluk","#efe3c8","#b5622a"],guc:GK,zay:BI,tarz:"temkin",h:1.25,soz:["Su aksın, taş dönsün.","Sıra bende!","Un elendi.","Değirmen durdu."]},
{fr:"gumus",ad:"Bekçi Korkut",la:"Surların Gözü",z:"#28415e",t:1,b:["migfer","#6f7d8c","#c0392b"],s:"#3a2a1c",k:"pala",g:["zirh","#59687a","#c0392b"],guc:TA,zay:CO,tarz:"temkin",h:1.1,soz:["Dur, kim var orada?","Nöbet değişimi!","Sur bizde.","Gözüm dalmış."]},
{ad:"Aşçı Melek",la:"Kazanın Hanımı",z:"#a33a24",t:0,b:["kulah","#fbf7ee","#d2442f"],s:"#a2521f",y:"kadin",g:["onluk","#f4efe4","#d2442f"],guc:GK,zay:CO,tarz:"hazine",h:1.05,soz:["Sofra kuruldu.","Tuzu biraz kaçacak!","Ellerime sağlık.","Dibi tuttu."]},
{fr:"gok",ad:"Balıkçı Temel",la:"Ağın Reisi",z:"#0f6a73",t:1,b:["bere","#26445c","#d2442f"],s:"#6b4a2c",k:"sakal",g:["cepken","#d9a92f","#26445c"],guc:CO,zay:SK,tarz:"zayif",h:.95,soz:["Ağlar suda.","Oltaya geldi!","Kasa doldu.","Balık kaçtı."]},
{fr:"ates",ad:"Süvari Alp",la:"Dörtnala",z:"#6e2a16",t:1,b:["migfer","#c98a3c","#7a1f2b"],s:"#2a1a10",y:"genc-e",g:["zirh","#a5672c","#ffe0a0"],guc:SP,zay:GK,tarz:"kale",h:.75,soz:["Atım eyerli.","Hücum!","Meydan bizim!","Nal düştü."]},
{fr:"gumus",ad:"Derviş Kerem",la:"Sabrın Yolcusu",z:"#4b5a3a",t:1,b:["sikke","#b08a55","#8a6a3a"],s:"#7d7266",k:"uzun",g:["pelerin","#e8dcc0","#8a6a3a"],guc:SK,zay:SP,tarz:"temkin",h:1.35,soz:["Selam olsun.","Vakit geldi.","Sabrın sonu.","Bir dahaki sefere."]},
{fr:"altin",ad:"Komutan Gökçe",la:"Tuğun Bekçisi",z:"#8f1f2a",t:0,b:["migfer","#d9b04a","#8f1f2a"],s:"#7a2a14",y:"kadin",g:["zirh","#b8862f","#8f1f2a"],e:["orgu"],guc:TA,zay:SK,tarz:"kale",h:.9,soz:["Saflar sıkı dursun.","Kol, ileri!","Zafer bizim!","Geri çekilin."]},
{ad:"Çırak Can",la:"Meraklı Göz",z:"#2f7a8f",t:0,b:["yok"],s:"#8a4a1e",y:"cocuk",g:["onluk","#7a5232","#e8d6b0"],e:["cil"],guc:BI,zay:TA,tarz:"atak",h:.8,soz:["Ustam izin verdi!","Ben de yaparım!","Oldu, oldu!","Tekrar deneyeyim."]},
{ad:"Bahçıvan Lale",la:"Çiçeklerin Sırdaşı",z:"#7a2f3a",t:1,b:["bag","#e94f8a","#ffe0a0"],s:"#6b2f16",y:"kadin",g:["onluk","#3f6b3a","#e8d6b0"],e:["cil"],guc:BI,zay:GK,tarz:"bolge",h:1.05,soz:["Toprak uyanıyor.","Tohumu attım!","Çiçek açtı.","Don vurdu."]},
{ad:"Çiçekçi Nergis",kis:"Nergis",la:"Bahçelerin Neşesi",z:"#7a2f5a",t:0,b:["yok","#e94f6a","#ffd54a"],s:"#8f4a22",sc:"kuyruk",y:"genc",g:["cepken","#c23a5e","#ffe0b0"],e:["cicek"],guc:SK,zay:SP,tarz:"bolge",h:1,soz:["Günün çiçek gibi geçsin.","Buraya da bir çiçek dikelim!","Bahçem genişledi.","Bir dal kırıldı, yenisi çıkar."]},
{fr:"gok",ad:"Kâşif Defne",kis:"Defne",la:"Bilinmeyenin Peşinde",z:"#1d5a52",t:1,b:["yok","#2d7a6a","#e0b04a"],s:"#1b1412",sc:"kut",y:"genc",g:["pelerin","#a8662c","#ffe0a0"],e:["gozluk"],guc:BI,zay:SP,tarz:"hazine",h:.95,soz:["Yeni bir yol deneyelim.","Burayı keşfetmek istiyorum!","Notlarım işe yaradı.","Hesapta bir hata yapmışım."]},
{fr:"gumus",ad:"Binici Asya",kis:"Asya",la:"Rüzgârın Yoldaşı",z:"#8a4a1c",t:2,b:["yok","#c9702c","#ffd97a"],s:"#2b1a12",sc:"kivir",y:"genc",g:["zirh","#7a4a2a","#e0b04a"],e:["kupe"],guc:SP,zay:TA,tarz:"atak",h:.8,soz:["Atım hazır, sen de hazır mısın?","Dörtnala geliyorum!","İlk ben vardım!","Nalım düştü."]},
{ad:"Şair Leyla",kis:"Leyla",la:"Dizelerin Efendisi",z:"#3c2f6e",t:0,b:["yok","#b8508f","#ffe0a0"],s:"#a3451f",sc:"topuz",y:"kadin",g:["kaftan","#6a3f8f","#e8c9f0"],e:["kupe"],guc:SK,zay:CO,tarz:"temkin",h:1.1,soz:["Söze seninle başlayalım.","Bu dize senin toprağında biter!","Kafiyeyi tutturdum.","Vezin şaştı."]}];
// ad -> karakter; "Rüzgâr (Bot)" gibi eski ekleri de tanır
const RKN=new Map(RK.map(r=>[r.ad,r])),rkOf=n=>RKN.get(String(n==null?"":n).replace(/ \(Bot\)$/,""))||null;
/* portre: 64x64, ışık soldan gelir, yüzün sağı gölgelidir */
const rkSvg=(()=>{
 const TEN=[["#f3cba4","#d9a378"],["#e3ae80","#c08656"],["#c98a5c","#a4683d"],["#a56c43","#804c2b"]];
 const mix=(a,b,k)=>{const h=x=>[1,3,5].map(i=>parseInt(x.slice(i,i+2),16)),A=h(a.length==4?"#"+[...a.slice(1)].map(c=>c+c).join(""):a),B=h(b);return"#"+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,"0")).join("")},dk=(c,k=.32)=>mix(c,"#0a0610",k),lt=(c,k=.28)=>mix(c,"#ffffff",k);
 const p=(d,f,x="")=>`<path d="${d}" fill="${f}"${x}/>`,l=(d,c,w,x="")=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"${x}/>`;
 // iki yarı: sol açık, sağ koyu (şekil x=32 çevresinde bakışımlı olmalı)
 const ik=(d,c,id,k)=>p(d,c)+`<g clip-path="url(#${id})">${p(d,dk(c,k||.26))}</g>`;
 let N=0;
 return r=>{const id="rk"+(++N),[ta,tb]=TEN[r.t||0],e=r.e||[],kad=/kadin|genc$|nine/.test(r.y||""),coc=r.y=="cocuk",nine=r.y=="nine",S=r.s,[bt,bc="#888",bs="#ffd54a"]=r.b,[gt_,gc,gs]=r.g;
  let o=`<defs><clipPath id="${id}"><path d="M32-4H70V70H32Z"/></clipPath><radialGradient id="${id}z" cx="38%" cy="30%" r="78%"><stop offset="0" stop-color="${lt(r.z,.18)}"/><stop offset=".55" stop-color="${r.z}"/><stop offset="1" stop-color="${dk(r.z,.62)}"/></radialGradient></defs><circle cx="32" cy="32" r="32" fill="url(#${id}z)"/>`;
  // arkadaki saç
  const SC=r.sc,cr=(L,k)=>L.map(c=>`<circle cx="${c[0]}" cy="${c[1]}" r="${c[2]}" fill="${c[0]>32?dk(S,k||.2):S}"/>`).join("");
  if(SC=="dalga")o+=ik("M15 27Q14 9.6 32 9.4Q50 9.6 49 27Q48.4 33 51.4 38Q54.4 44 51 49.4Q53.6 53.6 50 58.4Q45.6 61.4 42 56.6H22Q18.4 61.4 14 58.4Q10.4 53.6 13 49.4Q9.6 44 12.6 38Q15.6 33 15 27Z",S,id,.22);
  else if(SC=="kuyruk")o+=p("M42 13.6Q55 10.6 57.4 23Q59 34.4 53.4 41Q55.6 48 49.4 53.6Q50.4 45.6 47.6 40Q51 31 46 24Z",dk(S,.2))+l("M47 16Q53.4 21 52.6 31Q51.6 38 51.4 46",lt(S,.12),1)+ik("M17 31Q14.6 11 32 10.2Q49.4 11 47 31L46 37H18Z",S,id,.2)+`<path d="M43.4 13.4L48 21.6" stroke="${bc}" stroke-width="3.2" stroke-linecap="round"/>`;
  else if(SC=="kut")o+=ik("M15.4 27Q14 9.8 32 9.6Q50 9.8 48.6 27L50.4 44.6Q45 48.4 40.4 46.4H23.6Q19 48.4 13.6 44.6Z",S,id,.22);
  else if(SC=="kivir")o+=ik("M14 30Q13 9 32 8.4Q51 9 50 30L52 46Q46 52 41 49H23Q18 52 12 46Z",S,id,.2)+cr([[18,15,5.4],[25,10.6,5.2],[32.4,9,5.2],[39.6,10.8,5.2],[46,15.4,5.4],[14,22.4,5.2],[50,22.8,5.2],[12.2,30.4,5.2],[51.8,30.8,5.2],[12,38.6,5.2],[52,38.8,5.2],[14.4,46,4.8],[49.6,46.2,4.8]]);
  else if(SC=="topuz")o+=ik("M24.6 9.4Q23.4 1.6 32 1.2Q40.6 1.6 39.4 9.4Q37 13 32 13T24.6 9.4Z",S,id,.22)+l("M27.4 9Q28 4.6 33.4 4.2M30.6 10.6Q32 7 36.6 7.4",dk(S,.3),1)+ik("M17 31Q14.6 11 32 10.2Q49.4 11 47 31L45.4 38H18.6Z",S,id,.2)+p("M25.6 10.4Q32 13.4 38.4 10.4L38 12.8Q32 15.4 26 12.8Z",bc);
  else if(kad&&bt!="kapuson"){if(e.includes("orgu"))o+=ik("M17 30Q15 13 32 11Q49 13 47 30L46 44H18Z",S,id);else if(nine)o+="";else o+=ik("M16 30Q14 12 32 11Q50 12 48 30L51 55Q45 59 41 54H23Q19 59 13 55Z",S,id)}
  if(bt=="posu")o+=ik("M13 40Q9 9 32 7Q55 9 51 40L54 60H10Z",bc,id,.3);
  if(bt=="ortu")o+=ik("M14 38Q9 9 32 7Q55 9 50 38L52 58H12Z",dk(bc,.18),id,.3);
  if(bt=="hotoz"&&!SC)o+=ik("M15 26Q14 14 32 12Q50 14 49 26L54 58H10Z",mix(bs,"#ffffff",.55),id,.2);
  // omuz ve giysi
  const om="M4 66Q5 54 20 51.5L27 49H37L44 51.5Q59 54 60 66Z";
  o+=ik(om,gc,id);
  if(gt_=="kaftan")o+=p("M25 49.5L32 60L39 49.5L43 51.5L34.5 66H29.5L21 51.5Z",gs)+p("M27 49H37L32 57Z",tb);
  if(gt_=="zirh")o+=l("M8 60Q32 70 56 60M20 52Q32 61 44 52",dk(gc,.45),1.6)+ik("M3 62Q4 52 14 51.5Q21 53 20 62Z",lt(gc,.2),id)+ik("M61 62Q60 52 50 51.5Q43 53 44 62Z",dk(gc,.12),id)+l("M4 60Q6 53 14 53M60 60Q58 53 50 53",gs,1.8)+p("M27 49H37L32 55Z",dk(gc,.4));
  if(gt_=="kurk")o+=ik("M8 60Q9 50 19 50.5L22 48.5L25 51L28 49L32 55L36 49L39 51L42 48.5L45 50.5Q55 50 56 60L51 57.5L47 61L43 57L39 61.5L35 58L32 63L29 58L25 61.5L21 57L17 61L13 57.5Z",gs,id,.3);
  if(gt_=="onluk")o+=p("M22 51L25 66H39L42 51L38 50.5L37 58H27L26 50.5Z",gs)+p("M27 49H37L35 54H29Z",tb);
  if(gt_=="cepken")o+=p("M26 49L22 66H42L38 49Z",mix(gs,"#ffffff",.55))+l("M25 50L21.5 66M39 50L42.5 66",gs,2.2)+p("M27 49H37L32 55Z",tb);
  if(gt_=="pelerin")o+=ik("M10 60Q12 50 24 48.5Q32 56 40 48.5Q52 50 54 60L50 66H14Z",lt(gc,.1),id)+`<circle cx="32" cy="55" r="2.6" fill="${gs}" stroke="${dk(gs,.5)}" stroke-width=".9"/>`;
  // boyun, kulak, yüz
  o+=ik("M26.5 42H37.5V50Q32 55 26.5 50Z",tb,id,.22);
  if(!/ortu|kapuson|posu/.test(bt))o+=`<ellipse cx="19.6" cy="33.5" rx="2.6" ry="3.9" fill="${ta}"/><ellipse cx="44.4" cy="33.5" rx="2.6" ry="3.9" fill="${tb}"/>`;
  const yz=kad||coc?"M20.5 28Q20 14.5 32 14.5T43.5 28Q44 36 40.5 41.5Q36.5 47.6 32 47.8T23.5 41.5Q20 36 20.5 28Z":"M20 27Q20 14.5 32 14.5T44 27L43.6 36Q43 42 38.6 45.8Q35.4 48.6 32 48.6T25.4 45.8Q21 42 20.4 36Z";
  o+=p(yz,ta)+`<g clip-path="url(#${id})">${p(yz,tb)}</g>`;
  if(coc||kad&&!nine)o+=`<circle cx="24.4" cy="38" r="2.6" fill="#e8604c" opacity=".26"/><circle cx="39.6" cy="38" r="2.6" fill="#c23f30" opacity=".26"/>`;
  if(nine)o+=l("M23 38.5Q24.6 40 24.2 42M41 38.5Q39.4 40 39.8 42M27 21.5Q32 20 37 21.5",tb,1.1);
  // gözler
  const gy=33,gx=[26.4,37.6];gx.forEach((x,i)=>{if(i==1&&e.includes("bant"))return;const R=coc?3.1:kad?2.9:2.7;o+=p(`M${x-R-.5} ${gy+.3}Q${x} ${gy-R-.5} ${x+R+.5} ${gy+.3}Q${x} ${gy+R-.1} ${x-R-.5} ${gy+.3}Z`,i?"#e6dfd6":"#fffaf2")+`<circle cx="${x}" cy="${gy}" r="${coc?2:1.8}" fill="${e.includes("pece")?"#8f6bf0":kad?"#4a2a16":"#2a1a12"}"/><circle cx="${x-.6}" cy="${gy-.7}" r=".6" fill="#fff"/>`+l(`M${x-R-.6} ${gy+.1}Q${x} ${gy-R-.8} ${x+R+.6} ${gy+.1}`,"#1d120c",kad?1.5:1.15)+(kad&&!nine?l(i?`M${x+R+.4} ${gy}L${x+R+1.7} ${gy-1.4}`:`M${x-R-.4} ${gy}L${x-R-1.7} ${gy-1.4}`,"#1d120c",1.2):"")});
  // kaşlar
  const kr=/^#(d|e|f)/i.test(S)?mix(S,"#8a8a92",.25):dk(S,.15);o+=kad||coc?l("M22.6 28.4Q26 26.2 29.6 28M34.4 28Q38 26.2 41.4 28.4",kr,coc?1.5:1.35):p("M21.6 29.2Q25.6 25.4 30.6 28.6L30.3 30.4Q26 28.4 22 30.6Z",kr)+p("M42.4 29.2Q38.4 25.4 33.4 28.6L33.7 30.4Q38 28.4 42 30.6Z",dk(kr,.2));
  // burun, ağız
  o+=kad||coc?p("M32 34.5L31 39.6Q32.4 40.6 34 39.4Z",dk(tb,.14)):p("M32 31.5L29.8 39.4Q32 41 34.6 39.3Z",dk(tb,.12))+l("M31.6 31.5L30 38.8",lt(ta,.3),.9);
  o+=kad&&!nine?p("M28.6 43Q30.6 41.7 32 42.5Q33.4 41.7 35.4 43Q32 46 28.6 43Z","#b8323a"):coc?p("M28.4 42.4Q32 44 35.6 42.4Q34.6 46 32 46T28.4 42.4Z","#7a1f1a")+p("M29.4 42.9Q32 44 34.6 42.9L34.2 43.9Q32 44.6 29.8 43.9Z","#fff"):l("M28.8 43.6Q32 44.8 35.2 43.4",dk(tb,.5),1.2);
  if(e.includes("cil"))o+=[[24,37.4],[26,38.6],[22.8,39],[38,38.6],[40,37.4],[41.2,39]].map(c=>`<circle cx="${c[0]}" cy="${c[1]}" r=".6" fill="#b5622a" opacity=".8"/>`).join("");
  if(e.includes("yara"))o+=l("M39.5 24.5L42 36",mix(tb,"#7a1f1a",.55),1.3)+l("M39.4 28.4L42 27.6M40.2 32L42.8 31.2",mix(tb,"#7a1f1a",.55),.9);
  // yüz kılı
  const pala="M32 40.8Q28.4 38.4 24.6 40.9Q21.4 43.4 17.4 40.6Q17.8 46.6 23.4 46.4Q29 45.8 32 42.8Q35 45.8 40.6 46.4Q46.2 46.6 46.6 40.6Q42.6 43.4 39.4 40.9Q35.6 38.4 32 40.8Z",biy="M32 40.6Q28.6 39 25 41.6Q23.6 43 22.4 44.2Q28.6 44.6 32 42.4Q35.4 44.6 41.6 44.2Q40.4 43 39 41.6Q35.4 39 32 40.6Z";
  if(r.k=="pala")o+=ik(pala,S,id);if(r.k=="biyik")o+=ik(biy,S,id);
  if(r.k=="dolgun")o+=ik("M32 40.4Q27 37.6 23 41.6Q20.6 45.4 24 47.4Q29 47.6 32 43.8Q35 47.6 40 47.4Q43.4 45.4 41 41.6Q37 37.6 32 40.4Z",S,id);
  if(r.k=="sarkik")o+=ik("M32 40.6Q28 39 25 41.4Q22.6 44.6 22.2 53.4Q24.6 53 25.8 48.4Q26.8 44.6 32 42.6Q37.2 44.6 38.2 48.4Q39.4 53 41.8 53.4Q41.4 44.6 39 41.4Q36 39 32 40.6Z",S,id);
  if(r.k=="ince")o+=l("M31 41.4Q28 40.4 25 43M33 41.4Q36 40.4 39 43",S,1.5);
  if(r.k=="keci")o+=l("M31 41.4Q28 40.6 26 43M33 41.4Q36 40.6 38 43",S,1.6)+ik("M28.6 46Q32 44.8 35.4 46L33.4 54.4Q32 56 30.6 54.4Z",S,id);
  const sk="M20.2 33Q21 38.4 25 40.4Q28.4 38.8 32 40.4Q35.6 38.8 39 40.4Q43 38.4 43.8 33Q46 47 38.6 51.6Q32 55.4 25.4 51.6Q18 47 20.2 33Z";
  if(r.k=="sakal")o+=ik(sk,S,id)+p("M28.4 43Q32 44.6 35.6 43Q34 45.6 32 45.6T28.4 43Z",dk(tb,.55));
  if(r.k=="kirli")o+=`<g opacity=".34">${p(sk,S)}</g>`+l("M28.8 43.6Q32 44.8 35.2 43.4",dk(tb,.55),1.3);
  if(r.k=="uzun")o+=ik("M20.2 33Q21 38.4 25 40.4Q28.4 38.6 32 40.4Q35.6 38.6 39 40.4Q43 38.4 43.8 33Q46.4 48 40 57L32 66L24 57Q17.6 48 20.2 33Z",S,id)+l("M27 47L29 58M32 47V61M37 47L35 58",dk(S,.22),.9)+p("M28.4 43Q32 44.6 35.6 43Q34 45.6 32 45.6T28.4 43Z",dk(tb,.55));
  // saç önü
  // açık saçın önü: yandan ayrılmış kâkül; kısa ve kıvırcık saçta düz ya da bukleli
  const YA="M19 33Q17 12.6 33 12.2Q47 12.6 45 33Q44.4 25.4 38.6 21.4Q33.4 20.4 29.4 16.6Q27.6 22.4 22.6 24.4Q19.8 27.6 19 33Z";
  if(SC=="dalga"||SC=="kuyruk"||SC=="topuz")o+=ik(YA,S,id,.2)+l("M29.8 16.4Q31.4 13.6 35 13M24 19Q26.6 16.6 28.4 15.4M41.6 20.4Q39 17 35.4 15.6",lt(S,.16),.9);
  if(SC=="topuz")o+=l("M19.6 31Q18.4 37 20 41.4M44.4 31Q45.6 37 44 41.4",S,1.3);
  if(SC=="kut")o+=ik("M18.4 35Q16.6 12.6 32 12.2Q47.4 12.6 45.6 35Q44.8 29.4 43.8 25.4Q38 23.4 32 24.2Q26 23.4 20.2 25.4Q19.2 29.4 18.4 35Z",S,id,.2)+l("M26 14.6Q24.4 18.6 24.2 23M32 13.4V23.4M38 14.6Q39.6 18.6 39.8 23",dk(S,.35),.8);
  if(SC=="kivir")o+=ik("M19 31Q18 13 32 12.4Q46 13 45 31Q43.6 24 38 20.8Q32 19.4 26 20.8Q20.4 24 19 31Z",S,id,.2)+cr([[22,20.6,3.4],[27,17.8,3.4],[32.2,17,3.4],[37.2,17.8,3.4],[42.2,20.8,3.4]],.14);
  if(!SC&&kad&&!nine&&/bag|yok|tuylu|hotoz|bandana|migfer|kulah/.test(bt))o+=ik("M19.4 31Q17.6 13 32 12.4Q46.4 13 44.6 31Q43.4 24 38 20.6Q30 21.4 25 21Q20.6 24.6 19.4 31Z",S,id);
  if(kad&&bt=="kapuson")o+=ik("M20 32Q19 16 32 15Q45 16 44 32Q42 22.6 32 20Q22 22.6 20 32Z",S,id);
  if(kad&&bt=="ortu")o+=ik("M21 27Q22 16 32 15Q42 16 43 27Q38 20.6 32 20Q26 20.6 21 27Z",S,id);
  if(!kad&&/yok|bag|tuylu|bere|kulah|sikke/.test(bt))o+=ik("M19 33L18.6 25Q19 12 32 11.6Q45 12 45.4 25L45 33Q43.6 25 40 21.6Q36 23 32 21.6Q26 23 23 21.8Q20.6 26 19 33Z",S,id);
  if(coc&&bt=="yok")o+=ik("M17.6 28Q15 15 24 12Q27 7.6 33 9.6Q40 7 44 13Q49 17 46.4 28Q44 22 40 20.4L38 23.4L34 19.8L30 23.4L26.6 19.6L23.4 23Q19.6 23.6 17.6 28Z",S,id);
  if(e.includes("orgu"))o+=[0,1,2,3].map(i=>ik(`M${46.5+i*.5} ${37+i*6}q5 0 5 3.4t-5 3.4t-5-3.4t5-3.4Z`,S,id,.12)).join("")+`<rect x="44.6" y="60" width="6.4" height="2.6" rx="1.2" fill="${bs}"/>`;
  // başlıklar
  if(bt=="kel")o+=p("M22.6 21Q25.6 16 31 16.4Q27 18 24.6 23Z",lt(ta,.45),' opacity=".7"')+l("M20.4 27Q20 31 20.2 33M43.6 27Q44 31 43.8 33",dk(S,.1),1.6);
  if(bt=="bandana")o+=p("M44 23L54 19.5L51 25.4L55.4 30.6L45 27.6Z",dk(bc,.3))+ik("M18.4 28Q16.6 11 32 10.4Q47.4 11 45.6 28Q32 20.4 18.4 28Z",bc,id)+l("M19 26.6Q32 19.4 45 26.6",bs,1.7)+[[24,17],[31,14.4],[38,17],[28,19.4],[35.4,19.4]].map(c=>`<circle cx="${c[0]}" cy="${c[1]}" r="1" fill="${bs}"/>`).join("");
  if(bt=="ortu")o+=ik("M16.4 42Q11 11 32 9Q53 11 47.6 42Q46.6 25 32 18.6Q17.4 25 16.4 42Z",bc,id)+ik("M16 40Q18.4 50 32 51.4Q45.6 50 48 40L50.4 54Q42 61 32 60.4T13.6 54Z",bc,id)+(nine?l("M18.4 31Q22 20.8 32 19.4Q42 20.8 45.6 31",bs,1.4):[...Array(7)].map((_,i)=>{const a=(i-3)*.3;return`<circle cx="${(32+Math.sin(a)*12.4).toFixed(1)}" cy="${(31.6-Math.cos(a)*11.4).toFixed(1)}" r="1.55" fill="${bs}" stroke="${dk(bs,.5)}" stroke-width=".5"/>`}).join(""));
  if(bt=="kavuk")o+=ik("M24 12Q24 2.6 32 2Q40 2.6 40 12Z",bs,id)+ik("M14.6 20.6Q11 8.6 32 8Q53 8.6 49.4 20.6Q49.6 28.6 32 25.4Q14.4 28.6 14.6 20.6Z",bc,id,.22)+l("M15.6 21Q26 24 40.6 9.4M17 14.4Q24 17.4 32.6 8.6M23.4 25.4Q38 24 47.6 13M34.6 25.4Q44 24 49 19",dk(bc,.3),1)+`<circle cx="32" cy="17" r="2.5" fill="${bs}" stroke="${dk(bs,.5)}" stroke-width=".9"/>`;
  if(bt=="kalpak")o+=ik("M20 13Q22 3.4 32 3Q42 3.4 44 13Z",bs,id)+ik("M15.4 27.6L12.8 23L14.4 19.4L13 15.4L16.8 13L18.6 9.6L22.8 10.4L26 7.8L29.4 9.6L32 7.4L34.6 9.6L38 7.8L41.2 10.4L45.4 9.6L47.2 13L51 15.4L49.6 19.4L51.2 23L48.6 27.6Q40 22.4 32 22.4T15.4 27.6Z",bc,id,.3)+l("M19 16L21 19.6M25 12.6L26.6 17M32 12V17M39 12.6L37.4 17M45 16L43 19.6M29 19L29.6 21M35 19L34.4 21",dk(bc,.35),1);
  if(bt=="migfer")o+=ik("M18.8 30Q14.6 40 17.6 49.4Q22.6 51.4 23 45.6L20.8 31Z",dk(bc,.32),id)+ik("M45.2 30Q49.4 40 46.4 49.4Q41.4 51.4 41 45.6L43.2 31Z",dk(bc,.32),id)+p("M30.7 6L32-1.6L33.3 6Z",bs)+ik("M18 26.4Q17 10 32 4.6Q47 10 46 26.4Q32 20.4 18 26.4Z",bc,id,.34)+l("M32 5V22M24.6 9.6Q22.6 16 22.8 23.4M39.4 9.6Q41.4 16 41.2 23.4",dk(bc,.38),1)+p("M17 25.4Q32 18.4 47 25.4V29.8Q32 22.6 17 29.8Z",bs)+(kad||r.y=="genc-e"?"":p("M30.6 24.4H33.4V36.6L32 38.4L30.6 36.6Z",dk(bs,.12)));
  if(bt=="kapuson")o+=ik("M9 62Q5 24 32 5.4Q59 24 55 62L45.6 53Q52 32 32 15Q12 32 18.4 53Z",bc,id,.34)+l("M18.6 52Q12.6 32 32 15.6Q51.4 32 45.4 52",bs,1.3,' opacity=".85"')+p("M20.6 30Q22 19 32 15.6Q42 19 43.4 30Q38 22 32 21.6T20.6 30Z","#0008");
  if(bt=="hotoz")o+=ik("M20.6 22L16.6 9.4L24 14.6L27 6L32 12.4L37 6L40 14.6L47.4 9.4L43.4 22Q32 17.4 20.6 22Z",bc,id)+p("M20 21.6Q32 16.6 44 21.6V25Q32 20 20 25Z",dk(bc,.18))+[[24.4,20.6],[32,19],[39.6,20.6]].map((c,i)=>`<circle cx="${c[0]}" cy="${c[1]}" r="${i==1?1.9:1.4}" fill="${i==1?bs:"#4cc9f0"}" stroke="#fff" stroke-width=".5"/>`).join("");
  if(bt=="bork")o+=ik("M45 8.6Q57 14 53.4 39L46.8 36Q48.4 21 42 12Z",dk(bc,.14),id)+ik("M18.6 24.6L19.6 8.4Q32 1.4 44.4 8.4L45.4 24.6Q32 18.6 18.6 24.6Z",bc,id,.18)+p("M17.6 23.4Q32 16.8 46.4 23.4V28.2Q32 21.4 17.6 28.2Z",bs)+p("M30.4 6.4H33.6V20H30.4Z","#e0b04a")+`<circle cx="32" cy="6.6" r="2.6" fill="#e0b04a" stroke="#7a5310" stroke-width=".8"/>`;
  if(bt=="tuylu")o+=l("M40 14Q50 10 55.4 .8",dk(bs,.3),1)+p("M39.4 15Q41.6 4.6 56 .4Q55 11.6 42.4 16Z",bs)+ik("M19.6 21.4Q21 8.4 32 7.8T44.4 21.4Z",bc,id)+ik("M12.4 25.6Q18 16.4 32 16.2T51.6 25.6Q42 21.4 32 21.4T12.4 25.6Z",dk(bc,.12),id);
  if(bt=="bag")o+=(kad?"":"")+p("M18.6 24.4Q32 17.6 45.4 24.4V28.6Q32 21.8 18.6 28.6Z",bc)+`<circle cx="32" cy="22.8" r="2.3" fill="${bs}" stroke="${dk(bs,.5)}" stroke-width=".8"/>`;
  if(bt=="kulah")o+=ik("M19 24Q22.6 5.6 32 2.4Q41.4 5.6 45 24Q32 17.6 19 24Z",bc,id,.2)+p("M18 23.2Q32 16.2 46 23.2V27.6Q32 20.8 18 27.6Z",bs);
  if(bt=="sikke")o+=ik("M20.4 24L22.4 4.6Q32 .6 41.6 4.6L43.6 24Q32 18.4 20.4 24Z",bc,id,.24)+p("M19.4 22.6Q32 16.4 44.6 22.6V26Q32 19.8 19.4 26Z",bs);
  if(bt=="bere")o+=ik("M18.4 25Q17 8.4 32 7.6Q47 8.4 45.6 25Z",bc,id)+ik("M17.4 20.6Q32 14.6 46.6 20.6V27.6Q32 21.4 17.4 27.6Z",lt(bc,.16),id)+l("M22 19.4V25M27 17.8V23.4M32 17.4V22.8M37 17.8V23.4M42 19.4V25",dk(bc,.3),1)+`<circle cx="32" cy="7" r="3" fill="${bs}"/>`;
  if(bt=="posu")o+=ik("M16.6 34Q11.4 10.4 32 9Q52.6 10.4 47.4 34Q45 23.4 32 20Q19 23.4 16.6 34Z",bc,id,.24)+p("M17.4 27.6Q21 18 32 16.8Q43 18 46.6 27.6L46.8 31Q42 21.4 32 20.2Q22 21.4 17.2 31Z",bs)+ik("M14 47Q32 58 50 47L55 61Q32 71 9 61Z",bc,id,.24)+l("M14 53Q32 63 50 53",dk(bc,.28),1.1);
  if(e.includes("pece"))o+=ik("M20 36Q32 33 44 36L43 47Q32 55 21 47Z",dk(bc,.05),id,.4)+l("M21 40Q32 37 43 40",bs,.9,' opacity=".6"');
  if(e.includes("gozluk"))o+=`<g fill="#bfe6ff" fill-opacity=".16" stroke="${nine?"#e8c26a":"#2a1a12"}" stroke-width="1.25"><circle cx="26.3" cy="33.2" r="4.7"/><circle cx="37.7" cy="33.2" r="4.7"/></g>`+l("M31 32.6Q32 31.6 33 32.6",nine?"#e8c26a":"#2a1a12",1.25);
  if(e.includes("bant"))o+=p("M33.4 30Q37.6 28.2 42 30.2Q42.4 36.6 37.8 37.6Q33.4 36.4 33.4 30Z","#16100d")+l("M33.4 30.4L21 25M42 30.6L45 29.6","#16100d",1.3);
  if(e.includes("kupe"))o+=`<circle cx="19.6" cy="39.6" r="1.7" fill="none" stroke="#ffd54a" stroke-width="1.1"/>`+(kad?`<circle cx="44.4" cy="39.6" r="1.7" fill="none" stroke="#d9a92f" stroke-width="1.1"/>`:"");
  if(e.includes("cicek"))o+=[0,1,2,3,4].map(i=>{const a=i*1.2566-1.57;return`<circle cx="${(20.6+Math.cos(a)*2.7).toFixed(1)}" cy="${(20.4+Math.sin(a)*2.7).toFixed(1)}" r="2.1" fill="${bc}" stroke="${dk(bc,.35)}" stroke-width=".5"/>`}).join("")+`<circle cx="20.6" cy="20.4" r="1.6" fill="${bs}"/>`;
  if(e.includes("yildiz"))o+=p("M32 11.6L33.4 15.6L37.6 15.8L34.4 18.4L35.4 22.4L32 20.2L28.6 22.4L29.6 18.4L26.4 15.8L30.6 15.6Z","#ffd54a",' stroke="#7a5310" stroke-width=".7"')+[[10,18],[54,14],[8,36],[56,34]].map(c=>`<circle cx="${c[0]}" cy="${c[1]}" r=".9" fill="#fff" opacity=".8"/>`).join("");
  return`<g clip-path="circle(32px at 32px 32px)">${o}</g>`}})();

/* ---- oyunla bağlantı ---- */
const rkSrc=(()=>{const M={};return r=>M[r.ad]||(M[r.ad]="data:image/svg+xml,"+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'+rkSvg(r)+"</svg>"))})();
const rkAv=(r,sz)=>`<span class="pfa rkp${r.fr?" fr-"+r.fr:""}" style="width:${sz}px;height:${sz}px"><img alt="" src="${rkSrc(r)}"></span>`;
const rkKs=n=>{const r=rkOf(n);return r?r.kis||r.ad.split(" ").pop():n};
// koltuktaki bot karakteri (2v2'de koltuk 0-3, diğer oyunda oyuncu numarası); insan oyuncuda null
const rkS=s=>s==null||s<=0||!(M4?B4[s]:BOT[s])?null:rkOf(M4?M4P[s]:NM[s]);
// n farklı karakter; son maçlarda çıkanlar geriye atılır. Rövanşta (RVN) aynı rakipler gelir
function rkSec(n){if(RVN){const a=RVN;RVN=null;if(a.length>=n)return a.slice(0,n)}let L=[];try{L=JSON.parse(localStorage.getItem("fa_rk")||"[]")}catch(e){__ce(e)}if(!Array.isArray(L))L=[];const A=rnd(RK.map(r=>r.ad)).sort((a,b)=>L.indexOf(a)-L.indexOf(b)),S=A.slice(0,n);try{localStorage.setItem("fa_rk",JSON.stringify(L.filter(x=>!S.includes(x)).concat(S).slice(-18)))}catch(e){__ce(e)}return S}
// oyundan ayrılanın yerine geçen karakter: addan hesaplanır, her cihazda aynı çıkar
function rkYer(nick,dolu){let h=7;for(const c of String(nick||""))h=(h*31+c.charCodeAt(0))%9973;for(let i=0;i<RK.length;i++){const a=RK[(h+i)%RK.length].ad;if(!dolu.includes(a))return a}return RK[0].ad}
// güçlü konuda biraz daha iyi, zayıf konuda biraz daha kötü; ortalama zorluk değişmez
const rkK=(s,q)=>{const r=rkS(s),c=r&&q&&CATM.get(q[0]);return!c?0:c==r.guc?.14:c==r.zay?-.14:0},rkH=s=>{const r=rkS(s);return r?r.h:1};
// oyun tarzı: hedef seçiminde eklenen ağırlık (p oyuncu ya da takım)
const rkDeg=(p,k)=>{const r=rkS(M4?oi:p);if(!r)return 0;const o=RG[k].o,w=ph=="war"&&o>=0&&o!=p,ko=[...RN[k]].filter(j=>RG[j].o==p).length,uc=y=>{const L=[0,1,2].filter(x=>x!=p&&x<NM.length&&!elim[x]&&RG.some(g=>g.o==x));return L.length?L.sort((a,b)=>y*(SC(b)-SC(a)))[0]:-1};
 return r.tarz=="atak"?(w?1.1:0):r.tarz=="kale"?(w&&RG[k].cap?1.8:0):r.tarz=="hazine"?(RG[k].hz?2.4:0):r.tarz=="bolge"?ko*.8:r.tarz=="lider"?(w&&o==uc(1)?1.8:0):r.tarz=="zayif"?(w&&o==uc(-1)?1.8:0):(RG[k].cap?-1.4:0)+ko*.4};
// konuşma: puan kutusunun altında kısa balon. i: 1 saldırı, 2 sevinç, 3 üzüntü
let rkT=0;
function rkSoz(s,i){const r=rkS(s);if(!r)return;const n=performance.now();if(n<rkT)return;rkT=n+2600;const c=document.querySelector('#bar .sc[data-k="'+(M4?s&1:s)+'"]');if(!c)return;c.querySelectorAll(".rks").forEach(e=>e.remove());const e=document.createElement("q");e.className="rks";e.innerHTML=(M4?`<b>${xe(rkKs(r.ad))}</b> `:"")+xe(r.soz[i]);c.appendChild(e);window.setTimeout(()=>e.remove(),2400)}
// bölge el değiştirince (ev sahibi ve konuk aynı yoldan geçer): alan sevinir ya da kaybeden üzülür
function rkFetih(yeni,eski){const S=t=>(M4?[t,t+2]:[t]).filter(x=>rkS(x)),a=S(yeni),b=S(eski),L=a.length&&(!b.length||Math.random()<.6)?[a,2]:b.length?[b,3]:null;if(!L||Math.random()<.35)return;rkSoz(rnd(L[0].slice())[0],L[1])}
// dar alanlarda gösterilen ad: karakterse kısası (n oyuncu numarası; 2v2 düellosunda takım)
const rkAd=n=>{const r=M4&&NM.length==2?null:rkS(n);return r?rkKs(r.ad):pnm(n)};
const rkKn=c=>{const m=CTI[c]||["","#6e7681"];return`<span class="rkc" style="--k:${m[1]}"><i>${m[0]}</i>${c}</span>`};
// puan kutusundaki portreye dokununca açılan kart
function rkKart(r){if(document.querySelector(".cfm.mpf"))return;const e=document.createElement("div");e.className="cfm mpf";e.innerHTML=`<div class="cfb mpb rkm"><div class="mpx"><div class="mpz"><div class="mpa">${rkAv(r,76)}</div><b>${r.ad}</b><div class="rkl">${r.la}</div><em class="rkbt">Bilgisayar rakibi</em></div><div class="mpk"><q>${r.soz[0]}</q><dl><div><dt>Güçlü kategorisi</dt><dd>${rkKn(r.guc)}</dd></div><div><dt>Zayıf kategorisi</dt><dd>${rkKn(r.zay)}</dd></div><div class="gn"><dt>Oyun tarzı</dt><dd><b>${RKT[r.tarz][0]}</b><small>${RKT[r.tarz][1]}</small></dd></div></dl></div></div><div class="tbn"><button class="sk mpc">Kapat</button></div></div>`;document.body.appendChild(e);
 const qv=()=>{const q=$("q");return!!q&&getComputedStyle(q).display!="none"};let q0=qv();const tm=window.setInterval(()=>{if(!e.isConnected)return window.clearInterval(tm);const v=qv();if(v&&!q0)kap();q0=v},200),kap=()=>{window.clearInterval(tm);e.remove()};e.querySelector(".mpc").onclick=()=>{sfx("tikla");kap()};e.onclick=x=>{if(x.target===e)kap()}}
// maç başı: rakiplerin (2v2'de takım arkadaşının da) kısa tanıtımı; dokununca geçer
function rkGir(cb){const L=(M4?[2,1,3]:[1,2]).map(s=>[s,rkS(s)]).filter(x=>x[1]);if(OL.on||!L.length||typeof TUT!="undefined"&&TUT.on)return cb();const g=GID,e=document.createElement("div");e.className="ovl rkg";let b=0;
 e.innerHTML=`<h3>${M4?"Takımlar":"Rakiplerin"}</h3><div>${L.map(([s,r],i)=>`<section style="--c:${cv(COL[M4?s&1:s])};--i:${i}">${rkAv(r,84)}<b>${r.ad}</b><em>${M4?(s==2?"Takım arkadaşın":"Rakibin"):r.la}</em><q>${r.soz[0]}</q><p><small>Güçlü kategorisi</small>${rkKn(r.guc)}</p></section>`).join("")}</div><small class="rkd">Devam etmek için dokun</small>`;
 const git=()=>{if(b)return;b=1;bulAc();e.classList.add("ck");window.setTimeout(()=>e.remove(),220);if(g===GID)cb()};document.body.appendChild(e);window.setTimeout(()=>{e.onclick=()=>{sfx("tikla");git()}},350);gt(git,3800)}
