# Aynı sınıf adı iki işte kullanılmasın: JS'nin sonradan taktığı durum sınıfı, stil dosyasında kendi başına biçim verilen
# bir kutunun adıysa o kutunun biçimi öbür öğeye bulaşır (v7.08: joker kutuları .rpl yüzünden dağıldı, kullanıcı bildirdi).
# Kullanım: python3 -I tests/sinif-testi.py
import re,sys,glob
K=__file__.rsplit('/tests/',1)[0] if '/tests/' in __file__ else '.'
oku=lambda p:open(p,encoding='utf-8').read()
C=re.sub(r'/\*.*?\*/','',oku(K+'/css/oyun.css'),flags=re.S);J=''.join(oku(p) for p in sorted(glob.glob(K+'/js/*.js')))
# bakıldı, zararsız: öğenin kendi biçimi (avi, hk) ya da yalnızca yazı rengi (err)
IZIN={'avi','hk','err'}
D={x for m in re.findall(r'classList\.(?:add|toggle)\(([^)]*)\)',J) for x in re.findall(r'"([\w-]+)"',m)}
Y=re.compile(r'(?:^|;)\s*(display|position|padding|margin|width|height|background|border|flex|grid|inset|transform|opacity|animation|font-size|overflow)\b');B={}
for sel,b in re.findall(r'([^{}]+)\{([^{}]*)\}',C):
    for s in re.split(r',(?![^(]*\))',sel):
        m=re.fullmatch(r'\.([\w-]+)',s.strip())
        if m and m[1] in D-IZIN and Y.search(b):B.setdefault(m[1],b[:90])
for k,b in sorted(B.items()):print('HATA  .%s hem durum sınıfı hem tek başına biçimli kutu: %s'%(k,b))
print('TAMAM' if not B else 'HATA ','%d durum sınıfı tarandı'%len(D));print('SONUÇ:','TAMAM' if not B and len(D)>100 else 'HATA');sys.exit(1 if B or len(D)<=100 else 0)
