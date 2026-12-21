-- Fetih Arenası v2.90: misafir hesabı sunucu tarafında da arkadaş isteği gönderemez.
-- friend_request, v2.84 hâliyle aynıdır; yalnızca başa misafir denetimi eklenmiştir.
--   * Misafir = e-postası @misafir.fetiharenasi.app ile biten ve Google'a bağlı olmayan hesap.
--   * Google'a bağlanan misafir normal oyuncu gibi arkadaş ekleyebilir.
-- Bu dosya yalnızca SQL fonksiyonunu değiştirir; tablo ya da veri silmez. Güvenle tekrar çalıştırılabilir.

create or replace function public.friend_request(n text)
returns text language plpgsql security definer set search_path to 'public' as $$
declare
  me uuid := auth.uid();
  t uuid;
  e public.friendships;
begin
  if me is null then raise exception 'giris'; end if;
  -- Misafir (Google'a bağlanmamış) hesap arkadaş isteği gönderemez / kabul ettiremez.
  if exists (select 1 from auth.users u where u.id = me and u.email like '%@misafir.fetiharenasi.app')
     and not exists (select 1 from auth.identities i where i.user_id = me and i.provider = 'google') then
    raise exception 'misafir_yasak';
  end if;
  select id into t from public.profiles
   where lower(nick) = lower(trim(n)) and status <> 'blocked';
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

select 'v2.90 tamam' as sonuc;
