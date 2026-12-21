-- Fetih Arenası v295: mağaza yenilemesi. Supabase > SQL Editor'da bir kez çalıştır. Tekrar çalıştırmak güvenlidir.
--   * Her ürüne nadirlik, yeni fiyat ve seviye (tablo: docs/magaza-denge.md). Alınmış ürünler oyuncuda kalır.
--   * Unvanlar, Sezon 1 (Anka) koleksiyonu, günün fırsatı ve set ödülleri.
-- Altın, TP, kupa ve oyuncu kayıtlarını değiştirmez.

-- 1) Katalog
alter table public.shop_items add column if not exists min_level int not null default 0;
alter table public.shop_items add column if not exists rarity smallint not null default 1;
alter table public.shop_items add column if not exists from_at timestamptz;
alter table public.shop_items add column if not exists to_at timestamptz;
insert into public.shop_items(id, price, kind, min_level, rarity, from_at, to_at) values
  ('jk4', 1150, 'jk', 15, 4, null, null),
  ('jk5', 1350, 'jk', 18, 4, null, null),
  ('jk7', 500, 'jk', 2, 1, null, null),
  ('jk8', 700, 'jk', 6, 2, null, null),
  ('jk9', 700, 'jk', 6, 2, null, null),
  ('jk11', 1200, 'jk', 16, 4, null, null),
  ('jk13', 850, 'jk', 9, 3, null, null),
  ('jk16', 950, 'jk', 11, 3, null, null),
  ('jk17', 700, 'jk', 6, 2, null, null),
  ('jk18', 650, 'jk', 5, 2, null, null),
  ('jks1', 650, 'jk', 0, 2, null, null),
  ('jks2', 1050, 'jk', 0, 3, null, null),
  ('jks3', 900, 'jk', 0, 3, null, null),
  ('fr_gumus', 260, 'fr', 2, 1, null, null),
  ('fr_altin', 500, 'fr', 5, 2, null, null),
  ('fr_ates', 1300, 'fr', 11, 3, null, null),
  ('fr_gok', 750, 'fr', 7, 2, null, null),
  ('fr_elmas', 1600, 'fr', 13, 3, null, null),
  ('fr_kor', 1800, 'fr', 17, 4, timestamptz '2027-01-01 00:00:00+03', timestamptz '2027-02-01 00:00:00+03'),
  ('av_kurt', 450, 'av', 5, 2, null, null),
  ('av_kaplan', 1000, 'av', 10, 3, null, null),
  ('av_boga', 400, 'av', 5, 2, null, null),
  ('av_ejder', 1200, 'av', 11, 3, null, null),
  ('av_anka', 2450, 'av', 20, 4, timestamptz '2027-01-01 00:00:00+03', timestamptz '2027-02-01 00:00:00+03'),
  ('fx_konfeti', 270, 'fx', 2, 1, null, null),
  ('fx_alev', 400, 'fx', 5, 2, null, null),
  ('fx_yildiz', 350, 'fx', 5, 2, null, null),
  ('fx_simsek', 400, 'fx', 5, 2, null, null),
  ('fx_altin', 600, 'fx', 6, 2, null, null),
  ('fx_kilic', 600, 'fx', 6, 2, null, null),
  ('fx_buz', 950, 'fx', 10, 3, null, null),
  ('fx_anka', 1600, 'fx', 13, 3, timestamptz '2027-01-01 00:00:00+03', timestamptz '2027-02-01 00:00:00+03'),
  ('mu_nese', 230, 'mu', 2, 1, null, null),
  ('mu_canlar', 310, 'mu', 2, 1, null, null),
  ('mu_epik', 400, 'mu', 5, 2, null, null),
  ('mu_mehter', 1000, 'mu', 10, 3, null, null),
  ('un_akinci', 280, 'un', 2, 1, null, null),
  ('un_muhafiz', 320, 'un', 2, 1, null, null),
  ('un_sancak', 500, 'un', 5, 2, null, null),
  ('un_bilge', 550, 'un', 6, 2, null, null),
  ('un_hazine', 600, 'un', 6, 2, null, null),
  ('un_kuzey', 650, 'un', 6, 2, null, null),
  ('un_strateji', 950, 'un', 10, 3, null, null),
  ('un_ejder', 1100, 'un', 10, 3, null, null),
  ('un_serdar', 1150, 'un', 11, 3, null, null),
  ('un_efendi', 1850, 'un', 17, 4, null, null),
  ('un_fatih', 1950, 'un', 18, 4, null, null),
  ('un_cihan', 2100, 'un', 18, 4, null, null),
  ('un_anka', 2100, 'un', 18, 4, timestamptz '2027-01-01 00:00:00+03', timestamptz '2027-02-01 00:00:00+03'),
  ('rc_mor', 500, 'rc', 5, 2, null, null),
  ('rc_turuncu', 500, 'rc', 5, 2, null, null),
  ('rc_turkuaz', 500, 'rc', 5, 2, null, null),
  ('rc_pembe', 500, 'rc', 5, 2, null, null),
  ('rc_altin', 1000, 'rc', 10, 3, null, null),
  ('rc_gece', 1000, 'rc', 10, 3, null, null),
  ('sp1', 170, 'sp', 1, 1, null, null),
  ('sp6', 170, 'sp', 1, 1, null, null),
  ('sp2', 220, 'sp', 2, 1, null, null),
  ('sp3', 220, 'sp', 2, 1, null, null),
  ('sp4', 220, 'sp', 2, 1, null, null),
  ('sp5', 280, 'sp', 2, 1, null, null),
  ('em1', 450, 'em', 5, 2, null, null),
  ('em2', 450, 'em', 5, 2, null, null)
