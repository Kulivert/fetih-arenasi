# yeni ana menü: python3 yama.py KÖK
import sys,re,base64,json
K=sys.argv[1];S='/tmp/claude-0/s/974029130000/scratchpad'
def oku(p):return open(f'{K}/{p}',encoding='utf-8').read()
def yaz(p,s):open(f'{K}/{p}','w',encoding='utf-8').write(s)
def b64(p):return base64.b64encode(open(p,'rb').read()).decode()
# --- sahne verisi
yaz('data/menu.js','(self.FA_D=self.FA_D||{}).menu='+json.dumps(dict(z=b64(S+'/menu2/zemin80.webp'),b0=b64(S+'/menu3/b0.webp'),b1=b64(S+'/menu3/b1.webp')))+';\n')
h=oku('index.html')
if 'data/menu.js' not in h:
    m=re.search(r'<script src="data/ferman\.js[^>]*></script>\n',h);h=h[:m.end()]+'<script src="data/menu.js?v=0000000000"></script>\n'+h[m.end():];yaz('index.html',h)
# --- eski #menu.mm kuralları
c=oku('css/oyun.css');n0=len(c)
def ayir(s):
    # düz bölümleyici: (seçici, gövde) ve @ blokları; yorumlar korunur
    i=0;o=[]
    while i<len(s):
        j=s.find('{',i)
        if j<0:o.append(('ham',s[i:]));break
        pre=s[i:j];d=1;k=j+1
        while d:
            if s[k]=='{':d+=1
            elif s[k]=='}':d-=1
            k+=1
        o.append(('k',pre,s[j+1:k-1]));i=k
    return o
sil=[0]
# eski görevler penceresinin sınıfları (yenisi .gvp-*)
ESKI=re.compile(r'\.(dlb|dlh|dls|dlr|dlf|dlt|dlg|dlks|dlk|dlgl|dlbn|dld|dlcn|dlc|srl|srk|srm|srh|srx|srn|srs|srt|srq|sra|sre|srr|srg|sg1)(?![\w-])|^\s*\.ovl\.dl\s*$')
def sel(pre):
    m=re.match(r'((?:\s|/\*.*?\*/)*)(.*)$',pre,re.S);bas,s=m[1],m[2]
    par=[];d=0;b=''
    for ch in s:
        if ch in '([':d+=1
        if ch in ')]':d-=1
        if ch==',' and d==0:par.append(b);b='';continue
        b+=ch
    par.append(b);return bas,par
def suz(L):
    o=''
    for x in L:
        if x[0]=='ham':o+=x[1];continue
        _,pre,g=x
        t=re.sub(r'/\*.*?\*/','',pre,flags=re.S).strip()
        if t.startswith('@media') or t.startswith('@supports'):
            y=suz(ayir(g));
            if y.strip():o+=pre+'{'+y+'}'
            else:o+=re.match(r'\s*',pre)[0]
            continue
        if t.startswith('@'):
            o+=pre+'{'+g+'}';continue
        bas,par=sel(pre);kal=[p for p in par if('#menu.mm' not in p or 'body:has(#menu.mm' in p)and not ESKI.search(p)]
        if len(kal)==len(par):o+=pre+'{'+g+'}'
        else:
            sil[0]+=len(par)-len(kal)
            o+=bas+(','.join(kal)+'{'+g+'}' if kal else '')
    return o
