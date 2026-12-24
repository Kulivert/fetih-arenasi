# yap.py sonrası: ölü kural ve proje notu: python3 -I kapat.py KÖK
import sys
K=sys.argv[1]+'/';p=K+'css/oyun.css';s=open(p,encoding='utf-8').read()
L=s.split('\n');n=[l for l in L if l.startswith('.gvp-t.ok .gvp-b s{')];assert len(n)==1
open(p,'w',encoding='utf-8').write('\n'.join(l for l in L if l!=n[0]))
p=K+'js/oyun.js';s=open(p,encoding='utf-8').read()
s=s.replace('DLB=[[3],[7],[14],[30]];','DLB=[3,7,14,30];').replace('sr=DLB.find(b=>b[0]>s),h=sr?sr[0]:30;','sr=DLB.find(b=>b>s),h=sr||30;')
assert s.count('DLB=[3,7,14,30];')==1 and s.count('sr=DLB.find(b=>b>s),h=sr||30;')==1;open(p,'w',encoding='utf-8').write(s)
p=K+'CLAUDE.md';s=open(p,encoding='utf-8').read();i=s.index('- **Günlük ödüller (v5.11');j=s.index('\n',i)+1
s=s[:j]+"- **Görevler ekranı (`dlShow`, `.gvp`, v6.35, 24 Aralık 2026):** Kullanıcı eskisini \"çok karışık\" buldu. İki bölüm vardır: \"Bugünün görevleri\" ve \"Günlük seri\". Seride yalnızca sıradaki ödül gösterilir. Basamak adları (Kıvılcım, Alev, Kor, Efsane), \"En iyi\" ve \"Tüm görevleri bitirdiğin gün\" sayıları bilerek kaldırıldı, geri ekleme. Ödüller ve kurallar değişmedi.\n"+s[j:]
open(p,'w',encoding='utf-8').write(s)
