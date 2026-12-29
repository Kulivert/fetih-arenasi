#!/usr/bin/env python3
"""Kullanıcı adında küfür denetimi (v6.51).

Kullanım: python3 -I tests/ad-testi.py [--resim KLASÖR]
 1. Küfürlü adlar ve yazım oyunları engellenir, normal Türkçe adlar ve soru bankasındaki sözcükler serbest kalır.
 2. Oyundaki kural (js/cevrimici.js, nkBad) ile sunucudaki (supabase-v307.sql, nick_temiz) aynı metinleri kullanır.
 3. Ad girilen dört ekranda da "Bu kullanıcı adı alınamaz." yazar.
AD_PG="-h /yol -p 5498 -U postgres -d deneme" verilirse yerel Postgres'teki nick_temiz ile sonuçlar da tek tek karşılaştırılır.
"""
import os,sys,re,glob,threading,functools,subprocess,shlex
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));RES=sys.argv[sys.argv.index('--resim')+1] if '--resim' in sys.argv else '';HATA=[]
UYARI='Bu kullanıcı adı alınamaz.'
KOTU='''Azgın|orospu|siken|sikiş|sik|pornocu|amsiken|AZGIN|azgin|Azgın Teke|OROSPU|orospu cocugu|0r0spu|o.r.o.s.p.u|Oro Spu|oro.spu.cocugu|orosbu|oruspu|SİKEN|SIKEN|SiKTiR|s1k3n|s.i.k.e.n|si.ken|S_i_K_e_N|s i k e n|siiiken|ananı siken|AnaniSiken|karısiken|sıken|sıktır git|siktir|hassiktir|sktr|sikerim|SikKafa|sik31|31ci|31 çek|sikici|zikerim|siqen|yarrak|YARRAK|yarrağım|dalyarak|yarram|amcık|AMCIK|amcik|amına koyim|Amına Koyayım|aminakoyim|ananın amı|amk|AMK|a.m.k|Ulan amk|Ulan aq|a.q.|piç|PİÇ|piç kurusu|O.Ç.|göt|GÖT|got|götveren|götlek|ibne|İBNE|1bne|ipne|topibne|puşt|pezevenk|yavşak|kahpe|kahbe|sürtük|gavat|kaltak|kevaşe|fahişe|şerefsiz|taşak|taşşak|porno|p0rno|PornStar|seks|SEKS|sexy|s3x|oralseks|sevişelim|fuck|FuckYou|b1tch|pussy|bullshit|dick|milf|gerizekalı|sıçtım|bok|boktan|kancık|kerhane|abazan|tecavüzcü|eskort|hitler|nigga|\u0455ik\u0435n|\ua731\u026a\u1d0b\u1d07\u0274|\u24c8\u24d8\u24da\u24d4\u24dd|sîken|şiktir'''.split('|')
IYI='''Işık|Işık Eren|IşıkErcan|isikercan|IŞIK ENES|Aşık İsmail|Aşık Emre|asikercan|Asik.Emre|ozisikemre|Klasik Enes|KlasikEmre|Musiki|Eksik Etek|Beşiktaşlı|BESIKTASLI|Yakışıklı|Karışık|Kaşıkçı|Kesikbaş|Sıkı|Sıkıcı|Sıkışık|Psikolog|Bisiklet|Meksika|Korsika|Toksik|Şike|Şık|Sikke|Sikender|Amina|AMINA|Amina Koyuncu|Emine|Çamköy|Toros Paşa|Toros Burak|Toros_Pusat|Horus Burak|Spor Nuri|SporNuri|Trabzonspor|Habib Nejat|habibnejat|Seksen|Seksek|Yazgın|Askerim|Götür|Göteborg|Gotik|Adamcık|Babamcığım|Akşamcı|Yaşayarak|Boks|Boksör|Sıçan|Kampüste|Nigar|Nazi|Nazire|Saksofon|Analiz|Kanal|Cuma|İpek|İbrahim|Picasso|Mustafa Kemal|Kemal MK|Islam K|Islam.K|Adam_K|Bayram.K|M.Kemal|Yusufçuk|Yusufcuk|diyarramazan|Şekerhane|Taşağıl|Reshit|Şehitler|Mücahitler|Kavağına|Slovağına|megavat|Zamk|Osman61|Can5151|31Cihan|Cihan31|Ali1907|Oyuncu_7175|Oyuncu_b00b|Oyuncu_a1b_c3d|Osmanlı|Orhan|Sinan|Tarık|Yaralı|Pusula|Domates|Skor|Zikrullah'''.split('|')
BILINEN={'Hitler','Adolf Hitler','Dick','Philip K. Dick','Dick Fosbury','Piç','kaşar','Kaşar','sık','Sık','sokarım','Moby Dick'} # soru bankasında geçen, ad olarak alınamayanlar
def ok(c,t,ek=''):
    print(('TAMAM  ' if c else 'HATA   ')+t+('' if c else '  '+str(ek)[:300]),flush=True)
    if not c:HATA.append(t)
