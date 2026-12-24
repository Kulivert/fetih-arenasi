import sys,http.server,threading,functools,re
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
h=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=sys.argv[1]));threading.Thread(target=h.serve_forever,daemon=True).start();B='http://127.0.0.1:%d/'%h.server_address[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page();kot=[];pg.on('response',lambda r:r.status>=400 and kot.append(r.url))
    for w,hh in((320,568),(360,740),(768,1024),(1024,600),(1920,1080),(2560,1300)):
        pg.set_viewport_size({'width':w,'height':hh})
        for y in('index.html','gizlilik.html','hesap-sil.html','lisanslar.html'):
            pg.goto(B+y);r=pg.evaluate("""()=>{const L=[...document.querySelectorAll('.soz,.lead,.btn,.ust img,.nav')].map(e=>e.getBoundingClientRect()),d=document.documentElement;const u=document.querySelector('.ust img'),s=document.querySelector('.soz');return[d.scrollWidth-innerWidth,L.filter(r=>r.left<0||r.right>innerWidth+1).length,u?Math.round(s.getBoundingClientRect().top-u.getBoundingClientRect().bottom):0]}""")
            if r[0]>0 or r[1] or r[2]<0 or y=='index.html':print(w,hh,y,'yatay taşma',r[0],'dışarıda',r[1],'logo-yazı arası',r[2])
    print('bulunamayan',kot);pg.set_viewport_size({'width':1920,'height':1080});pg.goto(B);pg.wait_for_timeout(300);pg.screenshot(path='/tmp/claude-0/s/974029130000/scratchpad/site3/g/t1920.png');b.close()
