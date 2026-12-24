# giriş ekranı görüntüleri: python3 -I gor.py PORT KÖK WxH ad adım...   adım: "bek:ms" "tik:CSS" "yaz:CSS|metin" "js:..." "cek"
import sys,json,threading,functools,os
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
PORT,KOK,BY,AD=sys.argv[1:5];ST=sys.argv[5:];D='/tmp/claude-0/s/974029130000/scratchpad/giris/'
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def handle_one_request(self):
        try:super().handle_one_request()
        except (ConnectionResetError,BrokenPipeError):pass
srv=ThreadingHTTPServer(('127.0.0.1',int(PORT)),functools.partial(H,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start()
SUN=open(KOK+'/js/sunucu.js',encoding='utf-8').read();import re
SUN=re.sub(r'const GCID="[^"]*"','const GCID="test.apps.googleusercontent.com"',SUN) if 'const GCID=""' in SUN else SUN
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for r in BY.split(','):
        W,h=map(int,r.split('x'));tch=W<1000
        cx=b.new_context(viewport={'width':W,'height':h},has_touch=tch,is_mobile=tch,service_workers='block');pg=cx.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:200]))
        pg.route('**/vendor/supabase/supabase.js*',lambda q:q.fulfill(body=open(D+'sahte.js',encoding='utf-8').read(),content_type='application/javascript'))
        pg.route('**/js/sunucu.js*',lambda q:q.fulfill(body=SUN,content_type='application/javascript'))
        pg.route('**/version.json*',lambda q:q.fulfill(body=json.dumps({'v':re.search(r'v(\d+\.\d+)',open(KOK+'/index.html',encoding='utf-8').read())[1],'apk':6,'google':1}),content_type='application/json'))
        pg.route('https://**/*',lambda q:q.abort());n=0
        pg.goto('http://127.0.0.1:%s/index.html'%PORT,wait_until='commit')
        for a in ST:
            k,_,v=a.partition(':')
            try:
                if k=='bek':pg.wait_for_timeout(int(v))
                elif k=='gir':pg.wait_for_function("()=>document.querySelector('#gir.hz')",timeout=9000)
                elif k=='tik':pg.click(v,timeout=3000)
                elif k=='yaz':c,_,t=v.partition('|');pg.fill(c,t)
                elif k=='js':
                    x=pg.evaluate(v)
                    if x is not None:print(r,json.dumps(x,ensure_ascii=False)[:500])
                elif k=='cek':pg.screenshot(path=f'{D}g/{AD}{n}_{W}.png');n+=1
            except Exception as x:print(r,'HATA',a[:60],str(x)[:200])
        if E:print(r,'SAYFA HATASI',E[:4])
        cx.close()
    b.close()
srv.shutdown()
