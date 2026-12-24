# menüden maça bulutlu geçiş + joker seçimi görünümü: python3 -I yama.py KÖK
import sys,re,json,base64
K=sys.argv[1]+'/';D='/tmp/claude-0/s/974029130000/scratchpad/bulut/';A=lambda p:open(p,encoding='utf-8').read();b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
def yaz(p,s):open(p,'w',encoding='utf-8').write(s)
def ed(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
p=K+'data/menu.js';s=A(p);assert s.rstrip().endswith('};') and '"c0"' not in s;s=s.rstrip()[:-2]+', "c0": "%s", "c1": "%s"};\n'%(b64(D+'b0.webp'),b64(D+'b1.webp'));yaz(p,s)
p=K+'data/ferman.js';s=A(p);s,n=re.subn(r'(\bcz"?:\s*")[^"]+',lambda m:m[1]+b64(D+'cz.woff2'),s);assert n==1;yaz(p,s)   # başlık yazısı: noktalama işaretleri eklendi
p=K+'css/oyun.css';s=A(p);yaz(p,s.rstrip('\n')+'\n'+A(D+'bulut.css'))
p=K+'js/oyun.js';s=A(p)
ed('function jsClose(){',A(D+'bulut.js')+'function jsClose(){')
ed('document.querySelectorAll(".cfm.jgw").forEach(x=>x.remove());window.jsForce=null}','document.querySelectorAll(".cfm.jgw").forEach(x=>x.remove());window.jsForce=null;blBak(60)}')
ed('if(seen){$("menu").style.display="none";start()}else startTut()','if(seen)bulKap(()=>{$("menu").style.display="none";start()});else startTut()')
ed('dfPick(start,null)','dfPick(()=>bulKap(start),null)')
ed('RVN=rvAd();start()};','bulKap(()=>{RVN=rvAd();start()})};')
ed('gir(()=>step(true),600)}else jkSelect(()=>rkGir(()=>gir(()=>step(true),0)))','gir(()=>step(true),600+bulSure())}else jkSelect(()=>rkGir(()=>gir(()=>step(true),bulSure())))')
ed('function showMenu(){','function showMenu(){bulAc();window.setTimeout(blHaz,1500);')
yaz(p,s)
p=K+'js/rakip.js';s=A(p);ed('const git=()=>{if(b)return;b=1;','const git=()=>{if(b)return;b=1;bulAc();');yaz(p,s)
p=K+'js/cevrimici.js';s=A(p)
ed('sfx("tikla");qStop();$("menu").style.display="none";if(QM4)M4REQ=true;start()','sfx("tikla");qStop();const t4=QM4;bulKap(()=>{$("menu").style.display="none";if(t4)M4REQ=true;start()})')
ed('const go=()=>{if(!H)return;menu().style.display="none";startResync();start()};','const go=()=>bulKap(()=>{if(!H)return bulAc();menu().style.display="none";startResync();start()});')
ed('if(!RV||!RV.go||!H||!H.started)return;RVN=rvAd();start()','if(!RV||!RV.go||!H||!H.started)return;bulKap(()=>{if(!H||!H.started)return bulAc();RVN=rvAd();start()})')
ed('music("game");$("menu").style.display="none";','music("game");bulMenu(d);',2)
ed('function mirrorInit4(d){','// konuk: menü ya da maç sonu ekranı bulutların altında kapanır (d.jk: süren maça dönüş)\nfunction bulMenu(d){const m=$("menu");if(m.style.display=="none"&&"jk" in d)return;bulKap(()=>{m.style.display="none"})}\nfunction mirrorInit4(d){')
yaz(p,s);print('bulutlu geçiş yaması tamam')
