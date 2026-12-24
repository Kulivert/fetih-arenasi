import re
s=open('/tmp/claude-0/s/974029130000/scratchpad/menu3/stil.css',encoding='utf-8').read()
for l in s.split('\n'):
    if re.search(r'#menu\.mm(?: |>|\.)',l) and re.search(r'animation|z-index|position',l):print(l[:420]);print()
