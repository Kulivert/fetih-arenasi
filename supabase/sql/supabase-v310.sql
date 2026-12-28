-- Fetih Arenası v310: online odaların sunucu tarafı. Yeni sürüm yayınlanmadan önce bir kez çalıştır.
-- Tekrar çalıştırmak güvenlidir. Şu an yayındaki sürümün oyununa, odalarına ve eşleşmesine dokunmaz.
--   * Oda, oda üyeleri, oda sahibi ve oda şifresi sunucuda tutulur.
--   * Eşleşme sırası sunucuda tutulur, oyuncuları sunucu bir araya getirir.
--   * Davet ve arkadaşlık bildirimlerini sunucu gönderir.
--   * Oda iletilerinin göndereni, kanal izinleriyle (RLS) doğrulanır.
-- Oyuncu, altın, kupa, rozet ve maç kayıtlarına dokunmaz.

begin;

do $$ begin
  if to_regclass('realtime.messages') is null or to_regprocedure('realtime.topic()') is null
     or to_regprocedure('realtime.send(jsonb,text,text,boolean)') is null then
    raise exception 'Realtime bileşenleri bulunamadı. Hiçbir şey değiştirilmedi, durumu bildir.';
  end if;
  if not (select relrowsecurity from pg_class where oid = 'realtime.messages'::regclass) then
    raise exception 'Kanal izinleri kapalı görünüyor. Hiçbir şey değiştirilmedi, durumu bildir.';
  end if;
end $$;

-- ---------------------------------------------------------------- tablolar
create table if not exists public.odalar (
  id uuid primary key default gen_random_uuid(),
  kod text not null,
  mod smallint not null check (mod in (2, 3, 4)),
  surum text not null,
  sifre text,                                   -- yalnızca özeti (bcrypt)
  oto boolean not null default false,           -- eşleşmeden kurulan oda
  durum text not null default 'lobi' check (durum in ('lobi', 'oyun', 'bitti')),
  sahip smallint not null default 1,            -- oda sahibinin üye numarası
  ep integer not null default 1,                -- sahip her değiştiğinde bir artar
  acildi timestamptz not null default now(),
  hareket timestamptz not null default now()
);
create unique index if not exists odalar_kod on public.odalar (kod) where durum <> 'bitti';
create index if not exists odalar_hareket on public.odalar (hareket);

create table if not exists public.oda_uyeleri (
  oda uuid not null references public.odalar (id) on delete cascade,
  n smallint not null,
  uid uuid not null references auth.users (id) on delete cascade,
  durum text not null default 'var' check (durum in ('var', 'cikti', 'atildi')),
  girdi timestamptz not null default now(),
  nabiz timestamptz not null default now(),
  primary key (oda, n),
  unique (oda, uid)
);
create index if not exists oda_uyeleri_uid on public.oda_uyeleri (uid);

create table if not exists public.oda_davetleri (
  oda uuid not null references public.odalar (id) on delete cascade,
  uid uuid not null references auth.users (id) on delete cascade,
  gonderen uuid not null references auth.users (id) on delete cascade,
  at timestamptz not null default now(),
  primary key (oda, uid)
);

create table if not exists public.eslesme_sirasi (
  uid uuid primary key references auth.users (id) on delete cascade,
  mod smallint not null check (mod in (3, 4)),
  surum text not null,
  onay boolean not null default false,
  girdi timestamptz not null default now(),
  nabiz timestamptz not null default now(),
  oda uuid references public.odalar (id) on delete set null
);
create index if not exists eslesme_sirasi_mod on public.eslesme_sirasi (mod, surum, girdi);

alter table public.odalar enable row level security;
alter table public.oda_uyeleri enable row level security;
alter table public.oda_davetleri enable row level security;
alter table public.eslesme_sirasi enable row level security;
revoke all on public.odalar, public.oda_uyeleri, public.oda_davetleri, public.eslesme_sirasi from public, anon, authenticated;

-- ---------------------------------------------------------------- yardımcılar (yalnızca sunucu kullanır)
create or replace function public.oda_ben() returns uuid
language plpgsql stable security definer set search_path = public as $$
declare me uuid := auth.uid();
begin
  if me is null then raise exception 'giris'; end if;
  if not exists (select 1 from public.profiles p where p.id = me and p.status is distinct from 'blocked') then raise exception 'giris'; end if;
  return me;
