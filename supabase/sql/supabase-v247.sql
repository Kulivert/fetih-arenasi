-- Fetih Arenası v2.47: profil resmi (hayvan avatarı + isteğe bağlı fotoğraf)
-- Supabase > SQL Editor'da bir kez çalıştır.

create table if not exists public.profile_looks (
  id uuid primary key references auth.users(id) on delete cascade,
  avatar smallint check (avatar is null or (avatar >= 0 and avatar <= 10)),
  photo text check (photo is null or (length(photo) <= 40000 and photo like 'data:image/jpeg;base64,%')),
  updated_at timestamptz not null default now()
);
alter table public.profile_looks enable row level security;
-- doğrudan tablo erişimi yok; yalnızca aşağıdaki fonksiyonlar

create or replace function public.set_my_look(a smallint, p text)
returns void language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if a is not null and (a < 0 or a > 10) then raise exception 'Geçersiz avatar'; end if;
  if p is not null and (length(p) > 40000 or p not like 'data:image/jpeg;base64,%') then raise exception 'Geçersiz fotoğraf'; end if;
  insert into public.profile_looks(id, avatar, photo, updated_at) values (auth.uid(), a, p, now())
  on conflict (id) do update set avatar = excluded.avatar, photo = excluded.photo, updated_at = now();
end $$;

-- Fotoğraf yalnızca kişinin kendisine ve arkadaşlarına gösterilir; diğerlerine sadece avatar.
create or replace function public.get_looks(ids uuid[])
returns table(id uuid, avatar smallint, photo text)
language sql security definer stable set search_path = public as $$
  select l.id, l.avatar,
    case when l.id = auth.uid()
           or exists (select 1 from public.my_friends() f where f.id = l.id and f.rel = 'friend')
         then l.photo else null end
  from public.profile_looks l
  where l.id = any(ids) and auth.uid() is not null
  limit 200
$$;

grant execute on function public.set_my_look(smallint, text) to authenticated;
grant execute on function public.get_looks(uuid[]) to authenticated;
