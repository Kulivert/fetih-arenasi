# eğitim yaması (bulut/yama.py'den sonra): python3 -I yama.py KÖK
import sys,re,shutil
K=sys.argv[1]+'/';D='/tmp/claude-0/s/974029130000/scratchpad/egitim/';A=lambda p:open(p,encoding='utf-8').read()
def yaz(p,s):open(p,'w',encoding='utf-8').write(s)
def deg(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:100]);return s.replace(a,b)
o=A(K+'js/oyun.js')
# eski eğitim: kart dizisi ve not kutuları kalkar
i=o.index('function showTut(cb){');j=o.index('function gameMenu(){',i);o=o[:i]+o[j:]
i=o.index('function egtAc(){');j=o.index('const TUT={on:0,',i);o=o[:i]+o[j:]
o=deg(o,'const TUT={on:0,ov:0,seen:{},fought:0,wr:0};','// Eğitim durumu (akış js/egitim.js\'te): on açık, sec bölge seçimini alan işlev, bas maç kurulunca bir kez çalışır\nconst TUT={on:0,sec:null,bas:null};')
i=o.index('const TC={');j=o.index('/* v1.82 – günlük görevler ve seriler */',i);o=o[:i]+o[j:]
# maç motoruna bağlantılar
o=deg(o,'function start(){M4=','function start(){if(TUT.on&&!TUT.bas)tutRestore();M4=')
o=deg(o,'gir(()=>step(true),600+bulSure())}else jkSelect(','gir(()=>step(true),600+bulSure())}else if(TUT.on){const f=TUT.bas;TUT.bas=null;gt(f,bulSure())}else jkSelect(')
o=deg(o,'function pick(k){if(busy','function pick(k){if(TUT.on)return TUT.sec&&TUT.sec(k);if(busy')
o=deg(o,'if(typeof TUT!=="undefined")tutRestore();','if(typeof tutRestore=="function")tutRestore();')
o=deg(o,'if(typeof egtLazim=="function"&&egtLazim())return egtAc(1);','if(egtLazim()&&!document.body.classList.contains("egm")){const b=()=>window.egtAc?egtAc():window.setTimeout(b,50);b();return}')
i=o.index('function offGo(){');j=o.index('\n',i);o=o[:i]+'function offGo(){bulKap(()=>{$("menu").style.display="none";start()})}'+o[j:]
# eski yardım düğmesinden kalan ölü kod
o=deg(o,"const HLP='',hlpW=()=>{const h=$(\"abh\");if(h)h.onclick=()=>{sfx(\"tikla\");showTut(()=>{})}};\n","");o=deg(o,'{a.innerHTML=HLP;hlpW();return}','{a.innerHTML="";return}')
o=deg(o,'a.innerHTML=HLP+(n?','a.innerHTML=(n?');o=deg(o,'"</div>");hlpW();','"</div>");')
# Android geri tuşu: menüden açılan eğitimde Atla, girişin ad adımında geri; zorunlu eğitimde bir şey kapatmaz
o=deg(o,'[".cfm",".sk"],','[".cfm",".sk"],["#eg",".eg-a"],["#gir",".gr-a:not(.mes) .gr-x"],')
# tutRestore menüde sınıfı kaldırır; eğitim menü sahnesini kendisi açıyorsa kalmalı
yaz(K+'js/oyun.js',o)
c=A(K+'js/cevrimici.js')
c=deg(c,'function gBonusShow(n){if(!($("menu").classList.contains("mm")','function gBonusShow(n){if(document.body.matches(".egm,.tutm")||!($("menu").classList.contains("mm")')
for a in ['async function gAsk(n){n=n||0;const m=$("menu");if(!m||','async function avAsk(n){n=n||0;if(avAsk.p)return;const m=$("menu");if(!m||']:c=deg(c,a,a[:-len('!m||')]+'document.body.matches(".egm,.tutm")||!m||')
yaz(K+'js/cevrimici.js',c)
e=A(D+'egitim.js');yaz(K+'js/egitim.js',e)
h=A(K+'index.html');m=re.search(r'<script src="js/cevrimici\.js[^>]*></script>',h);assert m
h=h[:m.end()]+m[0].replace('js/cevrimici.js','js/egitim.js')+h[m.end():];yaz(K+'index.html',h)
s=A(K+'css/oyun.css');yaz(K+'css/oyun.css',s.rstrip('\n')+'\n'+A(D+'egitim.css'))
print('eğitim yaması tamam')
