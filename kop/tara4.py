import json,re
F='/root/.claude/projects/-home-user/a486668b-59a3-508a-a7a7-a0643812a11d.jsonl'
for i,l in enumerate(open(F,encoding='utf-8')):
    if i<15954 or i>17800:continue
    o=json.loads(l)
    if o.get('type')!='user':continue
    m=o.get('message',{}).get('content')
    if isinstance(m,str):t=m
    else:
        t=' '.join(x.get('text','') for x in m if isinstance(x,dict) and x.get('type')=='text')
    if t.strip():print(i,len(t),t[:700].replace('\n',' | '));print()
