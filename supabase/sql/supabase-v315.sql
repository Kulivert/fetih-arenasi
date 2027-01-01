-- Fetih Arenası v315 – teslim olma ve rakibi kalmayan oyuncunun kupası (2 Ocak 2027)
--
-- NE ZAMAN: v1.0 yayınlanmadan önce bir kez. Yayındaki sürümün oyununa dokunmaz, tekrar çalıştırmak güvenlidir.
-- NE YAPAR:
--   1. Teslim olan oyuncu aynı maça dönemez (oda_teslim).
--   2. Teslim olan, takımı sonradan kazansa da yenilmiş sayılır; maçı yarıda bırakmış sayılmaz.
--   3. Karşıda onaylayacak kimse kalmadıysa (hepsi teslim oldu ya da en az 30 saniyedir yok) kazananın kupası yazılır.
-- NE YAPMAZ: Ödül miktarları, tek kullanımlık bilet, 150 saniye şartı, günlük altın, TP ve kupa sınırları aynı kalır.
--   Kimsenin altınına, TP'sine, kupasına dokunmaz.
-- Hata çıkarsa hiçbir satırı uygulanmaz.

begin;

do $$ begin
  if to_regclass('public.oda_uyeleri') is null or not exists (select 1 from information_schema.columns c
      where c.table_schema = 'public' and c.table_name = 'match_joins' and c.column_name = 'n') then
    raise exception 'Önce supabase-v310.sql ve supabase-v311.sql çalıştırılmalı';
  end if;
end $$;

alter table public.oda_uyeleri add column if not exists teslim timestamptz;   -- teslim olduğu an
alter table public.oda_uyeleri add column if not exists erken boolean not null default false;   -- erken ya da öndeyken bıraktı: dönemez, kupada ayrılmış sayılır
alter table public.match_joins add column if not exists oda uuid;             -- maçın oynandığı oda

-- ---------------------------------------------------------------- yardımcılar (yalnızca sunucu kullanır)
-- Oyuncu bu maçta cezasız teslim oldu mu (erken bırakan ayrılmış sayılır)
create or replace function public.mac_teslim(p_mid text, p uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.match_joins j join public.oda_uyeleri y on y.oda = j.oda and y.uid = j.uid
                  where j.mid = p_mid and j.uid = p and y.teslim is not null and not y.erken)
$$;

-- Oyuncu artık maçta değil mi: teslim oldu ya da en az 30 saniyedir ses vermiyor (çıkan oyuncunun sesi çıktığı an kesilir)
create or replace function public.mac_yok(p_mid text, p uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.match_joins j join public.oda_uyeleri y on y.oda = j.oda and y.uid = j.uid
                  where j.mid = p_mid and j.uid = p and (y.teslim is not null or y.nabiz < now() - interval '30 seconds'))
$$;

-- Odanın üyelere gösterilen hâli (t: 1 teslim oldu, 2 erken bıraktı)
create or replace function public.oda_hal(o uuid) returns jsonb
language sql stable security definer set search_path = public as $$
  select jsonb_build_object('id', d.id, 'kod', d.kod, 'mod', d.mod, 'oto', d.oto, 'durum', d.durum, 'sahip', d.sahip, 'ep', d.ep,
    'sifreli', d.sifre is not null,
    'uye', (select coalesce(jsonb_agg(jsonb_build_object('n', u.n, 'u', u.uid, 'ad', p.nick, 'd', u.durum, 't', case when u.teslim is null then 0 when u.erken then 2 else 1 end) order by u.n), '[]'::jsonb)
              from public.oda_uyeleri u left join public.profiles p on p.id = u.uid where u.oda = d.id))
  from public.odalar d where d.id = o
$$;

