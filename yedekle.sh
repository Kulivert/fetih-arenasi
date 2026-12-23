#!/bin/bash
# Yayınlanmamış tasarım kaynaklarını oyundan ayrı "tasarim-yedek" dalına koyar: bash yedekle.sh "not"
S=/tmp/claude-0/s/974029130000/scratchpad; R=/home/user/fetih-arenasi; Y=$S/yedek-dal
cd $R || exit 1
if [ ! -d $Y ]; then
  if git ls-remote --exit-code origin refs/heads/tasarim-yedek >/dev/null 2>&1; then git fetch -q origin tasarim-yedek && git worktree add -q -B tasarim-yedek $Y FETCH_HEAD
  else git worktree add -q --detach $Y HEAD && cd $Y && git checkout -q --orphan tasarim-yedek && git rm -rfq . ; fi
fi
cd $Y || exit 1
for d in menu2 menu3 giris gecis2 egit m22 muzik zafer joker bask gtest vit online; do
  [ -d $S/$d ] || continue; mkdir -p $d
  find $S/$d -maxdepth 1 -type f \( -name '*.py' -o -name '*.js' -o -name '*.css' -o -name '*.sh' -o -name '*.json' -o -name '*.md' -o -name '*.webp' -o -name '*.svg' -o -name 'il.npz' -o -name 'kam.npz' -o -name 'kale_?.png' \) -size -1100k -exec cp -u {} $d/ \;
done
mkdir -p zafer/secilen muzik/yeni; cp -u $S/zafer/secilen/* zafer/secilen/; cp -u $S/muzik/yeni/3-boru-yok.mp3 muzik/yeni/; cp -u $S/*.sh . 2>/dev/null
[ -f README.md ] || printf '# Tasarım yedeği\n\nHenüz yayınlanmamış tasarımların kaynakları. Oyuna ve siteye etkisi yoktur.\n\n- `menu3/`: yeni ana menü ve alt menüler (`bash yenile.sh` deneme kopyasını kurar)\n- `giris/`: giriş ekranı\n- `menu2/`, `gecis2/`: harita zemini ve bulutlu geçiş çizimi\n- `m22/`: 2v2 haritası\n- `muzik/`, `zafer/`: ses düzenleme betikleri ve seçilen sesler (kaynak ve lisanslar oyundaki docs/zafer-muzikleri.md dosyasında)\n- `gtest/`, `egit/`, `vit/`: deneme araçları\n' > README.md
git add -A && (git diff --cached --quiet && echo "değişiklik yok" || git commit -qm "${1:-Yedek: yayınlanmamış tasarım kaynakları}") && git push -q origin tasarim-yedek 2>&1 | tail -2; git log --oneline -1 | cat; du -sh --exclude=.git . | cut -f1; git ls-files | wc -l