end $$;

create or replace function public.oda_engelli(a uuid, b uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.blocked_players x where (x.uid = a and x.target = b) or (x.uid = b and x.target = a))
$$;

-- Odanın üyelere gösterilen hâli
create or replace function public.oda_hal(o uuid) returns jsonb
language sql stable security definer set search_path = public as $$
  select jsonb_build_object('id', d.id, 'kod', d.kod, 'mod', d.mod, 'oto', d.oto, 'durum', d.durum, 'sahip', d.sahip, 'ep', d.ep,
    'sifreli', d.sifre is not null,
    'uye', (select coalesce(jsonb_agg(jsonb_build_object('n', u.n, 'u', u.uid, 'ad', p.nick, 'd', u.durum) order by u.n), '[]'::jsonb)
              from public.oda_uyeleri u left join public.profiles p on p.id = u.uid where u.oda = d.id))
  from public.odalar d where d.id = o
$$;

-- Sunucu duyurusu. Ulaşmazsa oyun bozulmaz: oda_nabiz aynı bilgiyi verir.
create or replace function public.oda_duyur(o uuid) returns void
language plpgsql security definer set search_path = public as $$
begin
  perform realtime.send(jsonb_build_object('ep', d.ep, 'durum', d.durum), 'd', 'oda:' || o || ':0:0', true) from public.odalar d where d.id = o;
exception when others then null;
end $$;

create or replace function public.oda_kod_uret() returns text
language plpgsql volatile security definer set search_path = public, extensions as $$
declare h constant text := 'abcdefghjkmnpqrstuvwxyz23456789'; k text; b bytea; i int; v int;
begin
  loop
    k := '';
    while length(k) < 5 loop
      b := gen_random_bytes(16);
      for i in 0..15 loop v := get_byte(b, i); if v < 248 and length(k) < 5 then k := k || substr(h, 1 + v % 31, 1); end if; end loop;
    end loop;
    exit when not exists (select 1 from public.odalar where kod = k and durum <> 'bitti');
  end loop;
  return k;
end $$;

-- Sahiplik sırası: önce bağlantısı canlı olanlar, içlerinden en önce giren
create or replace function public.oda_siradaki(o uuid) returns smallint
language sql stable security definer set search_path = public as $$
  select u.n from public.oda_uyeleri u where u.oda = o and u.durum = 'var' order by (u.nabiz > now() - interval '12 seconds') desc, u.n limit 1
$$;

-- Oyuncunun önceki odalarından çıkışı. Başlamış oyunda sahiplik kalan ilk üyeye geçer, başlamamış oda kapanır.
create or replace function public.oda_ayril(me uuid, haric uuid) returns void
language plpgsql security definer set search_path = public as $$
declare r record; y smallint;
begin
  for r in select d.id from public.odalar d join public.oda_uyeleri u on u.oda = d.id
            where u.uid = me and u.durum = 'var' and d.durum <> 'bitti' and d.id is distinct from haric order by d.id loop
    perform 1 from public.odalar where id = r.id for update;
    update public.oda_uyeleri set durum = 'cikti' where oda = r.id and uid = me and durum = 'var';
    if not found then continue; end if;
    select public.oda_siradaki(r.id) into y;
    update public.odalar d set
        durum = case when y is null or (d.durum = 'lobi' and d.sahip = (select n from public.oda_uyeleri where oda = d.id and uid = me)) then 'bitti' else d.durum end,
        ep = d.ep + case when d.sahip = (select n from public.oda_uyeleri where oda = d.id and uid = me) then 1 else 0 end,
        sahip = case when y is not null and d.sahip = (select n from public.oda_uyeleri where oda = d.id and uid = me) then y else d.sahip end,
        hareket = now()
      where d.id = r.id;
    perform public.oda_duyur(r.id);
  end loop;
end $$;

create or replace function public.oda_kur_ic(me uuid, p_mod int, p_surum text, p_sifre text, p_oto boolean) returns uuid
language plpgsql security definer set search_path = public, extensions as $$
declare o uuid; i int;
begin
  for i in 1..5 loop
    begin
      insert into public.odalar (kod, mod, surum, sifre, oto)
      values (public.oda_kod_uret(), p_mod, p_surum, case when coalesce(p_sifre, '') = '' then null else crypt(p_sifre, gen_salt('bf', 8)) end, p_oto)
      returning id into o;
      exit;
    exception when unique_violation then o := null;
    end;
  end loop;
  if o is null then raise exception 'tekrar_dene'; end if;
  insert into public.oda_uyeleri (oda, n, uid) values (o, 1, me);
  return o;
