# açılış verisini böler: python3 -I bol.py KÖK
import sys,os,json,re
K=sys.argv[1]
def oku(ad,al):
    t=open(K+'/data/%s.js'%ad,encoding='utf-8').read();on='(self.FA_D=self.FA_D||{}).%s='%al;assert t.startswith(on),(ad,t[:60]);return json.loads(t[len(on):].rstrip().rstrip(';'))
import subprocess
def okuJ(ad,al):
    # JSON olmayan (anahtarı tırnaksız) dosyalar için node ile
    r=subprocess.run(['node','-e','global.self=global;require(process.argv[1]);process.stdout.write(JSON.stringify(self.FA_D[process.argv[2]]))',K+'/data/%s.js'%ad,al],capture_output=True,text=True,check=True);return json.loads(r.stdout)
def yaz(ad,al,v):open(K+'/data/%s.js'%ad,'w',encoding='utf-8').write('(self.FA_D=self.FA_D||{}).%s='%al+json.dumps(v,ensure_ascii=False,separators=(',',':'))+';\n')
I3=okuJ('img3','img3');I4=okuJ('img4','img4');F=okuJ('ferman','fer')
assert set(I3)=={'r','b','g','o'} and all(len(I3[c])==4 for c in'rbg'),{k:len(v) for k,v in I3.items()}
assert all(set(I4[c])=={'u','dw','dh','b'} for c in'rbg'),{c:list(I4[c]) for c in I4}
print('ferman alanları',{k:len(v) for k,v in F.items()})
yaz('img3','img3',{**{c:[I3[c][0]] for c in'rbg'},'o':I3['o']})
yaz('img4','img4',{c:{k:I4[c][k] for k in('u','dw','dh')} for c in'rbg'})
yaz('yikik','yikik',{c:[I4[c]['b']]+I3[c][1:] for c in'rbg'})
yaz('ferman','fer',{k:F[k] for k in F if k not in('bg','sn','sm')})
yaz('kart','kart',{k:F[k] for k in('bg','sn','sm')})
def ed(p,L):
    s=open(K+'/'+p,encoding='utf-8').read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:110]);s=s.replace(a,b)
    open(K+'/'+p,'w',encoding='utf-8').write(s)
