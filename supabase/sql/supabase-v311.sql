-- Fetih Arenası v311 – maç sonucunun iç tutarlılığı ve kupada çelişki denetimi (28 Aralık 2026)
--
-- NE ZAMAN: v308'den sonra herhangi bir an. Yayındaki oyunla (v7.10) uyumludur, oyundan önce ya da sonra çalıştırılabilir.
-- NE YAPAR:
--   1. Oyun kurallarıyla bağdaşmayan maç sonucuna ödül verilmez (nedeni match_tickets.red sütununda durur).
--   2. Doğru, fetih ve düello sayılarının üst sınırı gerçek maç ölçümlerine göre belirlenir.
--   3. Katılım kaydına maçın türü (3 kişilik ya da Takım Savaşı) yazılır, ödül ve kupa bununla karşılaştırılır.
--   4. Oyuncuların bildirdiği sonuçlar birbiriyle çelişiyorsa o maçta kupa kimseye yazılmaz.
-- NE YAPMAZ: Ödül miktarları, tek kullanımlık bilet, 150 saniye şartı, günlük altın, TP ve kupa sınırları aynı kalır.
--   Kimsenin altınına, TP'sine, kupasına dokunmaz.
-- Yeniden çalıştırılabilir. Hata çıkarsa hiçbir satırı uygulanmaz.

begin;

do $$ begin
  if to_regprocedure('public.mac_ode(uuid,uuid,jsonb,timestamptz)') is null then
    raise exception 'Önce supabase-v308.sql çalıştırılmalı';
  end if;
end $$;

alter table public.match_joins add column if not exists n smallint;       -- 3: 3 kişilik, 4: Takım Savaşı (eski kayıtta boş)
alter table public.match_tickets add column if not exists red text;       -- ödül verilmeyen sonucun nedeni

-- ---------------------------------------------------------------- katılım kaydı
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
  insert into public.match_joins(mid, uid, ids, n) values (match_join.mid, me, hs, jsonb_array_length(match_join.ids)) on conflict do nothing;
  if random() < 0.02 then delete from public.match_joins j where j.at < now() - interval '3 days'; end if;
end $function$;

-- ---------------------------------------------------------------- maç ödülü
create or replace function public.mac_ode(me uuid, t uuid, r jsonb, biti timestamptz)
returns json
language plpgsql
security definer
set search_path to 'public'
as $function$
declare
  k public.match_tickets; w public.wallet; p public.player_xp;
  today date := (now() at time zone 'Europe/Istanbul')::date;
  prev timestamptz; m4 boolean; el boolean; onl boolean; place int; v_rg int; v_fe int; v_ok int; v_dw int; v_d date; son int;
  g int; x int := 0; xm int; l0 int; l1 int; i int; reward int := 0; nd int; tn int := 0; tg int := 0; tx int := 0; ta boolean := false;
  v_es uuid; a_g int; a_w int; a_ok int; a_rg int; a_dw int; v_res json; adm boolean; eski boolean;
  jd uuid[]; jn int; neden text; p0 int; rg0 int; ok0 int; fe0 int; dw0 int;