-- Odaya giriş (v310 ile aynı, teslim olan dönemez)
create or replace function public.oda_gir(p_kod text, p_surum text, p_sifre text default null) returns jsonb
language plpgsql security definer set search_path = public, extensions as $$
declare me uuid := public.oda_ben(); d public.odalar; u public.oda_uyeleri; s int; y smallint;
begin
  if not public.rate_ok('oda_gir', 40, interval '10 minutes') then return jsonb_build_object('hata', 'cok_fazla'); end if;
  select * into d from public.odalar where kod = lower(btrim(coalesce(p_kod, ''))) and durum <> 'bitti' for update;
  if not found or d.hareket < now() - interval '3 hours' then return jsonb_build_object('hata', 'yok'); end if;
  if d.surum is distinct from p_surum then return jsonb_build_object('hata', 'surum', 'surum', d.surum); end if;
  select * into u from public.oda_uyeleri where oda = d.id and uid = me;
  if found then
    if u.durum = 'atildi' then return jsonb_build_object('hata', 'atildi'); end if;
    if u.teslim is not null then return jsonb_build_object('hata', 'teslim'); end if;   -- teslim olan aynı maça dönemez
    if u.durum = 'cikti' and d.durum = 'lobi' and (select count(*) from public.oda_uyeleri where oda = d.id and durum = 'var') >= greatest(d.mod, 2) then return jsonb_build_object('hata', 'dolu'); end if;
    -- sayfası yenilenen oda sahibi oyunun hâlini bilmez: sahiplik bağlı olan ilk üyeye geçer
    if d.durum = 'oyun' and d.sahip = u.n then
      select x.n into y from public.oda_uyeleri x where x.oda = d.id and x.n <> u.n and x.durum = 'var' and x.nabiz > now() - interval '12 seconds' order by x.n limit 1;
      if y is null then
        update public.odalar set durum = 'bitti', hareket = now() where id = d.id;
        return jsonb_build_object('hata', 'yok');
      end if;
      update public.odalar set sahip = y, ep = ep + 1 where id = d.id;
    end if;
    -- kendi yerine döner
    update public.oda_uyeleri set durum = 'var', nabiz = now() where oda = d.id and n = u.n;
    y := u.n;
  else
    if d.durum <> 'lobi' then return jsonb_build_object('hata', 'basladi'); end if;
    if d.oto then return jsonb_build_object('hata', 'yok'); end if;
    if public.oda_engelli(me, (select uid from public.oda_uyeleri where oda = d.id and n = d.sahip)) then return jsonb_build_object('hata', 'yok'); end if;
    if d.sifre is not null and not exists (select 1 from public.oda_davetleri v where v.oda = d.id and v.uid = me) then
      if coalesce(p_sifre, '') = '' then return jsonb_build_object('hata', 'sifre_gerek'); end if;
      -- yanlış denemeler hem oyuncu hem oda başına sınırlıdır
      if not public.rate_ok('oda_sifre', 10, interval '10 minutes') then return jsonb_build_object('hata', 'cok_fazla'); end if;
      if crypt(left(p_sifre, 24), d.sifre) <> d.sifre then return jsonb_build_object('hata', 'sifre'); end if;
    end if;
    -- başlamamış odada 20 saniyedir sesi çıkmayanın yeri boşalır
    update public.oda_uyeleri set durum = 'cikti' where oda = d.id and durum = 'var' and n <> d.sahip and nabiz < now() - interval '20 seconds';
    select count(*) filter (where durum = 'var'), max(n) + 1 into s, y from public.oda_uyeleri where oda = d.id;
    if s >= d.mod then return jsonb_build_object('hata', 'dolu'); end if;
    if y > 40 then return jsonb_build_object('hata', 'dolu'); end if;
    insert into public.oda_uyeleri (oda, n, uid) values (d.id, y, me);
  end if;
  delete from public.eslesme_sirasi where uid = me and oda is distinct from d.id;
  perform public.oda_ayril(me, d.id);
  update public.odalar set hareket = now() where id = d.id;
  perform public.oda_duyur(d.id);
  return public.oda_hal(d.id) || jsonb_build_object('ben', y);
end $$;

