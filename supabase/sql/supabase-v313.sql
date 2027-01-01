-- Fetih Arenası v313: telefon bildirimleri. Bir kez çalıştır, tekrar çalıştırmak güvenlidir.
--   * Yalnızca Android uygulamasında izin veren oyunculara gider. Uygulamanın yeni sürümü yayına girmeden hiç kimseye bildirim gitmez.
--   * Bildirimleri "bildirim-gonder" Edge Function'ı Firebase'e iletir (supabase/functions/bildirim-gonder).
--   * Hatırlatmalar her gün 19.30'da (Türkiye saati) seçilir, oyuncu başına günde en fazla bir tanedir.
create extension if not exists pg_net;
create extension if not exists pg_cron;
begin;

create table if not exists public.bildirim_cihaz (
  token text primary key,
  uid uuid not null references auth.users (id) on delete cascade,
  hatir boolean not null default true,  -- false: yalnızca davet ve arkadaşlık bildirimleri
  at timestamptz not null default now()
);
create index if not exists bildirim_cihaz_uid on public.bildirim_cihaz (uid);

create table if not exists public.bildirim_kuyruk (
  id bigint generated always as identity primary key,
  uid uuid not null references auth.users (id) on delete cascade,
  tur text not null check (tur in ('davet', 'istek', 'kabul', 'seri', 'odul', 'geri', 'sezon', 'duyuru', 'deneme')),
  baslik text not null,
  metin text not null,
  veri jsonb not null default '{}'::jsonb,
  gonderen uuid references auth.users (id) on delete cascade,
  at timestamptz not null default now(),
  son timestamptz not null,
  alindi boolean not null default false
);
create index if not exists bildirim_kuyruk_bekleyen on public.bildirim_kuyruk (id) where not alindi;
create index if not exists bildirim_kuyruk_uid on public.bildirim_kuyruk (uid, at);

alter table public.bildirim_cihaz enable row level security;
alter table public.bildirim_kuyruk enable row level security;
revoke all on public.bildirim_cihaz, public.bildirim_kuyruk from public, anon, authenticated;

-- ---------------------------------------------------------------- oyuncunun çağırdıkları
-- Telefonu kaydeder ya da tercihini günceller. Aynı telefonda başka hesaba geçilirse kayıt yeni hesaba taşınır.
create or replace function public.bildirim_kayit(p_token text, p_hatir boolean default true) returns boolean
language plpgsql security definer set search_path = public as $$
declare me uuid := auth.uid();
begin
  if me is null then raise exception 'giris'; end if;
  if p_token is null or length(p_token) not between 20 and 1000 or p_token !~ '^[A-Za-z0-9_:.-]+$' then raise exception 'gecersiz'; end if;
  if not public.rate_ok('bildirim', 30, interval '1 hour') then raise exception 'cok_fazla'; end if;
  insert into public.bildirim_cihaz (token, uid, hatir) values (p_token, me, coalesce(p_hatir, true))
    on conflict (token) do update set uid = excluded.uid, hatir = excluded.hatir, at = now();
  delete from public.bildirim_cihaz where uid = me and token not in
    (select token from public.bildirim_cihaz where uid = me order by at desc, token limit 5);
  return true;
end $$;

create or replace function public.bildirim_sil(p_token text) returns void
language sql security definer set search_path = public as $$
  delete from public.bildirim_cihaz where token = p_token and uid = auth.uid() $$;

-- ---------------------------------------------------------------- sunucunun iç işleri
-- Gönderici fonksiyonu uyandırır
create or replace function public.bildirim_uyar() returns void
language plpgsql security definer set search_path = public as $$
begin
  perform net.http_post(url := 'https://qggjowbuskkzjghblkwh.supabase.co/functions/v1/bildirim-gonder',
                        body := '{}'::jsonb, headers := '{"content-type":"application/json"}'::jsonb, timeout_milliseconds := 5000);
exception when others then null;  -- bildirim aksarsa oyun işlemi bozulmaz; bekçi yeniden dener
end $$;

