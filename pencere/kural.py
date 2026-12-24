# css kurallarını seçiciye göre listeler: python3 kural.py css 'regex' uzunluk
import re,sys
s=open(sys.argv[1],encoding='utf-8').read();k=re.compile(sys.argv[2]);U=int(sys.argv[3])
s=re.sub(r'/\*.*?\*/','',s,flags=re.S);d=0;b=0;i=0
for m in re.finditer(r'([^{}]+)\{([^{}]*)\}',s):
    if k.search(m[1]):print(m[1].strip()[:200],'{',m[2].strip()[:U],'}')
