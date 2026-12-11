-- Fetih Arenası v3.73: Profil resmi kaydedilememe sorunu
-- Sahip olunmayan bir çerçeve takılıyken (ör. yönetici hesabı Normal moddayken)
-- profil resmi/fotoğrafı kaydı tamamen reddediliyordu. Artık çerçeve yoksayılıp resim kaydedilir.
-- Supabase > SQL Editor'da bir kez çalıştır. Tekrar çalıştırmak güvenlidir.

create table if not exists public.admin_mode (
  id uuid primary key references auth.users(id) on delete cascade,
  normal boolean not null default false,
  alt_equipped jsonb not null default '{}'
);
alter table public.admin_mode enable row level security;
create or replace function public.is_admin_eff() returns boolean
language sql stable security definer set search_path = public as $$
  select public.is_admin() and not coalesce((select normal from public.admin_mode where id = auth.uid()), false)
$$;
grant execute on function public.is_admin_eff() to authenticated;

create or replace function public.set_my_look(a smallint, p text, fr text default null) returns void
language plpgsql security definer set search_path = public as $$
declare f text := nullif(fr, '');
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if a is not null and (a < 0 or a > 14) then raise exception 'Geçersiz avatar'; end if;
  if p is not null and (length(p) > 40000 or p not like 'data:image/jpeg;base64,%') then raise exception 'Geçersiz fotoğraf'; end if;
  if a is not null and a >= 11 and not public.is_admin_eff() and not exists (
      select 1 from public.wallet where id = auth.uid()
        and ('av_' || case a when 11 then 'kurt' when 12 then 'kaplan' when 13 then 'boga' else 'ejder' end) = any(owned)) then
    raise exception 'Bu avatar sana ait değil';
  end if;
  if f is not null and not public.is_admin_eff() and not exists (select 1 from public.wallet where id = auth.uid() and f = any(owned)) then
    f := null;   -- sahip olunmayan çerçeve sessizce çıkarılır
  end if;
  insert into public.profile_looks(id, avatar, photo, frame, updated_at) values (auth.uid(), a, p, f, now())
  on conflict (id) do update set avatar = excluded.avatar, photo = excluded.photo, frame = excluded.frame, updated_at = now();
end $$;
grant execute on function public.set_my_look(smallint, text, text) to authenticated;
