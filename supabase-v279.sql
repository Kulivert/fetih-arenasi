-- v279: Joker satın alımında seviye şartı (sunucu tarafı)
-- Çalıştırdıktan sonra istemci ile aynı seviye tablosu geçerli olur.
create or replace function public.shop_buy(item text) returns json
language plpgsql security definer set search_path = public as $$
declare w public.wallet; pr int; need int; lv int;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid() for update;
  select price into pr from public.shop_items where id = item;
  if pr is null then raise exception 'Ürün bulunamadı'; end if;
  if item = any(w.owned) then raise exception 'Bu ürüne zaten sahipsin'; end if;
  need := case item
    when 'jk9' then 2 when 'jk7' then 3 when 'jk13' then 4 when 'jk17' then 6
    when 'jk8' then 8 when 'jk18' then 10 when 'jk16' then 12 when 'jk11' then 14
    when 'jk4' then 16 when 'jk5' then 18 else 0 end;
  if need > 0 and not public.is_admin_eff() then
    select public.xp_level(coalesce((select xp from public.player_xp where id = auth.uid()), 0)) into lv;
    if lv < need then raise exception 'Bu joker Seviye % de açılır', need; end if;
  end if;
  if w.gold < pr then raise exception 'Yetersiz altın'; end if;
  update public.wallet set gold = gold - pr, owned = array_append(owned, item), updated_at = now()
    where id = auth.uid() returning * into w;
  return json_build_object('gold', w.gold, 'owned', w.owned, 'equipped', w.equipped);
end $$;
grant execute on function public.shop_buy(text) to authenticated;
