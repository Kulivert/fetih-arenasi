-- Fetih Arenası v297: set halinde alımda %20 indirim. v296'dan sonra bir kez çalıştır, tekrar çalıştırmak güvenlidir.
--   * Oyuncu bir setin kalan parçalarının tamamını (en az 2 parça) birlikte alırsa indirim uygulanır.
--   * Günün fırsatındaki parça daha ucuzsa o fiyat geçerlidir. Parçalar tek tek alınırsa fiyat değişmez.
-- Altına, sahip olunan ürünlere ve oyuncu kayıtlarına dokunmaz.

do $$ begin
  if to_regprocedure('public.shop_set_check(uuid)') is null then raise exception 'Önce supabase-v295.sql çalıştırılmalı'; end if;
end $$;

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
    'set_off', 20, 'set', g);
end $$;
revoke all on function public.shop_state() from public, anon;
grant execute on function public.shop_state() to authenticated;

-- Fiyatı sunucu belirler. expect = oyuncunun ekranında gördüğü fiyat, uyuşmazsa satış yapılmaz.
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
    if i.min_level > lv and not public.is_admin_eff() then raise exception 'Bu set Seviye % de açılır', i.min_level; end if;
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

-- Kontrol: set_indirimi 20, set_alma true, set_sayisi 5 olmalı
select substring(pg_get_functiondef('public.shop_state()'::regprocedure) from '''set_off'', ([0-9]+)')::int as set_indirimi,
       has_function_privilege('authenticated', 'public.shop_buy_set(text, int)', 'execute') and not has_function_privilege('anon', 'public.shop_buy_set(text, int)', 'execute') as set_alma,
       (select count(*) from public.shop_sets) as set_sayisi;
