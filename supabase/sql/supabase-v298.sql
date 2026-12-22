-- Fetih Arenası v298: her set beş parça (avatar, çerçeve, fetih efekti, zafer müziği, unvan) ve beş yeni set.
-- v297'den sonra bir kez çalıştır, tekrar çalıştırmak güvenlidir. Fiyat tablosu: docs/magaza-denge.md
-- Altına, sahip olunan ürünlere, daha önce kazanılmış set ödüllerine ve oyuncu kayıtlarına dokunmaz.

do $$ begin
  if to_regprocedure('public.shop_buy_set(text, int)') is null then raise exception 'Önce supabase-v297.sql çalıştırılmalı'; end if;
end $$;

begin;

-- 1) 27 yeni ürün
insert into public.shop_items(id, price, kind, min_level, rarity, from_at, to_at) values
  ('av_aslan', 1450, 'av', 12, 3, null, null),
  ('av_sahin', 750, 'av', 7, 2, null, null),
  ('av_kopek', 650, 'av', 6, 2, null, null),
  ('av_panter', 600, 'av', 6, 2, null, null),
  ('av_kobra', 950, 'av', 10, 3, null, null),
  ('fr_celik', 750, 'fr', 7, 2, null, null),
  ('fr_yildirim', 1200, 'fr', 11, 3, null, null),
  ('fr_dalga', 1050, 'fr', 10, 3, null, null),
  ('fr_golge', 1200, 'fr', 11, 3, null, null),
  ('fr_kum', 1100, 'fr', 10, 3, null, null),
  ('fr_demir', 900, 'fr', 9, 3, null, null),
  ('fx_dalga', 750, 'fx', 7, 2, null, null),
  ('fx_pence', 800, 'fx', 9, 3, null, null),
  ('fx_kum', 800, 'fx', 9, 3, null, null),
  ('fx_sarsinti', 700, 'fx', 7, 2, null, null),
  ('mu_ejder', 550, 'mu', 6, 2, null, null),
  ('mu_firtina', 500, 'mu', 5, 2, null, null),
  ('mu_deniz', 550, 'mu', 6, 2, null, null),
  ('mu_golge', 320, 'mu', 2, 1, null, null),
  ('mu_col', 600, 'mu', 6, 2, null, null),
  ('mu_savas', 700, 'mu', 7, 2, null, null),
  ('mu_anka', 800, 'mu', 9, 3, timestamptz '2027-01-01 00:00:00+03', timestamptz '2027-03-01 00:00:00+03'),
  ('un_firtina', 650, 'un', 6, 2, null, null),
  ('un_deniz', 700, 'un', 7, 2, null, null),
  ('un_golge', 1050, 'un', 10, 3, null, null),
  ('un_col', 1100, 'un', 10, 3, null, null),
  ('un_demir', 950, 'un', 10, 3, null, null)
on conflict (id) do update set price = excluded.price, kind = excluded.kind, min_level = excluded.min_level,
  rarity = excluded.rarity, from_at = excluded.from_at, to_at = excluded.to_at;

-- 2) Setler
insert into public.shop_sets(id, items, reward) values
  ('altin', array['av_aslan','fr_altin','fx_altin','mu_epik','un_hazine'], 'fr_sultan'),
  ('kutup', array['av_kurt','fr_elmas','fx_buz','mu_canlar','un_kuzey'], 'fr_kutup'),
  ('firtina', array['av_sahin','fr_yildirim','fx_simsek','mu_firtina','un_firtina'], 'fr_firtina'),
  ('deniz', array['av_kopek','fr_dalga','fx_dalga','mu_deniz','un_deniz'], 'fr_okyanus'),
  ('gece', array['av_panter','fr_golge','fx_pence','mu_golge','un_golge'], 'fr_ay'),
  ('col', array['av_kobra','fr_kum','fx_kum','mu_col','un_col'], 'fr_firavun'),
  ('demir', array['av_boga','fr_demir','fx_sarsinti','mu_savas','un_demir'], 'fr_boynuz'),
  ('ejder', array['av_ejder','fr_ates','fx_alev','mu_ejder','un_ejder'], 'fr_ejder'),
  ('fetih', array['av_kaplan','fr_celik','fx_kilic','mu_mehter','un_fatih'], 'fr_fatih'),
  ('anka', array['av_anka','fr_kor','fx_anka','mu_anka','un_anka'], 'fr_anka')
on conflict (id) do update set items = excluded.items, reward = excluded.reward;

-- 3) Yeni avatarlar (16-20)
alter table public.profile_looks drop constraint if exists profile_looks_avatar_check;
alter table public.profile_looks add constraint profile_looks_avatar_check check (avatar is null or (avatar between 0 and 20));
create or replace function public.set_my_look(a smallint, p text, fr text default null) returns void
language plpgsql security definer set search_path = public as $$
declare f text := nullif(fr, '');
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if a is not null and (a < 0 or a > 20) then raise exception 'Geçersiz avatar'; end if;
  if p is not null and (length(p) > 40000 or p not like 'data:image/jpeg;base64,%') then raise exception 'Geçersiz fotoğraf'; end if;
  if a is not null and a >= 11 and not public.is_admin_eff() and not exists (
      select 1 from public.wallet where id = auth.uid()
        and ('av_' || (array['kurt','kaplan','boga','ejder','anka','aslan','sahin','kopek','panter','kobra'])[a - 10]) = any(owned)) then
    raise exception 'Bu avatar sana ait değil';
  end if;
  if f is not null and not public.is_admin_eff() and not exists (select 1 from public.wallet where id = auth.uid() and f = any(owned)) then
    f := null;   -- sahip olunmayan çerçeve sessizce çıkarılır
  end if;
  insert into public.profile_looks(id, avatar, photo, frame, updated_at) values (auth.uid(), a, p, f, now())
  on conflict (id) do update set avatar = excluded.avatar, photo = excluded.photo, frame = excluded.frame, updated_at = now();
end $$;
revoke all on function public.set_my_look(smallint, text, text) from public, anon;
grant execute on function public.set_my_look(smallint, text, text) to authenticated;

commit;

-- Kontrol: yeni_urun 27, set_sayisi 10, bes_parcali 10, eksik_urun 0 olmalı
select (select count(*) from public.shop_items where id = any(array['av_aslan','av_sahin','av_kopek','av_panter','av_kobra','fr_celik','fr_yildirim','fr_dalga','fr_golge','fr_kum','fr_demir','fx_dalga','fx_pence','fx_kum','fx_sarsinti','mu_ejder','mu_firtina','mu_deniz','mu_golge','mu_col','mu_savas','mu_anka','un_firtina','un_deniz','un_golge','un_col','un_demir'])) as yeni_urun,
       (select count(*) from public.shop_sets) as set_sayisi,
       (select count(*) from public.shop_sets where cardinality(items) = 5) as bes_parcali,
       (select count(*) from public.shop_sets s, unnest(s.items) u where not exists (select 1 from public.shop_items i where i.id = u)) as eksik_urun;
