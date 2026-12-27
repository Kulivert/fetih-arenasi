-- Fetih Arenası v309: Sezon 1 "çok yakında". 31 Aralık 2026 gece yarısından (Türkiye saati) önce bir kez çalıştır.
-- Tekrar çalıştırmak güvenlidir.
--   * Sezon 1, 1 Ocak'ta kendiliğinden başlamaz; sezon öncesi sürer. Günü belli olunca ayrı bir dosyayla başlatılır.
--   * Anka koleksiyonu da sezon başlayana kadar satışa açılmaz.
-- Kupalara, rozetlere, altına ve oyuncu kayıtlarına dokunmaz.

do $$ declare n int; begin
  if exists (select 1 from public.seasons where id > 1) or exists (select 1 from public.seasons where id = 1 and (closed or ends_at <= now())) then
    raise exception 'Sezon 1 başlamış. Hiçbir şey değiştirilmedi, durumu bildir.';
  end if;
  update public.seasons set ends_at = timestamptz '2099-01-01 00:00:00+03' where id = 1 and not closed;
  get diagnostics n = row_count;
  if n <> 1 then raise exception 'Sezon öncesi kaydı bulunamadı. Hiçbir şey değiştirilmedi.'; end if;
  update public.shop_items set from_at = timestamptz '2099-01-01 00:00:00+03', to_at = timestamptz '2099-03-01 00:00:00+03'
   where from_at = timestamptz '2027-01-01 00:00:00+03';
end $$;

-- Kontrol: iki satırda da TAMAM yazmalı
select 'Sezon 1 bekletiliyor' as kontrol,
       case when (select count(*) = 1 and bool_and(id = 1 and not closed and ends_at = timestamptz '2099-01-01 00:00:00+03') from public.seasons) then 'TAMAM' else 'HATA' end as sonuc
union all
select 'Anka koleksiyonu bekletiliyor',
       case when (select count(*) = 5 and bool_and(from_at = timestamptz '2099-01-01 00:00:00+03' and to_at > from_at) from public.shop_items where id in ('av_anka','fr_anka','fx_anka','mu_anka','un_anka'))
             and not exists (select 1 from public.shop_items where from_at is not null and from_at < timestamptz '2099-01-01 00:00:00+03') then 'TAMAM' else 'HATA' end;
