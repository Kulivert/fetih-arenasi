-- v288: Kupa raporu, seri ödülü ve maç ödülü için sunucu kontrolleri (19 Aralık 2026)
-- ÖNCE oyunun v5.31 sürümü yayında olmalı: maç kimliğini maç başında üreten ve katılım kaydı gönderen sürüm.
-- Daha eski sürümle oynanan online maçlar bu dosyadan sonra kupa vermez.
--
-- Yapılanlar:
--   * Katılım kaydı (match_join): her oyuncu maç başında kendi cihazından "bu maçtayım" kaydı ve gördüğü
--     oyuncu listesini bırakır. Kupa raporu yalnızca listedeki her gerçek oyuncunun kaydı varsa ve her birinin
--     kendi gördüğü liste rapordaki oyuncuları içeriyorsa uygulanır. Oynanmamış bir maçla başkasının kupası düşürülemez.
--   * 2v2: sonucun uygulanması için iki takımdan da en az bir oyuncu aynı raporu vermiş olmalı.
--     Bir takımın tamamı ayrıldıysa kupa değişmez.
--   * Günlük kupa kazancı en fazla 300 (kayıplar sınırsız). Sınıra takılan maç sonucu "capped" olarak işaretlenir.
--   * Seri ödülü (3/7/14/30 gün) şimdiye kadar hiç verilemiyordu: streak_claim her ödülde "column reference n is
--     ambiguous" hatası veriyordu (v273'ten beri). Düzeltildi. Ayrıca sunucu artık oynanan günleri kaydeder ve
--     ödülden önce bakar. En fazla bir gün eksik olabilir (gece yarısı ve bağlantı kopması payı), en az bir
--     oynanmış gün gerekir. Kayıt bu dosyanın çalıştırıldığı gün başlar; önceki günler sorulmaz.
--   * Maç altını ve TP'si: iki talep arasında en az 2 dakika.
--   * touch_seen artık hesabın durumunu da döndürür; oyun ayrıca engel kontrolü yapmaz.
-- Tekrar çalıştırmak güvenlidir.

begin;

create table if not exists public.match_joins (
  mid text not null,
  uid uuid not null references auth.users(id) on delete cascade,
  ids uuid[] not null,
  at timestamptz not null default now(),
  primary key (mid, uid)
);
create index if not exists match_joins_uid_at on public.match_joins (uid, at);
create index if not exists match_joins_at on public.match_joins (at);
alter table public.match_joins enable row level security;
revoke all on table public.match_joins from anon, authenticated;

create table if not exists public.cup_daily (
  uid uuid not null references auth.users(id) on delete cascade,
  day date not null,
  gain int not null default 0,
  primary key (uid, day)
);
alter table public.cup_daily enable row level security;
revoke all on table public.cup_daily from anon, authenticated;

create table if not exists public.play_days (
  uid uuid not null references auth.users(id) on delete cascade,
  day date not null,
  primary key (uid, day)
);
alter table public.play_days enable row level security;
revoke all on table public.play_days from anon, authenticated;

create table if not exists public.server_flags (
  k text primary key,
  d date not null
);
alter table public.server_flags enable row level security;
revoke all on table public.server_flags from anon, authenticated;
insert into public.server_flags(k, d) values ('play_days_from', (now() at time zone 'Europe/Istanbul')::date)
  on conflict (k) do nothing;

alter table public.match_players add column if not exists capped boolean not null default false;
alter table public.wallet        add column if not exists match_at timestamptz;
alter table public.player_xp     add column if not exists match_at timestamptz;


create or replace function public.match_join(mid text, ids jsonb)
returns void
language plpgsql
security definer
set search_path to 'public'
as $function$
declare
  me uuid := auth.uid();
  hs uuid[] := '{}'; x jsonb; u uuid; i int; n int;
