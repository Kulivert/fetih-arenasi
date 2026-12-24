-- Fetih Arenası v306 – ödül güvenliği ve yetki sıkılaştırma (24 Aralık 2026 denetimi)
--
-- NE ZAMAN: Oyunun v6.40 ya da daha yeni sürümü yayına girdikten sonra.
-- NE YAPAR:
--   1. Maç bileti: ödül artık "maç bitti" diyen isteğe değil, sunucunun maç başında verdiği bilete bağlı.
--      Altın, TP ve görev ödülünü sunucu hesaplar. Aynı bilet ikinci kez ödül vermez. İki maçın süresi üst üste binemez.
--   2. Kupa: maç en az 150 saniye sürmüş olmalı ve bir oyuncu aynı anda iki maçtan kupa alamaz.
--   3. Eski ödül yolu 2 gün daha açık kalır (sayfası eski sürümde kalan oyuncu kaybetmesin), sonra kendiliğinden kapanır.
--   4. Geri bildirim, soru bildirimi ve arkadaş isteğine hız sınırı.
--   5. Profil fotoğrafı yalnızca gerçek resim verisi olabilir.
--   6. Oyunun doğrudan okumadığı tablolar dışarıya tamamen kapanır, giriş yapmadan çağrılabilen fonksiyonlar azaltılır.
-- NE YAPMAZ: Kimsenin altınına, TP'sine, kupasına, rozetine, eşyasına ve arkadaşlarına dokunmaz. Günlük sınırlar aynı kalır.
-- Yeniden çalıştırılabilir. Hata çıkarsa hiçbir satırı uygulanmaz.

begin;

-- ---------------------------------------------------------------- tablolar
create table if not exists public.match_tickets (
  id   uuid primary key default gen_random_uuid(),
  uid  uuid not null references auth.users(id) on delete cascade,
  at   timestamptz not null default now(),   -- maçın başladığı an (sunucu saati)
  mid  text,                                 -- online maç kimliği, botlu maçta boş
  done timestamptz,                          -- ödülün verildiği an
  day  date,                                 -- oyuncunun takvim günü (günlük görevler)
  won  boolean, ok smallint, fe smallint, dw smallint,   -- kazandı mı, doğru cevap, fethedilen bölge, kazanılan düello
  res  json                                  -- verilen yanıt: aynı bilet yeniden gelirse aynısı döner
);
create index if not exists match_tickets_uid_at on public.match_tickets(uid, at desc);
create unique index if not exists match_tickets_uid_mid on public.match_tickets(uid, mid) where mid is not null;

create table if not exists public.rate_log (
  uid uuid not null references auth.users(id) on delete cascade,
  k   text not null,
  at  timestamptz not null default now()
);
create index if not exists rate_log_uid_k_at on public.rate_log(uid, k, at desc);

-- eski ödül yolunun kapanacağı gün (dosya yeniden çalıştırılırsa ilk tarih korunur)
insert into public.server_flags(k, d) values ('eski_odul_son', (now() at time zone 'Europe/Istanbul')::date + 2)
  on conflict (k) do nothing;

-- ---------------------------------------------------------------- yardımcılar (dışarıdan çağrılamaz)
-- hız sınırı: son w süresinde k işi n kereyi aşmadıysa kaydeder ve true döner
create or replace function public.rate_ok(k text, n int, w interval)
returns boolean
language plpgsql
security definer
set search_path to 'public'
as $function$
declare me uuid := auth.uid(); c int;
begin
  if me is null then return true; end if;   -- sunucunun kendi işlemleri
  perform pg_advisory_xact_lock(87003, hashtext(me::text || rate_ok.k));
  select count(*) into c from public.rate_log r where r.uid = me and r.k = rate_ok.k and r.at > now() - w;
  if c >= n then return false; end if;
  insert into public.rate_log(uid, k) values (me, rate_ok.k);
  if random() < 0.02 then delete from public.rate_log r where r.at < now() - interval '2 days'; end if;
  return true;
