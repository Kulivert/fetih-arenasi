-- Fetih Arenası v2.91: her oyuncuya 7 haneli oyuncu ID'si (21 Aralık 2026)
-- Güvenli: tekrar çalıştırılabilir, mevcut ID'leri değiştirmez, hiçbir veri silmez.
--   * profiles.pid: 7 karakter, yalnızca BÜYÜK HARF ve rakam. Üretilen ID'lerde karışmasın diye 0, 1, O, I kullanılmaz.
--   * Mevcut tüm oyunculara rastgele ID atanır. Yeni hesaplara kayıt anında otomatik atanır.
--   * Oyuncu ID'sini istemciden değiştiremez (SQL Editor'dan yönetici değiştirebilir).
--   * Yönetici hesabının ID'si BJK1903 olur (birden fazla yönetici varsa yalnızca ilki; sonuç tablosunda görürsün).
--   * claim_google_bonus(): Google hesabı bağlayan/giriş yapan oyuncuya 100 altın (her Google hesabı için bir kez).
--   * my_pid(): oyuncu kendi ID'sini okur. friend_request: kullanıcı adı ya da ID ile (#BJK1903) arkadaş isteği.
-- supabase-v290.sql önce çalıştırılmış olmalı.

alter table public.profiles add column if not exists pid text;

create or replace function public.gen_pid() returns text
language plpgsql volatile as $$
declare
  alfa constant text := 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  s text;
  i int;
begin
  loop
    s := '';
    for i in 1..7 loop
      s := s || substr(alfa, 1 + floor(random() * length(alfa))::int, 1);
    end loop;
    exit when not exists (select 1 from public.profiles where pid = s);
  end loop;
  return s;
end $$;

-- Yeni hesaplara kayıt anında ID ver
create or replace function public.profiles_pid_set() returns trigger
language plpgsql as $$
begin
  if new.pid is null then new.pid := public.gen_pid(); end if;
  return new;
end $$;
drop trigger if exists profiles_pid_set on public.profiles;
create trigger profiles_pid_set before insert on public.profiles
for each row execute function public.profiles_pid_set();

-- İstemci ID'yi değiştiremesin (auth.uid() boşsa: SQL Editor / sunucu, serbest)
create or replace function public.profiles_pid_lock() returns trigger
language plpgsql as $$
begin
  if new.pid is distinct from old.pid and auth.uid() is not null then
    raise exception 'pid_degismez';
  end if;
  return new;
end $$;
drop trigger if exists profiles_pid_lock on public.profiles;
create trigger profiles_pid_lock before update on public.profiles
for each row execute function public.profiles_pid_lock();

-- Mevcut oyunculara ID ata (yalnızca ID'si olmayanlara)
update public.profiles set pid = public.gen_pid() where pid is null;

create unique index if not exists profiles_pid_uniq on public.profiles (pid);
do $$ begin
  alter table public.profiles add constraint profiles_pid_bicim check (pid ~ '^[A-Z0-9]{7}$');
exception when duplicate_object then null; end $$;

-- Yönetici ID'si
update public.profiles set pid = 'BJK1903'
 where id = (select id from public.admins order by id limit 1)
   and pid is distinct from 'BJK1903'
   and not exists (select 1 from public.profiles x where x.pid = 'BJK1903');

create or replace function public.my_pid() returns text
language sql stable security definer set search_path to 'public' as $$
  select pid from public.profiles where id = auth.uid();
$$;
grant execute on function public.my_pid() to authenticated;

create or replace function public.friend_request(n text)
returns text language plpgsql security definer set search_path to 'public' as $$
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
  -- '#BJK1903' yalnızca oyuncu ID'siyle arar. Başında '#' yoksa önce kullanıcı adı, bulunamazsa 7 haneli ID denenir.
  if left(q, 1) = '#' then
    select id into t from public.profiles where pid = upper(substr(q, 2)) and status <> 'blocked';
  else
    select id into t from public.profiles where lower(nick) = lower(q) and status <> 'blocked';
    if t is null and q ~ '^[A-Za-z0-9]{7}$' then
      select id into t from public.profiles where pid = upper(q) and status <> 'blocked';
    end if;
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
  insert into public.friendships(requester, addressee) values (me, t);
  return 'sent';
end $$;

-- Google hesabı bağlama ödülü: 100 altın, her Google hesabı için yalnızca bir kez
-- (anahtar Google'ın hesap numarasıdır; oyun hesabı silinip yeniden açılsa da aynı Google hesabı tekrar alamaz).
create table if not exists public.google_bonus (
  sub text primary key,
  uid uuid not null,
  at timestamptz not null default now()
);
alter table public.google_bonus enable row level security;
revoke all on table public.google_bonus from anon, authenticated;

create or replace function public.claim_google_bonus() returns json
language plpgsql security definer set search_path = public as $$
declare
  me uuid := auth.uid();
  g text;
  n int;
  w public.wallet;
begin
  if me is null then raise exception 'giris'; end if;
  select coalesce(identity_data ->> 'sub', provider_id) into g
    from auth.identities where user_id = me and provider = 'google' limit 1;
  if g is null then return json_build_object('granted', false); end if;
  insert into public.google_bonus(sub, uid) values (g, me) on conflict (sub) do nothing;
  get diagnostics n = row_count;
  insert into public.wallet(id) values (me) on conflict (id) do nothing;
  if n = 0 then
    select * into w from public.wallet where id = me;
    return json_build_object('granted', false, 'gold', w.gold);
  end if;
  update public.wallet set gold = gold + 100, updated_at = now() where id = me returning * into w;
  return json_build_object('granted', true, 'added', 100, 'gold', w.gold);
end $$;
revoke all on function public.claim_google_bonus() from public;
grant execute on function public.claim_google_bonus() to authenticated;

select p.nick as yonetici_adi, p.pid as yonetici_id from public.profiles p join public.admins a on a.id = p.id;
select count(*) as toplam_oyuncu, count(pid) as id_si_olan, count(distinct pid) as farkli_id from public.profiles;
