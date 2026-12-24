# eski kalan pencerelerin yaması (madalya yamasından sonra): python3 -I yama.py KÖK
import sys
K=sys.argv[1]+'/';D='/tmp/claude-0/s/974029130000/scratchpad/pencere/';A=lambda p:open(p,encoding='utf-8').read()
def yaz(p,s):open(p,'w',encoding='utf-8').write(s)
def deg(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:110]);return s.replace(a,b)
yaz(K+'css/oyun.css',A(K+'css/oyun.css').rstrip('\n')+'\n'+A(D+'stil.css').strip('\n')+'\n')
c=A(K+'js/cevrimici.js')
# günlük giriş ödülü
c=deg(c,'''e.innerHTML=`<div class="nwb"><small class="nwk">GÜNLÜK GİRİŞ ÖDÜLÜ</small><b class="nwt">+${r.added} altın</b><div class="dgr">${R.map((a,i)=>`<div class="dgc${i+1<p?" dn":i+1==p?" nw":""}${i==6?" bg":""}"><small>${i+1}. gün</small><span>${GC(i==6?34:24)}</span><b>${a}</b>''',
'''e.innerHTML=`<div class="nwb gun"><small class="nwk">Günlük Giriş Ödülü</small><div class="dgr">${R.map((a,i)=>`<div class="dgc${i+1<p?" dn":i+1==p?" nw":""}${i==6?" bg":""}" style="--i:${i}"><small>${i+1}. gün</small><span>${i==6?`<svg viewBox="-17 -15 34 29" aria-hidden="true">${HZS}</svg>`:GC(pcU(29))}</span><b>${a}</b>''')
c=deg(c,'''</div>`).join("")}</div><div class="nwa"><button class="nw1">Tamam</button></div></div>`;
 document.body.appendChild(e);try{sfx("badge")}catch(x){__ce(x)}
 const cg=''','''</div>`).join("")}</div><div class="nwa"><b class="nwt">${GC(pcU(31))}+${r.added} altın</b><button class="nw1">Tamam</button></div></div>`;
 document.body.appendChild(e);try{sfx("badge")}catch(x){__ce(x)}
 const cg=''')
