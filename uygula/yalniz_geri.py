import sys,runpy,os
R=sys.argv[1];m=runpy.run_path(R+'/tests/oyun-testi.py')
from playwright.sync_api import sync_playwright
srv,url=m['serve']()
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--no-sandbox'],executable_path='/usr/bin/google-chrome');m['back_test'](b,url);b.close()
srv.shutdown();print('hata sayısı',len(m['HATA']))