end $$;

-- ---------------------------------------------------------------- oyunun çağırdığı işlemler
create or replace function public.oda_ac(p_mod int, p_surum text, p_sifre text default null) returns jsonb
language plpgsql security definer set search_path = public as $$
declare me uuid := public.oda_ben(); o uuid;
begin
  if p_mod is null or p_mod not in (2, 3, 4) or p_surum is null or p_surum !~ '^\d{1,3}\.\d{1,3}$' or char_length(coalesce(p_sifre, '')) > 24 then raise exception 'gecersiz'; end if;
  if not public.rate_ok('oda_ac', 20, interval '10 minutes') then raise exception 'cok_fazla'; end if;
  delete from public.eslesme_sirasi where uid = me;
  perform public.oda_ayril(me, null);
  o := public.oda_kur_ic(me, p_mod, p_surum, p_sifre, false);
  if random() < 0.05 then
    delete from public.odalar where hareket < now() - interval '1 day';
    delete from public.eslesme_sirasi where nabiz < now() - interval '1 hour';
  end if;
  return public.oda_hal(o) || jsonb_build_object('ben', 1);
end $$;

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

-- Yaşam belirtisi ve odanın güncel hâli
create or replace function public.oda_nabiz(p_oda uuid) returns jsonb
language plpgsql security definer set search_path = public as $$
declare me uuid := public.oda_ben(); y smallint; b text;
begin
  update public.oda_uyeleri set nabiz = now() where oda = p_oda and uid = me and durum = 'var' returning n into y;
  if y is null then
    select durum into b from public.oda_uyeleri where oda = p_oda and uid = me;
    return jsonb_build_object('hata', coalesce(b, 'yok'));
  end if;
  update public.odalar set hareket = now() where id = p_oda and sahip = y and hareket < now() - interval '1 minute';
  return public.oda_hal(p_oda) || jsonb_build_object('ben', y);
end $$;

create or replace function public.oda_cik(p_oda uuid) returns void
language plpgsql security definer set search_path = public as $$
declare me uuid := public.oda_ben(); y smallint; d public.odalar; yeni smallint;
begin
  select * into d from public.odalar where id = p_oda for update;
  if not found then return; end if;
  update public.oda_uyeleri set durum = 'cikti' where oda = p_oda and uid = me and durum = 'var' returning n into y;
  if y is null then return; end if;
  select public.oda_siradaki(p_oda) into yeni;
  if yeni is null or (d.durum = 'lobi' and d.sahip = y) then update public.odalar set durum = 'bitti', hareket = now() where id = p_oda;
  elsif d.sahip = y then update public.odalar set sahip = yeni, ep = ep + 1, hareket = now() where id = p_oda;
  end if;
  perform public.oda_duyur(p_oda);
end $$;

-- Yalnızca oda sahibi
create or replace function public.oda_basla(p_oda uuid) returns boolean
language plpgsql security definer set search_path = public as $$
declare me uuid := public.oda_ben();
begin
  update public.odalar d set durum = 'oyun', hareket = now()
   where d.id = p_oda and d.durum = 'lobi' and exists (select 1 from public.oda_uyeleri u where u.oda = d.id and u.n = d.sahip and u.uid = me and u.durum = 'var');
  if not found then return false; end if;
  perform public.oda_duyur(p_oda);
  return true;
end $$;

create or replace function public.oda_cikar(p_oda uuid, p_n int) returns boolean
language plpgsql security definer set search_path = public as $$
declare me uuid := public.oda_ben(); d public.odalar;
begin
  select * into d from public.odalar where id = p_oda and durum = 'lobi' for update;
  if not found or p_n is null or p_n = d.sahip or not exists (select 1 from public.oda_uyeleri where oda = p_oda and n = d.sahip and uid = me and durum = 'var') then return false; end if;
  update public.oda_uyeleri set durum = 'atildi' where oda = p_oda and n = p_n and durum = 'var';
  if not found then return false; end if;
  delete from public.oda_davetleri v using public.oda_uyeleri u where v.oda = p_oda and u.oda = p_oda and u.n = p_n and v.uid = u.uid;
  perform public.oda_duyur(p_oda);
  return true;
