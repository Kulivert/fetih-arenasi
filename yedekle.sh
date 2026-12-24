#!/bin/bash
# Yayınlanmamış tasarım kaynaklarını oyundan ayrı "tasarim-yedek" dalına koyar: bash yedekle.sh "not"
S=/tmp/claude-0/s/974029130000/scratchpad; R=/home/user/fetih-arenasi; Y=$S/yedek-dal
cd $R || exit 1
if [ ! -d $Y ]; then
  if git ls-remote --exit-code origin refs/heads/tasarim-yedek >/dev/null 2>&1; then git fetch -q origin tasarim-yedek && git worktree add -q -B tasarim-yedek $Y FETCH_HEAD
  else git worktree add -q --detach $Y HEAD && cd $Y && git checkout -q --orphan tasarim-yedek && git rm -rfq . ; fi
fi
cd $Y || exit 1
for d in menu2 menu3 giris gecis2 egit hud m22 muzik zafer joker bask gtest vit online bulut egitim madalya uygula pencere font akici acilis site3 onay gorev titre dunya devir kop kayma zaman ortam cspt gnc son_test; do
  [ -d $S/$d ] || continue; mkdir -p $d
  find $S/$d -maxdepth 1 -type f \( -name '*.py' -o -name '*.js' -o -name '*.css' -o -name '*.sh' -o -name '*.json' -o -name '*.md' -o -name '*.webp' -o -name '*.svg' -o -name '*.woff2' -o -name 'il.npz' -o -name 'kam.npz' -o -name 'kale_?.png' \) -size -1100k -exec cp -u {} $d/ \;
done
cp -u $S/gecis2/film.mp4 gecis2/ 2>/dev/null; mkdir -p zafer/secilen muzik/yeni; cp -u $S/zafer/secilen/* zafer/secilen/; cp -u $S/muzik/yeni/3-boru-yok.mp3 muzik/yeni/; cp -u $S/*.sh $S/testyama.py . 2>/dev/null; cp -u $S/uygula/surum.txt uygula/ 2>/dev/null; mkdir -p madalya/cik; cp -u $S/madalya/cik/*.webp madalya/cik/ 2>/dev/null
# herkese açık dal: saldırı denemeleri (xss.py), sunucu/, xss/ ve rapor640/ yedeklenmez
rm -f ortam/xss.py cspt/gez.py
printf '# Tasarım yedeği\n\nHenüz yayınlanmamış tasarımların kaynakları. Oyuna ve siteye etkisi yoktur.\n\n- `menu3/`: yeni ana menü ve alt menüler (`bash yenile.sh` deneme kopyasını kurar)\n- `giris/`: giriş ekranı\n- `menu2/`, `gecis2/`: harita zemini ve bulutlu geçiş çizimi\n- `bulut/`: menüden maça geçiş, joker seçimi ve maç sonu görünümü\n- `egitim/`: yeni eğitim\n- `pencere/`: ödül, kutlama ve mağaza pencereleri\n- `madalya/`: zafer müziği resimleri (simgeler: game-icons.net, Delapouite ve Lorc, CC BY 3.0)\n- `uygula/`: onaydan sonra tasarımı oyuna tek adımda uygulayan betik, sürüm notları ve CLAUDE.md ekleri\n- `m22/`: 2v2 haritası\n- `muzik/`, `zafer/`: ses düzenleme betikleri ve seçilen sesler (kaynak ve lisanslar oyundaki docs/zafer-muzikleri.md dosyasında)\n- `gtest/`, `egit/`, `vit/`, `ortam/`, `son_test/`, `kayma/`, `gnc/`: deneme ve ölçüm araçları\n' > README.md
git add -A && (git diff --cached --quiet && echo "değişiklik yok" || git commit -qm "${1:-Yedek: yayınlanmamış tasarım kaynakları}") && git push -q origin tasarim-yedek 2>&1 | tail -2; git log --oneline -1 | cat; du -sh --exclude=.git . | cut -f1; git ls-files | wc -l
