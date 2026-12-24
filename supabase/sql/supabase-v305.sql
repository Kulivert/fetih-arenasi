-- Fetih Arenası v305: süreli seviye izni. v304'ten sonra bir kez çalıştır, tekrar çalıştırmak güvenlidir.
--   * seviye_izni tablosunda satırı olan oyuncu, yazılan saate kadar mağazada seviye şartı aranmadan alışveriş yapar. Süre dolunca kural kendiliğinden geri gelir, alınanlar oyuncuda kalır.
--   * Fiyat, altın ve sezon tarihi kuralları değişmez. İzni yalnızca proje sahibi SQL Editor'dan verir, oyun bu tabloyu okuyamaz ve yazamaz.
--   * İzin vermek için (15 dakika, çalıştırıldığı anda başlar):
--       insert into public.seviye_izni(uid, bitis) select id, now() + interval '15 minutes' from public.profiles where lower(nick) in ('ad1', 'ad2')
--       on conflict (uid) do update set bitis = excluded.bitis;

do $$ begin
  if to_regprocedure('public.shop_buy_set(text,integer)') is null then raise exception 'Önce supabase-v297.sql çalıştırılmalı'; end if;
end $$;

create table if not exists public.seviye_izni (
  uid uuid primary key references public.profiles(id) on delete cascade,
  bitis timestamptz not null);
alter table public.seviye_izni enable row level security;
revoke all on public.seviye_izni from public, anon, authenticated;

create or replace function public.seviye_serbest() returns boolean
language sql stable security definer set search_path = public as
$$ select exists(select 1 from public.seviye_izni where uid = auth.uid() and bitis > now()) $$;
revoke all on function public.seviye_serbest() from public, anon, authenticated;

-- Mağaza durumu: izin süresince seviye şartı 0 gönderilir, oyun kilitleri buna göre çizer
create or replace function public.shop_state() returns json
language plpgsql security definer set search_path = public as $$
declare d date := (now() at time zone 'Europe/Istanbul')::date; g text;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  g := public.shop_set_check(auth.uid());
  return json_build_object(
    'items', (select json_object_agg(id, json_build_array(price, case when public.seviye_serbest() then 0 else min_level end, rarity)) from public.shop_items),
    'deals', public.shop_deals_for(auth.uid()), 'now', now(),
    'day_end', ((d + 1)::timestamp at time zone 'Europe/Istanbul'),
    'season_from', (select min(from_at) from public.shop_items), 'season_to', (select max(to_at) from public.shop_items),
    'set_off', 20, 'set', g);
end $$;
revoke all on function public.shop_state() from public, anon;
grant execute on function public.shop_state() to authenticated;

-- Satın alma: fiyatı sunucu belirler. expect = oyuncunun ekranında gördüğü fiyat, uyuşmazsa satış yapılmaz.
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
  if i.min_level > 0 and not public.is_admin_eff() and not public.seviye_serbest() then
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

create or replace function public.shop_buy_set(sid text, expect int) returns json
language plpgsql security definer set search_path = public as $$
declare w public.wallet; s public.shop_sets; i record; pr int := 0; n int := 0; lv int; dl int; miss text[] := '{}'; g text;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid() for update;
  select * into s from public.shop_sets where id = sid;
  if not found then raise exception 'Set bulunamadı'; end if;
  lv := public.xp_level(coalesce((select xp from public.player_xp where id = auth.uid()), 0));
  for i in select * from public.shop_items where id = any(s.items) and not id = any(w.owned) loop
    if i.from_at is not null and now() < i.from_at then raise exception 'Bu set henüz satışta değil'; end if;
    if i.to_at is not null and now() >= i.to_at then raise exception 'Bu set artık satılmıyor'; end if;
    if i.min_level > lv and not public.is_admin_eff() and not public.seviye_serbest() then raise exception 'Bu set Seviye % de açılır', i.min_level; end if;
    dl := null;
    select (e->>2)::int into dl from public.shop_deals d, jsonb_array_elements(d.items) e
      where d.uid = auth.uid() and d.day = (now() at time zone 'Europe/Istanbul')::date and e->>0 = i.id;
    pr := pr + least((round(i.price * 0.08) * 10)::int, coalesce(dl, i.price));
    n := n + 1; miss := array_append(miss, i.id);
  end loop;
  if n < 2 then raise exception 'Set indirimi için en az 2 eksik parça olmalı'; end if;
  if expect is null or expect <> pr then raise exception 'Fiyat değişti. Mağazayı yenile.'; end if;
  if w.gold < pr then raise exception 'Yetersiz altın'; end if;
  update public.wallet set gold = gold - pr, owned = owned || miss, updated_at = now() where id = auth.uid();
  g := public.shop_set_check(auth.uid());
  select * into w from public.wallet where id = auth.uid();
  return json_build_object('gold', w.gold, 'owned', w.owned, 'equipped', w.equipped, 'set', g);
end $$;
revoke all on function public.shop_buy_set(text, int) from public, anon;
grant execute on function public.shop_buy_set(text, int) to authenticated;

-- Kontrol: izin_hazir true, satir_yazilamaz true olmalı
select position('seviye_serbest' in pg_get_functiondef('public.shop_buy(text,integer)'::regprocedure)) > 0
   and position('seviye_serbest' in pg_get_functiondef('public.shop_buy_set(text,integer)'::regprocedure)) > 0
   and position('seviye_serbest' in pg_get_functiondef('public.shop_state()'::regprocedure)) > 0 as izin_hazir,
       not has_table_privilege('authenticated', 'public.seviye_izni', 'insert') and not has_table_privilege('anon', 'public.seviye_izni', 'select') as satir_yazilamaz;