-- Tek kişilik bildirim. Kayıtlı telefonu olmayana ya da az önce aynısı gidene yazılmaz.
create or replace function public.bildirim_ekle(p_uid uuid, p_tur text, p_baslik text, p_metin text, p_veri jsonb, p_gonderen uuid, p_sure interval, p_ara interval) returns boolean
language plpgsql security definer set search_path = public as $$
begin
  if not exists (select 1 from public.bildirim_cihaz where uid = p_uid) then return false; end if;
  if exists (select 1 from public.bildirim_kuyruk where uid = p_uid and tur = p_tur and gonderen is not distinct from p_gonderen and at > now() - p_ara) then return false; end if;
  insert into public.bildirim_kuyruk (uid, tur, baslik, metin, veri, gonderen, son)
    values (p_uid, p_tur, p_baslik, p_metin, coalesce(p_veri, '{}'::jsonb), p_gonderen, now() + p_sure);
  perform public.bildirim_uyar();
  return true;
end $$;

create or replace function public.bildirim_davet() returns trigger
language plpgsql security definer set search_path = public as $$
declare ad text; k text;
begin
  select nick into ad from public.profiles where id = new.gonderen;
  select kod into k from public.odalar where id = new.oda;
  if ad is not null and k is not null then
    perform public.bildirim_ekle(new.uid, 'davet', ad || ' seni oyuna davet ediyor', 'Odaya girmek için dokun.', jsonb_build_object('oda', new.oda, 'kod', k), new.gonderen, interval '10 minutes', interval '1 minute');
  end if;
  return null;
exception when others then return null;
end $$;
drop trigger if exists bildirim_davet on public.oda_davetleri;
create trigger bildirim_davet after insert or update of at on public.oda_davetleri for each row execute function public.bildirim_davet();

create or replace function public.bildirim_arkadas() returns trigger
language plpgsql security definer set search_path = public as $$
declare ad text;
begin
  if tg_op = 'INSERT' and new.status = 'pending' then
    select nick into ad from public.profiles where id = new.requester;
    if ad is not null then perform public.bildirim_ekle(new.addressee, 'istek', 'Yeni arkadaşlık isteği', ad || ' arkadaşın olmak istiyor.', null, new.requester, interval '1 day', interval '1 day'); end if;
  elsif tg_op = 'UPDATE' and new.status = 'accepted' and old.status <> 'accepted' then
    select nick into ad from public.profiles where id = new.addressee;
    if ad is not null then perform public.bildirim_ekle(new.requester, 'kabul', ad || ' artık arkadaşın', 'Arkadaşlık isteğin kabul edildi.', null, new.addressee, interval '1 day', interval '1 day'); end if;
  end if;
  return null;
exception when others then return null;
end $$;
drop trigger if exists bildirim_arkadas on public.friendships;
create trigger bildirim_arkadas after insert or update of status on public.friendships for each row execute function public.bildirim_arkadas();

