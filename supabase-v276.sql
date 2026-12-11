-- Fetih Arenası v3.72: Diğer oyuncuların seviyesini görme
-- supabase-v275.sql çalışmış olmalı. Supabase > SQL Editor'da bir kez çalıştır.
create or replace function public.get_levels(ids uuid[])
returns table(id uuid, lvl int)
language sql security definer stable set search_path = public as $$
  select x.id, public.xp_level(x.xp)
  from public.player_xp x
  where x.id = any(ids) and auth.uid() is not null
  limit 200
$$;
grant execute on function public.get_levels(uuid[]) to authenticated;
