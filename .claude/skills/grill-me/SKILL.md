---
name: grill-me
description: Bir planı, fikri ya da değişikliği yapmadan önce kullanıcıyı sorularla sorgulayıp ortak anlayışa varmak. Kullanıcı /grill-me yazınca çalışır.
disable-model-invocation: true
---
<!-- Kaynak: mattpocock/skills (MIT, Copyright (c) 2026 Matt Pocock), grill-me + grilling, projeye uyarlandı. -->

Kullanıcıyı, ortak bir anlayışa varana kadar sorgula. Kararları bir **karar ağacı** gibi düşün: her karar, ona bağlı başka kararlar doğurur.

Soruları **turlar** hâlinde sor. Bir turda yalnızca şu an cevaplanabilecek soruları sor, yani ön koşulu çözülmüş olanları. Her soruyu numarala ve kendi önerdiğin cevabı yaz. Sonra kullanıcının cevaplarını bekle.

Biçim:

```
**S1 – <kısa başlık>:** <soru; gerekirse seçenekler>
Önerim: <önerilen cevap>
```

Soruyu, "evet" cevabı önerini kabul etmek anlamına gelecek şekilde kur.

Her turdan sonra ağacı yeniden hesapla. Başka bir açık soruya bağlı olan soru sonraki tura kalır.

Bilgi bulmak senin işin, kullanıcının değil. Koda, dosyalara ya da testlere bakarak öğrenebileceğin bir şeyi kullanıcıya sorma. Kendin bak, yardımcı ajan başlatma. Kararlar kullanıcıya ait: her kararı ona sor ve cevabını bekle.

Sorulacak soru kalmadığında oturum biter: her dal konuşulmuş, her bilgi kontrol edilmiş, hiçbir şey sessizce varsayılmamış olmalı. Ardından vardığınız anlaşmayı kısa maddelerle özetle. Kullanıcı onaylamadan uygulamaya geçme.

Kurallar: Türkçe, kısa ve sade yaz. Kullanıcı teknik terimleri bilmeyebilir, gerekirse terimi bir cümleyle açıkla. Bir turda en fazla 5 soru sor.