begin
  if me is null then raise exception 'giris'; end if;
  if t is null or r is null or jsonb_typeof(r) <> 'object' then raise exception 'Geçersiz istek'; end if;
  insert into public.wallet(id) values (me) on conflict (id) do nothing;
  insert into public.player_xp(id) values (me) on conflict (id) do nothing;
  select * into w from public.wallet where id = me for update;      -- aynı oyuncunun istekleri sırayla işlenir
  select * into p from public.player_xp where id = me for update;
  select * into k from public.match_tickets mt where mt.id = t and mt.uid = me;
  if not found then return json_build_object('gold', w.gold, 'added', 0, 'xp', p.xp, 'why', 'yok'); end if;
  if k.done is not null then return (k.res::jsonb || '{"dup":true}'::jsonb)::json; end if;
  if k.at < now() - interval '12 hours' then return json_build_object('gold', w.gold, 'added', 0, 'xp', p.xp, 'why', 'gec'); end if;
  -- süre, bu biletin başlangıcı ile oyuncunun son ödül aldığı andan hangisi sonraysa oradan sayılır: maçlar üst üste binemez
  select max(mt.done) into prev from public.match_tickets mt where mt.uid = me and mt.done is not null and mt.done <= biti;
  son := extract(epoch from biti - greatest(k.at, coalesce(prev, k.at)))::int;
  if exists (select 1 from public.match_tickets mt where mt.uid = me and mt.done > biti and mt.at < biti) then son := 0; end if;
  if son < 150 then return json_build_object('gold', w.gold, 'added', 0, 'xp', p.xp, 'why', 'erken'); end if;

  m4 := coalesce((r ->> 'm4')::boolean, false);
  el := not m4 and coalesce((r ->> 'el')::boolean, false);   -- Takım Savaşı'nda elenen oyuncu takımının sonucunu alır
  p0 := coalesce((r ->> 'place')::int, 3);
  rg0 := greatest(0, coalesce((r ->> 'rg')::int, 0));
  ok0 := greatest(0, coalesce((r ->> 'ok')::int, 0));
  fe0 := greatest(0, coalesce((r ->> 'fe')::int, 0));
  dw0 := greatest(0, coalesce((r ->> 'dw')::int, 0));
  if k.mid is not null then select j.ids, j.n into jd, jn from public.match_joins j where j.mid = k.mid and j.uid = me; end if;

  -- Oyunun kurallarıyla bağdaşmayan sonuç: ödül verilmez, bilet kapanır, nedeni kaydedilir.
  -- Sınırlar gerçek oyun koduyla oynatılan maçlardan ölçüldü ve pay bırakıldı (ölçülen en çok: 25 doğru, 6 fetih, 17 düello)
  neden := case
    when jn is not null and (jn = 4) <> m4 then 'mod'                     -- maçın türü katılım kaydıyla uyuşmuyor
    when rg0 > (case when m4 then 22 else 18 end) then 'bolge'            -- haritadakinden çok bölge
    when not m4 and p0 <= 1 and rg0 = 0 then 'galip'                      -- 3 kişilik maçı bölgesiz kazanan olmaz
    when el and (rg0 > 0 or p0 <= 1) then 'elenen'                        -- elenen oyuncunun bölgesi kalmaz
    when ok0 > 45 or fe0 > 10 then 'sayi'                                 -- bir oyuncunun 6 hamlesi ve bir Çifte Saldırı'sı vardır
    when dw0 > ok0 or fe0 > ok0 + 2 then 'oran' end;                      -- düello ve fetih, doğru cevap olmadan olmaz
  if neden is not null then
    v_res := json_build_object('gold', w.gold, 'added', 0, 'xp', p.xp, 'why', 'tutarsiz');
    update public.match_tickets mt set done = biti, late = null, red = neden, res = v_res,
      lr = jsonb_build_object('m4', m4, 'el', el, 'place', p0, 'rg', rg0, 'ok', ok0, 'fe', fe0, 'dw', dw0, 'son', son) where mt.id = t;
    return v_res;
  end if;
  el := el or (not m4 and rg0 = 0);

  place := least(case when m4 then 2 else 3 end, greatest(1, p0));
  -- sonucu iki tarafın onayıyla yazılmış maçta kazanan o kayıttakidir
  if place = 1 and exists (select 1 from public.match_results mr where mr.mid = k.mid
      and not coalesce(me::text = (mr.ids ->> 0) or (m4 and me::text = (mr.ids ->> 1)), false)) then place := 2; end if;
  if m4 and (r ->> 'es') ~ '^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$' then
    v_es := (r ->> 'es')::uuid;
    if v_es = me or not coalesce(v_es = any(jd), false) then v_es := null; end if;   -- takım arkadaşı o maçın katılımcısı olmalı
  end if;
  v_rg := least(case when m4 then 20 else 18 end, rg0);
  v_fe := least(8, fe0);
  v_ok := least(45, son / 8, ok0);   -- ölçülen en hızlı maçta bir doğruya en az 12 saniye düştü
  v_dw := least(v_ok, dw0);
  v_d := case r ->> 'd' when to_char(today - 1, 'YYYY-MM-DD') then today - 1 when to_char(today + 1, 'YYYY-MM-DD') then today + 1 else today end;
  -- online çarpanı: başka bir gerçek oyuncu aynı maça katılmış ve iki kayıt birbirini göstermiş olmalı
  onl := jd is not null and exists (select 1 from public.match_joins j
    where j.mid = k.mid and j.uid <> me and j.uid = any(jd) and me = any(j.ids));
  adm := public.is_admin_eff();
  select today <= f.d into eski from public.server_flags f where f.k = 'eski_odul_son';

  insert into public.play_days(uid, day) values (me, today) on conflict do nothing;
  if w.day is distinct from today then w.day := today; w.earned_today := 0; w.task_today := 0; end if;
  if p.day is distinct from today then p.day := today; p.xp_today := 0; p.task_today := 0; end if;
  l0 := public.xp_level(p.xp);

  -- maç ödülü (oyundaki eski hesapla aynı)
  g := (case when m4 then array[40, 15] else array[30, 15, 8] end)[place] + least(20, v_rg * 2);
  if el then g := least(g, 8); end if;
  if onl then g := round(g * 1.5); end if;
  g := least(g, greatest(0, 400 - w.earned_today));
  w.earned_today := w.earned_today + g; w.match_at := now();
  if not adm then
    x := (array[50, 30, 20])[place] + least(20, v_ok * 2);
    if el then x := least(x, 20); end if;
    if onl then x := round(x * 1.5); end if;
    x := least(x, greatest(0, 1000 - p.xp_today));
    p.xp_today := p.xp_today + x; p.xp := p.xp + x; p.match_at := now();
  end if;
  xm := p.xp;

  update public.match_tickets set done = biti, day = v_d, es = case when m4 then v_es end, late = null, won = (place = 1), ok = v_ok, fe = v_fe, dw = v_dw where id = t;

  -- günlük görevler: yalnızca bileti kapanmış maçlardan sayılır
  select count(*), count(*) filter (where mt.won), coalesce(sum(mt.ok), 0), coalesce(sum(mt.fe), 0), coalesce(sum(mt.dw), 0)
    into a_g, a_w, a_ok, a_rg, a_dw
    from public.match_tickets mt where mt.uid = me and mt.done is not null and mt.day = v_d;
  select count(*) into nd from public.gunun_gorevleri(to_char(v_d, 'YYYY-MM-DD')) z
   where (case z.tur when 'g' then a_g when 'w' then a_w when 'ok' then a_ok when 'rg' then a_rg else a_dw end) >= z.hedef;
  for i in 1..nd loop
    insert into public.wallet_log(uid, key) values (me, 'dl:' || to_char(v_d, 'YYYY-MM-DD') || ':' || i) on conflict do nothing;
    if found then tn := tn + 1; tg := tg + 10; end if;
    insert into public.wallet_log(uid, key) values (me, 'xp:dl:' || to_char(v_d, 'YYYY-MM-DD') || ':' || i) on conflict do nothing;
    if found then tx := tx + 25; end if;
  end loop;
  if nd = 3 then
    insert into public.wallet_log(uid, key) values (me, 'dla:' || to_char(v_d, 'YYYY-MM-DD')) on conflict do nothing;
    if found then ta := true; tg := tg + 20; end if;
    insert into public.wallet_log(uid, key) values (me, 'xp:dla:' || to_char(v_d, 'YYYY-MM-DD')) on conflict do nothing;
    if found then tx := tx + 50; end if;
  end if;
  tg := least(tg, greatest(0, 50 - w.task_today)); w.task_today := w.task_today + tg;
  tx := case when adm then 0 else least(tx, greatest(0, 125 - p.task_today)) end; p.task_today := p.task_today + tx; p.xp := p.xp + tx;

  l1 := public.xp_level(p.xp);
  if not adm and l1 > p.lvl_paid then
    for i in (p.lvl_paid + 1)..l1 loop reward := reward + case when i % 5 = 0 then 100 else 25 end; end loop;
    p.lvl_paid := l1;
  end if;
  w.gold := w.gold + g + tg + reward;
  update public.wallet set gold = w.gold, day = w.day, earned_today = w.earned_today, task_today = w.task_today,
    match_at = w.match_at, updated_at = now() where id = me;
  if not adm then
    update public.player_xp set xp = p.xp, lvl_paid = p.lvl_paid, day = p.day, xp_today = p.xp_today,
      task_today = p.task_today, match_at = p.match_at, updated_at = now() where id = me;
  end if;
  v_res := json_build_object('gold', w.gold, 'added', g, 'capped', g = 0, 'xp', p.xp, 'xm', xm, 'xadd', x, 'level', l1, 'up', l1 > l0,
    'reward', reward, 'nd', nd, 'tn', tn, 'tg', tg, 'tx', tx, 'ta', ta, 'eski', coalesce(eski, false));
  update public.match_tickets set res = v_res where id = t;
  return v_res;
