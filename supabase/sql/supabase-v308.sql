-- Fetih Arenası v308 – Takım Savaşı'nda kalesi düşen oyuncunun ödülü (27 Aralık 2026)
--
-- NE ZAMAN: Dört kaleli Takım Savaşı'nı getiren sürümle aynı gün. Oyundan önce ya da sonra çalıştırılabilir.
-- NE YAPAR:
--   1. Takım Savaşı'nda kalesi düşen oyuncu, takımının sonucuna göre ödül alır (eskiden en çok 8 altın ve 20 TP alıyordu).
--   2. Kalesi düşen oyuncu maçtan çıkarsa ödülü hemen verilmez. Maçı bitiren gerçek oyuncunun bildirdiği sonuca göre,
--      maç bittikten sonra verilir. Sonucu ödülü alacak oyuncu değil, maçta kalan oyuncu belirler.
-- NE YAPMAZ: Ödül miktarları, günlük sınırlar ve 3 kişilik maçlar aynı kalır. Kimsenin altınına, TP'sine, kupasına dokunmaz.
-- Yeniden çalıştırılabilir. Hata çıkarsa hiçbir satırı uygulanmaz.

begin;

alter table public.match_tickets
  add column if not exists es uuid,            -- Takım Savaşı: bu oyuncunun takım arkadaşı
  add column if not exists late timestamptz,   -- kalesi düşüp maçtan çıktığı an (ödülü bekliyor)
  add column if not exists lr jsonb;           -- çıkarken gönderdiği sayılar
create index if not exists match_tickets_mid on public.match_tickets(mid) where mid is not null;

-- Ödülü hesaplayıp yazar (yalnızca sunucunun içinden çağrılır). biti: maçın bu oyuncu için bittiği an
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
  place := least(case when m4 then 2 else 3 end, greatest(1, coalesce((r ->> 'place')::int, 3)));
  if m4 and (r ->> 'es') ~ '^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$' then v_es := (r ->> 'es')::uuid; end if;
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

create or replace function public.match_close(t uuid, r jsonb)
returns json
language plpgsql
security definer
set search_path to 'public'
as $function$
begin
  if auth.uid() is null then raise exception 'giris'; end if;
  return public.mac_ode(auth.uid(), t, r, now());
end $function$;

-- Kalesi düşüp çıkan oyuncu. İlk çağrı sayılarını ve çıkış anını kaydeder, sonraki çağrılar maçın bitip bitmediğine bakar.
-- Yanıt: {"wait":true} ya da match_close ile aynı ödül kaydı (place: 1 takımı kazandı, 2 kaybetti)
create or replace function public.match_late(t uuid, r jsonb default null)
returns json
language plpgsql
security definer
set search_path to 'public'
as $function$
declare me uuid := auth.uid(); k public.match_tickets; kz int; ky int; pl int; o json;
begin
  if me is null then raise exception 'giris'; end if;
  perform pg_advisory_xact_lock(87006, hashtext(me::text));
  select * into k from public.match_tickets mt where mt.id = t and mt.uid = me;
  if not found or k.mid is null then return json_build_object('why', 'yok'); end if;
  if k.done is not null then return (coalesce(k.res, '{}')::jsonb || '{"dup":true}'::jsonb)::json; end if;
  if k.late is null then
    if r is null or jsonb_typeof(r) <> 'object' or length(r::text) > 600 then raise exception 'Geçersiz istek'; end if;
    update public.match_tickets set late = now(), lr = r where id = t returning * into k;
  end if;
  -- maçı bitiren oyuncular: takım arkadaşım bensem sonucu aynıdır, değilse tersidir
  select count(*) filter (where (mt.es = me) = mt.won), count(*) filter (where (mt.es = me) <> mt.won) into kz, ky
    from public.match_tickets mt
   where mt.mid = k.mid and mt.uid <> me and mt.done is not null and mt.es is not null and mt.done >= k.late
     and exists (select 1 from public.match_joins j where j.mid = k.mid and j.uid = mt.uid and me = any(j.ids))
     and exists (select 1 from public.match_joins j where j.mid = k.mid and j.uid = me and mt.uid = any(j.ids));
  if kz + ky = 0 then
    if now() - k.late < interval '20 minutes' then return json_build_object('wait', true); end if;
    pl := 2;   -- maçı bitiren kimse kalmadı
  else pl := case when kz > ky then 1 else 2 end; end if;
  o := public.mac_ode(me, t, k.lr || jsonb_build_object('m4', true, 'place', pl, 'rg', 0, 'es', null), k.late);
  o := (o::jsonb || jsonb_build_object('place', pl))::json;
  update public.match_tickets set done = k.late, res = o where id = t;   -- süresi yetmeyen maç da kapanır, yeniden sorulmaz
  return o;
end $function$;

revoke all on function public.mac_ode(uuid, uuid, jsonb, timestamptz) from public, anon, authenticated;
revoke all on function public.match_close(uuid, jsonb), public.match_late(uuid, jsonb) from public, anon;
grant execute on function public.match_close(uuid, jsonb), public.match_late(uuid, jsonb) to authenticated;
revoke all on table public.match_tickets from anon, authenticated;

notify pgrst, 'reload schema';
commit;

-- Kontrol: üçü de true olmalı
select has_function_privilege('authenticated', 'public.match_late(uuid,jsonb)', 'execute')
         and has_function_privilege('authenticated', 'public.match_close(uuid,jsonb)', 'execute') as odul_yolu,
       not has_function_privilege('authenticated', 'public.mac_ode(uuid,uuid,jsonb,timestamptz)', 'execute')
         and not has_function_privilege('anon', 'public.match_late(uuid,jsonb)', 'execute') as yetki,
       (select count(*) = 3 from information_schema.columns c where c.table_schema = 'public' and c.table_name = 'match_tickets'
          and c.column_name in ('es', 'late', 'lr')) as kayit;
