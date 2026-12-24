# Oda Kur / Odaya Katıl yeni tasarımı: python3 -I oda_yap.py KÖK  (kaynak: v6.31)
import sys
R=sys.argv[1]+'/'
def ed(p,L):
    s=open(p,encoding='utf-8').read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:90]);s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
S3='ANK.map(([k,x,y,w])=>kl(k,x*100,y*100,w*1.28)).join("")'
S4='kl("b",24.4,57.6,10)+kl("b",38,60.6,12.6)+kl("r",75.4,57.4,10)+kl("r",61.6,60.6,12.6)+`<svg viewBox="-34 -34 68 68" style="width:19%">${GCD}${GCI.kilic}</svg>`'
KL='kl=(k,x,y,w)=>`<img alt="" src="data:image/webp;base64,${IM3[k][0].split(",").pop()}" style="left:${x}%;top:${y}%;width:${w}%">`'
ed(R+'js/cevrimici.js',[
 (' // iki kart da ana menü sahnesinden kesitle çizilir (--anz), kaleler haritadaki yerinde durur\n',''),
 ('  '+KL+',\n',''),
 ('kart=(a,z,ic,t,d)=>`<button class="oc" data-a="${a}"><span class="oz"><span class="oza"><i class="zr" style="${z}"></i>${ic}</span><i class="gl"></i></span>','kart=(a,m,t,d)=>`<button class="oc" data-a="${a}">${mdS(m)}'),
 ('${kart("q3","",'+S3+',"3 Kişilik"','${kart("q3",3,"3 Kişilik"'),
 ('${kart("q4",`background-image:url(${ANZ.t})`,'+S4+',"Takım Savaşı"','${kart("q4",4,"Takım Savaşı"'),
 ('function home(){if(GOADM)','''// oyun modu sahnesi: ana menü sahnesinden kesit (--anz), kaleler haritadaki yerinde durur. m: 3 üç kişilik, 4 takım savaşı, 0 geniş sahne (Odaya Katıl)
const mdS=m=>{const '''+KL+''';return`<span class="oz${m?"":" gn"}"><span class="oza"><i class="zr"${m==4?` style="background-image:url(${ANZ.t})"`:""}></i>${m==4?'''+S4+''':ANK.map(([k,x,y,w])=>kl(k,x*100,y*100,m?w*1.28:w)).join("")}</span><i class="gl"></i></span>`};
function home(){if(GOADM)'''),
 (' let mode=3;const pc=(window.PMN||[0,1,2]).map(k=>cv(CL[k]).trim()),ck=RIC(\'<path d="m5 12 5 5 9-10"/>\');',' let mode=3;const ck=RIC(\'<path d="m5 12 5 5 9-10"/>\'),md=(m,t,d)=>`<button class="oc${m==3?" on":""}" data-m="${m}">${mdS(m)}<i class="rck">${ck}</i><span class="oy"><span><b>${t}</b><small>${d}</small></span></span></button>`;'),
 ('''`<div class="rl2">Oyun Modu</div><div class="rmd" id="md"><button data-m="3" class="on">${rArt(3,pc)}<span><b>3 Kişilik</b><small>Herkes tek başına</small></span><i class="rck">${ck}</i></button><button data-m="4">${rArt(4,pc)}<span><b>Takım Savaşı</b><small>2 takım · 4 oyuncu</small></span><i class="rck">${ck}</i></button></div><div class="rl2">Oda Şifresi<em>İsteğe bağlı</em></div><div class="rrow"><label class="rin">${RLK}<input class="in" id="pw" maxlength="12" placeholder="Şifresiz oda"></label>${btn("▶","Odayı Aç","","main")}</div>''',
  '''`<div class="onl"><div class="hero" id="md">${md(3,"3 Kişilik","Herkes tek başına")}${md(4,"Takım Savaşı","2 takım, 4 oyuncu")}</div></div><div class="rpl"><div class="rl2">Oda Şifresi<em>İsteğe bağlı</em></div><div class="rrow"><label class="rin">${RLK}<input class="in" id="pw" maxlength="12" placeholder="Şifresiz oda"></label>${btn("▶","Odayı Aç","","main")}</div></div>'''),
 ('"Arkadaşının paylaştığı kodu gir"','"Arkadaşının kodunu gir"'),
 ('''`<div class="rl2">Oda Kodu</div><label class="rcd">''','''`<div class="onl"><div class="oc rkp">${mdS(0)}<label class="rcd"><b>Oda Kodu</b>'''),
 ('''${"<i></i>".repeat(5)}</label><div class="rl2">Oda Şifresi<em>Varsa</em></div><div class="rrow"><label class="rin">${RLK}<input class="in" id="pw" maxlength="12" placeholder="Şifre (varsa)"></label>${btn("➜","Katıl","","main")}</div>''','''${"<i></i>".repeat(5)}</label></div></div><div class="rpl"><div class="rl2">Oda Şifresi<em>Varsa</em></div><div class="rrow"><label class="rin">${RLK}<input class="in" id="pw" maxlength="12" placeholder="Şifresiz oda"></label>${btn("➜","Katıl","","main")}</div></div>'''),
])
s=open(R+'js/cevrimici.js',encoding='utf-8').read();i=s.index('const rArt=');j=s.index('\n',i);open(R+'js/cevrimici.js','w',encoding='utf-8').write(s[:i]+s[j+1:])  # eski kalkan çizimi artık kullanılmıyor
s=open(R+'css/oyun.css',encoding='utf-8').read().rstrip('\n')
s+='''
/* ---- Oda Kur ve Odaya Katıl: online sayfasındaki sahneli kartlar (mdS), altta şifre ve ana düğme ---- */
#menu.rm:not(.mm)>.rmb:has(>.onl){width:min(96%,max(780px,calc(150*var(--vh))))!important;max-width:none!important;gap:clamp(8px,calc(2.600*var(--vh)),18px)}
#menu>.onl,.rmb>.onl{width:min(96%,max(860px,calc(150*var(--vh))))}.rmb>.onl{width:100%}
.onl .oc{--oh:clamp(138px,calc(47*var(--vh)),max(250px,calc(42*var(--vh))))}
.rmb>.onl .oc{--oh:clamp(134px,calc(48*var(--vh)),max(250px,calc(46*var(--vh))))}
.rmb .oc .rck{position:absolute;z-index:3;right:12px;top:12px;width:clamp(24px,calc(7.400*var(--vh)),34px);height:clamp(24px,calc(7.400*var(--vh)),34px);border-radius:50%;display:grid;place-items:center;border:1.500px solid #ffffff8c;background:#06152b99;color:#0000}
.rmb .oc .rck svg{width:62%;height:62%}
.rmb .oc.on .rck{background:linear-gradient(180deg,#fff0b4 0,#ffd257 40%,#f0a624 64%,#ffcb52 100%);border-color:#6b4110;color:#4a2705;box-shadow:0 0 0 1.500px #ffe9ad,0 2px 6px #0009}
.rmb #md .oc{transition:transform .18s ease-out}
.rmb #md .oc:not(.on){transform:scale(.965)}
.rmb #md .oc:not(.on) .gl{background:linear-gradient(180deg,#061a36a8 0,#061a3699 45%,#04101fe6 100%)}
.rmb #md .oc:not(.on) .oy{opacity:.82}
.rmb #md .oc.on{box-shadow:0 0 0 1.500px #5c390f,0 0 0 4.200px #ffd66b,0 0 0 5.400px #5c390f,0 10px 26px #000a,0 0 26px #ffd2574d}
.rpl{display:grid;gap:6px;width:100%;box-sizing:border-box;padding:clamp(8px,calc(2.600*var(--vh)),14px) clamp(12px,calc(1.600*var(--vw)),20px);border-radius:16px;background:var(--knv);border:1.200px solid var(--kbr);box-shadow:0 4px 14px #0006,inset 0 1px 0 #ffffff21}
.rpl .mi.main{justify-content:center}.rpl .rl2{margin:0}.rpl .rrow{margin:0}
/* Odaya Katıl: kod kutuları geniş sahnenin üstünde */
.onl .oc.rkp{cursor:default}.onl .oc.rkp::after{display:none}
.onl .oz.gn .oza{width:100%;top:46%}
.onl .oz.gn>.gl{background:linear-gradient(180deg,#0a234a40 0,#0000 30%,#04101f8c 62%,#04101fe0 100%)}
#menu .rkp .rcd{position:absolute;z-index:2;left:50%;bottom:clamp(10px,calc(3.600*var(--vh)),22px);width:min(88%,560px);transform:translateX(-50%);margin:0;display:grid;grid-template-columns:repeat(5,1fr);gap:clamp(7px,calc(1*var(--vw)),12px)}
#menu .rkp .rcd>b{display:block;position:static;grid-column:1/-1;text-align:center;font:800 clamp(14px,calc(4.400*var(--vh)),21px)/1.1 FCz,Georgia,serif;letter-spacing:.05em;text-transform:uppercase;color:#fff3d2;text-shadow:0 2px 5px #000c;justify-self:center;padding:clamp(3px,calc(1.200*var(--vh)),7px) clamp(34px,calc(6*var(--vw)),80px);background:linear-gradient(90deg,#04101f00,#04101fd9 26%,#04101fd9 74%,#04101f00)}
#menu:not(.mm) .rkp .rcd i{width:auto;height:clamp(44px,calc(15*var(--vh)),74px);background:#061630e8;border:1.500px solid #e2b35a;box-shadow:inset 0 2px 8px #000a,0 3px 8px #0007}
#menu:not(.mm) .rkp .rcd i.f{background:linear-gradient(180deg,#1f4f7ff5,#0f2f55f5)}
'''
open(R+'css/oyun.css','w',encoding='utf-8').write(s)