J=open(K+'/js/cevrimici.js',encoding='utf-8').read()
# 2. iki taraf aynı metinler
q=(glob.glob(K+'/supabase/sql/supabase-v307.sql') or [''])[0]
if q and 'const NKA=' in J:
    S=open(q,encoding='utf-8').read();g=lambda r,t:(re.search(r,t,re.S) or [None,None])[1]
    al=lambda n:g(r"\n  "+n+r" constant text := '([^']*)';",S)
    c=g(r'NKR=new RegExp\(\[(.*?)\]\.join',J);c='|'.join(re.findall(r'"([^"]*)"',c)) if c else None
    for ad,a,b in(('harf tablosu',(g(r'NKA="([^"]*)"',J),g(r'NKB="([^"]*)"',J)),(al('a'),al('b'))),('küfür kalıpları',c,al('kufur')),('tam ad',g(r'NKX=/(.*?)/,',J),al('tam')),('serbest sözcükler',(g(r'NKS=/(.*?)/g',J),g(r'NKI=/(.*?)/g',J)),(al('serbest'),al('sik'))),('31',g(r'NK31=/(.*?)/;',J),al('bir'))):
        ok(a and a==b,'oyun ile sunucu aynı metni kullanıyor: '+ad,(str(a)[:120],str(b)[:120]))
else:ok(False,'supabase-v307.sql ve yeni kural bulundu')
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
s=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=s.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/index.html'%s.server_address[1]
KANCA=J.replace('window.nkBad=nkBad;','window.nkBad=nkBad;window.__ad={girAc:()=>{girAc();grAdim("ad")},google:()=>gNickOv({id:"g1"},""),kayit:()=>register(""),degis:()=>api.changeNick("u0","Kartal")};',1)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    p=b.new_context(viewport={'width':844,'height':390},service_workers='block',device_scale_factor=2 if RES else 1).new_page();ER=[];p.on('pageerror',lambda e:'accounts.google.com' in (e.stack or '') or ER.append(str(e)[:200]))
    p.route('**/js/cevrimici.js*',lambda r:r.fulfill(body=KANCA,content_type='application/javascript; charset=utf-8'))
    p.route(re.compile(r'supabase\.co/'),lambda r:r.abort()) # canlı sunucuya hiçbir istek gitmez
    p.goto(U);p.wait_for_timeout(1500)
    dene=lambda L:p.evaluate('L=>L.filter(x=>nkBad(x))',L)
    t=dene(KOTU);ok(len(t)==len(KOTU),'%d küfürlü ad ve yazım oyunu engellendi'%len(KOTU),[x for x in KOTU if x not in t])
    t=dene(IYI);ok(not t,'%d normal ad serbest'%len(IYI),t)
    W=set()
    for f in glob.glob(K+'/data/bank*.js')+[K+'/js/rakip.js']:
        x=open(f,encoding='utf-8').read();W|={w for w in re.findall(r"[^\W\d_]{3,14}",x)};W|={w for w in re.findall(r'["\']([^\W\d_][\w .\-]{2,13})["\']',x)}
    W=sorted(W);t=[x for x in dene(W) if x not in BILINEN];ok(len(W)>15000 and not t,'soru bankası ve bot adlarındaki %d sözcük serbest'%len(W),t)
    pg=os.environ.get('AD_PG')
    if pg:
        L=sorted(set(KOTU+IYI+W));o=subprocess.run(['psql']+shlex.split(pg)+['-X','-q','-At','-v','ON_ERROR_STOP=1','-c','create temp table t(i serial,x text)','-c','\\copy t(x) from stdin','-c','select nick_temiz(x) from t order by i'],input='\n'.join(L)+'\n',capture_output=True,text=True)
        r=o.stdout.split();e=set(dene(L));f=[x for x,y in zip(L,r) if (y=='f')!=(x in e)];ok(len(r)==len(L) and not f,'yerel Postgres: %d adda oyunla aynı sonuç'%len(L),f or o.stderr)
    # 3. ad girilen dört ekran: küfürlü ad uyarı verir, sunucuya istek gitmez
    IST=[];p.on('request',lambda r:IST.append(r.url) if 'supabase.co' in r.url else None)
    for ad,ac,alan,dug,er in(('misafir girişi','girAc','#nk','#gro','#er'),('Google ile ilk ad','google','#gnk','#gok','#gerr'),('kayıt ekranı','kayit','#nk','#menu button.mi.main','#er'),('ad değiştirme','degis','#nk','#menu button.mi.main','#er')):
        try:
            p.evaluate("k=>{document.querySelectorAll('.ovl,.coach,#tut,.updo,#gacv'+(/kayit|degis/.test(k)?',#gir':'')).forEach(e=>e.remove());__ad[k]()}",ac);p.wait_for_timeout(700)
            n=len(IST);Y=[]
            for v in('s1k3n','Azgın'):
                p.evaluate("([a,v,d])=>{const x=[...document.querySelectorAll(a)].pop();x.value=v;[...document.querySelectorAll(d)].pop().click()}",[alan,v,dug]);p.wait_for_timeout(250)
                Y.append(p.evaluate("e=>[...document.querySelectorAll(e)].pop().textContent",er))
            ok(Y==[UYARI]*2 and len(IST)==n,'%s: "%s"'%(ad,UYARI),(Y,IST[n:]))
            if RES:os.makedirs(RES,exist_ok=True);p.screenshot(path='%s/%s.png'%(RES,ac))
        except Exception as e:ok(False,ad+' ekranı açıldı',str(e)[:200])
    ok('nick_gecersiz:"%s"'%UYARI in open(K+'/js/sunucu.js',encoding='utf-8').read(),'sunucu reddederse de aynı yazı')
    ok(not ER,'sayfa hatası yok',ER);b.close()
s.shutdown();print('SONUÇ: '+('%d HATA'%len(HATA) if HATA else 'TAMAM'));sys.exit(bool(HATA))
