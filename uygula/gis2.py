import sys,runpy
R=sys.argv[1];m=runpy.run_path(R+'/tests/oyun-testi.py')
from playwright.sync_api import sync_playwright
srv,url=m['serve']()
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--no-sandbox'],executable_path='/usr/bin/google-chrome');c=b.new_context(viewport={"width":851,"height":393},has_touch=True,service_workers="block");p=c.new_page()
    p.on('pageerror',lambda e:print('HATA',str(e)[:120],str(e.stack)[:200]));p.on('request',lambda r:'127.0.0.1' in r.url or r.url.startswith('data') or print('istek',r.url[:110]));p.on('requestfailed',lambda r:print('  düştü',r.url[:80],r.failure));p.on('response',lambda r:'127.0.0.1' in r.url or r.url.startswith('data') or print('  yanıt',r.status,r.url[:80]))
    p.route("https://**/*",lambda r:(print('  yakalandı',r.request.url[:60]),r.abort()));p.add_init_script(m['INIT']);p.goto(url);p.wait_for_timeout(2500)
    for j in("showMenu()","shopScreen()"):
        print('>',j);p.evaluate('()=>{%s}'%j);p.wait_for_timeout(1500)
    b.close()
srv.shutdown()
