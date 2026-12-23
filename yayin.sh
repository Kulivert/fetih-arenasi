# yayın: bash yayin.sh "X.YY" "commit mesajı" (yalnızca testler temizse)
set -e
cd /home/user/fetih-arenasi; git fetch -q origin main; [ -z "$(git log --oneline HEAD..origin/main)" ] || { echo "uzakta yeni commit var"; exit 1; }
grep -q "\"v\": *\"$1\"" version.json; git add -A; git commit -q -m "$2"; git push origin HEAD:main 2>&1 | tail -1
python3 -I tools/web-yayin.py 2>&1 | tail -1
cd /home/user/fetiharenasi-site; git add -A; git commit -q -m "Oyun v$1"; git push origin HEAD:main 2>&1 | tail -1
A=$(git rev-parse HEAD); B=$(git -C /home/user/fetih-arenasi rev-parse HEAD)
for i in $(seq 1 25); do a=$(gh run list -R Kulivert/fetiharenasi-site -L 1 --json headSha,status,conclusion -q '.[0]|.headSha+" "+.status+" "+.conclusion'); b=$(gh run list -R Kulivert/fetih-arenasi -L 1 --json headSha,status,conclusion -q '.[0]|.headSha+" "+.status+" "+.conclusion'); case "$a|$b" in "$A completed"*"|$B completed"*) break;; esac; sleep 3; done
echo "site ${A:0:7} | $a"; echo "oyun ${B:0:7} | $b"; cat oyun/version.json
