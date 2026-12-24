# tanıtım sitesi, yeni tema: python3 -I kur.py SİTE   (oyun/ klasörüne dokunmaz)
import sys,re,os,base64,io
from PIL import Image,ImageDraw
R=sys.argv[1]+'/';G='/tmp/claude-0/s/974029130000/scratchpad/site3/g/';D=R+'gorsel/';os.makedirs(D,exist_ok=True)
g=Image.open(G+'genis.png').convert('RGB');g.save(D+'sahne.webp',quality=80,method=6)
w=int(1000*.86);g.crop((960-w//2,0,960+w//2,1000)).save(D+'sahne-dik.webp',quality=78,method=6)
for a in('mac','soru','online'):Image.open(G+a+'.png').convert('RGB').resize((1120,517),Image.LANCZOS).save(D+a+'.webp',quality=80,method=6)
F=dict(re.findall(r'[{,](\w+):"([^"]*)"',open('/home/user/fetih-arenasi/data/ferman.js',encoding='utf-8').read()))
for k in('cz','cx'):open(D+k+'.woff2','wb').write(base64.b64decode(F[k]))
open(D+'logo.svg','w').write(open('/tmp/claude-0/s/974029130000/scratchpad/acilis/logo.svg').read())
TEMEL='''@font-face{font-family:FCz;font-weight:800;font-display:swap;src:url(/gorsel/cz.woff2)}@font-face{font-family:FCz;font-weight:800;font-display:swap;unicode-range:U+11E,U+11F,U+130,U+131,U+15E,U+15F;src:url(/gorsel/cx.woff2)}
:root{--bg:#0a1730;--card:#10233f;--tx:#eef3fa;--mut:#b3c1d6;--ac:#ffd98a;--al:#e2b35a;--ln:#e2b35a55}
*{box-sizing:border-box}
'''
s=open(R+'index.html',encoding='utf-8').read()
css=TEMEL+'''html{scroll-behavior:smooth;background:var(--bg)}
body{margin:0;background:var(--bg);color:var(--tx);font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;min-height:100vh;display:flex;flex-direction:column}
a{color:var(--ac)}
.wrap{max-width:1060px;margin:0 auto;padding:0 20px;width:100%}
.hero{position:relative;overflow:hidden;min-height:min(100vh,52.2vw,900px);min-height:min(100svh,52.2vw,900px);display:flex;flex-direction:column;background:linear-gradient(180deg,#0b1a3c 0,#33427f 20%,#a95f80 34%,#ffb877 43%,#33406b 44%,#0a1730 100%)}
.hero>picture img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 40%}
.hero::after{content:"";position:absolute;inset:auto 0 0;height:46%;background:linear-gradient(#0a173000,#0a1730c7 62%,var(--bg))}
.nav,.ust,.alt{position:relative;z-index:1}
.nav{display:flex;align-items:center;justify-content:space-between;padding-top:16px;padding-bottom:0}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;font-size:16px;color:var(--tx);text-decoration:none;text-shadow:0 1px 4px #000a}
.brand img{width:36px;height:36px;border-radius:9px}
.nav a.l{color:var(--tx);text-decoration:none;font-size:14.5px;margin-left:18px;padding:10px 0;display:inline-block;text-shadow:0 1px 4px #000a}
.nav a.l:hover{color:var(--ac)}
.ust{text-align:center;padding:0 20px}
.ust h1{margin:0}.ust h1 img{display:block;width:min(560px,84vw,40vw + 130px);height:auto;margin:0 auto;filter:drop-shadow(0 6px 14px #0009)}
.alt{margin-top:auto;text-align:center;padding:18vh 20px 34px}
.soz{margin:0 0 8px;font:800 clamp(21px,3.1vw,36px)/1.2 FCz,Georgia,serif;letter-spacing:.03em;color:#ffe9b8;text-shadow:0 2px 0 #3d2208,0 4px 14px #000c;text-wrap:balance}
.lead{color:#e6ecf6;font-size:17px;margin:0 auto 22px;max-width:620px;text-shadow:0 1px 4px #000c;text-wrap:balance}
.stores{display:flex;gap:14px;flex-wrap:wrap;justify-content:center}
.btn{display:inline-flex;align-items:center;gap:12px;padding:9px 20px 9px 16px;border-radius:14px;color:#fff;text-decoration:none;text-align:left;min-width:196px;position:relative;transition:transform .15s}
.btn svg{width:28px;height:28px;flex:none}
.btn small{display:block;font-size:11.5px;line-height:1.15}
.btn b{display:block;font-size:20px;line-height:1.2;font-weight:650;letter-spacing:-.2px}
.btn.web{background:linear-gradient(180deg,#ffe08a,#f0a624 60%,#d98a14);box-shadow:0 0 0 2px #fff0c4 inset,0 0 0 1.5px #7a4a0c,0 10px 26px #0009;color:#2f1a04;padding-inline:20px 26px}
.btn.web:hover,.btn.play:hover{transform:translateY(-2px)}
.btn.play,.btn.soon{background:linear-gradient(180deg,#14294a,#0b1930);box-shadow:0 0 0 1.5px var(--al),0 8px 22px #0008}
.btn.soon{cursor:default;min-width:226px}.btn.soon>span:not(.tag),.btn.soon>svg{opacity:.78}
.btn.soon .tag{position:absolute;top:-13px;right:10px;background:linear-gradient(#d9483c,#a82a22);color:#fff;font-size:11.5px;font-weight:700;line-height:1;padding:5px 10px;border-radius:99px;box-shadow:0 0 0 1px #ffd98a}
.bas{margin:52px 0 20px;text-align:center;font:800 clamp(23px,3vw,32px)/1.2 FCz,Georgia,serif;letter-spacing:.03em;color:#ffe3a0}
.bas::after{content:"";display:block;width:220px;height:2px;margin:12px auto 0;background:linear-gradient(90deg,#0000,var(--al),#0000)}
.feats{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.feat{background:linear-gradient(180deg,#14294a,#0d1c36);border-radius:18px;box-shadow:0 0 0 1.5px var(--al),0 14px 34px #0006;overflow:hidden}
.feat img{display:block;width:100%;height:auto;aspect-ratio:1120/517;border-bottom:1.5px solid var(--al)}
.feat h3{margin:16px 18px 6px;font-size:18px;color:var(--ac)}
.feat p{margin:0 18px 18px;color:var(--mut);font-size:15.5px}
.how{counter-reset:a;list-style:none;margin:0 0 56px;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.how li{counter-increment:a;display:flex;gap:14px;align-items:center;color:#dbe4f1;font-size:16px;line-height:1.5}
.how li::before{content:counter(a);flex:none;width:52px;height:52px;display:grid;place-items:center;border-radius:50%;font:800 24px/1 FCz,Georgia,serif;color:#ffe9b8;background:radial-gradient(circle at 50% 35%,#24457a,#0d1c36);box-shadow:0 0 0 2px var(--al),0 6px 16px #0007}
footer{margin-top:auto;border-top:1px solid var(--ln);padding:20px 0 28px;color:var(--mut);font-size:14.5px;background:#081228}
footer .wrap{display:flex;gap:10px 22px;flex-wrap:wrap;justify-content:space-between;align-items:center}
footer nav a{white-space:nowrap;margin-right:20px;color:var(--mut);display:inline-block;padding:8px 0}footer nav a:last-child{margin-right:0}
footer nav a:hover{color:var(--ac)}
a:focus-visible{outline:3px solid #fff;outline-offset:3px;border-radius:8px}
@media(max-width:900px){.hero{min-height:min(760px,100vh);min-height:min(760px,100svh)}.hero>picture img{object-position:50% 0;height:86%;-webkit-mask-image:linear-gradient(#000 72%,#0000);mask-image:linear-gradient(#000 72%,#0000)}.hero::after{height:58%}.alt{padding-top:26vh}}
@media(max-width:760px){.nav{padding-top:12px}.brand span{display:none}.lead{font-size:16px}.ust{padding-top:6px}.feats,.how{grid-template-columns:1fr}.how{max-width:420px;margin-inline:auto}.stores{gap:16px}.btn{min-width:min(290px,80vw)}footer .wrap{justify-content:center;text-align:center}footer nav a{margin:0 10px}}
@media(max-height:560px) and (min-width:761px){.hero{min-height:500px}.hero>picture img{height:72%;-webkit-mask-image:linear-gradient(#000 60%,#0000);mask-image:linear-gradient(#000 60%,#0000)}.alt{padding-top:150px;padding-bottom:22px}.ust h1 img{width:330px}.ust{margin-top:-34px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.btn{transition:none}}
'''
i=s.index('<style>')+8;j=s.index('</style>');s=s[:i]+css+s[j:]
H=s[s.index('<div class="wrap">\n <div class="nav">'):s.index('<footer>')]
st=H[H.index('<div class="stores">'):H.index('  </div>\n  <div class="art">')].rstrip()
st=st[:st.rindex('</div>')+6]
N='''<header class="hero">
 <picture><source media="(max-width:900px)" srcset="/gorsel/sahne-dik.webp"><img src="/gorsel/sahne.webp" alt="" width="1920" height="1000" fetchpriority="high"></picture>
 <div class="nav wrap"><a class="brand" href="/"><img src="icon-192.png" alt="Fetih Arenası"><span>Fetih Arenası</span></a><div><a class="l" href="#nasil">Nasıl oynanır</a><a class="l" href="gizlilik.html">Gizlilik</a></div></div>
 <div class="ust"><h1><img src="/gorsel/logo.svg" alt="Fetih Arenası" width="1000" height="330"></h1></div>
 <div class="alt">
   <p class="soz">SORULARLA SAVAŞ, <span style="white-space:nowrap">HARİTAYA HÜKMET</span></p>
   <p class="lead">Türkiye haritası üzerinde sorulara cevap ver, bölgeleri ele geçir ve rakiplerini alt et. Botlara karşı ya da online rakiplerle oyna.</p>
   '''+st+'''
 </div>
</header>
<main class="wrap">
 <h2 class="bas">OYUNDA NELER VAR</h2>
 <section class="feats">
  <div class="feat"><img src="/gorsel/mac.webp" alt="Maç haritası" width="1120" height="517" loading="lazy"><h3>Haritayı ele geçir</h3><p>Sorulara doğru cevap ver, bölgelerini genişlet ve rakiplerinin topraklarına saldır.</p></div>
  <div class="feat"><img src="/gorsel/soru.webp" alt="Soru ekranı" width="1120" height="517" loading="lazy"><h3>Binlerce soru</h3><p>Genel kültürden tarihe, coğrafyadan spora yedi binden fazla soruyla bilgini sına.</p></div>
  <div class="feat"><img src="/gorsel/online.webp" alt="Online oyun seçimi" width="1120" height="517" loading="lazy"><h3>Tek başına ya da takımla</h3><p>Botlara karşı oyna, hızlı eşleşmeye gir ya da Takım Savaşı'nda arkadaşlarınla yarış.</p></div>
 </section>
 <h2 class="bas" id="nasil">NASIL OYNANIR</h2>
 <ol class="how">
  <li>Oyuna Google hesabınla ya da misafir olarak gir.</li>
  <li>Haritadan bölgeni seç ve soruları cevapla.</li>
  <li>Jokerlerini akıllıca kullan. Savaş turlarında en çok puanı toplayan kazanır.</li>
 </ol>
</main>
'''
s=s.replace(H,N).replace('content="#0d2a42"','content="#0b1a3c"').replace('https://fetiharenasi.com/icon-512.png">\n<meta property="og:url"','https://fetiharenasi.com/gorsel/paylas.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta name="twitter:card" content="summary_large_image">\n<meta property="og:url"')
open(R+'index.html','w',encoding='utf-8').write(s)
# alt sayfalar
import shutil
if os.path.exists(G+'paylas.jpg'):shutil.copy(G+'paylas.jpg',D+'paylas.jpg')
for f in('gizlilik.html','hesap-sil.html','lisanslar.html','404.html'):
    t=open(R+f,encoding='utf-8').read()
    t=re.sub(r'content="#(103b5c|0d2a42)"','content="#0b1a3c"',t)
    t=re.sub(r':root\{--bg:[^}]*\}\n?(\*\{box-sizing:border-box\}\n?)?',lambda m:TEMEL,t,1)
    t=re.sub(r'background:radial-gradient\([^;]*?fixed','background:linear-gradient(180deg,#0b1a3c 0,#28376f 80px,#6d4c78 170px,#2a2c55 280px,#0a1730 430px) no-repeat,var(--bg)',t,1)
    t=t.replace('</style>','@media(max-width:480px){table{font-size:13.5px;table-layout:fixed}th,td{padding:7px 5px;overflow-wrap:anywhere;hyphens:auto}}\n</style>',1) if '<table' in t else t
    t=t.replace('#9fd8ff','#ffd98a').replace('border:1px solid var(--ln);border-radius:16px','box-shadow:0 0 0 1.5px var(--al);border-radius:16px')
    t=t.replace('h1{margin:0;font-size:26px;line-height:1.2}','h1{margin:0;font-size:26px;line-height:1.2;text-shadow:0 2px 6px #0008}').replace('.sub{color:var(--mut)','.sub{color:#e3e9f3')
    open(R+f,'w',encoding='utf-8').write(t)
p=R+'404.html';t=open(p,encoding='utf-8').read();t=t.replace('background:#0d2a42;','background:#0a1730 url(/gorsel/sahne.webp) 50% 40%/cover no-repeat;').replace('h1{margin:0 0 8px}','h1{margin:0 0 8px;color:#ffe9b8}body>div{background:#0b1930e6;padding:26px 34px;border-radius:18px;box-shadow:0 0 0 1.5px #e2b35a,0 14px 34px #0008}');open(p,'w',encoding='utf-8').write(t)
p=R+'oyna/index.html';t=open(p,encoding='utf-8').read()
gr='linear-gradient(180deg,#0b1a3c 0,#33427f 20%,#a95f80 34%,#ffb877 43%,#33406b 44%,#0a1730 100%)'
t=t.replace('overflow:hidden;background:#0b2238}','overflow:hidden;background:#0a1730 '+gr+' no-repeat}').replace('background:#103b5c}','background:none}').replace('#0d2a42','#0b1a3c');open(p,'w',encoding='utf-8').write(t)
for f in sorted(os.listdir(D)):print(f,os.path.getsize(D+f))
