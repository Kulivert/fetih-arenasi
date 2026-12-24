import re
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--no-sandbox'],executable_path='/usr/bin/google-chrome')
    for k in ['https://**','https://**/*','**/*','https://*/**',re.compile('^https://')]:
        p=b.new_page();n=[];p.route(k,lambda r:(n.append(r.request.url),r.abort()));p.set_content('<img src="https://ornek.invalid/a/b.png"><script src="https://ornek.invalid/c.js"></script>');p.wait_for_timeout(300);print(k,len(n));p.close()
    b.close()
