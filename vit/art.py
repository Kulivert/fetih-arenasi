import re
from playwright.sync_api import sync_playwright
D='/tmp/claude-0/s/974029130000/scratchpad/vit'
s=open('/home/user/fetih-arenasi/js/cevrimici.js',encoding='utf-8').read().split('\n')
def L(k): return next(x for x in s if x.startswith(k))
js='\n'.join([L('const PAL='),L('const GL='),L('const BD='),L('const BLIST='),'let BU=0;',open(D+'/art.js',encoding='utf-8').read()])
h='<body style="margin:0;background:radial-gradient(#25608a,#0b2238);font-family:Inter,Arial;color:#fff"><div id=a style="display:flex"></div><div id=b style="display:flex;flex-wrap:wrap;gap:14px;padding:10px"></div><script>'+js+';a.innerHTML=["acemi","bronz","gumus","altin","elmas","efsane"].map(t=>`<div style="width:200px">${cupSvg(t)}</div>`).join("");b.innerHTML=BLIST.map(t=>`<div style="width:110px">${medSvg(t)}</div>`).join("")</script>'
open(D+'/art.html','w',encoding='utf-8').write('<meta charset=utf-8>'+h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1200,'height':620})
    pg.on('pageerror',lambda e:print(e));pg.goto('file://'+D+'/art.html');pg.screenshot(path=D+'/art.png');b.close()
