-- Fetih Arenası v302: sezon koleksiyonundaki bütün ürünler Efsanevi olur (kullanıcı kuralı).
-- v301'i de içerir (Kor Halkası sezon ürünü değildir, her zaman satılır); v301 çalıştırılmadıysa yalnızca bunu çalıştırmak yeter.
-- v300'den sonra bir kez çalıştır, tekrar çalıştırmak güvenlidir. Fiyat, seviye ve sahip olunan ürünler değişmez.
update public.shop_items set from_at = null, to_at = null where id = 'fr_kor';
update public.shop_items set rarity = 4 where id in ('av_anka', 'fr_anka', 'fx_anka', 'mu_anka', 'un_anka');

-- Kontrol: kor_surekli 1, sezon_urunu 5, sezon_efsanevi 5, anka_seti true olmalı
select (select count(*) from public.shop_items where id = 'fr_kor' and from_at is null and to_at is null) as kor_surekli,
       (select count(*) from public.shop_items where to_at is not null) as sezon_urunu,
       (select count(*) from public.shop_items where to_at is not null and rarity = 4) as sezon_efsanevi,
       (select items = '{av_anka,fr_anka,fx_anka,mu_anka,un_anka}'::text[] from public.shop_sets where id = 'anka') as anka_seti;