-- Teslim ol: geri dönüşü yoktur. Oyun sürerken, odadaki oyuncu çağırır; sahiplik kalan üyeye geçer.
create or replace function public.oda_teslim(p_oda uuid, p_erken boolean default false) returns boolean
language plpgsql security definer set search_path = public as $$
declare me uuid := public.oda_ben(); d public.odalar; y public.oda_uyeleri; yeni smallint;
begin
  select * into d from public.odalar where id = p_oda for update;
  if not found then return false; end if;
  select * into y from public.oda_uyeleri where oda = p_oda and uid = me;
  if not found then return false; end if;
  if y.teslim is not null then return true; end if;
  if d.durum <> 'oyun' or y.durum <> 'var' then return false; end if;
  update public.oda_uyeleri set durum = 'cikti', teslim = now(), erken = coalesce(p_erken, false) where oda = p_oda and uid = me;
  select public.oda_siradaki(p_oda) into yeni;
  if yeni is null then update public.odalar set durum = 'bitti', hareket = now() where id = p_oda;
  elsif d.sahip = y.n then update public.odalar set sahip = yeni, ep = ep + 1, hareket = now() where id = p_oda;
  end if;
  perform public.oda_duyur(p_oda);
  return true;
end $$;

-- ---------------------------------------------------------------- katılım kaydı (v311 ile aynı, oda da yazılır)
create or replace function public.match_join(mid text, ids jsonb)
returns void
language plpgsql
security definer
set search_path to 'public'
as $function$
declare
  me uuid := auth.uid();
  hs uuid[] := '{}'; x jsonb; u uuid; i int; n int; o uuid;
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
  select y.oda into o from public.oda_uyeleri y join public.odalar d on d.id = y.oda
   where y.uid = me and y.durum = 'var' and d.durum <> 'bitti' order by y.girdi desc limit 1;
  insert into public.match_joins(mid, uid, ids, n, oda) values (match_join.mid, me, hs, jsonb_array_length(match_join.ids), o) on conflict do nothing;
  if random() < 0.02 then delete from public.match_joins j where j.at < now() - interval '3 days'; end if;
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
  gl uuid[] := '{}'; tl uuid[] := '{}'; pay jsonb; agree int; h int; tdy date; hk text;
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
  -- teslim olanlar: kaydı sunucudadır, bildirilen listeye bakılmaz
  select coalesce(array_agg(z.p), '{}') into tl from unnest(hs) z(p) where public.mac_teslim(report_match.mid, z.p);
  perform pg_advisory_xact_lock(hashtext(mid));   -- aynı maçın bildirimleri sırayla işlenir
  insert into public.match_reports(mid, reporter, payload) values (mid, me, pay)
    on conflict on constraint match_reports_pkey do update set payload = excluded.payload;
  if exists (select 1 from public.match_results r where r.mid = report_match.mid) then
    return jsonb_build_object('applied', true);
  end if;
  select count(*) into agree from public.match_reports r where r.mid = report_match.mid and r.payload = pay;
  -- karşıda onaylayacak kimse kalmadıysa (hepsi teslim oldu ya da maçtan ayrıldı) kalan oyuncunun bildirimi yeter
  if agree < 1 or (agree < 2 and exists (select 1 from unnest(hs) z(p) where z.p <> me and not public.mac_yok(report_match.mid, z.p))) then
    return jsonb_build_object('applied', false);
  end if;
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
                 where k.mid = report_match.mid and k.uid = any(hs) and not (k.uid = any(tl)) and k.done is not null and k.won is not null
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
    u := (x #>> '{}')::uuid; place := case when i = 0 and u = any(tl) then 1 else i end; lf := u = any(gl) and not (u = any(tl)); b := 0; cap := false;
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
  gl uuid[] := '{}'; tl uuid[] := '{}'; pay jsonb; aw int; al int; tdy date; hk text;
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
  -- teslim olanlar: kaydı sunucudadır, bildirilen listeye bakılmaz
  select coalesce(array_agg(z.p), '{}') into tl from unnest(hs) z(p) where public.mac_teslim(report_match4.mid, z.p);
  perform pg_advisory_xact_lock(hashtext(mid));
  insert into public.match_reports(mid, reporter, payload) values (mid, me, pay)
    on conflict on constraint match_reports_pkey do update set payload = excluded.payload;
  if exists (select 1 from public.match_results r where r.mid = report_match4.mid) then
    return jsonb_build_object('applied', true);
  end if;
  select count(*) filter (where r.reporter = any(hs[1:2])), count(*) filter (where r.reporter = any(hs[3:4]))
    into aw, al
    from public.match_reports r where r.mid = report_match4.mid and r.payload = pay;
  -- kaybeden takımda onaylayacak kimse kalmadıysa (ikisi de teslim oldu ya da maçtan ayrıldı) kazanan takımın bildirimi yeter
  if aw < 1 or (al < 1 and exists (select 1 from unnest(hs[3:4]) z(p) where not public.mac_yok(report_match4.mid, z.p))) then
    return jsonb_build_object('applied', false);
  end if;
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
                 where k.mid = report_match4.mid and k.uid = any(hs) and not (k.uid = any(tl)) and k.done is not null and k.won is not null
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
    u := (x #>> '{}')::uuid; place := case when i < 2 and not (u = any(tl)) then 0 else 2 end; lf := u = any(gl) and not (u = any(tl)); b := 0; cap := false;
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

-- ---------------------------------------------------------------- yetkiler
revoke all on function public.mac_teslim(text, uuid), public.mac_yok(text, uuid), public.oda_hal(uuid) from public, anon, authenticated;
revoke all on function public.oda_teslim(uuid, boolean), public.oda_gir(text, text, text), public.match_join(text, jsonb),
  public.report_match(text, jsonb, jsonb), public.report_match4(text, jsonb, jsonb) from public, anon;
grant execute on function public.oda_teslim(uuid, boolean), public.oda_gir(text, text, text), public.match_join(text, jsonb),
  public.report_match(text, jsonb, jsonb), public.report_match4(text, jsonb, jsonb) to authenticated;

notify pgrst, 'reload schema';
commit;

-- Kontrol: dört satırda da TAMAM yazmalı
select v.k as kontrol, case when v.s then 'TAMAM' else 'EKSİK' end as sonuc from (values
  (1, 'Teslim olma', position('teslim' in pg_get_functiondef('public.oda_gir(text,text,text)'::regprocedure)) > 0
      and position('teslim' in pg_get_functiondef('public.oda_hal(uuid)'::regprocedure)) > 0),
  (2, 'Rakibi kalmayanın kupası', position('mac_yok' in pg_get_functiondef('public.report_match(text,jsonb,jsonb)'::regprocedure)) > 0
      and position('mac_yok' in pg_get_functiondef('public.report_match4(text,jsonb,jsonb)'::regprocedure)) > 0),
  (3, 'Yeni sütunlar', (select count(*) = 2 from information_schema.columns c where c.table_schema = 'public'
      and (c.table_name, c.column_name) in (('oda_uyeleri', 'teslim'), ('match_joins', 'oda')))),
  (4, 'Yetkiler', has_function_privilege('authenticated', 'public.oda_teslim(uuid,boolean)', 'execute')
      and has_function_privilege('authenticated', 'public.oda_gir(text,text,text)', 'execute')
      and has_function_privilege('authenticated', 'public.match_join(text,jsonb)', 'execute')
      and has_function_privilege('authenticated', 'public.report_match(text,jsonb,jsonb)', 'execute')
      and has_function_privilege('authenticated', 'public.report_match4(text,jsonb,jsonb)', 'execute')
      and not has_function_privilege('anon', 'public.oda_teslim(uuid,boolean)', 'execute')
      and not has_function_privilege('authenticated', 'public.mac_yok(text,uuid)', 'execute')
      and not has_function_privilege('authenticated', 'public.oda_hal(uuid)', 'execute'))
) v(sira, k, s) order by v.sira;
