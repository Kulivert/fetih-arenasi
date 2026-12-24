from playwright.sync_api import sync_playwright
G='<g fill="none" stroke="#e6f3ff" stroke-width="1.900">%s</g>'
B='<circle cx="20" cy="20" r="14.500" fill="url(#q)"/>'
D='<defs><radialGradient id="q" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#6cb4ff"/><stop offset=".55" stop-color="#2f7fd6"/><stop offset="1" stop-color="#174f98"/></radialGradient></defs>'
V={'eski':'<circle cx="20" cy="20" r="14.500" fill="#2f7fd6"/><path d="M5.500 20h29M20 5.500C9.500 13.500 9.500 26.500 20 34.500 30.500 26.500 30.500 13.500 20 5.500M8.500 12.500q11.500 5 23 0M8.500 27.500q11.500-5 23 0" fill="none" stroke="#d6ecff" stroke-width="2"/>',
'A':D+B+G%'<path d="M5.500 20h29M20 5.500v29M7.800 12.200h24.400M7.800 27.800h24.400"/><ellipse cx="20" cy="20" rx="6.800" ry="14.500"/><circle cx="20" cy="20" r="14.500"/>',
'B':D+B+G%'<path d="M5.500 20h29"/><ellipse cx="20" cy="20" rx="6.800" ry="14.500"/><circle cx="20" cy="20" r="14.500"/>',
'C':D+B+G%'<path d="M7.700 12.400h24.600M7.700 27.600h24.600"/><ellipse cx="20" cy="20" rx="6.800" ry="14.500"/><circle cx="20" cy="20" r="14.500"/>'}
h='<body style="margin:0;background:#10294a;color:#fff;font:700 15px sans-serif">'+''.join('<div style="display:inline-block;padding:12px;text-align:center"><svg viewBox="0 0 40 40" width="150" style="overflow:visible">%s</svg><br><svg viewBox="0 0 40 40" width="25" style="overflow:visible">%s</svg> %s</div>'%(v,v,k) for k,v in V.items())
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':730,'height':230},device_scale_factor=2);g.set_content(h);g.screenshot(path='/tmp/claude-0/s/974029130000/scratchpad/dunya/k.png');b.close()