end $function$;

-- ---------------------------------------------------------------- kupa: 3 kişilik maç
create or replace function public.report_match(mid text, ids jsonb, gone jsonb DEFAULT '[]'::jsonb)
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
                                 where j.mid = report_match.mid and j.uid = t.p and hs <@ j.ids and coalesce(j.n, 3) = 3)) then
    return jsonb_build_object('applied', false, 'why', 'katilim');
  end if;
  -- Sonuç çelişkisi: maça katılan bir oyuncu başka bir sonuç bildirdiyse ya da bir oyuncunun kapanmış maç kaydı bu sonuçla
  -- uyuşmuyorsa kupa hiç kimseye yazılmaz
  if exists (select 1 from public.match_reports r
               join public.match_joins j on j.mid = r.mid and j.uid = r.reporter and me = any(j.ids)
              where r.mid = report_match.mid and r.payload <> pay)
     or exists (select 1 from public.match_tickets k
                 where k.mid = report_match.mid and k.uid = any(hs) and k.done is not null and k.won is not null
                   and (k.uid = any(gl) or k.won <> coalesce(k.uid::text = (ids ->> 0), false))) then
    return jsonb_build_object('applied', false, 'why', 'celiski');
  end if;
  -- Bütün oyuncular henüz bildirmediyse ilk bildirimden sonra 4 saniye beklenir (oyun bildirimi kendisi yineler)
  if (select count(*) from public.match_reports r where r.mid = report_match.mid and r.reporter = any(hs)) < h
     and (select min(r.created_at) from public.match_reports r where r.mid = report_match.mid) > now() - interval '4 seconds' then
    return jsonb_build_object('applied', false, 'why', 'bekle');
  end if;

  -- Aynı oyuncuların maçları sırayla işlenir (kilitler hep aynı sırayla alınır)
  for u in select z from unnest(hs) z order by z loop perform pg_advisory_xact_lock(87005, hashtext(u::text)); end loop;
  -- Maç gerçekten oynanmış olmalı: ilk katılımın üstünden en az 150 saniye geçmiş
  if (select min(j.at) from public.match_joins j where j.mid = report_match.mid and j.uid = any(hs)) > now() - interval '150 seconds' then
    return jsonb_build_object('applied', false, 'why', 'sure');
  end if;
  -- Bir oyuncu aynı anda iki maçta olamaz: bu maça katıldıktan sonra başka bir maçı sonuçlanmışsa kupa verilmez
  if exists (select 1 from public.match_joins j
               join public.match_players mp on mp.uid = j.uid and mp.mid <> j.mid
               join public.match_results mr on mr.mid = mp.mid
              where j.mid = report_match.mid and j.uid = any(hs) and mr.applied_at > j.at + interval '150 seconds') then
    return jsonb_build_object('applied', false, 'why', 'cakisma');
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