on conflict (id) do update set price = excluded.price, kind = excluded.kind, min_level = excluded.min_level,
  rarity = excluded.rarity, from_at = excluded.from_at, to_at = excluded.to_at;
delete from public.shop_items where id = 'jk12';   -- Kumar artık ücretsiz
update public.shop_items set min_level = case when id = 'bay_ejder' then 7 else 5 end where kind = 'bay';

create table if not exists public.shop_sets (id text primary key, items text[] not null, reward text not null);
insert into public.shop_sets(id, items, reward) values
  ('altin', array['fr_altin','fx_altin','mu_epik','un_hazine'], 'fr_sultan'),
  ('kutup', array['av_kurt','fr_elmas','fx_buz','un_kuzey'], 'fr_kutup'),
  ('ejder', array['av_ejder','fr_ates','fx_alev','un_ejder'], 'fr_ejder'),
  ('fetih', array['av_kaplan','fx_kilic','mu_mehter','un_fatih'], 'fr_fatih'),
  ('anka',  array['av_anka','fr_kor','fx_anka','un_anka'], 'fr_anka')
on conflict (id) do update set items = excluded.items, reward = excluded.reward;

-- oyuncunun o günkü üç indirimi: [[ürün, yüzde, indirimli fiyat], ...]
create table if not exists public.shop_deals (
  uid uuid primary key references auth.users(id) on delete cascade,
  day date not null,
  items jsonb not null
);
alter table public.shop_items enable row level security;
alter table public.shop_sets enable row level security;
alter table public.shop_deals enable row level security;
revoke all on public.shop_items, public.shop_sets, public.shop_deals from anon, authenticated;

