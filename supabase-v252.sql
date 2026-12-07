-- Fetih Arenası v2.52: profil fotoğrafı artık oyundaki tüm oyunculara görünür
-- supabase-v248.sql çalışmış olmalı. Supabase > SQL Editor'da bir kez çalıştır.
drop function if exists public.get_looks(uuid[]);
create or replace function public.get_looks(ids uuid[])
returns table(id uuid, avatar smallint, photo text, frame text)
language sql security definer stable set search_path = public as $$
  select l.id, l.avatar, l.photo, l.frame
  from public.profile_looks l
  where l.id = any(ids) and auth.uid() is not null
  limit 200
$$;
grant execute on function public.get_looks(uuid[]) to authenticated;
