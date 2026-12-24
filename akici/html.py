import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':int(sys.argv[3]),'height':int(sys.argv[4])},device_scale_factor=float(sys.argv[5]) if len(sys.argv)>5 else 1);g.goto('file://'+sys.argv[1]);g.wait_for_timeout(300);g.screenshot(path=sys.argv[2],full_page=True);b.close()