end $$;

-- Oda sahibinden 9 saniyedir ses yoksa sahiplik, isteyen etkin üyeye geçer
create or replace function public.oda_devral(p_oda uuid, p_ep int) returns jsonb
language plpgsql security definer set search_path = public as $$
declare me uuid := public.oda_ben(); d public.odalar; y smallint; son timestamptz;
begin
  select * into d from public.odalar where id = p_oda and durum = 'oyun' for update;
  if not found then return jsonb_build_object('hata', 'yok'); end if;
  select n into y from public.oda_uyeleri where oda = p_oda and uid = me and durum = 'var';
  if y is null then return jsonb_build_object('hata', 'yok'); end if;
  select case when durum = 'var' then nabiz end into son from public.oda_uyeleri where oda = p_oda and n = d.sahip;
  if d.ep = p_ep and d.sahip <> y and (son is null or son < now() - interval '9 seconds') then
    update public.odalar set sahip = y, ep = ep + 1, hareket = now() where id = p_oda;
    update public.oda_uyeleri set nabiz = now() where oda = p_oda and n = y;
    perform public.oda_duyur(p_oda);
  end if;
  return public.oda_hal(p_oda) || jsonb_build_object('ben', y);
end $$;

-- Eşleşme: sırada bekleyen oyuncu bunu yaklaşık 2 saniyede bir çağırır
create or replace function public.es_ara(p_mod int, p_surum text, p_onay boolean default false) returns jsonb
language plpgsql security definer set search_path = public as $$
declare me uuid := public.oda_ben(); s public.eslesme_sirasi; g uuid[]; k int; o uuid; i int; hepsi boolean; l jsonb; m int;
begin
  if p_mod is null or p_mod not in (3, 4) or p_surum is null or p_surum !~ '^\d{1,3}\.\d{1,3}$' then raise exception 'gecersiz'; end if;
  perform pg_advisory_xact_lock(87010, p_mod);
  select * into s from public.eslesme_sirasi where uid = me;
  -- eşleşmiş: odasını öğrenir
  if found and s.oda is not null then
    if s.mod = p_mod and exists (select 1 from public.odalar d join public.oda_uyeleri u on u.oda = d.id and u.uid = me and u.durum = 'var' where d.id = s.oda and d.durum <> 'bitti') and s.nabiz > now() - interval '30 seconds' then
      delete from public.eslesme_sirasi where uid = me;
      return public.oda_hal(s.oda) || jsonb_build_object('ben', (select n from public.oda_uyeleri where oda = s.oda and uid = me));
    end if;
    delete from public.eslesme_sirasi where uid = me;
  end if;
  insert into public.eslesme_sirasi as e (uid, mod, surum, onay)
  values (me, p_mod, p_surum, coalesce(p_onay, false))
  on conflict (uid) do update set mod = excluded.mod, surum = excluded.surum, onay = excluded.onay, nabiz = now(), oda = null,
    girdi = case when e.nabiz < now() - interval '10 seconds' or e.mod <> excluded.mod or e.surum <> excluded.surum then now() else e.girdi end;
  -- sıradakiler: son 7 saniyede sesi çıkmış, birbirini engellememiş oyuncular
  g := array[]::uuid[];
  for s in select * from public.eslesme_sirasi e where e.mod = p_mod and e.surum = p_surum and e.oda is null and e.nabiz > now() - interval '7 seconds' order by e.girdi, e.uid loop
    if not exists (select 1 from unnest(g) x where public.oda_engelli(x, s.uid)) then g := g || s.uid; end if;
    exit when cardinality(g) = p_mod;
  end loop;
  k := cardinality(g);
  select coalesce(bool_and(e.onay), false) into hepsi from public.eslesme_sirasi e where e.uid = any (g);
  if me = any (g) and (k = p_mod or (k >= 2 and hepsi)) then
    m := case when p_mod = 4 then 4 when k = 3 then 3 else 2 end;
    for i in 1..k loop perform public.oda_ayril(g[i], null); end loop;
    o := public.oda_kur_ic(g[1], m, p_surum, null, true);
    for i in 2..k loop insert into public.oda_uyeleri (oda, n, uid) values (o, i, g[i]); end loop;
    update public.eslesme_sirasi set oda = o, nabiz = now() where uid = any (g) and uid <> me;
    delete from public.eslesme_sirasi where uid = me;
    return public.oda_hal(o) || jsonb_build_object('ben', array_position(g, me));
  end if;
  -- onay, sırada tek kalınca düşer
  if k < 2 then update public.eslesme_sirasi set onay = false where uid = me; end if;
  select coalesce(jsonb_agg(jsonb_build_object('u', e.uid, 'ad', p.nick, 'ok', e.onay, 'y', floor(extract(epoch from now() - e.girdi) * 1000)::int) order by e.girdi, e.uid), '[]'::jsonb) into l
    from public.eslesme_sirasi e left join public.profiles p on p.id = e.uid where e.uid = any (case when me = any (g) then g else array[me] end);
  return jsonb_build_object('bekle', l);