c=suz(ayir(c));c=re.sub(r'@keyframes (?:srt|srd)\{(?:[^{}]|\{[^{}]*\})*\}','',c);c=re.sub(r'\n{2,}','\n',c).rstrip()+'\n'+open(S+'/menu3/stil.css',encoding='utf-8').read()+open(S+'/menu3/alt.css',encoding='utf-8').read()+open(S+'/menu3/alt2.css',encoding='utf-8').read()+open(S+'/menu3/alt3.css',encoding='utf-8').read()+open(S+'/menu3/gorev.css',encoding='utf-8').read()+open(S+'/menu3/seri.css',encoding='utf-8').read()+open(S+'/menu3/sancak.css',encoding='utf-8').read()
# Seri maçtaki soru parçalarını kullanır: şık ve soru metni kuralları ona da geçer
n=c.count('#q .sq-c')+c.count('#q .sq-t{');c=c.replace('#q .sq-c',':is(#q,.srl) .sq-c').replace('#q .sq-t{',':is(#q,.srl) .sq-t{');assert n>8,n
c=c.rstrip()+'\n'+open(S+'/menu3/pencere.css',encoding='utf-8').read()
yaz('css/oyun.css',c);print('silinen seçici',sil[0],'css',n0,'→',len(c))
# --- oyun.js
s=oku('js/oyun.js')
def deg(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
deg('''m.innerHTML='<div class="mh"><img class="mlogo" alt="" src="'+cu("o")+'"><div class="mtt">Fetih Arenası</div></div><div class="mver">'+document.title.replace(/^.*[–-]\\s*/,"")+'</div><div class="mb"></div><div class="acc" id="acc"></div>';acctDraw();updShow();''',
 '''m.classList.remove("ayr");m.innerHTML=anmHTML();acctDraw();''')
i=s.index('mb.appendChild(b)});{const by=k=>mb.querySelector(');j=s.index('try{typeof OLH!="undefined"&&OLH.frBadge()}catch(e){__ce(e)}faSoon(1200)',i)
s=s[:i]+'mb.appendChild(b)});anmYer(m,mb);updShow();'+s[j:]
deg('''.concat([{i:'<svg class="ico" viewBox="0 0 24 24"><path fill="currentColor" stroke="none" d="M7 6h10a6 6''','''.concat([].concat([{i:'<svg class="ico" viewBox="0 0 24 24"><path fill="currentColor" stroke="none" d="M7 6h10a6 6''')
k=s.index('k:"soon",t:"Farklı Oyun Modları",d:"Yakında"}])');s=s.replace('k:"soon",t:"Farklı Oyun Modları",d:"Yakında"}])','k:"soon",t:"Farklı Oyun Modları",d:"Yakında"}]).slice(1))',1)
# "Farklı Oyun Modları" satırını tümden çıkar
a=s.rindex('.concat([].concat([{i:',0,k+40);b=s.index('.slice(1))',a)+len('.slice(1))');s=s[:a]+s[b:]
deg('m.querySelector(".mb"),t=m.querySelector(".mtt");if(!mb||!t||t.textContent!=="Fetih Arenası"||$("updb"))return;const b=document.createElement("button");b.className="mi main"','m.querySelector(".anm-o"),t=m.querySelector(".mtt");if(!mb||!t||t.textContent!=="Fetih Arenası"||$("updb"))return;const b=document.createElement("button");b.className="mi"')
deg('window.avMe?avMe(30,n):""','window.avMe?avMe(anmU(36),n):""')
yeni=open(S+'/menu3/parca.js',encoding='utf-8').read()
i=s.index('\nfunction showMenu(){')+1;s=s[:i]+yeni+s[i:]
# görevler penceresi
a=s.index('function dlShow(){');b=s.index('function dlToast(){',a);s=s[:a]+open(S+'/menu3/gorev.js',encoding='utf-8').read()+s[b:]
# seri ekranı
a=s.index('function serieOpen(){');b=s.index('const mIco=',a);s=s[:a]+open(S+'/menu3/seri.js',encoding='utf-8').read()+s[b:]
# ayarlar sayfası: iki sütunlu düzen
deg('m.classList.remove("mm");m.innerHTML=`<div class="mh"><div class="mtt">Ayarlar</div><div class="msb">Ses, müzik ve grafik</div>','m.classList.remove("mm","wd","rm","frw");m.classList.add("ayr");m.innerHTML=`<div class="mh"><div class="mtt">Ayarlar</div><div class="msb"></div>')
deg('<a class="pvl" id="pvl" href="gizlilik.html">Gizlilik Politikası</a><a class="pvl" id="lsl" href="lisanslar.html">Lisanslar</a>','<div class="alk tam"><a class="pvl" id="pvl" href="gizlilik.html">Gizlilik Politikası</a><a class="pvl" id="lsl" href="lisanslar.html">Lisanslar</a><span>${document.title.replace(/^.*[–-]\\s*/,"")}</span></div>')
# jokerler sayfası: ortak başlık şeridi
deg('<div class="jsh2"><button class="jbk" id="bk">‹ Geri</button><div class="jst"><b>Jokerler</b><small>Oyun başında şıklı soru için 3, tahmin sorusu için 2, harita için 1 joker seçilir.</small></div></div>','<div class="wt"><b>Jokerler</b><small></small></div><button class="mi bkb" id="bk"><span class="ic">‹</span><span><b>Geri</b></span></button>')
deg("'Ayrıntılarını görmek için bir jokere dokun'","'Oyun başında şıklı soru için 3, tahmin sorusu için 2, harita için 1 joker seçilir.'")
assert s.count('<button class="nx">Verileri Sil</button>')==1;s=s.replace('<button class="nx">Verileri Sil</button>','<button class="nx kir">Verileri Sil</button>')
yaz('js/oyun.js',s)
# --- cevrimici.js: mağaza şeridi ve sezon plaketi
s=oku('js/cevrimici.js')
deg('b.classList.add("shgf");','')
deg('LOOP(shTag,1000);','''LOOP(shTag,1000);
// ana menüdeki sezon plaketi: sezon bitince görünmez, dokununca koleksiyon açılır
function anmSz(){const b=$("anmz");if(!b)return;const st=szSt();b.style.display=st=="bitti"?"none":"";const t=st?(st=="once"?"Başlamasına "+cdT(CAT.sf-catNow()):"Bitmesine "+cdT(CAT.st-catNow())):Date.now()<SZT?"1 Ocak’ta başlıyor":"Sezon devam ediyor",e=b.querySelector(":scope>span");if(e.textContent!=t)e.textContent=t;const i=b.querySelector("i");if(!i.firstChild)i.innerHTML=avH({a:15,p:null,f:"fr_anka"},anmU(33));
 b.onclick=()=>{sfx("tikla");shopScreen("sz")}}
LOOP(anmSz,1000);''')
deg('try{shTag()}catch(e){__ce(e)}return r}}','try{shTag();anmSz()}catch(e){__ce(e)}return r}}')
deg('m.classList.remove("wd");m.classList.remove("rm");m.innerHTML=','m.classList.remove("wd");m.classList.remove("rm");m.classList.remove("ayr");m.innerHTML=')
# online sayfası
a=s.index(' const pc=(window.PMN||[0,1,2]).map(k=>cv(CL[k]).trim()),SH=');b=s.index(' const go=(a,f)=>{const e=m.querySelector',a)
s=s[:a]+open(S+'/menu3/online.js',encoding='utf-8').read()+s[b:]
# mağaza: ortak başlık şeridi (geri düğmesi ortak görünümde)
deg('<div class="shh"><button class="jbk" id="bk">‹ Geri</button><div class="sht">','<button class="mi bkb" id="bk"><span class="ic">‹</span><span><b>Geri</b></span></button><div class="shh"><div class="sht">')
# oda ekranları: ortak başlık şeridi, geri düğmesi klavye kaydırmasından etkilenmesin diye .mb dışında
deg(""" const h=document.createElement("div");h.className="rh";h.innerHTML=(bk?`<button class="rbk${sq?" sq":""}" aria-label="${esc(lb||"Geri")}">${RIC('<path d="m15 5-7 7 7 7"/>')}${sq?"":`<span>${esc(lb)}</span>`}</button>`:"")+`<div><h1>${t}</h1><small>${sub||""}</small></div>`;
 if(bk){bk.classList.add("rhid");h.querySelector(".rbk").onclick=()=>bk.click()}b.prepend(h);return b}""",""" if(bk){bk.classList.add("rhid");const h=document.createElement("button");h.className="mi bkb rbk";h.innerHTML=`<span class="ic">${RIC('<path d="m15 5-7 7 7 7"/>')}</span><span><b>${esc(sq?"Geri":lb)}</b></span>`;h.onclick=()=>bk.click();m.appendChild(h)}return b}""")
# eşleşme, oda ve bekleme ekranları: oyuncu sancakları
def kes(a,b,y):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);i=s.index(a);j=s.index(b,i);s=s[:i]+y+s[j:]
kes('function tmHtml(P,mine,bots){','function tmOvl(',open(S+'/menu3/sancak.js',encoding='utf-8').read())
kes('function tmCss(){','const tmCnt=t=>','')
kes(' let ln=0;const draw=n=>{if(n===ln)return;ln=n;const b=shell("Eşleşme Aranıyor"',' draw(1);\n',open(S+'/menu3/eslesme.js',encoding='utf-8').read())
deg(' draw(1);\n',' draw();\n')
deg('draw(Math.min(L.length,QN));cd();','draw();cd();')
deg('QS={n:L.length,at:L.length>=2?','QS={L,n:L.length,at:L.length>=2?')
deg('.map(x=>[H.slots[x].nick,H.slots[x].tm,0]))','.map(x=>[H.slots[x].nick,H.slots[x].tm,0,H.slots[x].by]))')
deg('<div class="rl2">Takımını Seç<em>${n} / 4 oyuncu</em></div>${tmHtml(P,H.hT,false)}','${tmHtml(P,H.hT,false)}')
deg('<div class="pl">${[rSlot(ME.nick,["Sen"])].concat(RS().slice(0,H.need).map(s=>rSlot(H.slots[s]?H.slots[s].nick||"":""))).join("")}${H.mode==2?rBot():""}</div>','${snR(snH(),"Bağlanıyor")}<div class="rwt"><i class="rsp"></i><span>Oyun kendiliğinden başlayacak</span></div>')
deg('<div class="rl2">Oyuncular<em>${n+1} / ${H.need+1}</em></div><div class="pl">${[rSlot(ME.nick,["Ev sahibi","Sen"])].concat(RS().slice(0,H.need).map(s=>rSlot(H.slots[s]?H.slots[s].nick||"":null))).join("")}${H.mode==2?rBot():""}</div>','${snR(snH(),"Bekleniyor")}')
deg('names,tm,pc:M4ON?H.pc:undefined','names,u:[ME.id].concat(RS().map(s=>H.slots[s]&&H.slots[s].by||null)),tm,pc:M4ON?H.pc:undefined')
deg('case"lobby":OL.auto=!!d.auto;','case"lobby":OL.auto=!!d.auto;LBU=(Array.isArray(d.u)?d.u:[]).slice(0,4).map(x=>/^[\\w-]{6,60}$/.test(String(x||""))?String(x):null);')
deg('pl=`<div class="pl">${L.map((x,i)=>x?rSlot(x,(i==0?["Ev sahibi"]:[]).concat(i==OL.G?["Sen"]:[])):OL.auto?rSlot(""):rSlot(null)).join("")}${mode==2?rBot():""}</div>`,','SL=L.map((x,i)=>x?{n:i==OL.G?"Sen":x,n0:x,me:i==OL.G,u:LBU[i],t:i==0&&!OL.auto?"Ev sahibi":""}:null).concat(mode==2?[{n:"Bot",bot:1}]:[]),pl=snR(SL,OL.auto?"Bağlanıyor":"Bekleniyor"),')
deg('<div class="rl2">Oyuncular<em>${nf} / ${L.length}</em></div>${pl}','${pl}')
deg('${OL.auto?"":`<div class="rwt"><i class="rsp"></i><span>Ev sahibinin oyunu başlatması bekleniyor</span></div>`}','<div class="rwt"><i class="rsp"></i><span>${OL.auto?"Oyun kendiliğinden başlayacak":"Ev sahibinin oyunu başlatması bekleniyor"}</span></div>')
deg(' const sv=()=>{try{room&&room.emit("m",{t:"vote"',' snLk(SL);const sv=()=>{try{room&&room.emit("m",{t:"vote"')
deg('P.push([names[i],GTM[i],i==G])','P.push([names[i],GTM[i],i==G,LBU[i]])')
deg('tm=`<div class="rl2">Takımını Seç<em>${P.length} / 4 oyuncu</em></div>${tmHtml(P,mine,false)}','tm=`${tmHtml(P,mine,false)}')
deg('rshell("Oyuncular Bağlanıyor","Oyun otomatik başlayacak",','rshell("Oyuncular Bağlanıyor","",')
deg('H.mode==3?"3 Kişilik · arkadaşlarını bekle":"Arkadaşını bekle"','H.mode==3?"3 Kişilik":"2 oyuncu + bot"')
deg('"Takım Savaşı · arkadaşlarını bekle"','"Takım Savaşı"')
deg('OL.auto?"Oyun otomatik başlayacak":"Ev sahibi oyunu başlatacak"','""')
# "bitiyor kaldı" yazısı
deg('const kLeft=(end,now)=>','const kLeftK=(e,n)=>{const x=kLeft(e,n);return x=="bitiyor"?"bitiyor":x+" kaldı"},kLeft=(end,now)=>')
deg('${kLeft(D.season_end||(D.me&&D.me.season_end),D.now||(D.me&&D.me.now))} kaldı</small>','${kLeftK(D.season_end||(D.me&&D.me.season_end),D.now||(D.me&&D.me.now))}</small>')
deg('${kLeft(c.season_end,c.now)}<small>kaldı</small>','${kLeft(c.season_end,c.now)}${Date.parse(c.season_end)>Date.parse(c.now)?"<small>kaldı</small>":""}')
# boş durum ekranları
BOS="""const bosD=(ic,t,p)=>`<div class="bosd"><i>${RIC(ic)}</i><b>${t}</b><p>${p}</p></div>`,BOI={ag:'<path d="M2.500 8.500a15 15 0 0 1 19 0M5.800 12a10 10 0 0 1 12.400 0M9 15.500a5 5 0 0 1 6 0M12 19h.01M4 3l16 18"/>',kilit:'<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'};
"""
i=s.index('function unavailable(msg,bk){');j=s.index('\n',i);s=s[:i]+BOS+"""function unavailable(msg,bk){const g=/giriş yap/.test(msg||"");const b=shell("Online Oyna","",bosD(g?BOI.kilit:BOI.ag,g?"Giriş Gerekli":"Bağlantı Yok",esc(msg||"Online mod şu an kullanılamıyor."))+btn("‹","Geri"));wire(b,[bk||back])}"""+s[j:]
deg('<div class="sr">Hesabın online oyundan engellenmiş.</div>','${bosD(BOI.kilit,"Erişim Kapalı","Hesabın online oyundan engellenmiş.")}')
yaz('js/cevrimici.js',s)