-- Günlük hatırlatma. g: son girişten bu yana geçen gün (0: bugün girdi, bildirim gitmez).
--   1: seri ya da günlük ödül (haftada en fazla 3)   2, 4, 8: bir, üç ve yedi gün girmeyene çağrı   sonrası: gitmez
create or replace function public.bildirim_gunluk() returns int
language plpgsql security definer set search_path = public as $$
declare bugun date := (now() at time zone 'Europe/Istanbul')::date; basladi boolean; bitiyor int; n int;
begin
  perform pg_advisory_xact_lock(87013);
  select exists (select 1 from public.seasons where starts_at between now() - interval '24 hours' and now()) into basladi;
  select id into bitiyor from public.seasons where not closed and ends_at > now() + interval '24 hours' and ends_at <= now() + interval '48 hours' limit 1;
  with o as (
    select p.id, coalesce(w.login_streak, 0) as seri, w.login_day,
           bugun - greatest((coalesce(p.last_seen, p.created_at) at time zone 'Europe/Istanbul')::date, w.login_day) as g
      from public.profiles p left join public.wallet w on w.id = p.id
     where coalesce(p.status, '') <> 'blocked'
       and exists (select 1 from public.bildirim_cihaz c where c.uid = p.id and c.hatir)
       and not exists (select 1 from public.bildirim_kuyruk k where k.uid = p.id and k.at > now() - interval '20 hours' and k.tur in ('seri', 'odul', 'geri', 'sezon', 'duyuru'))
  ), s as (
    select o.*, case
        when g between 1 and 30 and basladi then 'sezon1'
        when g between 1 and 30 and bitiyor is not null and exists (select 1 from public.player_stats t where t.uid = o.id and t.season = bitiyor and t.games > 0) then 'sezon2'
        when g = 1 and (select count(*) from public.bildirim_kuyruk k where k.uid = o.id and k.tur in ('seri', 'odul') and k.at > now() - interval '7 days') < 3
          then case when seri >= 3 and login_day = bugun - 1 then 'seri' else 'odul' end
        when g = 2 then 'geri1' when g = 4 then 'geri3' when g = 8 then 'geri7' end as m
      from o
  )
  insert into public.bildirim_kuyruk (uid, tur, baslik, metin, son)
  select id, rtrim(m, '1237'),
         case m when 'sezon1' then 'Yeni sezon başladı' when 'sezon2' then 'Sezonun bitmesine 1 gün kaldı'
                when 'seri' then seri || ' günlük serin bu gece bitiyor' when 'odul' then 'Günlük ödülün hazır'
                when 'geri1' then 'Kalen seni bekliyor' when 'geri3' then 'Üç gündür sefere çıkmadın' else 'Haritada yerin hâlâ hazır' end,
         case m when 'sezon1' then 'Herkes sıfırdan başlıyor. Yerini şimdi al.' when 'sezon2' then 'Sıralamadaki yerini yükseltmek için son şansın.'
                when 'seri' then 'Serini korumak için bugün oyuna gir.' when 'odul' then 'Bugünkü altınını almayı unutma.'
                when 'geri1' then 'Bugün bir fetih yapmaya ne dersin?' when 'geri3' then 'Bir maç yap, bilgini yeniden konuştur.' else 'Ordun toplandı, komutanını bekliyor.' end,
         now() + interval '3 hours'
    from s where m is not null;
  get diagnostics n = row_count;
  if n > 0 then perform public.bildirim_uyar(); end if;
  return n;
end $$;

-- On dakikada bir: bekleyen bildirim kaldıysa göndericiyi yeniden uyandırır, eskileri siler
create or replace function public.bildirim_bekci() returns void
language plpgsql security definer set search_path = public as $$
begin
  delete from public.bildirim_kuyruk where at < now() - interval '30 days';
  delete from public.bildirim_cihaz where at < now() - interval '180 days';
  if exists (select 1 from public.bildirim_kuyruk where not alindi and son > now()) then perform public.bildirim_uyar(); end if;
end $$;

-- ---------------------------------------------------------------- yönetici duyurusu
-- p_deneme = true: yalnızca yöneticinin kendi telefonuna gider. Dönen sayı: kaç oyuncuya yazıldığı.
create or replace function public.bildirim_duyuru(p_baslik text, p_metin text, p_deneme boolean default true) returns int
language plpgsql security definer set search_path = public as $$
declare me uuid := auth.uid(); b text := trim(coalesce(p_baslik, '')); m text := trim(coalesce(p_metin, '')); n int;
begin
  if me is null or not public.is_admin() then raise exception 'yetki'; end if;
  if length(b) not between 3 and 50 or length(m) not between 3 and 150 then raise exception 'uzunluk'; end if;
  if p_deneme is not false then
    insert into public.bildirim_kuyruk (uid, tur, baslik, metin, son)
      select me, 'deneme', b, m, now() + interval '10 minutes' where exists (select 1 from public.bildirim_cihaz where uid = me);
  else
    perform pg_advisory_xact_lock(87013);
    if exists (select 1 from public.bildirim_kuyruk where tur = 'duyuru' and at > now() - interval '12 hours') then raise exception 'az_once'; end if;
    insert into public.bildirim_kuyruk (uid, tur, baslik, metin, son)
      select distinct c.uid, 'duyuru', b, m, now() + interval '6 hours' from public.bildirim_cihaz c where c.hatir;
  end if;
  get diagnostics n = row_count;
  if n > 0 then perform public.bildirim_uyar(); end if;
  return n;
