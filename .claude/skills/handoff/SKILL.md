---
name: handoff
description: Sohbeti, yeni bir sohbette Claude'un kaldığı yerden devam edebilmesi için devir notuna çevirmek. Kullanıcı /handoff yazınca çalışır.
argument-hint: "Sonraki oturumda ne yapılacak?"
disable-model-invocation: true
---
<!-- Kaynak: mattpocock/skills (MIT, Copyright (c) 2026 Matt Pocock), handoff, projeye uyarlandı. -->

Bu sohbeti, yeni bir Claude oturumunun işi sürdürebileceği bir devir notuna dönüştür.

1. Notu `docs/devir-notu.md` dosyasına Türkçe yaz. Dosya varsa üzerine yaz; eski notun hâlâ geçerli maddelerini koru.
2. En üste tarihi ve saati yaz. Şunu ekle: "Buradaki her bilgi yazıldığı an doğruydu. İşlem yapmadan önce depoyu, sürümü ve açık işleri yeniden kontrol et."
3. Şu bölümler olsun:
   - **Güncel durum:** sürüm, son commit, bu oturumda neler yapıldı.
   - **Doğrulama:** ne test edildi, ne edilmedi. Gerçek telefonda ve gerçek sunucuda denenmemiş şeyleri ayrıca belirt.
   - **Açık işler:** numaralı liste. Kullanıcının "yapılmayacak" dediklerini ayrıca yaz.
   - **Kullanıcının yapması gerekenler:** örneğin çalıştırılacak SQL dosyaları.
   - **Önerilen beceriler:** sonraki oturumun kullanması gereken komutlar, örneğin `/grill-me`.
4. `CLAUDE.md`'de, commit'lerde ya da `docs/` altındaki belgelerde zaten yazılı olanı tekrar yazma. Dosya yolunu ya da commit'i göster.
5. Anahtar, şifre, e-posta gibi kişisel ya da gizli bilgileri yazma.
6. Kullanıcı komutla birlikte bir açıklama yazdıysa, notu o işe göre odakla.
7. Commit at ve main'e gönder (yalnızca belge değişikliği olduğu için sürüm artırılmaz). Ardından notun tam metnini sohbete de yaz, kullanıcı yeni sohbete yapıştırabilsin.
