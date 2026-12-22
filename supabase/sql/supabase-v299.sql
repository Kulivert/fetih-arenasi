-- Fetih Arenası v299: Ateş Çerçevesi Nadir oldu (750 altın, Seviye 7). v298'den sonra bir kez çalıştır, tekrar çalıştırmak güvenlidir.
-- Altına, sahip olunan ürünlere ve oyuncu kayıtlarına dokunmaz.
begin;
update public.shop_items set price = 750, min_level = 7, rarity = 2 where id = 'fr_ates';
-- bugünkü fırsatlarda Ateş Çerçevesi varsa indirimli fiyatı yeni fiyata göre düzeltilir
update public.shop_deals d set items = (
    select jsonb_agg(case when e->>0 = 'fr_ates'
                          then jsonb_build_array('fr_ates', (e->>1)::int, (round(750 * (100 - (e->>1)::int) / 500.0) * 5)::int)
                          else e end order by n)
      from jsonb_array_elements(d.items) with ordinality x(e, n))
  where exists (select 1 from jsonb_array_elements(d.items) e where e->>0 = 'fr_ates');
commit;

-- Kontrol: 750, 7, 2 olmalı
select price as fiyat, min_level as seviye, rarity as nadirlik from public.shop_items where id = 'fr_ates';