end $$;

create or replace function public.es_cik() returns void
language sql security definer set search_path = public as $$ delete from public.eslesme_sirasi where uid = auth.uid() $$;

-- Davet: yalnızca arkadaşa, yalnızca içinde olunan odaya. Oda şifresi gönderilmez, davetli şifresiz girer.
create or replace function public.davet_gonder(p_oda uuid, p_kime uuid) returns boolean
language plpgsql security definer set search_path = public as $$
declare me uuid := public.oda_ben(); d public.odalar;
begin
  select o.* into d from public.odalar o join public.oda_uyeleri u on u.oda = o.id and u.uid = me and u.durum = 'var' where o.id = p_oda and o.durum = 'lobi' and not o.oto;
  if not found or p_kime is null or p_kime = me then return false; end if;
  if not exists (select 1 from public.friendships f where f.status = 'accepted' and ((f.requester = me and f.addressee = p_kime) or (f.requester = p_kime and f.addressee = me)))
     or public.oda_engelli(me, p_kime) then return false; end if;
  if exists (select 1 from public.oda_uyeleri where oda = p_oda and uid = p_kime and durum = 'atildi') then return false; end if;
  if not public.rate_ok('davet', 30, interval '10 minutes') then raise exception 'cok_fazla'; end if;
  insert into public.oda_davetleri (oda, uid, gonderen) values (p_oda, p_kime, me) on conflict (oda, uid) do update set gonderen = excluded.gonderen, at = now();
  perform realtime.send(jsonb_build_object('t', 'inv', 'by', me, 'nick', (select nick from public.profiles where id = me), 'oda', d.id, 'code', d.kod), 'k', 'kisi:' || p_kime, true);
  return true;
end $$;

create or replace function public.davet_yanit(p_oda uuid, p_kabul boolean, p_neden text default null) returns void
language plpgsql security definer set search_path = public as $$
declare me uuid := public.oda_ben(); g uuid;
begin
  select gonderen into g from public.oda_davetleri where oda = p_oda and uid = me and at > now() - interval '10 minutes';
  if g is null or not public.rate_ok('davet_yanit', 30, interval '10 minutes') then return; end if;
  if not coalesce(p_kabul, false) then delete from public.oda_davetleri where oda = p_oda and uid = me; end if;
  perform realtime.send(jsonb_build_object('t', 'invr', 'by', me, 'nick', (select nick from public.profiles where id = me), 'ok', coalesce(p_kabul, false), 'why', case when p_neden in ('busy', 'red') then p_neden else '' end), 'k', 'kisi:' || g, true);
end $$;

-- Arkadaşlık isteği ya da kabulü varsa karşı tarafa anında haber verir
create or replace function public.arkadas_haber(p_kime uuid) returns void
language plpgsql security definer set search_path = public as $$
declare me uuid := public.oda_ben(); t text;
begin
  select case when f.status = 'accepted' then 'fra' when f.requester = me then 'frq' end into t from public.friendships f
   where (f.requester = me and f.addressee = p_kime) or (f.requester = p_kime and f.addressee = me);
  if t is null or public.oda_engelli(me, p_kime) or not public.rate_ok('haber', 30, interval '10 minutes') then return; end if;
  perform realtime.send(jsonb_build_object('t', t, 'by', me), 'k', 'kisi:' || p_kime, true);
end $$;