-- ---------------------------------------------------------------- kupa: Takım Savaşı
create or replace function public.report_match4(mid text, ids jsonb, gone jsonb DEFAULT '[]'::jsonb)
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
                                 where j.mid = report_match4.mid and j.uid = t.p and hs <@ j.ids and coalesce(j.n, 4) = 4)) then
    return jsonb_build_object('applied', false, 'why', 'katilim');
  end if;
  -- Sonuç çelişkisi: maça katılan bir oyuncu başka bir sonuç bildirdiyse ya da bir oyuncunun kapanmış maç kaydı bu sonuçla
  -- uyuşmuyorsa kupa hiç kimseye yazılmaz
  if exists (select 1 from public.match_reports r
               join public.match_joins j on j.mid = r.mid and j.uid = r.reporter and me = any(j.ids)
              where r.mid = report_match4.mid and r.payload <> pay)
     or exists (select 1 from public.match_tickets k
                 where k.mid = report_match4.mid and k.uid = any(hs) and k.done is not null and k.won is not null
                   and (k.uid = any(gl) or k.won <> (k.uid = any(hs[1:2])))) then
    return jsonb_build_object('applied', false, 'why', 'celiski');
  end if;
  -- Bütün oyuncular henüz bildirmediyse ilk bildirimden sonra 4 saniye beklenir (oyun bildirimi kendisi yineler)
  if (select count(*) from public.match_reports r where r.mid = report_match4.mid and r.reporter = any(hs)) < 4
     and (select min(r.created_at) from public.match_reports r where r.mid = report_match4.mid) > now() - interval '4 seconds' then
    return jsonb_build_object('applied', false, 'why', 'bekle');
  end if;

  -- Aynı oyuncuların maçları sırayla işlenir (kilitler hep aynı sırayla alınır)
  for u in select z from unnest(hs) z order by z loop perform pg_advisory_xact_lock(87005, hashtext(u::text)); end loop;
  -- Maç gerçekten oynanmış olmalı: ilk katılımın üstünden en az 150 saniye geçmiş
  if (select min(j.at) from public.match_joins j where j.mid = report_match4.mid and j.uid = any(hs)) > now() - interval '150 seconds' then
    return jsonb_build_object('applied', false, 'why', 'sure');
  end if;
  -- Bir oyuncu aynı anda iki maçta olamaz: bu maça katıldıktan sonra başka bir maçı sonuçlanmışsa kupa verilmez
  if exists (select 1 from public.match_joins j
               join public.match_players mp on mp.uid = j.uid and mp.mid <> j.mid
               join public.match_results mr on mr.mid = mp.mid
              where j.mid = report_match4.mid and j.uid = any(hs) and mr.applied_at > j.at + interval '150 seconds') then
    return jsonb_build_object('applied', false, 'why', 'cakisma');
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

