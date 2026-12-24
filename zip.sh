# yayındaki sürümün bütün dosyalarını zipler: bash zip.sh SÜRÜM  (git geçmişi ve yardımcı beceri dosyaları hariç)
set -e
V=$1;S=/tmp/claude-0/s/974029130000/scratchpad;R=/home/user/fetih-arenasi;D=$S/zip;mkdir -p $D;cd $R
[ -z "$(git status --short)" ] || { echo "kaydedilmemiş değişiklik var";exit 1; }
[ "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" ] || { echo "yayınlanan sürümle aynı değil";exit 1; }
git archive --format=zip -9 --prefix=fetih-arenasi/ -o $D/fetih-arenasi-v$V.zip HEAD . ':(exclude).claude'
python3 -I - "$D/fetih-arenasi-v$V.zip" <<'PY'
import sys,zipfile,re
z=zipfile.ZipFile(sys.argv[1]);assert z.testzip() is None;L=z.namelist();k={}
for i in z.infolist():
    if i.is_dir():continue
    p=i.filename.split('/')[1:];d=p[0]+'/' if len(p)>1 else '(ana klasör)';a=k.setdefault(d,[0,0]);a[0]+=1;a[1]+=i.file_size
print(sum(v[0] for v in k.values()),'dosya, açık boyut %.1f MB, zip %.1f MB'%(sum(v[1] for v in k.values())/2**20,__import__('os').path.getsize(sys.argv[1])/2**20))
for d,(n,b) in sorted(k.items(),key=lambda x:-x[1][1]):print('  %-18s %3d dosya %7.1f KB'%(d,n,b/1024))
K=re.compile(rb'service_role["\' :=]+ey|sb_secret_|BEGIN (RSA |EC )?PRIVATE|storePassword\s*[=:]\s*["\'][^"\']|AIza[0-9A-Za-z_-]{30}|ghp_[0-9A-Za-z]{20}|GOCSPX-');kot=[n for n in L if re.search(r'\.(jks|keystore|p12|pem|env|pfx)$',n)]
for n in L:
    if not n.endswith(('.apk','.webp','.png','.woff2')) and K.search(z.read(n)):kot.append(n)
print('gizli anahtar ya da imza dosyası:',kot or 'yok');print('sürüm',z.read('fetih-arenasi/version.json').decode())
PY
