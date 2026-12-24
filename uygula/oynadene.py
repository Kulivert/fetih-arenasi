# menüden gerçek tıklamayla OYNA: joker seçimi açılıyor mu?
import os,sys
PO,K=sys.argv[1:3];S='/tmp/claude-0/s/974029130000/scratchpad/'
kod=open(S+'giris/ucus.py',encoding='utf-8').read();i=kod.index("import time\nAD=");exec(kod[:i])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    try:
        cx,pg=ac(b);print('giriş',bekle(pg,gir))
        pg.evaluate("()=>{const o=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){return o.call(this,k,k==='fa_egt'?'1':v)};localStorage.setItem('fa_egt','1');localStorage.setItem('fa_shopnews2','1')}")
        pg.click('#grm');pg.wait_for_timeout(300);pg.fill('#nk','Semih');pg.evaluate("()=>{egtIste(0);avAsk.p=1}");pg.click('#gro');print('menü',bekle(pg,men,9000))
        for i in range(8):
            pg.wait_for_timeout(700);print(i,pg.evaluate("()=>{const e=document.querySelector('#menu .mi[data-k=\"new\"]'),r=e&&e.getBoundingClientRect(),h=r&&document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return {b:document.body.className,m:document.getElementById('menu').className,h:h&&(h.tagName+'.'+h.className+' '+(h.closest('.mi')?h.closest('.mi').dataset.k:'')),cfm:[...document.querySelectorAll('.cfm,.ovl,#gir,#eg')].map(e=>e.id+'.'+e.className+':'+e.textContent.slice(0,50))}}"))
        r=pg.evaluate("()=>{const e=document.querySelector('#menu .mi[data-k=\"new\"]').getBoundingClientRect();return[e.x+e.width/2,e.y+e.height/2]}");pg.mouse.click(*r)
        for i in range(8):
            pg.wait_for_timeout(600);print('tık',i,pg.evaluate("()=>({b:document.body.className,js:!!document.querySelector('.jsel'),f:typeof jsForce,ek:[...document.querySelectorAll('.cfm,.ovl')].map(e=>e.className+':'+e.textContent.slice(0,80))})"))
        print('hatalar',pg.E)
    finally:b.close()
srv.shutdown()
