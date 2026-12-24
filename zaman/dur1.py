# duraklatma sarmalayıcısının davranışını sayar: python3 -I dur1.py KÖK
import sys,re,json,threading,http.server,functools
from playwright.sync_api import sync_playwright
K=sys.argv[1]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=sv.serve_forever,daemon=True).start()
R={}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport={'width':932,'height':430})
    c.route(re.compile('^https://'),lambda r:r.abort())
    c.add_init_script("window.__raf0=requestAnimationFrame.bind(window);window.__RC=0;window.requestAnimationFrame=f=>{window.__RC++;return __raf0(f)};window.__pn=performance.now.bind(performance);window.__dn=Date.now;window.__st=setTimeout.bind(window)")
    g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:160]));g.goto('http://127.0.0.1:%d/index.html'%sv.server_address[1]);g.wait_for_timeout(2500)
    R=g.evaluate("""async()=>{const W=ms=>new Promise(r=>__st(r,ms)),o={};
    // 1) duraklatma sırasında bekleyen kare sayısı
    let k=0;const dn=()=>{k++;requestAnimationFrame(dn)};requestAnimationFrame(dn);await W(200);const a0=k,r0=__RC;__pause();await W(1000);o.dur_kare=__RC-r0;o.dur_cagri=k-a0;
    // 2) duraklatma sırasında kurulan zamanlayıcılar
    let t1=0,i1=0;setTimeout(()=>t1++,300);const I=setInterval(()=>i1++,100);await W(150);__resume();await W(450);o.durda_kurulan_timeout_kac_kez=t1;clearInterval(I);const i2=i1;await W(500);o.temizlenen_interval_sonra=i1-i2;
    // 3) cancelAnimationFrame
    let x=0;const id=requestAnimationFrame(()=>x++);cancelAnimationFrame(id);await W(100);o.iptal_kare_calisti=x;
    __pause();const id2=requestAnimationFrame(()=>x++);await W(120);cancelAnimationFrame(id2);__resume();await W(150);o.durda_iptal_calisti=x;
    // 4) saat: duraklatma sonrası Date.now gerçek zamandan geri kalıyor mu; kare damgası ile performance.now farkı
    const d0=Date.now()-__dn();__pause();await W(1200);__resume();o.date_geri_ms=Math.round((Date.now()-__dn())-d0);o.toplam_geri_ms=Math.round(Date.now()-__dn());
    o.kare_damga_farki_ms=await new Promise(r=>requestAnimationFrame(t=>r(Math.round(t-performance.now()))));
    // 5) aralıklı zamanlayıcının fazı: 1000 ms, 900. ms'de duraklat
    let l=[];const s0=__pn();const J=setInterval(()=>l.push(Math.round(__pn()-s0)),1000);await W(900);__pause();await W(300);__resume();const s1=__pn()-s0;await W(1300);clearInterval(J);o.interval_ilk_vurus_devamdan_sonra_ms=l.length?Math.round(l[0]-s1):null;
    // 6) dokunma duraklatılmış sesi açıyor mu
    try{const c=ac();await c.resume();await W(100);__pause();await W(200);o.ses_dur=c.state;document.dispatchEvent(new Event('pointerup'));await W(300);o.ses_dokunma_sonrasi=c.state;__resume()}catch(e){o.ses=String(e)}
    return o}""");R['hata']=er;b.close()
print(json.dumps(R,ensure_ascii=False,indent=1))
