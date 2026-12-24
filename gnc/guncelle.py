# gerçek servis çalışanıyla güncelleme: python3 -I guncelle.py ESKİ YENİ etiket [bozuk]
import sys,re,json,threading,http.server,time,gzip,os
from playwright.sync_api import sync_playwright
A,B,ET=sys.argv[1:4];ST={'kok':A,'L':[],'kapali':0,'bozuk':None}
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def translate_path(s,p):s.directory=ST['kok'];return super().translate_path(p)
    def do_GET(s):
        if ST['kapali']:s.connection.close();return
        p=s.translate_path(s.path)
        if os.path.isdir(p):p+='/index.html'
        if not os.path.isfile(p):s.send_error(404);return
        b=open(p,'rb').read();x=p.rsplit('.',1)[-1]
        if ST['bozuk'] and ST['bozuk'] in s.path:b=b[:len(b)//2]
        g=gzip.compress(b,6) if x in('js','css','html','json','webmanifest') else b
        ST['L'].append((s.path,len(g)));s.send_response(200);s.send_header('content-type',{'js':'text/javascript','css':'text/css','html':'text/html; charset=utf-8','json':'application/json','webmanifest':'application/manifest+json','png':'image/png'}.get(x,'application/octet-stream'))
        if g is not b:s.send_header('content-encoding','gzip')
        s.send_header('cache-control','max-age=600');s.send_header('content-length',str(len(g)));s.end_headers();s.wfile.write(g)
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=sv.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/index.html'%sv.server_address[1]
INI="try{localStorage.setItem('fa_nick','Deneme');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_gqs','1');localStorage.setItem('fa_rn','9999');localStorage.setItem('sb-x-auth-token','0123456789')}catch(e){}"
SAY="()=>caches.keys().then(async k=>{const o={};for(const x of k)o[x]=(await(await caches.open(x)).keys()).map(r=>r.url.split('/').pop());return o})"
top=lambda:round(sum(n for _,n in ST['L'])/1024)
def bek(g,sr,kosul):
    t=time.time()
    while time.time()-t<sr:
        try:
            if kosul():return True
        except Exception:pass
        g.wait_for_timeout(250)
    return False
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1']);c=b.new_context(viewport={'width':932,'height':430});c.add_init_script(INI)
    g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]));g.goto(U)
    n0=len(json.loads(re.search(r'const PRE=(\[.*?\]);',open(A+'/sw.js',encoding='utf-8').read()).group(1)))
    ok=bek(g,40,lambda:any(len(v)>=n0 for v in g.evaluate(SAY).values()));z=g.evaluate(SAY);print(ET,'ilk açılış: inen',top(),'KB, istek',len(ST['L']),'| önbellek',{k:len(v) for k,v in z.items()},'tam' if ok else 'EKSİK')
    dup={}
    for p,n in ST['L']:dup[p]=dup.get(p,0)+1
    print('   iki kez inen:',[p.split('/')[-1].split('?')[0] for p,k in dup.items() if k>1])
    g.reload();g.wait_for_timeout(3000);print('   yenileme: denetleyen',g.evaluate("()=>!!navigator.serviceWorker.controller"));ST['L'].clear();g.reload();g.wait_for_timeout(3000);print('   önbellekten açılış: inen',top(),'KB',sorted({p.split('/')[-1].split('?')[0] for p,_ in ST['L']}))
    v0=g.title();ST['kok']=B;ST['L'].clear();t=time.time();g.evaluate("()=>{updRun()}");bek(g,60,lambda:g.title()!=v0);sr=time.time()-t;n1=top();L1=sorted(((p.split('/')[-1].split('?')[0],round(n/1024)) for p,n in ST['L']),key=lambda x:-x[1])
    PB=json.loads(re.search(r'const PRE=(\[.*?\]);',open(B+'/sw.js',encoding='utf-8').read()).group(1));bek(g,40,lambda:len(g.evaluate(SAY))==1 and all(len(v)>=len(PB) for v in g.evaluate(SAY).values()))
    z=g.evaluate(SAY);print('   GÜNCELLEME:',v0.split('–')[-1],'->',g.title().split('–')[-1],'| %.1f sn'%sr,'| inen',n1,'KB, istek',len(L1),L1[:9],'| sonrası toplam',top(),'KB | önbellek',{k:len(v) for k,v in z.items()})
    ek=[p for p in PB if not any(p.split('/')[-1]==(u or '') or (p in('./',) and u=='') for v in z.values() for u in v)];print('   yeni sürümün önbellekte eksik dosyası:',ek)
    # sorgulu adres önbelleği şişirmesin
    for i in range(4):g.goto(U+'?x=%d&code=gizli'%i);g.wait_for_timeout(900)
    z=g.evaluate(SAY);print('   sorgulu 4 açılış sonrası kayıt:',{k:len(v) for k,v in z.items()},'sorgulu kayıt:',sum('code=' in u for v in z.values() for u in v))
    ST['kapali']=1;g.goto(U);g.wait_for_timeout(3500);print('   internetsiz açılış:',g.title().split('–')[-1],'menü',g.evaluate("()=>document.getElementById('menu').style.display"),'zemin',g.evaluate("()=>!!document.querySelector('#ter image')"));ST['kapali']=0
    print('   sayfa hatası:',er[:3]);c.close()
    if len(sys.argv)>4:
        ST.update(kok=A,bozuk='oyun.js');ST['L'].clear();c=b.new_context();c.add_init_script(INI);g=c.new_page();g.goto(U);g.wait_for_timeout(16000);z=g.evaluate(SAY);print('   YARIM DOSYA: önbellek',{k:len(v) for k,v in z.items()},'yarım oyun.js kaydı:',any('oyun.js' in u for v in z.values() for u in v));ST['bozuk']=None;c.close()
    b.close()