-- 2) Günün fırsatı: üç farklı türden, sahip olunmayan ürün. Gün boyunca değişmez, sunucuda seçilir.
create or replace function public.shop_deals_for(u uuid) returns jsonb
language plpgsql security definer set search_path = public as $$
declare d date := (now() at time zone 'Europe/Istanbul')::date; r jsonb; own text[]; lv int;
begin
  select items into r from public.shop_deals where uid = u and day = d;
  if found then return r; end if;
  select owned into own from public.wallet where id = u;
  own := coalesce(own, '{}');
  lv := public.xp_level(coalesce((select xp from public.player_xp where id = u), 0));
  with a as (
    select i.*, i.min_level <= lv as acik, md5(u::text || d::text || i.id) as h
      from public.shop_items i
     where i.price > 0 and i.from_at is null and i.to_at is null and i.kind not in ('rc', 'bay')
       and i.id not like 'jks%' and not i.id = any(own)
       and not (i.id in ('jk7','jk11','jk16','jk17') and not 'jks3' = any(own))
  ), b as (
    select a.*, row_number() over (partition by kind order by acik desc, case when acik then 0 else min_level end, h) as sira from a
  ), c as (
    select id, price, acik, min_level, h,
      case rarity when 4 then 20 when 3 then 20 when 2 then 25 else 30 end
        + case when rarity = 4 then 0 else 5 * (('x' || substr(h, 1, 2))::bit(8)::int % 3) end as yuzde
      from b where sira = 1 order by acik desc, case when acik then 0 else min_level end, h limit 3
  )
  select coalesce(jsonb_agg(jsonb_build_array(id, yuzde, (round(price * (100 - yuzde) / 500.0) * 5)::int)), '[]'::jsonb) into r from c;
  insert into public.shop_deals(uid, day, items) values (u, d, r)
    on conflict (uid) do update set day = excluded.day, items = excluded.items where shop_deals.day <> excluded.day;
  select items into r from public.shop_deals where uid = u;
  return r;
end $$;
revoke all on function public.shop_deals_for(uuid) from public, anon, authenticated;

-- 3) Set ödülü: dört parçası da olan oyuncuya çerçeveyi verir, verilen ödülün kimliğini döndürür
create or replace function public.shop_set_check(u uuid) returns text
language plpgsql security definer set search_path = public as $$
declare own text[]; s record; r text;
begin
  select owned into own from public.wallet where id = u for update;
  for s in select * from public.shop_sets order by id loop
    if s.items <@ own and not s.reward = any(own) then own := array_append(own, s.reward); r := s.reward; end if;
  end loop;
  if r is not null then update public.wallet set owned = own, updated_at = now() where id = u; end if;
  return r;
end $$;
revoke all on function public.shop_set_check(uuid) from public, anon, authenticated;

-- 4) Mağaza durumu: fiyatlar, seviyeler, nadirlik, günün fırsatı, sezon tarihleri
create or replace function public.shop_state() returns json
language plpgsql security definer set search_path = public as $$
declare d date := (now() at time zone 'Europe/Istanbul')::date; g text;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  g := public.shop_set_check(auth.uid());
  return json_build_object(
    'items', (select json_object_agg(id, json_build_array(price, min_level, rarity)) from public.shop_items),
    'deals', public.shop_deals_for(auth.uid()), 'now', now(),
    'day_end', ((d + 1)::timestamp at time zone 'Europe/Istanbul'),
    'season_from', (select min(from_at) from public.shop_items), 'season_to', (select max(to_at) from public.shop_items),
    'set', g);
end $$;
revoke all on function public.shop_state() from public, anon;
grant execute on function public.shop_state() to authenticated;

-- 5) Satın alma: fiyatı sunucu belirler. expect = oyuncunun ekranında gördüğü fiyat, uyuşmazsa satış yapılmaz.
drop function if exists public.shop_buy(text);
create or replace function public.shop_buy(item text, expect int default null) returns json
language plpgsql security definer set search_path = public as $$
declare w public.wallet; i public.shop_items; pr int; lv int; g text;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid() for update;
  select * into i from public.shop_items where id = item;
  if not found then raise exception 'Ürün bulunamadı'; end if;
  if item = any(w.owned) then raise exception 'Bu ürüne zaten sahipsin'; end if;
  if i.from_at is not null and now() < i.from_at then raise exception 'Bu ürün henüz satışta değil'; end if;
  if i.to_at is not null and now() >= i.to_at then raise exception 'Bu ürün artık satılmıyor'; end if;
  if i.min_level > 0 and not public.is_admin_eff() then
    lv := public.xp_level(coalesce((select xp from public.player_xp where id = auth.uid()), 0));
    if lv < i.min_level then raise exception 'Bu ürün Seviye % de açılır', i.min_level; end if;
  end if;
  pr := i.price;
  select (e->>2)::int into pr from public.shop_deals s, jsonb_array_elements(s.items) e
    where s.uid = auth.uid() and s.day = (now() at time zone 'Europe/Istanbul')::date and e->>0 = item;
  pr := coalesce(pr, i.price);
  if expect is null then raise exception 'Mağaza yenilendi. Oyunu kapatıp yeniden aç.'; end if;
  if expect <> pr then raise exception 'Fiyat değişti. Mağazayı yenile.'; end if;
  if w.gold < pr then raise exception 'Yetersiz altın'; end if;
  update public.wallet set gold = gold - pr, owned = array_append(owned, item), updated_at = now() where id = auth.uid();
  g := public.shop_set_check(auth.uid());
  select * into w from public.wallet where id = auth.uid();
  return json_build_object('gold', w.gold, 'owned', w.owned, 'equipped', w.equipped, 'set', g);
