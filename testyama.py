# yeni giriş ekranı için testlerin başlangıç kaydı: python3 -I testyama.py KÖK
import sys
K=sys.argv[1]+'/tests/';A=lambda p:open(p,encoding='utf-8').read()
def ed(p,a,b):
    s=A(K+p);assert s.count(a)==1,(p,s.count(a),a[:80]);open(K+p,'w',encoding='utf-8').write(s.replace(a,b))
J="localStorage.setItem('sb-test-auth-token','0123456789');"
ed('ekran-testi.py','''add_init_script("localStorage.setItem('fa_rn','9999');''','''add_init_script("'''+J+'''localStorage.setItem('fa_rn','9999');''')
ed('oyun-testi.py','''INIT = ("localStorage.setItem('fa_rn','9999');''','''INIT = ("'''+J+'''localStorage.setItem('fa_rn','9999');''')
ed('online-testi.py','try{localStorage.setItem("fa_nick",NICK)}','try{localStorage.setItem("fa_nick",NICK);localStorage.setItem("sb-test-auth-token","0123456789")}')
ed('oyun-testi.py','1500 if before == "joker" else 700','2800 if before == "joker" else 700')  # maç bulutların arasından açılır
ed('oyun-testi.py','("jokerler", "jkCat()"), ("mağaza", "shopScreen()"))]','("jokerler", "jkCat()"))]')
ed('oyun-testi.py','    n = 0\n    for name, js, before, want, after in steps:','    # oturumu olan oyuncunun bağlantısı yokken mağaza açılmaz, giriş ekranı da çıkmaz: menüde kalır\n    steps += [("bağlantısız mağaza", "shopScreen()", "menü", 0, "menü")]\n    n = 0\n    for name, js, before, want, after in steps:')
print('testler uyarlandı')