begin
  if me is null then raise exception 'giris'; end if;
  if mid is null or char_length(mid) < 8 or char_length(mid) > 40 then raise exception 'mid'; end if;
  if jsonb_typeof(ids) <> 'array' or jsonb_array_length(ids) not in (3, 4) then raise exception 'ids'; end if;
  for i in 0..jsonb_array_length(ids) - 1 loop
    x := ids -> i;
    if jsonb_typeof(x) = 'string' then
      u := (x #>> '{}')::uuid;
      if not (u = any(hs)) then hs := hs || u; end if;
    elsif jsonb_typeof(x) <> 'null' then raise exception 'ids'; end if;
  end loop;
  if coalesce(array_length(hs, 1), 0) < 2 or not (me = any(hs)) then return; end if;
  select count(*) into n from public.match_joins j where j.uid = me and j.at > now() - interval '10 minutes';
  if n >= 20 then return; end if;
  insert into public.match_joins(mid, uid, ids) values (match_join.mid, me, hs) on conflict do nothing;
  if random() < 0.02 then delete from public.match_joins j where j.at < now() - interval '3 days'; end if;
end $function$;


create or replace function public.report_match(mid text, ids jsonb, gone jsonb default '[]'::jsonb)
returns jsonb
language plpgsql
security definer
set search_path to 'public'
as $function$
declare
  me uuid := auth.uid();
  hs uuid[] := '{}'; x jsonb; u uuid; i int;
  gl uuid[] := '{}'; pay jsonb; agree int; h int; tdy date; hk text;
  lock_n int; cp public.player_stats; d int; b int; place int; lf boolean;
  nb text[]; code text; lim boolean; bef int; cap boolean; gn int;
begin
  if me is null then raise exception 'giris'; end if;
  if mid is null or char_length(mid) < 8 or char_length(mid) > 40 then raise exception 'mid'; end if;
  if jsonb_typeof(ids) <> 'array' or jsonb_array_length(ids) <> 3 then raise exception 'ids'; end if;
  for i in 0..2 loop
    x := ids -> i;
    if jsonb_typeof(x) = 'string' then
      u := (x #>> '{}')::uuid;
      if u = any(hs) then raise exception 'ids'; end if;
      hs := hs || u;
    elsif jsonb_typeof(x) <> 'null' then raise exception 'ids'; end if;
  end loop;
  h := coalesce(array_length(hs, 1), 0);
  if h < 2 or not (me = any(hs)) then raise exception 'ids'; end if;
  if jsonb_typeof(gone) = 'array' then
    for x in select * from jsonb_array_elements(gone) loop
      u := (x #>> '{}')::uuid;
      if u = any(hs) and not (u = any(gl)) then gl := gl || u; end if;
    end loop;
  end if;
  pay := jsonb_build_object('ids', ids, 'gone', coalesce((select jsonb_agg(g order by g) from unnest(gl) g), '[]'::jsonb));
  perform pg_advisory_xact_lock(hashtext(mid));   -- aynı maçın bildirimleri sırayla işlenir
  insert into public.match_reports(mid, reporter, payload) values (mid, me, pay)
    on conflict on constraint match_reports_pkey do update set payload = excluded.payload;
  if exists (select 1 from public.match_results r where r.mid = report_match.mid) then
    return jsonb_build_object('applied', true);
  end if;
  select count(*) into agree from public.match_reports r where r.mid = report_match.mid and r.payload = pay;
  if agree < 2 then return jsonb_build_object('applied', false); end if;
  if exists (select 1 from unnest(hs) t(p)
              where not exists (select 1 from public.match_joins j
                                 where j.mid = report_match.mid and j.uid = t.p and hs <@ j.ids)) then
    return jsonb_build_object('applied', false, 'why', 'katilim');
  end if;

  select string_agg(g::text, ',' order by g::text) into hk from unnest(hs) g;
  select count(*) into lock_n from public.match_results r
   where r.hset = hk and r.applied_at > now() - interval '24 hours';
  lim := lock_n >= 6;   -- aynı oyuncular arasında 24 saatte en fazla 6 maç kupa verir
  insert into public.match_results(mid, hset, ids) values (mid, hk, ids);
  tdy := (now() at time zone 'Europe/Istanbul')::date;

  for i in 0..2 loop
    x := ids -> i;
    continue when jsonb_typeof(x) <> 'string';
    u := (x #>> '{}')::uuid; place := i; lf := u = any(gl); b := 0; cap := false;
    cp := public.touch_stat(u); bef := cp.cups;
    if lim then d := 0;
    elsif lf then d := case when h = 3 then -20 else -10 end;
    else d := case place when 0 then (case when h = 3 then 25 else 15 end)
                         when 1 then 0
                         else (case when h = 3 then -20 else -10 end) end;
    end if;
    if not lim and place = 0 and not lf then
      cp.streak := cp.streak + 1;
      if cp.streak >= 5 then b := b + 10; elsif cp.streak >= 3 then b := b + 5; end if;
      if cp.last_win_day is distinct from tdy then b := b + 10; cp.last_win_day := tdy; end if;
      cp.wins := cp.wins + 1; cp.total_wins := cp.total_wins + 1;
      cp.best_streak := greatest(cp.best_streak, cp.streak);
    elsif not lim then
      cp.streak := 0;
    end if;
    cp.games := cp.games + 1; cp.total_games := cp.total_games + 1;
    d := d + b;
    if d > 0 then
      insert into public.cup_daily(uid, day) values (u, tdy) on conflict do nothing;
      select c.gain into gn from public.cup_daily c where c.uid = u and c.day = tdy for update;
      if d > greatest(0, 300 - gn) then d := greatest(0, 300 - gn); b := least(b, d); cap := true; end if;
      update public.cup_daily c set gain = c.gain + d where c.uid = u and c.day = tdy;
    end if;
    update public.player_stats set
      cups = greatest(0, cp.cups + d), wins = cp.wins, games = cp.games, streak = cp.streak,
      best_streak = cp.best_streak, last_win_day = cp.last_win_day, total_games = cp.total_games,
      total_wins = cp.total_wins, best_cups = greatest(cp.best_cups, greatest(0, cp.cups + d))
     where uid = u returning * into cp;

    nb := '{}';
    for code in select c from (values
        ('ilk_oyun', cp.total_games >= 1), ('ilk_zafer', cp.total_wins >= 1),
        ('g10', cp.total_wins >= 10), ('g50', cp.total_wins >= 50), ('g100', cp.total_wins >= 100),
        ('o25', cp.total_games >= 25), ('o100', cp.total_games >= 100),
        ('seri3', cp.best_streak >= 3), ('seri5', cp.best_streak >= 5),
        ('bronz', cp.best_cups >= 1100), ('gumus', cp.best_cups >= 1250), ('altin', cp.best_cups >= 1400),
        ('elmas', cp.best_cups >= 1600), ('efsane', cp.best_cups >= 1800)
      ) t(c, ok) where ok loop
      insert into public.badges(uid, code, season) values (u, code, 0) on conflict do nothing;
      if found then nb := nb || code; end if;
    end loop;
    insert into public.match_players(mid, uid, place, delta, bonus, cups_before, cups_after, streak, left_game, new_badges, capped)
      values (mid, u, place, d, b, bef, cp.cups, cp.streak, lf, nb, cap);
  end loop;
  if random() < 0.01 then delete from public.cup_daily c where c.day < tdy - 7; end if;
  return jsonb_build_object('applied', true);
end $function$;


create or replace function public.report_match4(mid text, ids jsonb, gone jsonb default '[]'::jsonb)
returns jsonb
language plpgsql
security definer
set search_path to 'public'
as $function$
declare
  me uuid := auth.uid();
  hs uuid[] := '{}'; x jsonb; u uuid; i int;
  gl uuid[] := '{}'; pay jsonb; aw int; al int; tdy date; hk text;
  lock_n int; cp public.player_stats; d int; b int; place int; lf boolean;
  nb text[]; code text; lim boolean; bef int; cap boolean; gn int;
begin
  if me is null then raise exception 'giris'; end if;
  if mid is null or char_length(mid) < 8 or char_length(mid) > 40 then raise exception 'mid'; end if;
  if jsonb_typeof(ids) <> 'array' or jsonb_array_length(ids) <> 4 then raise exception 'ids'; end if;
  for i in 0..3 loop
    x := ids -> i;
    if jsonb_typeof(x) <> 'string' then raise exception 'ids'; end if;
    u := (x #>> '{}')::uuid;
    if u = any(hs) then raise exception 'ids'; end if;
    hs := hs || u;
  end loop;
  if not (me = any(hs)) then raise exception 'ids'; end if;
  if jsonb_typeof(gone) = 'array' then
    for x in select * from jsonb_array_elements(gone) loop
      u := (x #>> '{}')::uuid;
      if u = any(hs) and not (u = any(gl)) then gl := gl || u; end if;
    end loop;
  end if;
  pay := jsonb_build_object('ids', ids, 'gone', coalesce((select jsonb_agg(g order by g) from unnest(gl) g), '[]'::jsonb));
  perform pg_advisory_xact_lock(hashtext(mid));
  insert into public.match_reports(mid, reporter, payload) values (mid, me, pay)
    on conflict on constraint match_reports_pkey do update set payload = excluded.payload;
  if exists (select 1 from public.match_results r where r.mid = report_match4.mid) then
    return jsonb_build_object('applied', true);
  end if;
  select count(*) filter (where r.reporter = any(hs[1:2])), count(*) filter (where r.reporter = any(hs[3:4]))
    into aw, al
    from public.match_reports r where r.mid = report_match4.mid and r.payload = pay;
  if aw < 1 or al < 1 then return jsonb_build_object('applied', false); end if;
  if exists (select 1 from unnest(hs) t(p)
              where not exists (select 1 from public.match_joins j
                                 where j.mid = report_match4.mid and j.uid = t.p and hs <@ j.ids)) then
    return jsonb_build_object('applied', false, 'why', 'katilim');
  end if;

  select string_agg(g::text, ',' order by g::text) into hk from unnest(hs) g;
  select count(*) into lock_n from public.match_results r
   where r.hset = hk and r.applied_at > now() - interval '24 hours';
  lim := lock_n >= 6;   -- aynı 4 oyuncu arasında 24 saatte en fazla 6 maç kupa verir
  insert into public.match_results(mid, hset, ids) values (mid, hk, ids);
  tdy := (now() at time zone 'Europe/Istanbul')::date;

  for i in 0..3 loop
    x := ids -> i;
    u := (x #>> '{}')::uuid; place := case when i < 2 then 0 else 2 end; lf := u = any(gl); b := 0; cap := false;
    cp := public.touch_stat(u); bef := cp.cups;
    if lim then d := 0;
    elsif lf then d := -15;
    elsif place = 0 then d := 20;
    else d := -15;
    end if;
    if not lim and place = 0 and not lf then
      cp.streak := cp.streak + 1;
      if cp.streak >= 5 then b := b + 10; elsif cp.streak >= 3 then b := b + 5; end if;
      if cp.last_win_day is distinct from tdy then b := b + 10; cp.last_win_day := tdy; end if;
      cp.wins := cp.wins + 1; cp.total_wins := cp.total_wins + 1;
      cp.best_streak := greatest(cp.best_streak, cp.streak);
    elsif not lim then
      cp.streak := 0;
    end if;
    cp.games := cp.games + 1; cp.total_games := cp.total_games + 1;
    d := d + b;
    if d > 0 then
      insert into public.cup_daily(uid, day) values (u, tdy) on conflict do nothing;
      select c.gain into gn from public.cup_daily c where c.uid = u and c.day = tdy for update;
      if d > greatest(0, 300 - gn) then d := greatest(0, 300 - gn); b := least(b, d); cap := true; end if;
      update public.cup_daily c set gain = c.gain + d where c.uid = u and c.day = tdy;
    end if;
    update public.player_stats set
      cups = greatest(0, cp.cups + d), wins = cp.wins, games = cp.games, streak = cp.streak,
      best_streak = cp.best_streak, last_win_day = cp.last_win_day, total_games = cp.total_games,
      total_wins = cp.total_wins, best_cups = greatest(cp.best_cups, greatest(0, cp.cups + d))
     where uid = u returning * into cp;

    nb := '{}';
    for code in select c from (values
        ('ilk_oyun', cp.total_games >= 1), ('ilk_zafer', cp.total_wins >= 1),
        ('g10', cp.total_wins >= 10), ('g50', cp.total_wins >= 50), ('g100', cp.total_wins >= 100),
        ('o25', cp.total_games >= 25), ('o100', cp.total_games >= 100),
        ('seri3', cp.best_streak >= 3), ('seri5', cp.best_streak >= 5),
        ('bronz', cp.best_cups >= 1100), ('gumus', cp.best_cups >= 1250), ('altin', cp.best_cups >= 1400),
        ('elmas', cp.best_cups >= 1600), ('efsane', cp.best_cups >= 1800)
      ) t(c, ok) where ok loop
      insert into public.badges(uid, code, season) values (u, code, 0) on conflict do nothing;
      if found then nb := nb || code; end if;
    end loop;
    insert into public.match_players(mid, uid, place, delta, bonus, cups_before, cups_after, streak, left_game, new_badges, capped)
      values (mid, u, place, d, b, bef, cp.cups, cp.streak, lf, nb, cap);
  end loop;
  if random() < 0.01 then delete from public.cup_daily c where c.day < tdy - 7; end if;
  return jsonb_build_object('applied', true);
end $function$;


create or replace function public.match_result(mid text)
returns jsonb
language sql
stable security definer
set search_path to 'public'
as $function$
  select jsonb_build_object('place', p.place, 'delta', p.delta, 'bonus', p.bonus, 'before', p.cups_before,
         'cups', p.cups_after, 'streak', p.streak, 'left', p.left_game, 'badges', to_jsonb(p.new_badges),
         'tier', public.tier_of(p.cups_after), 'tier0', public.tier_of(p.cups_before), 'capped', p.capped)
    from public.match_players p where p.mid = match_result.mid and p.uid = auth.uid();
$function$;


create or replace function public.gold_earn(kind text, amt integer, k text default null::text)
returns json
language plpgsql
security definer
set search_path to 'public'
as $function$
declare w public.wallet; mx int; v_add int; today date := (now() at time zone 'Europe/Istanbul')::date;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  mx := case kind when 'match' then 70 when 'task' then 30 when 'tier' then 300 else 0 end;
  if mx = 0 or amt is null or amt <= 0 then raise exception 'Geçersiz istek'; end if;
  if kind in ('task', 'tier') and k is null then raise exception 'Geçersiz istek'; end if;
  if kind = 'tier' then
    amt := case k when 't:bronz' then 50 when 't:gumus' then 100 when 't:altin' then 150
                  when 't:elmas' then 200 when 't:efsane' then 250 else 0 end;
    if amt = 0 then raise exception 'Geçersiz istek'; end if;
  end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid() for update;
  if kind = 'match' then
    insert into public.play_days(uid, day) values (auth.uid(), today) on conflict do nothing;
    if w.match_at is not null and now() - w.match_at < interval '2 minutes' then
      return json_build_object('gold', w.gold, 'added', 0, 'wait', true);
    end if;
  end if;
  if w.day is distinct from today then w.day := today; w.earned_today := 0; w.task_today := 0; end if;
  v_add := least(amt, mx);
  if k is not null then
    insert into public.wallet_log(uid, key) values (auth.uid(), left(k, 60)) on conflict do nothing;
    if not found then return json_build_object('gold', w.gold, 'added', 0, 'dup', true); end if;
  end if;
  if kind = 'match' then
    v_add := least(v_add, greatest(0, 400 - w.earned_today));
    w.earned_today := w.earned_today + v_add;
    w.match_at := now();
  elsif kind = 'task' then
    v_add := least(v_add, greatest(0, 50 - w.task_today));
    w.task_today := w.task_today + v_add;
  end if;
  w.gold := w.gold + v_add;
  update public.wallet set gold = w.gold, day = w.day, earned_today = w.earned_today, task_today = w.task_today,
    match_at = w.match_at, updated_at = now() where id = auth.uid();
  return json_build_object('gold', w.gold, 'added', v_add, 'capped', (kind = 'match' and v_add = 0));
end $function$;


create or replace function public.xp_earn(kind text, amt integer, k text default null::text)
returns json
language plpgsql
security definer
set search_path to 'public'
as $function$
declare p public.player_xp; mx int; v_add int; l0 int; l1 int; i int; reward int := 0;
  today date := (now() at time zone 'Europe/Istanbul')::date;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  mx := case kind when 'match' then 120 when 'task' then 80 else 0 end;
  if mx = 0 or amt is null or amt <= 0 then raise exception 'Geçersiz istek'; end if;
  if kind = 'task' and k is null then raise exception 'Geçersiz istek'; end if;
  insert into public.player_xp(id) values (auth.uid()) on conflict (id) do nothing;
  select * into p from public.player_xp where id = auth.uid() for update;
  l0 := public.xp_level(p.xp);
  if public.is_admin_eff() then
    return json_build_object('xp', p.xp, 'level', l0, 'added', 0, 'frozen', true);
  end if;
  if kind = 'match' and p.match_at is not null and now() - p.match_at < interval '2 minutes' then
    return json_build_object('xp', p.xp, 'level', l0, 'added', 0, 'wait', true);
  end if;
  if k is not null then
    insert into public.wallet_log(uid, key) values (auth.uid(), left('xp:' || k, 60)) on conflict do nothing;
    if not found then return json_build_object('xp', p.xp, 'level', l0, 'added', 0, 'dup', true); end if;
  end if;
  if p.day is distinct from today then p.day := today; p.xp_today := 0; p.task_today := 0; end if;
  v_add := least(amt, mx);
  if kind = 'match' then
    v_add := least(v_add, greatest(0, 1000 - p.xp_today));
    p.xp_today := p.xp_today + v_add;
    p.match_at := now();
  else
    v_add := least(v_add, greatest(0, 125 - p.task_today));
    p.task_today := p.task_today + v_add;
  end if;
  p.xp := p.xp + v_add;
  l1 := public.xp_level(p.xp);
  if l1 > p.lvl_paid then
    for i in (p.lvl_paid + 1)..l1 loop
      reward := reward + case when i % 5 = 0 then 100 else 25 end;
    end loop;
    insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
    update public.wallet set gold = gold + reward, updated_at = now() where id = auth.uid();
    p.lvl_paid := l1;
  end if;
  update public.player_xp set xp = p.xp, lvl_paid = p.lvl_paid, day = p.day, xp_today = p.xp_today,
    task_today = p.task_today, match_at = p.match_at, updated_at = now() where id = auth.uid();
  return json_build_object('xp', p.xp, 'level', l1, 'added', v_add, 'up', l1 > l0, 'reward', reward,
    'gold', (select gold from public.wallet where id = auth.uid()), 'capped', (kind = 'match' and v_add = 0));
end $function$;


create or replace function public.streak_claim(n integer)
returns json
language plpgsql
security definer
set search_path to 'public'
as $function$
declare
  w public.wallet;
  today date := (now() at time zone 'Europe/Istanbul')::date;
  v_add int; prev date; v_from date; need int; have int;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  v_add := case n when 3 then 50 when 7 then 120 when 14 then 300 when 30 then 700 else 0 end;
  if v_add = 0 then raise exception 'Geçersiz istek'; end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid() for update;
  select last_day into prev from public.streak_claims where uid = auth.uid() and streak_claims.n = streak_claim.n;
  if prev is not null and today - prev < n then
    return json_build_object('gold', w.gold, 'added', 0, 'dup', true);
  end if;
  select f.d into v_from from public.server_flags f where f.k = 'play_days_from';
  v_from := greatest(today - (n - 1), coalesce(v_from, today));
  need := today - v_from + 1;
  select count(*) into have from public.play_days pd where pd.uid = auth.uid() and pd.day between v_from and today;
  if have < greatest(1, need - 1) then
    return json_build_object('gold', w.gold, 'added', 0, 'unverified', true);
  end if;
  update public.streak_claims sc set last_day = today where sc.uid = auth.uid() and sc.n = streak_claim.n;
  if not found then
    insert into public.streak_claims(uid, n, last_day) values (auth.uid(), streak_claim.n, today);
  end if;
  update public.wallet set gold = gold + v_add, updated_at = now() where id = auth.uid() returning * into w;
  return json_build_object('gold', w.gold, 'added', v_add, 'n', n);
end $function$;


drop function if exists public.touch_seen();
create function public.touch_seen()
returns json
language plpgsql
security definer
set search_path to 'public'
as $function$
declare st text;
begin
  if auth.uid() is null then return null; end if;
  update public.profiles set last_seen = now() where id = auth.uid() returning status into st;
  if not found then return json_build_object('gone', true); end if;
  return json_build_object('s', st);
end $function$;


revoke all on function public.match_join(text, jsonb) from public, anon;
grant execute on function public.match_join(text, jsonb) to authenticated;
revoke all on function public.report_match(text, jsonb, jsonb) from public, anon;
grant execute on function public.report_match(text, jsonb, jsonb) to authenticated;
revoke all on function public.report_match4(text, jsonb, jsonb) from public, anon;
grant execute on function public.report_match4(text, jsonb, jsonb) to authenticated;
revoke all on function public.match_result(text) from public, anon;
grant execute on function public.match_result(text) to authenticated;
revoke all on function public.gold_earn(text, int, text) from public, anon;
grant execute on function public.gold_earn(text, int, text) to authenticated;
revoke all on function public.xp_earn(text, int, text) from public, anon;
grant execute on function public.xp_earn(text, int, text) to authenticated;
revoke all on function public.streak_claim(int) from public, anon;
grant execute on function public.streak_claim(int) to authenticated;
revoke all on function public.touch_seen() from public, anon;
grant execute on function public.touch_seen() to authenticated;

commit;
