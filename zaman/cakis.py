# zamanlayıcı numarası çakışması, kesin deneme: python3 -I cakis.py KÖK
import sys
from playwright.sync_api import sync_playwright
K=sys.argv[1]
JS="""async()=>{const bek=t=>new Promise(r=>setTimeout(r,t));let say=0;const iv=setInterval(()=>say++,20);await bek(200);const once=say;
 // numaralar ilerlesin: kısa zamanlayıcılar kurulur, hepsi çalışıp biter
 const ids=[];for(let i=0;i<4000;i++)ids.push(setTimeout(()=>{},0));await bek(400);
 // bitmiş zamanlayıcıları temizlemek hiçbir şeyi değiştirmemeli
 ids.forEach(i=>clearTimeout(i));const a=say;await bek(400);const calisti=say-a;clearInterval(iv);return{once,sonra:calisti,sonuc:calisti>5?'SAĞLAM':'ÖLDÜ'}}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);p=b.new_page(viewport={'width':932,'height':430})
    p.goto('file://'+K+'/index.html');p.wait_for_timeout(1500);print(K.split('/')[-1],p.evaluate(JS));b.close()
