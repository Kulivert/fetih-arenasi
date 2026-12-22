-- Fetih Arenası v300: Set Kartı, maça giriş gösterisi ve set rozetleri. v299'dan sonra bir kez çalıştır, tekrar çalıştırmak güvenlidir.
--   * Gösterişli on çerçeve artık setin kendi parçası ve tek tek de satılır; sade çerçeveler mağazada ayrı ürün olarak kalır.
--   * Seti tamamlayan oyuncu Set Kartını (kt_*) ve setin rozetini kazanır. Giriş gösterisi takılı karta bağlıdır.
--   * Rozet ödülleri set değerine göre ölçülüdür (tek tek toplamın yaklaşık %3,5'i altın, 1,5 katı TP).
--   * Kimsenin altınına ya da sahip olduğu ürünlere dokunmaz.
begin;

-- 1) Çerçeveler satışa girer (Anka yalnızca sezon boyunca)
insert into public.shop_items(id, price, kind, min_level, rarity, from_at, to_at) values
  ('fr_sultan',  1550, 'fr', 13, 3, null, null),
  ('fr_kutup',   1450, 'fr', 12, 3, null, null),
  ('fr_firtina', 1400, 'fr', 12, 3, null, null),
  ('fr_okyanus', 1400, 'fr', 12, 3, null, null),
  ('fr_ay',      1350, 'fr', 12, 3, null, null),
  ('fr_firavun', 1450, 'fr', 12, 3, null, null),
  ('fr_boynuz',  1300, 'fr', 11, 3, null, null),
  ('fr_ejder',   1450, 'fr', 12, 3, null, null),
  ('fr_fatih',   1700, 'fr', 16, 4, null, null),
  ('fr_anka',    2100, 'fr', 18, 4, '2027-01-01 00:00:00+03', '2027-03-01 00:00:00+03')
on conflict (id) do update set price = excluded.price, kind = excluded.kind, min_level = excluded.min_level,
  rarity = excluded.rarity, from_at = excluded.from_at, to_at = excluded.to_at;

-- 2) Setlerin yeni parçaları ve ödülü
insert into public.shop_sets(id, items, reward) values
  ('altin',   '{av_aslan,fr_sultan,fx_altin,mu_epik,un_hazine}',      'kt_altin'),
  ('kutup',   '{av_kurt,fr_kutup,fx_buz,mu_canlar,un_kuzey}',         'kt_kutup'),
  ('firtina', '{av_sahin,fr_firtina,fx_simsek,mu_firtina,un_firtina}','kt_firtina'),
  ('deniz',   '{av_kopek,fr_okyanus,fx_dalga,mu_deniz,un_deniz}',     'kt_deniz'),
  ('gece',    '{av_panter,fr_ay,fx_pence,mu_golge,un_golge}',         'kt_gece'),
  ('col',     '{av_kobra,fr_firavun,fx_kum,mu_col,un_col}',           'kt_col'),
  ('demir',   '{av_boga,fr_boynuz,fx_sarsinti,mu_savas,un_demir}',    'kt_demir'),
  ('ejder',   '{av_ejder,fr_ejder,fx_alev,mu_ejder,un_ejder}',        'kt_ejder'),
  ('fetih',   '{av_kaplan,fr_fatih,fx_kilic,mu_mehter,un_fatih}',     'kt_fetih'),
  ('anka',    '{av_anka,fr_anka,fx_anka,mu_anka,un_anka}',            'kt_anka')
on conflict (id) do update set items = excluded.items, reward = excluded.reward;

-- 3) Tamamlanan setin kartı ve rozeti
create or replace function public.shop_set_check(u uuid) returns text
language plpgsql security definer set search_path = public as $$
declare own text[]; s record; r text;
begin
  select owned into own from public.wallet where id = u for update;
  for s in select * from public.shop_sets order by id loop
    if s.items <@ own then
      if not s.reward = any(own) then own := array_append(own, s.reward); r := s.reward; end if;
      insert into public.badges(uid, code, season) values (u, 'set_' || s.id, 0) on conflict do nothing;
    end if;
  end loop;
  if r is not null then update public.wallet set owned = own, updated_at = now() where id = u; end if;
  return r;
