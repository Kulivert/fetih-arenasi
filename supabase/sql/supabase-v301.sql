-- Fetih Arenası v301: Kor Halkası sezon ürünü olmaktan çıkar, her zaman satılan Efsanevi çerçeve olur.
-- v300'den sonra bir kez çalıştır, tekrar çalıştırmak güvenlidir. Fiyat, seviye ve sahip olunan ürünler değişmez.
update public.shop_items set from_at = null, to_at = null where id = 'fr_kor';

-- Kontrol: kor_surekli 1, sezon_urunu 5, anka_seti true olmalı
select (select count(*) from public.shop_items where id = 'fr_kor' and from_at is null and to_at is null) as kor_surekli,
       (select count(*) from public.shop_items where to_at is not null) as sezon_urunu,
       (select items = '{av_anka,fr_anka,fx_anka,mu_anka,un_anka}'::text[] from public.shop_sets where id = 'anka') as anka_seti;