end $$;
revoke all on function public.shop_buy(text, int) from public, anon;
grant execute on function public.shop_buy(text, int) to authenticated;

-- 6) Unvan: takılan unvan 'un' alanında tutulur, diğer oyunculara get_looks ile gider
create or replace function public.set_equipped(slot text, item text) returns void
language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if slot not in ('rc', 'bay', 'fx', 'mu', 'un') then raise exception 'Geçersiz alan'; end if;
  if item is not null and item <> '' and item not like slot || '\_%' then raise exception 'Geçersiz ürün'; end if;
  if item is not null and item <> '' and not public.is_admin_eff()
     and not exists (select 1 from public.wallet where id = auth.uid() and item = any(owned)) then
    raise exception 'Bu ürün sana ait değil';
  end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  update public.wallet set equipped = case when item is null or item = '' then equipped - slot else equipped || jsonb_build_object(slot, item) end, updated_at = now()
    where id = auth.uid();
end $$;
grant execute on function public.set_equipped(text, text) to authenticated;

drop function if exists public.get_looks(uuid[]);
create or replace function public.get_looks(ids uuid[])
returns table(id uuid, avatar smallint, photo text, frame text, fx text, un text)
language sql security definer stable set search_path = public as $$
  select u.id, l.avatar, l.photo, l.frame, w.equipped->>'fx', w.equipped->>'un'
  from unnest(ids) as u(id)
  left join public.profile_looks l on l.id = u.id
  left join public.wallet w on w.id = u.id
  where auth.uid() is not null
  limit 200
$$;
grant execute on function public.get_looks(uuid[]) to authenticated;

-- 7) Anka avatarı (15)
alter table public.profile_looks drop constraint if exists profile_looks_avatar_check;
alter table public.profile_looks add constraint profile_looks_avatar_check check (avatar is null or (avatar between 0 and 15));
create or replace function public.set_my_look(a smallint, p text, fr text default null) returns void
language plpgsql security definer set search_path = public as $$
declare f text := nullif(fr, '');
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if a is not null and (a < 0 or a > 15) then raise exception 'Geçersiz avatar'; end if;
  if p is not null and (length(p) > 40000 or p not like 'data:image/jpeg;base64,%') then raise exception 'Geçersiz fotoğraf'; end if;
  if a is not null and a >= 11 and not public.is_admin_eff() and not exists (
      select 1 from public.wallet where id = auth.uid()
        and ('av_' || (array['kurt','kaplan','boga','ejder','anka'])[a - 10]) = any(owned)) then
    raise exception 'Bu avatar sana ait değil';
  end if;
  if f is not null and not public.is_admin_eff() and not exists (select 1 from public.wallet where id = auth.uid() and f = any(owned)) then
    f := null;   -- sahip olunmayan çerçeve sessizce çıkarılır
  end if;
  insert into public.profile_looks(id, avatar, photo, frame, updated_at) values (auth.uid(), a, p, f, now())
  on conflict (id) do update set avatar = excluded.avatar, photo = excluded.photo, frame = excluded.frame, updated_at = now();
end $$;
grant execute on function public.set_my_look(smallint, text, text) to authenticated;

-- Kontrol: urun 63, unvan 13, sezon_urunu 4, set_sayisi 5, efsanevi 9 olmalı
select count(*) filter (where kind <> 'bay') as urun, count(*) filter (where kind = 'un') as unvan,
       count(*) filter (where from_at is not null) as sezon_urunu, (select count(*) from public.shop_sets) as set_sayisi,
       count(*) filter (where rarity = 4) as efsanevi
  from public.shop_items;