# seviye atlama: defne çelenkli madalyon
c=deg(c,'''<small>SEVİYE ATLADIN</small><div class="lvn">${l}</div>''','''<small>Seviye Atladın</small><div class="lvn">${lvCel()}<b${l>99?' class="u"':""}>${l}</b></div>''')
c=deg(c,'<div class="lvg">${GC(20)}<b>','<div class="lvg">${GC(pcU(22))}<b>')
c=deg(c,'function dlgShow(r){','''// pencere ölçü birimi (--q) kadar piksel: css ile büyüyen pencerelerin içindeki hazır çizimler için
const pcU=n=>Math.round(n*Math.max(.74,Math.min(1.55,innerHeight/430,innerWidth/760)));
function dlgShow(r){''')
c=deg(c,'function lvUp(l,rw){','''const lvCel=()=>{const u="lc"+(++BU);return`<svg viewBox="4 14 192 172" aria-hidden="true"><defs><linearGradient id="${u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3c0"/><stop offset=".45" stop-color="#f3bf45"/><stop offset="1" stop-color="#8f5a10"/></linearGradient><radialGradient id="${u}b" cx=".5" cy=".3" r=".85"><stop offset="0" stop-color="#2f6699"/><stop offset=".6" stop-color="#123560"/><stop offset="1" stop-color="#071a33"/></radialGradient></defs>${vMir(vLeaf(100,96,74,112,236,10,"#f0b93c","#6b4110"))}<circle cx="100" cy="96" r="58" fill="url(#${u})" stroke="#38210a" stroke-width="1.6"/><circle cx="100" cy="96" r="50" fill="url(#${u}b)" stroke="#38210a" stroke-width="1.6"/><circle cx="100" cy="96" r="46.500" fill="none" stroke="#ffe6a0" stroke-opacity=".45"/><path d="M100 153L106.500 165.500 120 167.500 110 177 112.500 190 100 183.500 87.500 190 90 177 80 167.500 93.500 165.500Z" transform="translate(30 50.500) scale(.7)" fill="url(#${u})" stroke="#38210a" stroke-width="1.600" stroke-linejoin="round"/></svg>`};
function lvUp(l,rw){''')
# lig atlama ve yeni rozet: kariyerdeki kupa ve madalya çizimi
c=deg(c,'e.className="ovl fx";let sp="";','e.className="ovl fx";e.style.setProperty("--lr",(PAL[(BD[x.c]||BD.acemi)[2]]||PAL.acemi)[0]);let sp="";')
c=deg(c,'<div class="fxb">${badgeSvg(x.c,96)}<small>','<div class="fxb">${medSvg(x.c)}<small>')
# sezon sonu: solda biten sezonun kupası, sağda yeni sezon
c=deg(c,'''${old.t?`<div class="ssr">${badgeSvg(old.t,54)}<span><small>SEZON SONU</small><b>${esc(tierName(old.t))} Lig · ${old.c} kupa</b></span></div>`:""}${nb.length?`<div class="ssg">${nb.map(x=>`<span>${badgeSvg(x.code,44)}<small>${esc(BD[x.code][0])}</small></span>`).join("")}</div>`:""}<div class="ssn"><small>YENİ SEZON</small><b>${szN(c.season)} başladı · ${c.cups} kupa · ${esc(tierName(c.tier))} Lig</b></div><button class="b2">''',
'''<div class="ssw">${old.t?`<div class="ssr">${cupSvg(old.t)}<span><small>SEZON SONU</small><b>${esc(tierName(old.t))} Lig</b><em>${tn(old.c)} kupa</em></span></div>`:""}<div class="ssn">${c.season-SZP==1?`<i>${avH({a:15,p:null,f:"fr_anka"},pcU(66))}</i>`:""}<span><small>YENİ SEZON BAŞLADI</small><b>${szN(c.season)}</b><em>${tn(c.cups)} kupa · ${esc(tierName(c.tier))} Lig</em></span></div></div>${nb.length?`<div class="ssg">${nb.map(x=>`<span>${medSvg(x.code)}<small>${esc(BD[x.code][0])}</small></span>`).join("")}</div>`:""}<button class="b2">''')
c=deg(c,'const ssKey=()=>"fa_ss_"+ME.id;','''const ssKey=()=>"fa_ss_"+ME.id;''')
yaz(K+'js/cevrimici.js',c)
s=A(K+'js/oyun.js')
# mağaza duyurusu giriş ekranında ve eğitimde açılmaz
s=deg(s,'const m=$("menu");if(!m||m.style.display=="none"||document.body.classList.contains("endd")||document.querySelector(".nws"))return;','const m=$("menu");if(!m||m.style.display=="none"||document.body.matches(".endd,.egm,.tutm")||document.querySelector(".nws,#gir,#eg"))return;')
s=deg(s,'<b>İyi haber! Oyunun yeni sürümü hazır 🎉</b>','<b>Oyunun yeni sürümü hazır</b>')
# oyun türü simgeleri: menüdeki seçim ile "Nasıl oynamak istersin?" penceresi aynı çizimi kullanır
import re
m=re.search(r'pl\.innerHTML=\[\["s","3 Kişilik",(anP\(.*?\))\],\["t","Takım Savaşı",(anP\(.*?\))\],\["o","Online",(\'<svg.*?</svg>\')\]\]\.map\(\(\[k,n,i\]\)=>`<button type="button" data-md="\$\{k\}">\$\{i\}\$\{n\}</button>`\)\.join\(""\);',s);assert m
s=s.replace(m[0],'pl.innerHTML=[["s","3 Kişilik"],["t","Takım Savaşı"],["o","Online"]].map(([k,n])=>`<button type="button" data-md="${k}">${MPI[k]}${n}</button>`).join("");')
s=deg(s,',B="#3f8cf5",R="#ef4b4b",G="#43cf73";',';')
r=lambda t:t.replace(',B]',',"#3f8cf5"]').replace(',R]',',"#ef4b4b"]').replace(',G]',',"#43cf73"]')
s=deg(s,'// düğmeleri yerlerine dizer: alt şerit, oyun türü seçimi, OYNA','// oyun türü simgeleri: üç kişilik, takım, online\nconst MPI={s:%s,t:%s,o:%s};\n// düğmeleri yerlerine dizer: alt şerit, oyun türü seçimi, OYNA'%(r(m[1]),r(m[2]),m[3]))
for k,e,n in[('b','▶','s'),('t','👥','t'),('o','🌐','o')]:s=deg(s,'<button class="mi" data-k="%s"><span class="ic">%s</span><span><b>%s'%(k,e,{'b':'Botlarla Oyna','t':'Takım Savaşı','o':'Online Oyna'}[k]),'<button class="mi" data-k="%s"><span class="ic">${MPI.%s}</span><span><b>%s'%(k,n,{'b':'Botlarla Oyna','t':'Takım Savaşı','o':'Online Oyna'}[k]))
yaz(K+'js/oyun.js',s)
print('pencere yaması tamam')