end $function$;

-- o günün üç görevi: oyundaki dlPick ile aynı hesap (js/oyun.js DLP listesi değişirse burası da değişmeli)
create or replace function public.gunun_gorevleri(g text)
returns table(tur text, hedef int)
language plpgsql
immutable
set search_path to 'public'
as $function$
declare h bigint := 0; i int; j int; a int[];
begin
  for i in 1..char_length(g) loop h := (h * 31 + ascii(substr(g, i, 1))) % 4294967296; end loop;
  for i in 0..2 loop
    j := ((h + i * 7) % 5)::int;
    a := case j when 0 then array[1, 3] when 1 then array[1, 2] when 2 then array[8, 15] when 3 then array[5, 10] else array[2, 4] end;
    tur := (array['g', 'w', 'ok', 'rg', 'dw'])[j + 1];
    hedef := a[((h / 8) % 2)::int + 1];
    return next;
  end loop;
end $function$;

-- ---------------------------------------------------------------- maç bileti
create or replace function public.match_open(mid text default null)
returns uuid
language plpgsql
security definer
set search_path to 'public'
as $function$
declare me uuid := auth.uid(); t uuid; n int;
begin
  if me is null then raise exception 'giris'; end if;
  if mid is not null and (char_length(mid) < 8 or char_length(mid) > 40) then raise exception 'mid'; end if;
  perform pg_advisory_xact_lock(87004, hashtext(me::text));
  if mid is not null then   -- maça geri dönen oyuncu aynı bileti alır
    select x.id into t from public.match_tickets x where x.uid = me and x.mid = match_open.mid;
    if found then return t; end if;
  end if;
  select count(*) into n from public.match_tickets x where x.uid = me and x.at > now() - interval '10 minutes';
  if n >= 20 then return null; end if;
  insert into public.match_tickets(uid, mid) values (me, match_open.mid) returning id into t;
  if random() < 0.02 then delete from public.match_tickets x where x.at < now() - interval '7 days'; end if;
  return t;
end $function$;

-- maç sonu: r = {m4, place, el, rg elde kalan bölge, fe fethedilen bölge, ok, dw, d}. Ödülü sunucu hesaplar, tek işlemde yazar.
-- Yanıt: gold son bakiye, added maç altını, xadd maç TP'si, xm görevlerden önceki TP, xp son TP, nd o gün biten görev, tn/tg/tx/ta bu maçta ödenen görev ödülleri
create or replace function public.match_close(t uuid, r jsonb)
returns json
language plpgsql
security definer
set search_path to 'public'
as $function$
declare
  me uuid := auth.uid(); k public.match_tickets; w public.wallet; p public.player_xp;
  today date := (now() at time zone 'Europe/Istanbul')::date;
  prev timestamptz; m4 boolean; el boolean; onl boolean; place int; v_rg int; v_fe int; v_ok int; v_dw int; v_d date; son int;
  g int; x int := 0; xm int; l0 int; l1 int; i int; reward int := 0; nd int; tn int := 0; tg int := 0; tx int := 0; ta boolean := false;
  a_g int; a_w int; a_ok int; a_rg int; a_dw int; v_res json; adm boolean; eski boolean;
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
  if k.at < now() - interval '6 hours' then return json_build_object('gold', w.gold, 'added', 0, 'xp', p.xp, 'why', 'gec'); end if;
  -- süre, bu biletin başlangıcı ile oyuncunun son ödül aldığı andan hangisi sonraysa oradan sayılır: maçlar üst üste binemez
  select max(mt.done) into prev from public.match_tickets mt where mt.uid = me and mt.done is not null;
  son := extract(epoch from now() - greatest(k.at, coalesce(prev, k.at)))::int;
  if son < 150 then return json_build_object('gold', w.gold, 'added', 0, 'xp', p.xp, 'why', 'erken'); end if;

  m4 := coalesce((r ->> 'm4')::boolean, false);
  el := coalesce((r ->> 'el')::boolean, false);
  place := least(case when m4 then 2 else 3 end, greatest(1, coalesce((r ->> 'place')::int, 3)));
  v_rg := least(case when m4 then 22 else 18 end, greatest(0, coalesce((r ->> 'rg')::int, 0)));
  v_fe := least(40, greatest(0, coalesce((r ->> 'fe')::int, 0)));
  v_ok := least(60, son / 5, greatest(0, coalesce((r ->> 'ok')::int, 0)));   -- bir soru en az 5 saniye sürer
  v_dw := least(v_ok + 20, greatest(0, coalesce((r ->> 'dw')::int, 0)));
  v_d := case r ->> 'd' when to_char(today - 1, 'YYYY-MM-DD') then today - 1 when to_char(today + 1, 'YYYY-MM-DD') then today + 1 else today end;
  -- online çarpanı yalnızca başka bir oyuncu da o maça gerçekten katıldıysa
  onl := k.mid is not null and exists (select 1 from public.match_joins j where j.mid = k.mid and j.uid = me)
     and exists (select 1 from public.match_joins j where j.mid = k.mid and j.uid <> me);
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

  update public.match_tickets set done = now(), day = v_d, won = (place = 1), ok = v_ok, fe = v_fe, dw = v_dw where id = t;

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

