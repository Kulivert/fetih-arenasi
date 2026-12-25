# Maç müzikleri: istek ve adaylar

**Durum (25 Aralık 2026, v6.47):** Kullanıcı ikinci turdan seçti, oyunda: genişleme = genisleme-5, fetih = fetih-4, izleme = izleme-4, son tur = fetih-6 (%12 hızlı, sesi incelmeden). Diğer adaylar yeniden önerilmez.

Dinletilen örnekler -22,9 LUFS düzeyindedir ve en çok 60 saniyedir. Lisanslar 25 Aralık 2026'da Freesound sayfalarından okundu, hepsi ticari kullanıma açıktır. Eklerken parça yeniden Freesound'dan indirilir, dikişsiz döngü yapılır (bkz. CLAUDE.md, Maç müziği).

| Dosya | Müzik | Kaynak | Lisans |
|---|---|---|---|
| genisleme-1 | "Relaxing Orchestra (Village)", Migfus20 | freesound.org/s/683264 | CC BY 4.0 |
| genisleme-2 | "calm_happy_rpgTownBackground.mp3", SciCodeDev | freesound.org/s/442911 | CC0 |
| genisleme-3 | "Renaissance Strings", TheoJT | freesound.org/s/510806 | CC BY 4.0 |
| fetih-1 | "Viking/Medieval Theme (Instrumental Version)", Mark_Murray | freesound.org/s/723857 | CC BY 4.0 |
| fetih-2 | "First Battle" Fantasy Combat Background Music Loop, ManuelGraf | freesound.org/s/808501 | CC BY 4.0 |
| fetih-3 | "Cinematic Battle Song", TheoJT | freesound.org/s/510953 | CC BY 4.0 |
| izleme-1 | "Double bass thriller tense music loop", elzozo | freesound.org/s/613389 | CC0 |
| izleme-2 | "Short Pizzicato Song", DanJFilms | freesound.org/s/529008 | CC0 |
| izleme-3 | "Mystery Solved (loop).wav", X3nus | freesound.org/s/449940 | CC BY 4.0 |

Aynı gün önceki adaylar da yeniden gönderildi: 1-kale-muzigi, 2-ortacag-yuruyusu, 4-han-muzigi, 5-ortacag-gitari.

**İlk tur sonucu (25 Aralık 2026):** Kullanıcı yukarıdaki dokuz adayın hiçbirini beğenmedi, yeniden önerilmez.

## İkinci tur adayları (25 Aralık 2026)
Lisanslar Freesound sayfalarından okundu, hepsi ticari kullanıma açık. Oyundaki müziklerle karşılaştırıldı, aynısı yok.

| Dosya | Müzik | Kaynak | Lisans |
|---|---|---|---|
| genisleme-4 | "Orchestral Adventure Theme", TheoJT | freesound.org/s/569782 | CC BY 4.0 |
| genisleme-5 | "Cinematic orchestral adventure music", humanoide9000 | freesound.org/s/689177 | CC BY 4.0 |
| genisleme-6 | "Realm of Adventure", waxsocks | freesound.org/s/683938 | CC0 |
| genisleme-7 | "A Story of the Sea", code_box | freesound.org/s/520193 | CC0 |
| fetih-4 | "Battle Tactics", code_box | freesound.org/s/559485 | CC0 |
| fetih-5 | "Cinematic Orchestral Heroic Army Music", humanoide9000 | freesound.org/s/686217 | CC BY 4.0 |
| fetih-6 | "Epic Orchestra", Migfus20 | freesound.org/s/641750 | CC BY 4.0 |
| fetih-7 | "One Minute Hi-Toms and Taikos Drum Loop", BuytheField | freesound.org/s/405127 | CC0 |
| izleme-4 | "Where is the enemy?!", code_box | freesound.org/s/521374 | CC0 |
| izleme-5 | "Orchestral_Song_Short17.wav", bainmack | freesound.org/s/622091 | CC0 |
| izleme-6 | "Analysis Loop", Ehved | freesound.org/s/726450 | CC0 |
| izleme-7 | "Mystery & Adventure theme", tyops | freesound.org/s/264873 | CC BY 4.0 |

## Döngüler
`tools/mac-muzik.py KAYIT CIKTI` üretir (KAYIT: Freesound yüksek kaliteli önizlemeleri, `<no>.mp3`).
- Fetih ve izleme kendini tekrar eden parçalardır: 11,80 → 46,71 sn (16 ölçü) ve 5,78 → 28,37 sn (8 ölçü). İki yer dalga olarak neredeyse aynıdır (0,99 ve 0,997).
- Genişleme ve son tur baştan sona çalar, kapanış vuruşu yeni başlangıcın ilk vuruşuna biner (25 ve 12 ölçü). Son turun sönen ikinci yarısı kullanılmaz.