-- ---------------------------------------------------------------- kanal izinleri
-- Oda kanalının adı: oda:<oda>:<gönderen üye>:<alıcı üye>. 0:0 sunucu duyurusudur.
create or replace function public.oda_kanal(p_konu text, p_yaz boolean) returns boolean
language plpgsql stable security definer set search_path = public as $$
declare me uuid := auth.uid(); a text[]; y smallint;
begin
  if me is null or p_konu is null then return false; end if;
  if p_konu like 'kisi:%' then return not p_yaz and p_konu = 'kisi:' || me; end if;
  a := regexp_match(p_konu, '^oda:([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}):(\d{1,2}):(\d{1,2})$');
  if a is null then return false; end if;
  select u.n into y from public.oda_uyeleri u join public.odalar d on d.id = u.oda where u.oda = a[1]::uuid and u.uid = me and u.durum = 'var' and d.durum <> 'bitti';
  if y is null then return false; end if;
  if p_yaz then return y = a[2]::int and a[3]::int <> y and a[3]::int > 0; end if;
  return y = a[2]::int or y = a[3]::int or (a[2] = '0' and a[3] = '0');
end $$;

drop policy if exists fa_oda_oku on realtime.messages;
create policy fa_oda_oku on realtime.messages for select to authenticated
  using (extension in ('broadcast', 'presence') and public.oda_kanal((select realtime.topic()), false));
drop policy if exists fa_oda_yaz on realtime.messages;
create policy fa_oda_yaz on realtime.messages for insert to authenticated
  with check (extension in ('broadcast', 'presence') and public.oda_kanal((select realtime.topic()), true));

-- ---------------------------------------------------------------- yetkiler
revoke all on function public.oda_ben(), public.oda_engelli(uuid, uuid), public.oda_hal(uuid), public.oda_duyur(uuid), public.oda_kod_uret(), public.oda_siradaki(uuid),
  public.oda_ayril(uuid, uuid), public.oda_kur_ic(uuid, int, text, text, boolean) from public, anon, authenticated;
revoke all on function public.oda_ac(int, text, text), public.oda_gir(text, text, text), public.oda_nabiz(uuid), public.oda_cik(uuid), public.oda_basla(uuid),
  public.oda_cikar(uuid, int), public.oda_devral(uuid, int), public.es_ara(int, text, boolean), public.es_cik(), public.davet_gonder(uuid, uuid),
  public.davet_yanit(uuid, boolean, text), public.arkadas_haber(uuid), public.oda_kanal(text, boolean) from public, anon;
grant execute on function public.oda_ac(int, text, text), public.oda_gir(text, text, text), public.oda_nabiz(uuid), public.oda_cik(uuid), public.oda_basla(uuid),
  public.oda_cikar(uuid, int), public.oda_devral(uuid, int), public.es_ara(int, text, boolean), public.es_cik(), public.davet_gonder(uuid, uuid),
  public.davet_yanit(uuid, boolean, text), public.arkadas_haber(uuid), public.oda_kanal(text, boolean) to authenticated;

commit;

-- Kontrol: dört satırda da TAMAM yazmalı
select 'Oda tabloları kapalı' as kontrol,
       case when (select count(*) = 4 and bool_and(relrowsecurity) from pg_class where oid in ('public.odalar'::regclass, 'public.oda_uyeleri'::regclass, 'public.oda_davetleri'::regclass, 'public.eslesme_sirasi'::regclass))
             and not has_table_privilege('authenticated', 'public.odalar', 'select') and not has_table_privilege('anon', 'public.oda_uyeleri', 'select') then 'TAMAM' else 'HATA' end as sonuc
union all
select 'Oda işlemleri hazır',
       case when has_function_privilege('authenticated', 'public.oda_ac(int,text,text)', 'execute') and has_function_privilege('authenticated', 'public.es_ara(int,text,boolean)', 'execute')
             and not has_function_privilege('anon', 'public.oda_gir(text,text,text)', 'execute') and not has_function_privilege('authenticated', 'public.oda_kur_ic(uuid,int,text,text,boolean)', 'execute') then 'TAMAM' else 'HATA' end
union all
select 'Kanal izinleri hazır',
       case when (select count(*) = 2 from pg_policies where schemaname = 'realtime' and tablename = 'messages' and policyname in ('fa_oda_oku', 'fa_oda_yaz')) then 'TAMAM' else 'HATA' end
union all
select 'Başka kanal izni yok',
       case when not exists (select 1 from pg_policies where schemaname = 'realtime' and tablename = 'messages' and policyname not in ('fa_oda_oku', 'fa_oda_yaz')) then 'TAMAM' else 'HATA' end;
