-- Fetih Arenası v2.80: yeni fetih efektleri (fiyat) + seviye kilidi. v275 ve v248 çalışmış olmalı.
insert into public.shop_items(id, price, kind) values
  ('fx_altin', 350, 'fx'), ('fx_kilic', 350, 'fx'), ('fx_buz', 300, 'fx'), ('jks3', 900, 'jk')
on conflict (id) do update set price = excluded.price, kind = excluded.kind;

-- v279: Mağaza ürünlerinde seviye şartı (sunucu tarafı: jokerler, çerçeve, avatar, efekt, renk, bayrak, müzik, paketler)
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
    when 'jk4' then 16 when 'jk5' then 18
    when 'fr_gumus' then 2 when 'sp1' then 3 when 'sp6' then 3 when 'rc_mor' then 3 when 'rc_turuncu' then 3 when 'rc_turkuaz' then 3 when 'rc_pembe' then 3 when 'fr_altin' then 5 when 'fx_konfeti' then 5 when 'fx_altin' then 7 when 'fx_kilic' then 9 when 'fx_buz' then 12 when 'rc_altin' then 5 when 'rc_gece' then 5 when 'bay_kartal' then 5 when 'bay_aslan' then 5 when 'bay_kurt' then 5 when 'bay_kaplan' then 5 when 'bay_boga' then 5 when 'mu_nese' then 5 when 'sp2' then 5 when 'sp3' then 5 when 'av_kurt' then 7 when 'av_kaplan' then 7 when 'av_boga' then 7 when 'fx_alev' then 7 when 'fx_yildiz' then 7 when 'bay_ejder' then 7 when 'mu_canlar' then 7 when 'sp4' then 7 when 'sp5' then 7 when 'fr_ates' then 9 when 'fx_simsek' then 9 when 'mu_mehter' then 9 when 'mu_epik' then 9 when 'em1' then 9 when 'em2' then 9 when 'fr_gok' then 12 when 'av_ejder' then 12 when 'fr_elmas' then 15 else 0 end;
  if need > 0 and not public.is_admin_eff() then
    select public.xp_level(coalesce((select xp from public.player_xp where id = auth.uid()), 0)) into lv;
    if lv < need then raise exception 'Bu ürün Seviye % de açılır', need; end if;
  end if;
  if w.gold < pr then raise exception 'Yetersiz altın'; end if;
  update public.wallet set gold = gold - pr, owned = array_append(owned, item), updated_at = now()
    where id = auth.uid() returning * into w;
  return json_build_object('gold', w.gold, 'owned', w.owned, 'equipped', w.equipped);
end $$;
grant execute on function public.shop_buy(text) to authenticated;

-- Diğer oyuncuların fetih efekti de görünsün: get_looks artık seçili efekti de döndürür.
drop function if exists public.get_looks(uuid[]);
create or replace function public.get_looks(ids uuid[])
returns table(id uuid, avatar smallint, photo text, frame text, fx text)
language sql security definer stable set search_path = public as $$
  select u.id, l.avatar, l.photo, l.frame, w.equipped->>'fx'
  from unnest(ids) as u(id)
  left join public.profile_looks l on l.id = u.id
  left join public.wallet w on w.id = u.id
  where auth.uid() is not null
  limit 200
$$;
grant execute on function public.get_looks(uuid[]) to authenticated;