end $$;
revoke all on function public.shop_set_check(uuid) from public, anon, authenticated;

-- 4) Rozet ödülleri: v292'deki on sekiz rozet aynı, on set rozeti eklendi
create or replace function public.badge_prizes() returns table(code text, gold int, xp int)
language sql immutable set search_path = public as $$
  values
    ('ilk_oyun',        20,   25), ('ilk_zafer',       30,   50),
    ('g10',             75,  100), ('g50',            200,  300), ('g100',           400,  600),
    ('o25',             75,  100), ('o100',           250,  400),
    ('seri3',           50,   75), ('seri5',          125,  150),
    ('bronz',           50,   50), ('gumus',           75,  150), ('altin',          125,  250),
    ('elmas',          200,  400), ('efsane',         300,  600),
    ('sezon_katilim',   50,  100), ('sezon_top10',    150,  250),
    ('sezon_top3',     250,  400), ('sezon_sampiyon', 500,  750),
    ('set_firtina',    130,  200), ('set_kutup',      135,  200), ('set_deniz',      145,  225),
    ('set_demir',      145,  225), ('set_gece',       145,  225), ('set_altin',      165,  250),
    ('set_ejder',      170,  250), ('set_col',        175,  250), ('set_fetih',      225,  350),
    ('set_anka',       325,  500)
$$;
revoke all on function public.badge_prizes() from public, anon, authenticated;

-- 5) Set Kartı takılabilir ('kt' alanı) ve diğer oyunculara get_looks ile gider
create or replace function public.set_equipped(slot text, item text) returns void
language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if slot not in ('rc', 'bay', 'fx', 'mu', 'un', 'kt') then raise exception 'Geçersiz alan'; end if;
  if item is not null and item <> '' and item not like slot || '\_%' then raise exception 'Geçersiz ürün'; end if;
  if item is not null and item <> '' and not public.is_admin_eff()
     and not exists (select 1 from public.wallet where id = auth.uid() and item = any(owned)) then
    raise exception 'Bu ürün sana ait değil';
  end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  update public.wallet set equipped = case when item is null or item = '' then equipped - slot else equipped || jsonb_build_object(slot, item) end, updated_at = now()
    where id = auth.uid();
end $$;
revoke all on function public.set_equipped(text, text) from public, anon;
grant execute on function public.set_equipped(text, text) to authenticated;

drop function if exists public.get_looks(uuid[]);
create function public.get_looks(ids uuid[])
returns table(id uuid, avatar smallint, photo text, frame text, fx text, un text, kt text)
language sql stable security definer set search_path = public as $$
  select u.id, l.avatar, l.photo, l.frame, w.equipped->>'fx', w.equipped->>'un', w.equipped->>'kt'
  from unnest(ids) as u(id)
  left join public.profile_looks l on l.id = u.id
  left join public.wallet w on w.id = u.id
  where auth.uid() is not null
  limit 200
$$;
revoke all on function public.get_looks(uuid[]) from public, anon;
grant execute on function public.get_looks(uuid[]) to authenticated;
commit;

-- Kontrol: 10, 10, 28, 0 olmalı
select (select count(*) from public.shop_items where id in ('fr_sultan','fr_kutup','fr_firtina','fr_okyanus','fr_ay','fr_firavun','fr_boynuz','fr_ejder','fr_fatih','fr_anka')) as cerceve,
       (select count(*) from public.shop_sets where reward = 'kt_' || id) as set_karti,
       (select count(*) from public.badge_prizes()) as rozet_odulu,
       (select count(*) from public.shop_sets s, unnest(s.items) x where not exists (select 1 from public.shop_items i where i.id = x)) as eksik_urun;
