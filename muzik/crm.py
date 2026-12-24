# oyundaki yeni maç müziğini Chrome'da çözer: süre, ses düzeyi, dikiş
import base64,json
from playwright.sync_api import sync_playwright
s=open('/home/user/fetih-arenasi/data/mus.js',encoding='utf-8').read();i=s.index('.mus=')+5;b=json.loads(s[i:s.rindex('}')+1])['game']
with sync_playwright() as p:
    t=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=t.new_page()
    print(g.evaluate('''async b=>{const u=Uint8Array.from(atob(b),c=>c.charCodeAt(0)),x=new OfflineAudioContext(2,44100*60,44100),a=await x.decodeAudioData(u.buffer);const n=x.createBufferSource();n.buffer=a;n.loop=true;n.loopStart=.15;n.loopEnd=.15+43.42857142857143;n.connect(x.destination);n.start(0,.15);const r=await x.startRendering(),d=r.getChannelData(0),L=Math.round(43.42857142857143*44100);let m=0,q=0;for(let i=L-3000;i<L+3000;i++){m=Math.max(m,Math.abs(d[i]-d[i-1]))}for(let i=L+44100*3;i<L+44100*3+6000;i++)q=Math.max(q,Math.abs(d[i]-d[i-1]));let k=0,e=0,f=0;for(let i=0;i<44100*8;i++){k+=d[i]*d[i+L];e+=d[i]**2;f+=d[i+L]**2}return{sure:a.duration,kanal:a.numberOfChannels,dikis_sicrama:m,normal_sicrama:q,ikinci_tur_ayni:k/Math.sqrt(e*f)}}''',b));t.close()