-- ---------------------------------------------------------------- eski ödül yolu (2 gün sonra kapanır)
create or replace function public.gold_earn(kind text, amt integer, k text DEFAULT NULL::text)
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
    -- Ödül yalnızca o ligin kupasına gerçekten ulaşmış oyuncuya verilir
    if coalesce((select s.best_cups from public.player_stats s where s.uid = auth.uid()), 0) <
       (case k when 't:bronz' then 1100 when 't:gumus' then 1250 when 't:altin' then 1400
               when 't:elmas' then 1600 else 1800 end) then
      raise exception 'Geçersiz istek';
    end if;
  end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid() for update;
  if kind in ('match', 'task') and exists (select 1 from public.server_flags f where f.k = 'eski_odul_son' and today > f.d) then
    return json_build_object('gold', w.gold, 'added', 0, 'old', true);   -- maç ve görev ödülü artık match_close ile verilir
  end if;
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


create or replace function public.xp_earn(kind text, amt integer, k text DEFAULT NULL::text)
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
  if exists (select 1 from public.server_flags f where f.k = 'eski_odul_son' and today > f.d) then
    return json_build_object('xp', p.xp, 'level', l0, 'added', 0, 'old', true);   -- maç ve görev TP'si artık match_close ile verilir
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


-- ---------------------------------------------------------------- kupa: süre ve çakışma denetimi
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
                                 where j.mid = report_match.mid and j.uid = t.p and hs <@ j.ids)) then
    return jsonb_build_object('applied', false, 'why', 'katilim');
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
                                 where j.mid = report_match4.mid and j.uid = t.p and hs <@ j.ids)) then
    return jsonb_build_object('applied', false, 'why', 'katilim');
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


-- ---------------------------------------------------------------- profil fotoğrafı ve arkadaş isteği
create or replace function public.set_my_look(a smallint, p text, fr text DEFAULT NULL::text)
returns void
language plpgsql
security definer
set search_path to 'public'
as $function$
declare f text := nullif(fr, '');
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if a is not null and (a < 0 or a > 20) then raise exception 'Geçersiz avatar'; end if;
  if p is not null and (length(p) > 40000 or p !~ '^data:image/jpeg;base64,[A-Za-z0-9+/]+={0,2}$') then raise exception 'Geçersiz fotoğraf'; end if;
  if a is not null and a >= 11 and not public.is_admin_eff() and not exists (
      select 1 from public.wallet where id = auth.uid()
        and ('av_' || (array['kurt','kaplan','boga','ejder','anka','aslan','sahin','kopek','panter','kobra'])[a - 10]) = any(owned)) then
    raise exception 'Bu avatar sana ait değil';
  end if;
  if f is not null and not public.is_admin_eff() and not exists (select 1 from public.wallet where id = auth.uid() and f = any(owned)) then
    f := null;   -- sahip olunmayan çerçeve sessizce çıkarılır
  end if;
  insert into public.profile_looks(id, avatar, photo, frame, updated_at) values (auth.uid(), a, p, f, now())
  on conflict (id) do update set avatar = excluded.avatar, photo = excluded.photo, frame = excluded.frame, updated_at = now();
