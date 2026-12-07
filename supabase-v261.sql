-- Fetih Arenası v2.61: yönetici hesabında mağazadaki tüm ürünler açık
-- supabase-v248.sql çalışmış olmalı. Supabase > SQL Editor'da bir kez çalıştır.
-- ÖNEMLİ: En alttaki satırda E-POSTA yerine yönetici hesabının e-posta adresini yaz.

drop table if exists public.admins cascade;   -- eski/uyumsuz tablo varsa temizler
create table public.admins (id uuid primary key references auth.users(id) on delete cascade);
alter table public.admins enable row level security;   -- doğrudan erişim yok

create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.admins where id = auth.uid())
$$;
grant execute on function public.is_admin() to authenticated;

create or replace function public.my_wallet() returns json
language plpgsql security definer set search_path = public as $$
declare w public.wallet;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid();
  return json_build_object('gold', w.gold, 'owned', w.owned, 'equipped', w.equipped, 'admin', public.is_admin());
end $$;

create or replace function public.set_equipped(slot text, item text) returns void
language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if slot not in ('rc', 'bay', 'fx', 'mu') then raise exception 'Geçersiz alan'; end if;
  if item is not null and item <> '' and not public.is_admin()
     and not exists (select 1 from public.wallet where id = auth.uid() and item = any(owned)) then
    raise exception 'Bu ürün sana ait değil';
  end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  update public.wallet set equipped = case when item is null or item = '' then equipped - slot else equipped || jsonb_build_object(slot, item) end, updated_at = now()
    where id = auth.uid();
end $$;

drop function if exists public.set_my_look(smallint, text);
create or replace function public.set_my_look(a smallint, p text, fr text default null) returns void
language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if a is not null and (a < 0 or a > 14) then raise exception 'Geçersiz avatar'; end if;
  if p is not null and (length(p) > 40000 or p not like 'data:image/jpeg;base64,%') then raise exception 'Geçersiz fotoğraf'; end if;
  if a is not null and a >= 11 and not public.is_admin() and not exists (
      select 1 from public.wallet where id = auth.uid()
        and ('av_' || case a when 11 then 'kurt' when 12 then 'kaplan' when 13 then 'boga' else 'ejder' end) = any(owned)) then
    raise exception 'Bu avatar sana ait değil';
  end if;
  if fr is not null and fr <> '' and not public.is_admin() and not exists (select 1 from public.wallet where id = auth.uid() and fr = any(owned)) then
    raise exception 'Bu çerçeve sana ait değil';
  end if;
  insert into public.profile_looks(id, avatar, photo, frame, updated_at) values (auth.uid(), a, p, nullif(fr, ''), now())
  on conflict (id) do update set avatar = excluded.avatar, photo = excluded.photo, frame = excluded.frame, updated_at = now();
end $$;
grant execute on function public.set_my_look(smallint, text, text) to authenticated;

-- Yönetici hesabını tanımla (E-POSTA yerine kendi adresini yaz, tırnakları silme)
insert into public.admins (id) select id from auth.users where lower(email) = lower('E-POSTA') on conflict do nothing;
