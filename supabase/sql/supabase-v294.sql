-- v294: Arkadaş eklerken ID'nin başında # zorunlu. Tekrar çalıştırılabilir.
--   * "#BJK1903" oyuncu ID'siyle arar; "BJK1903" artık yalnızca kullanıcı adı olarak aranır.
-- friend_request bunun dışında v291 hâliyle aynıdır. Arkadaşlıklara ve kayıtlara dokunmaz.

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
  insert into public.friendships(requester, addressee) values (me, t);
  return 'sent';
end $$;

-- Kontrol: diyez_zorunlu true olmalı
select position('upper(q)' in pg_get_functiondef('public.friend_request(text)'::regprocedure)) = 0 as diyez_zorunlu;
