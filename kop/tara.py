# konuşma dökümünde canlı sunucudan gelen fonksiyon tanımlarını bulur
import json,re
F='/root/.claude/projects/-home-user/a486668b-59a3-508a-a7a7-a0643812a11d.jsonl'
ad={}
for i,l in enumerate(open(F,encoding='utf-8')):
    try:o=json.loads(l)
    except Exception:continue
    t=json.dumps(o,ensure_ascii=False)
    for m in re.finditer(r'CREATE OR REPLACE FUNCTION public\.([a-z_0-9]+)',t):
        ad.setdefault(m[1],[]).append((i,o.get('type')))
for k in sorted(ad):print(k,len(ad[k]),ad[k][0],ad[k][-1])