ed('js/oyun.js',[
 ('const KAB=mk("image",{class:"kab",href:"data:image/webp;base64,"+FA_D.ter.k,x:-20,','const KAB=mk("image",{class:"kab",x:-20,'),
 ('["r","b","g"].forEach(c=>{const A=IM2[c],B=IM3[c],z=Z[c];if(!A||!B||!z)return;const has=A.length==5;if(on&&!has){A.splice(1,0,{u:z.u,dw:z.dw,dh:z.dh});B.splice(1,0,z.b)}else if(!on&&has){A.splice(1,1);B.splice(1,1)}})',
  '["r","b","g"].forEach(c=>{const A=IM2[c],z=Z[c];if(!A||!z)return;const has=A.length==5;if(on&&!has)A.splice(1,0,{u:z.u,dw:z.dw,dh:z.dh});else if(!on&&has)A.splice(1,1)})'),
 ('<div class="cfw"><img src="data:image/webp;base64,${IM3[CK[c]][s0]}"','<div class="cfw"><img src="data:image/webp;base64,${kalB(CK[c],s0)}"'),
 ('<img class="b" src="data:image/webp;base64,${IM3[CK[c]][s1]}"','<img class="b" src="data:image/webp;base64,${kalB(CK[c],s1)}"'),
 ('<div class="elb"><img src="data:image/webp;base64,${IM3[CK[0]][M4?4:3]}">','<div class="elb"><img src="data:image/webp;base64,${kalB(CK[0],M4?4:3)}">'),
 ('const IM2=FA_D.img2,IM3=FA_D.img3;','const IM2=FA_D.img2,IM3=FA_D.img3;\n// büyük kale resmi: 0 sağlam (img3), hasarlı ve yıkık hâller data/yikik.js\'te ([2v2 ara hâli, 1, 2, yıkık]). Henüz inmediyse haritadaki küçük resim kullanılır.\nconst kalB=(c,s)=>{if(!s)return IM3[c][0];const Y=FA_D.yikik;return Y?Y[c][M4?s-1:s]:IM2[c][s].u};'),
 ('.sq-fr{background-image:url(data:image/webp;base64,${F.bg})}.gc-k{--gcs:url(data:image/webp;base64,${F.sn});--gcm:url(data:image/webp;base64,${F.sm})}`;document.head.appendChild(e);\n window.setTimeout(()=>{try{document.fonts.load("800 20px FCz","A0Ş");document.fonts.load("700 20px FAl","aş");[F.bg,F.sn,F.sm].forEach(x=>{const i=new Image();i.src="data:image/webp;base64,"+x;i.decode().catch(()=>{})})}catch(x){__ce(x)}},3000)}',
  '`;document.head.appendChild(e);\n window.setTimeout(()=>{try{document.fonts.load("800 20px FCz","A0Ş");document.fonts.load("700 20px FAl","aş")}catch(x){__ce(x)}},3000)}'),
 ('/* ferman görseli ve yazı tipleri (tools/ferman/ ile üretilir) */','/* ferman yazı tipleri (tools/ferman/ ile üretilir) */'),
 ('/* harita zemini: tools/harita/ ile üretilir (gerçek yükseklik verisi). Ayrı katmandır, oyun boyunca yeniden çizilmez. */\n(()=>{const T=FA_D.ter,I=(k,x,y,w,h)=>`<image href="data:image/webp;base64,${T[k]}" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="none"/>`;document.getElementById("ter").innerHTML=I("c",-240,-360,1480,920)+T.v+I("t",-20,-16,1040,456);\nsvg.insertAdjacentHTML(',
  '''/* Maç resimleri açılışı bekletmez, menü göründükten sonra arkada iner (macVeri, index.html sonundan çağrılır):
   ter: harita zemini (tools/harita/, gerçek yükseklik verisi), ayrı katmandır, oyun boyunca yeniden çizilmez. kart: ferman ve sancak görselleri.
   Yerine konan resmin betikteki kopyası bırakılır. Yıkık kaleler (yikik) ilk maç başlayınca iner. */
const terKur=T=>{if(!T.c)return;const I=(k,x,y,w,h)=>`<image href="data:image/webp;base64,${T[k]}" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="none"/>`;document.getElementById("ter").innerHTML=I("c",-240,-360,1480,920)+T.v+I("t",-20,-16,1040,456);KAB.setAttribute("href","data:image/webp;base64,"+T.k);FA_D.ter={}},
 kartKur=F=>{if(!F.bg)return;const U=k=>`url(data:image/webp;base64,${F[k]})`,e=document.createElement("style");e.textContent=`.sq-fr{background-image:${U("bg")}}.gc-k{--gcs:${U("sn")};--gcm:${U("sm")}}`;document.head.appendChild(e);document.documentElement.classList.add("krt");["bg","sn","sm"].forEach(k=>{const i=new Image();i.src="data:image/webp;base64,"+F[k];i.decode().catch(()=>{})});FA_D.kart={}};
let MVP=null;const macHz=()=>!!(FA_D.ter&&FA_D.kart),
 macVeri=()=>MVP||(MVP=Promise.all([["ter",terKur],["kart",kartKur]].map(([n,f])=>new Promise(r=>FA_get(n,D=>{f(D);r()},()=>{MVP=null;r()})))));
svg.insertAdjacentHTML('''),
 # bulut örtüsü maç resimlerini en çok 8 sn bekler
 ('// bulutlar kapanır, tam örtünce fn çalışır (geçiş kapalıysa hemen); kapanırken gelen ikinci dokunuş yok sayılır\nbulKap=fn=>{const f=()=>{fn&&fn()};',
  '// maça giriş: örtü kapanınca maç resimleri inmediyse en çok 8 sn beklenir. Örtü yoksa beklenmez, resim gelince yerine konur.\nmacKap=fn=>bulKap(fn,1),\n// bulutlar kapanır, tam örtünce fn çalışır (geçiş kapalıysa hemen); kapanırken gelen ikinci dokunuş yok sayılır\nbulKap=(fn,mac)=>{const f=()=>{fn&&fn()};'),
 ('window.setTimeout(()=>{if(blE!==e)return;e.tam=1;e.classList.add("tam");B.classList.remove("blk");f();blBak(900)},680)},',
  'const ac=()=>{if(blE!==e||e.tam)return;e.tam=1;e.classList.add("tam");B.classList.remove("blk");f();blBak(900)};window.setTimeout(()=>{if(blE!==e)return;if(!mac||macHz())return ac();macVeri().then(ac);window.setTimeout(ac,8000)},680)},'),
 ('bulKap(()=>{RVN=rvAd();start()})','macKap(()=>{RVN=rvAd();start()})'),
 ('dfPick(()=>bulKap(start),null)','dfPick(()=>macKap(start),null)'),
 ('function offGo(){bulKap(()=>{','function offGo(){macKap(()=>{'),
 ('const SZ={"index":1.0e6,"bank":1.06e6,"img3":1.06e6,"mus":1.0e6,"snd":4.3e5,"img4":3.2e5,"img2":1.5e5,"map22":1.4e5,"img":8e4,"supabase":1.1e5}','const SZ={"index":4e4,"bank":1.06e6,"img3":3.1e5,"mus":1.2e6,"snd":4e5,"img4":6e4,"img2":1.9e5,"map22":1.4e5,"img":9e4,"supabase":1.1e5,"ter":8.2e5,"yikik":9.4e5,"kart":2.5e5,"menu":5.5e5,"gecis":2e6,"gir":3.2e5,"giris":2e5,"plak":1.5e5,"ferman":3e4}'),
])
ed('js/cevrimici.js',[
 ('qStop();const t4=QM4;bulKap(()=>{','qStop();const t4=QM4;macKap(()=>{'),
 ('const go=()=>bulKap(()=>{if(!H)return bulAc();','const go=()=>macKap(()=>{if(!H)return bulAc();'),
 ('if(!RV||!RV.go||!H||!H.started)return;bulKap(()=>{','if(!RV||!RV.go||!H||!H.started)return;macKap(()=>{'),
])
ed('js/egitim.js',[('bulKap(()=>{document.body.classList.remove("egm");','macKap(()=>{document.body.classList.remove("egm");')])
ed('index.html',[
 ('<script src="data/ter.js?v=a5b6a551f2"></script>\n',''),
 ('window.FA_SRC={"plak":','window.FA_SRC={"ter":"data/ter.js?v=0","kart":"data/kart.js?v=0","yikik":"data/yikik.js?v=0","plak":'),
 ('addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}))</script>','addEventListener("load",()=>{let n=0;const kur=()=>{if(!n++)navigator.serviceWorker.register("sw.js").catch(()=>{})};macVeri().then(kur);setTimeout(kur,12000)});else addEventListener("load",()=>macVeri())</script>'),
])