end $function$;


create or replace function public.friend_request(n text)
returns text
language plpgsql
security definer
set search_path to 'public'
as $function$
declare
  me uuid := auth.uid();
  t uuid;
  e public.friendships;
  q text := trim(coalesce(n, ''));
begin
  if me is null then raise exception 'giris'; end if;
  -- Misafir (Google'a bağlanmamış) hesap arkadaş isteği gönderemez / kabul ettiremez.
  if exists (select 1 from auth.users u where u.id = me and u.email like '%@misafir.fetiharenasi.app')
     and not exists (select 1 from auth.identities i where i.user_id = me and i.provider = 'google') then
    raise exception 'misafir_yasak';
  end if;
  -- '#BJK1903' oyuncu ID'siyle, başında '#' olmayan yazı yalnızca kullanıcı adıyla aranır.
  if left(q, 1) = '#' then
    select id into t from public.profiles where pid = upper(substr(q, 2)) and status <> 'blocked';
  else
    select id into t from public.profiles where lower(nick) = lower(q) and status <> 'blocked';
  end if;
  if t is null then raise exception 'bulunamadi'; end if;
  if t = me then raise exception 'kendin'; end if;
  if exists (select 1 from public.blocked_players where uid = t and target = me) then
    raise exception 'bulunamadi';
  end if;
  if exists (select 1 from public.blocked_players where uid = me and target = t) then
    raise exception 'engelli';
  end if;
  select * into e from public.friendships
   where (requester = me and addressee = t) or (requester = t and addressee = me);
  if found then
    if e.status = 'accepted' then raise exception 'zaten'; end if;
    if e.requester = me then raise exception 'bekliyor'; end if;
    update public.friendships set status = 'accepted' where requester = t and addressee = me;
    return 'accepted';
  end if;
  if (select count(*) from public.friendships where requester = me and created_at > now() - interval '1 hour') >= 20 then
    raise exception 'cok_fazla';
  end if;
  -- silinip yeniden gönderilen istekler de sayılır
  if not public.rate_ok('arkadas', 30, interval '1 hour') then raise exception 'cok_fazla'; end if;
  insert into public.friendships(requester, addressee) values (me, t);
  return 'sent';
end $function$;

-- geri bildirim ve soru bildirimi: hız sınırı
create or replace function public.bildirim_siniri()
returns trigger
language plpgsql
security definer
set search_path to 'public'
as $function$
begin
  if not public.rate_ok(tg_table_name, case tg_table_name when 'feedback' then 10 else 60 end, interval '1 hour') then
    raise exception 'Kısa sürede çok fazla bildirim gönderdin. Biraz sonra tekrar dene.';
  end if;
  return new;
end $function$;
drop trigger if exists bildirim_siniri on public.feedback;
create trigger bildirim_siniri before insert on public.feedback for each row execute function public.bildirim_siniri();
drop trigger if exists bildirim_siniri on public.reports;
create trigger bildirim_siniri before insert on public.reports for each row execute function public.bildirim_siniri();

-- ---------------------------------------------------------------- yetkiler
-- Oyunun doğrudan okumadığı tablolar dışarıya kapanır. Oyun bunlara yalnızca fonksiyonlarla ulaşır.
-- Bir tabloyu doğrudan kullanan (DEFINER olmayan) fonksiyon ya da kural varsa o tabloya dokunulmaz ve sonuçta yazılır.
create temp table if not exists v306_not(t text);
truncate v306_not;
do $$
declare t text;
begin
  foreach t in array array['admin_mode','admins','badge_claims','badges','blocked_players','cup_daily','friendships','google_bonus',
    'guest_signup_log','match_joins','match_players','match_reports','match_results','match_tickets','play_days','player_stats',
    'player_xp','profile_looks','rate_log','seasons','server_flags','shop_deals','shop_items','shop_sets','streak_claims',
    'wallet','wallet_log'] loop
    continue when to_regclass('public.' || t) is null;
    if exists (select 1 from pg_policies pp where pp.schemaname = 'public'
                 and (pp.tablename = t or coalesce(pp.qual, '') ~ ('\m' || t || '\M') or coalesce(pp.with_check, '') ~ ('\m' || t || '\M')))
       or exists (select 1 from pg_proc p where p.pronamespace = 'public'::regnamespace and p.prokind = 'f' and not p.prosecdef and p.prosrc ~ ('\m' || t || '\M'))
       or exists (select 1 from pg_views v where v.schemaname = 'public' and v.definition ~ ('\m' || t || '\M')) then
      insert into v306_not values (t);
      continue;
    end if;
    execute format('alter table public.%I enable row level security', t);
    execute format('revoke all on table public.%I from anon, authenticated', t);
  end loop;
end $$;

-- Giriş yapmadan yalnızca kullanıcı adı denetimi çağrılabilir. Oyuncu ve sunucu yetkileri aynen kalır.
do $$
declare f record;
begin
  for f in select p.oid::regprocedure as s, p.proname::text as ad from pg_proc p
            where p.pronamespace = 'public'::regnamespace and p.prokind = 'f' and p.prorettype <> 'trigger'::regtype
              and not exists (select 1 from pg_depend d where d.objid = p.oid and d.deptype = 'e')
              and p.proname <> 'nick_free' and has_function_privilege('anon', p.oid, 'execute') loop
    execute format('grant execute on function %s to authenticated, service_role', f.s);
    execute format('revoke execute on function %s from public, anon', f.s);
  end loop;
end $$;
-- yalnızca sunucunun kendi kullandığı yardımcılar
revoke execute on function public.rate_ok(text, int, interval), public.gunun_gorevleri(text), public.touch_stat(uuid), public.ensure_season() from public, anon, authenticated;
revoke execute on function public.match_open(text), public.match_close(uuid, jsonb), public.gold_earn(text, int, text), public.xp_earn(text, int, text),
  public.report_match(text, jsonb, jsonb), public.report_match4(text, jsonb, jsonb), public.set_my_look(smallint, text, text), public.friend_request(text) from public, anon;
grant execute on function public.match_open(text), public.match_close(uuid, jsonb), public.gold_earn(text, int, text), public.xp_earn(text, int, text),
  public.report_match(text, jsonb, jsonb), public.report_match4(text, jsonb, jsonb), public.set_my_look(smallint, text, text), public.friend_request(text) to authenticated;

-- PostgREST yeni fonksiyonları hemen görsün
notify pgrst, 'reload schema';
commit;

-- Kontrol: ilk üçü true, gorev 'rg10,g3,ok15', dokunulmayan boş olmalı
select to_regprocedure('public.match_close(uuid,jsonb)') is not null and has_function_privilege('authenticated', 'public.match_close(uuid,jsonb)', 'execute') as bilet,
       not has_function_privilege('anon', 'public.gold_earn(text,int,text)', 'execute') and has_function_privilege('anon', 'public.nick_free(text)', 'execute') as yetki,
       not exists (select 1 from pg_class c where c.relnamespace = 'public'::regnamespace and c.relkind = 'r' and not c.relrowsecurity) as rls,
       (select string_agg(tur || hedef, ',') from public.gunun_gorevleri('2026-12-20')) as gorev,
       (select d from public.server_flags where k = 'eski_odul_son') as eski_yol_son_gun,
       (select string_agg(t, ', ') from v306_not) as dokunulmayan;
