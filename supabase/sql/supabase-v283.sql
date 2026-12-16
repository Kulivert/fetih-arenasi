-- Fetih Arenası v2.83: engellenen oyuncular hesaba bağlı olsun (cihaz değişince de korunur).
-- Tabloya oyundan doğrudan erişim kapalı (RLS açık, kural yok). Yalnızca aşağıdaki fonksiyonlar kullanılır.
-- Hesap silinince hem engelleyenin hem engellenenin satırları otomatik silinir.

create table if not exists public.blocked_players (
  uid uuid not null references auth.users(id) on delete cascade,
  target uuid not null references auth.users(id) on delete cascade,
  nick text,
  created_at timestamptz not null default now(),
  primary key (uid, target),
  check (uid <> target)
);
alter table public.blocked_players enable row level security;
revoke all on public.blocked_players from anon, authenticated;

create or replace function public.block_player(t uuid, n text default null)
returns void language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then raise exception 'giris gerekli'; end if;
  if t is null or t = auth.uid() then raise exception 'gecersiz oyuncu'; end if;
  if (select count(*) from public.blocked_players where uid = auth.uid()) >= 200 then
    raise exception 'Engel listesi dolu';
  end if;
  insert into public.blocked_players(uid, target, nick)
  values (auth.uid(), t, left(coalesce(n, ''), 16))
  on conflict (uid, target) do update set nick = excluded.nick;
end $$;

create or replace function public.unblock_player(t uuid)
returns void language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then raise exception 'giris gerekli'; end if;
  delete from public.blocked_players where uid = auth.uid() and target = t;
end $$;

create or replace function public.my_blocks()
returns table(target uuid, nick text) language sql security definer stable set search_path = public as $$
  select b.target, b.nick from public.blocked_players b
  where b.uid = auth.uid() order by b.created_at limit 200
$$;

revoke all on function public.block_player(uuid, text) from public, anon;
revoke all on function public.unblock_player(uuid) from public, anon;
revoke all on function public.my_blocks() from public, anon;
grant execute on function public.block_player(uuid, text) to authenticated;
grant execute on function public.unblock_player(uuid) to authenticated;
grant execute on function public.my_blocks() to authenticated;
