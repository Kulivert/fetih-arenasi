-- Fetih Arenası v2.84: engellenen oyuncu arkadaşlık isteği gönderemez / kabul ettiremez (sunucu tarafı).
-- supabase-v283.sql (blocked_players) önce çalıştırılmış olmalı.
-- friend_request ve friend_respond, mevcut hâlleriyle aynıdır; yalnızca engel denetimi eklenmiştir.
--   * Karşı taraf seni engellediyse: 'bulunamadi' döner (engellendiğini belli etmez).
--   * Sen karşı tarafı engellediysen: 'engelli' döner (oyun açıklayıcı mesaj gösterir).
--   * friend_respond: iki taraftan biri diğerini engellediyse istek kabul edilmez, silinir.
-- Ayrıca: aralarında engel olan çiftlerin eski arkadaşlık/istek kayıtları temizlenir
-- (oyun engelleme sırasında zaten kaldırıyor; v283 öncesi yalnızca cihazda tutulan engeller için).

create or replace function public.friend_request(n text)
returns text language plpgsql security definer set search_path to 'public' as $$
declare
  me uuid := auth.uid();
  t uuid;
  e public.friendships;
begin
  if me is null then raise exception 'giris'; end if;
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

create or replace function public.friend_respond(u uuid, ok boolean)
returns void language plpgsql security definer set search_path to 'public' as $$
begin
  if ok and not exists (
       select 1 from public.blocked_players b
        where (b.uid = auth.uid() and b.target = u) or (b.uid = u and b.target = auth.uid())) then
    update public.friendships set status = 'accepted'
     where requester = u and addressee = auth.uid() and status = 'pending';
  else
    delete from public.friendships
     where requester = u and addressee = auth.uid() and status = 'pending';
  end if;
end $$;

delete from public.friendships f
 where exists (
   select 1 from public.blocked_players b
    where (b.uid = f.requester and b.target = f.addressee)
       or (b.uid = f.addressee and b.target = f.requester));
