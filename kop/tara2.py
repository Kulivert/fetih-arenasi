# RLS / policy / grant çıktısı geçen kullanıcı mesajları
import json,re
F='/root/.claude/projects/-home-user/a486668b-59a3-508a-a7a7-a0643812a11d.jsonl'
for i,l in enumerate(open(F,encoding='utf-8')):
    if not re.search(r'policyname|relrowsecurity|rowsecurity|with_check|pg_policies|security_invoker',l):continue
    o=json.loads(l)
    if o.get('type')!='user':continue
    c=o.get('message',{}).get('content')
    if isinstance(c,list):c=' '.join(x.get('text','') for x in c if isinstance(x,dict) and x.get('type')=='text')
    if c and len(c)>200:print(i,len(c),c[:200].replace('\n',' | '))
