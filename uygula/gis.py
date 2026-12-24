import sys,runpy
R=sys.argv[1];m=runpy.run_path(R+'/tests/oyun-testi.py')
from playwright.sync_api import sync_playwright
srv,url=m['serve']()
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--no-sandbox'],executable_path='/usr/bin/google-chrome');p=b.new_page(viewport={"width":851,"height":393})
    p.on('pageerror',lambda e:print('HATA',str(e)[:120],'\n',str(e.stack)[:900]));p.on('requestfailed',lambda r:print('istek',r.url[:90],r.failure));p.add_init_script(m['INIT']);p.goto(url);p.wait_for_timeout(2500)
    for j in("showMenu()","showSettings()","jkCat()","shopScreen()","dlShow()","showSettings();askExit()"):
        print('>',j);p.evaluate('()=>{%s}'%j);p.wait_for_timeout(900)
    b.close()
srv.shutdown()