-- yetkiler (öncekiyle aynı)
revoke all on function public.mac_ode(uuid, uuid, jsonb, timestamptz) from public, anon, authenticated;
revoke all on function public.match_join(text, jsonb), public.report_match(text, jsonb, jsonb), public.report_match4(text, jsonb, jsonb) from public, anon;
grant execute on function public.match_join(text, jsonb), public.report_match(text, jsonb, jsonb), public.report_match4(text, jsonb, jsonb) to authenticated;
revoke all on table public.match_joins, public.match_tickets, public.match_reports, public.match_results from anon, authenticated;

notify pgrst, 'reload schema';
commit;

-- Kontrol: dört satırda da TAMAM yazmalı
select v.k as kontrol, case when v.s then 'TAMAM' else 'EKSİK' end as sonuc from (values
  (1, 'Sonuç tutarlılığı', position('tutarsiz' in pg_get_functiondef('public.mac_ode(uuid,uuid,jsonb,timestamptz)'::regprocedure)) > 0),
  (2, 'Kupada çelişki denetimi', position('celiski' in pg_get_functiondef('public.report_match(text,jsonb,jsonb)'::regprocedure)) > 0
      and position('celiski' in pg_get_functiondef('public.report_match4(text,jsonb,jsonb)'::regprocedure)) > 0),
  (3, 'Yeni sütunlar', (select count(*) = 2 from information_schema.columns c where c.table_schema = 'public'
      and (c.table_name, c.column_name) in (('match_joins', 'n'), ('match_tickets', 'red')))),
  (4, 'Yetkiler', has_function_privilege('authenticated', 'public.report_match(text,jsonb,jsonb)', 'execute')
      and has_function_privilege('authenticated', 'public.report_match4(text,jsonb,jsonb)', 'execute')
      and has_function_privilege('authenticated', 'public.match_join(text,jsonb)', 'execute')
      and has_function_privilege('authenticated', 'public.match_close(uuid,jsonb)', 'execute')
      and not has_function_privilege('authenticated', 'public.mac_ode(uuid,uuid,jsonb,timestamptz)', 'execute')
      and not has_function_privilege('anon', 'public.report_match(text,jsonb,jsonb)', 'execute')
      and not has_table_privilege('authenticated', 'public.match_tickets', 'select'))
) v(sira, k, s) order by v.sira;
