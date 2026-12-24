import json,sys
from playwright.sync_api import sync_playwright
d=json.load(open('paket/package/icons.json'))['icons'];L=[k for k in sys.argv[2:] if k in d];print('yok:',[k for k in sys.argv[2:] if k not in d])
h='<body style="margin:0;background:#12304a;display:flex;flex-wrap:wrap;gap:8px;padding:8px;font:11px system-ui;color:#fff">'+''.join(f'<div style="width:112px;text-align:center"><svg viewBox="0 0 512 512" width="96" height="96" style="color:#ffd679">{d[k]["body"]}</svg><br>{k}</div>' for k in L)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1460,'height':100});g.set_content(h);g.screenshot(path=sys.argv[1],full_page=True);b.close()
