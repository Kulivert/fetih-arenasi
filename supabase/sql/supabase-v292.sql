-- v292: Başarım (rozet) ödülleri: altın ve TP (21 Aralık 2026)
--   * Her rozetin değerine göre sabit altın ve TP ödülü var; tutarlar yalnızca burada durur, oyun buradan okur.
--   * Oyuncu ödülü Kariyer ekranında "Ödülü Al" ile alır; her rozet (sezon rozetlerinde her sezon) bir kez öder.
--   * Rozet gerçekten kazanılmış olmalı (badges tablosu); istemciden tutar kabul edilmez.
--   * Önceden kazanılmış rozetlerin ödülü de alınabilir.
--   * Lig atlayınca otomatik verilen altın (gold_earn 'tier') değişmedi, bu ödül ondan ayrıdır.
-- Tekrar çalıştırmak güvenlidir.

create table if not exists public.badge_claims (
  uid    uuid not null references auth.users(id) on delete cascade,
  code   text not null,
  season int  not null default 0,
  gold   int  not null,
  xp     int  not null,
  at     timestamptz not null default now(),
  primary key (uid, code, season)
);
alter table public.badge_claims enable row level security;
revoke all on public.badge_claims from anon, authenticated;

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
    ('sezon_top3',     250,  400), ('sezon_sampiyon', 500,  750)
$$;
revoke all on function public.badge_prizes() from public, anon, authenticated;

-- Ödül listesi ve oyuncunun aldıkları
create or replace function public.badge_rewards() returns json
language sql stable security definer set search_path = public as $$
  select case when auth.uid() is null then null else json_build_object(
    'prizes', (select json_object_agg(p.code, json_build_array(p.gold, p.xp)) from public.badge_prizes() p),
    'claimed', coalesce((select json_agg(c.code || ':' || c.season) from public.badge_claims c where c.uid = auth.uid()), '[]'::json)
  ) end;
$$;
revoke all on function public.badge_rewards() from public, anon;
grant execute on function public.badge_rewards() to authenticated;

-- Ödül al: c boşsa bekleyen tüm ödüller, doluysa yalnızca o rozet (s: sezon, genel rozetlerde 0)
create or replace function public.claim_badges(c text default null, s int default 0) returns json
language plpgsql security definer set search_path = public as $$
declare
  me uuid := auth.uid();
  g int; x int; n int;
  p public.player_xp;
  l0 int; l1 int; i int; rw int := 0;
begin
  if me is null then raise exception 'Giriş gerekli'; end if;
  -- Yönetici modunda cüzdan dondurulmuştur; ödül boşa gitmesin diye kaydı da yazılmaz
  if public.is_admin_eff() then return json_build_object('frozen', true, 'n', 0, 'added', 0, 'xp_added', 0); end if;

  with yeni as (
    insert into public.badge_claims(uid, code, season, gold, xp)
    select b.uid, b.code, coalesce(b.season, 0), pr.gold, pr.xp
      from public.badges b join public.badge_prizes() pr on pr.code = b.code
     where b.uid = me and (c is null or (b.code = c and coalesce(b.season, 0) = coalesce(s, 0)))
    on conflict do nothing
    returning badge_claims.gold, badge_claims.xp)
  select coalesce(sum(yeni.gold), 0), coalesce(sum(yeni.xp), 0), count(*) into g, x, n from yeni;

  insert into public.player_xp(id) values (me) on conflict (id) do nothing;
  insert into public.wallet(id) values (me) on conflict (id) do nothing;
  select * into p from public.player_xp where id = me for update;
  l0 := public.xp_level(p.xp);
  l1 := l0;
  if n > 0 then
    l1 := public.xp_level(p.xp + x);
    for i in (p.lvl_paid + 1)..l1 loop
      rw := rw + case when i % 5 = 0 then 100 else 25 end;
    end loop;
    update public.player_xp set xp = p.xp + x, lvl_paid = greatest(p.lvl_paid, l1), updated_at = now() where id = me;
    update public.wallet set gold = gold + g + rw, updated_at = now() where id = me;
  end if;
  return json_build_object('n', n, 'added', g, 'xp_added', x, 'xp', p.xp + x, 'level', l1, 'up', l1 > l0, 'reward', rw,
    'gold', (select w.gold from public.wallet w where w.id = me));
end $$;
revoke all on function public.claim_badges(text, int) from public, anon;
grant execute on function public.claim_badges(text, int) to authenticated;

-- Kontrol: 18 ödül satırı ve oyuncuların bekleyen ödülleri
select (select count(*) from public.badge_prizes()) as odul_sayisi,
       (select count(*) from public.badges b join public.badge_prizes() pr on pr.code = b.code) as kazanilmis_rozet,
       (select coalesce(sum(pr.gold), 0) from public.badges b join public.badge_prizes() pr on pr.code = b.code) as bekleyen_altin,
       (select string_agg(distinct b.code, ', ') from public.badges b
         where not exists (select 1 from public.badge_prizes() pr where pr.code = b.code)) as odulsuz_rozet;
