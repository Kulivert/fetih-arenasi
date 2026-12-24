# eğitim denemesi: python3 -I gez.py PORT KÖK WxH ad adım…   adımlar: js:…  bek:ms  cek  tik:CSS
import sys,json,threading,functools,re
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
PORT,KOK,BOY,AD=sys.argv[1:5];ST=sys.argv[5:];D='/tmp/claude-0/s/974029130000/scratchpad/'
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def handle_one_request(self):
        try:super().handle_one_request()
        except (ConnectionResetError,BrokenPipeError):pass
srv=ThreadingHTTPServer(('127.0.0.1',int(PORT)),functools.partial(H,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start()
W,Hh=map(int,BOY.split('x'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    cx=b.new_context(viewport={'width':W,'height':Hh},has_touch=True,is_mobile=True,device_scale_factor=2,service_workers='block');cx.set_default_timeout(8000);pg=cx.new_page()
    pg.on('pageerror',lambda e:print('SAYFA HATASI',str(e)[:300],flush=True))
    pg.route('https://**/*',lambda q:q.abort())
    pg.add_init_script("localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_shopnews2','1');localStorage.setItem('fa_gqs','1');localStorage.setItem('fa_nick','Semih');localStorage.setItem('sb-test-auth-token',JSON.stringify({access_token:'x.y.z'}))")
    pg.route('**/version.json*',lambda q:q.fulfill(body=__import__('json').dumps({'v':__import__('re').search(r'v(\d+\.\d+)',open(KOK+'/version.json',encoding='utf-8').read().replace('"v":"','v'))[1],'apk':6,'google':1}),content_type='application/json'))
    pg.goto('http://127.0.0.1:%s/index.html'%PORT);pg.wait_for_function("()=>typeof start=='function'&&typeof RG!='undefined'&&window.FA_D&&FA_D.img");pg.wait_for_timeout(900);n=0
    for s in ST:
        try:
            if s.startswith('js:'):
                r=pg.evaluate(s[3:]);r is not None and print(json.dumps(r,ensure_ascii=False)[:1500],flush=True)
            elif s.startswith('bek:'):pg.wait_for_timeout(int(s[4:]))
            elif s.startswith('tik:'):pg.click(s[4:])
            elif s=='cek':pg.screenshot(path=f'{D}egit/g/{AD}{n}_{W}.png');n+=1
        except Exception as e:print('HATA',s[:80],str(e)[:300],flush=True)
    b.close()
srv.shutdown()