end $$;

-- ---------------------------------------------------------------- yalnızca gönderici fonksiyonun kullandıkları
create or replace function public.bildirim_al(p_n int default 200) returns jsonb
language plpgsql security definer set search_path = public as $$
declare r jsonb; k int;
begin
  with a as (
    update public.bildirim_kuyruk set alindi = true where id in
      (select id from public.bildirim_kuyruk where not alindi order by id limit least(greatest(p_n, 1), 500) for update skip locked) returning *
  )
  select count(distinct a.id), coalesce(jsonb_agg(jsonb_build_object('token', c.token, 'tur', a.tur, 'baslik', a.baslik, 'metin', a.metin, 'veri', a.veri,
           'ttl', greatest(1, floor(extract(epoch from a.son - now()))::int))) filter (where c.token is not null), '[]'::jsonb) into k, r
    from a left join public.bildirim_cihaz c on c.uid = a.uid and a.son > now() and (c.hatir or a.tur in ('davet', 'istek', 'kabul', 'deneme'));
  return jsonb_build_object('n', k, 'l', r);
end $$;

create or replace function public.bildirim_olu(p_tokenlar text[]) returns void
language sql security definer set search_path = public as $$ delete from public.bildirim_cihaz where token = any (p_tokenlar) $$;

revoke all on function public.bildirim_kayit(text, boolean), public.bildirim_sil(text), public.bildirim_uyar(), public.bildirim_ekle(uuid, text, text, text, jsonb, uuid, interval, interval),
  public.bildirim_davet(), public.bildirim_arkadas(), public.bildirim_gunluk(), public.bildirim_bekci(), public.bildirim_duyuru(text, text, boolean),
  public.bildirim_al(int), public.bildirim_olu(text[]) from public, anon, authenticated;
grant execute on function public.bildirim_kayit(text, boolean), public.bildirim_sil(text), public.bildirim_duyuru(text, text, boolean) to authenticated;
grant execute on function public.bildirim_al(int), public.bildirim_olu(text[]) to service_role;

select cron.schedule('fa-bildirim-gunluk', '30 16 * * *', 'select public.bildirim_gunluk()');  -- 16.30 UTC = 19.30 Türkiye
select cron.schedule('fa-bildirim-bekci', '*/10 * * * *', 'select public.bildirim_bekci()');

notify pgrst, 'reload schema';
commit;

-- Kontrol: dört satır da TAMAM yazmalı
select 'Tablolar kapalı' as kontrol, case when (select count(*) = 2 and bool_and(relrowsecurity) from pg_class where oid in ('public.bildirim_cihaz'::regclass, 'public.bildirim_kuyruk'::regclass))
    and not has_table_privilege('authenticated', 'public.bildirim_cihaz', 'select') and not has_table_privilege('authenticated', 'public.bildirim_kuyruk', 'insert') then 'TAMAM' else 'HATA' end as sonuc
union all select 'Yetkiler', case when has_function_privilege('authenticated', 'public.bildirim_kayit(text, boolean)', 'execute') and not has_function_privilege('anon', 'public.bildirim_kayit(text, boolean)', 'execute')
    and not has_function_privilege('authenticated', 'public.bildirim_al(int)', 'execute') and not has_function_privilege('authenticated', 'public.bildirim_gunluk()', 'execute')
    and has_function_privilege('service_role', 'public.bildirim_al(int)', 'execute') then 'TAMAM' else 'HATA' end
union all select 'Davet ve arkadaşlık', case when (select count(*) = 2 from pg_trigger where tgname in ('bildirim_davet', 'bildirim_arkadas') and not tgisinternal) then 'TAMAM' else 'HATA' end
union all select 'Günlük zamanlama', case when (select count(*) = 2 from cron.job where jobname in ('fa-bildirim-gunluk', 'fa-bildirim-bekci')) then 'TAMAM' else 'HATA' end;
