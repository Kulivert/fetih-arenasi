-- Fetih Arenası v3.64: Yönetici hesabında "Yönetici modu / Normal mod" geçişi
-- supabase-v248, v261 ve v272 çalışmış olmalı. Supabase > SQL Editor'da bir kez çalıştır.
-- Yönetici modu: tüm ürünler açık, altın sınırsız görünür, cüzdan kaydı değişmez (dondurulur).
-- Normal mod: herkes gibi; altın kazandıkça artar, ürünler satın alınınca açılır. Kayıtlar cüzdan satırında tutulur.
-- Kuşanılan ürünler (çerçeve, bayrak vb.) iki modda ayrı saklanır.

create table if not exists public.admin_mode (
  id uuid primary key references auth.users(id) on delete cascade,
  normal boolean not null default false,
  alt_equipped jsonb not null default '{}'
);
alter table public.admin_mode enable row level security;   -- doğrudan erişim yok

-- Etkin yönetici: yönetici hesabı ve normal moda geçmemiş
create or replace function public.is_admin_eff() returns boolean
language sql stable security definer set search_path = public as $$
  select public.is_admin() and not coalesce((select normal from public.admin_mode where id = auth.uid()), false)
$$;
grant execute on function public.is_admin_eff() to authenticated;

-- Yönetici modundayken cüzdanın altın, ürün ve giriş serisi kayıtları değişmesin
create or replace function public.wallet_admin_freeze() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is not null and public.is_admin_eff() then
    new.gold := old.gold; new.owned := old.owned; new.day := old.day; new.earned_today := old.earned_today;
    new.login_day := old.login_day; new.login_streak := old.login_streak;
  end if;
  return new;
end $$;
drop trigger if exists wallet_admin_freeze on public.wallet;
create trigger wallet_admin_freeze before update on public.wallet for each row execute function public.wallet_admin_freeze();

-- Mod değiştir (yalnızca yönetici). Kuşanılanlar iki mod arasında yer değiştirir.
create or replace function public.set_admin_mode(nm boolean) returns json
language plpgsql security definer set search_path = public as $$
declare cur boolean; a jsonb; e jsonb;
begin
  if auth.uid() is null or not public.is_admin() then raise exception 'Yetkisiz'; end if;
  insert into public.admin_mode(id) values (auth.uid()) on conflict do nothing;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select am.normal, am.alt_equipped into cur, a from public.admin_mode am where am.id = auth.uid() for update;
  if cur is distinct from nm then
    select equipped into e from public.wallet where id = auth.uid() for update;
    update public.wallet set equipped = coalesce(a, '{}'::jsonb) where id = auth.uid();
    update public.admin_mode set normal = nm, alt_equipped = coalesce(e, '{}'::jsonb) where id = auth.uid();
  end if;
  return json_build_object('normal', nm);
end $$;
revoke all on function public.set_admin_mode(boolean) from public;
grant execute on function public.set_admin_mode(boolean) to authenticated;

create or replace function public.my_wallet() returns json
language plpgsql security definer set search_path = public as $$
declare w public.wallet;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid();
  return json_build_object('gold', w.gold, 'owned', w.owned, 'equipped', w.equipped,
    'admin', public.is_admin_eff(), 'can_admin', public.is_admin(), 'normal', public.is_admin() and not public.is_admin_eff());
end $$;

create or replace function public.set_equipped(slot text, item text) returns void
language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if slot not in ('rc', 'bay', 'fx', 'mu') then raise exception 'Geçersiz alan'; end if;
  if item is not null and item <> '' and not public.is_admin_eff()
     and not exists (select 1 from public.wallet where id = auth.uid() and item = any(owned)) then
    raise exception 'Bu ürün sana ait değil';
  end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  update public.wallet set equipped = case when item is null or item = '' then equipped - slot else equipped || jsonb_build_object(slot, item) end, updated_at = now()
    where id = auth.uid();
end $$;

create or replace function public.set_my_look(a smallint, p text, fr text default null) returns void
language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if a is not null and (a < 0 or a > 14) then raise exception 'Geçersiz avatar'; end if;
  if p is not null and (length(p) > 40000 or p not like 'data:image/jpeg;base64,%') then raise exception 'Geçersiz fotoğraf'; end if;
  if a is not null and a >= 11 and not public.is_admin_eff() and not exists (
      select 1 from public.wallet where id = auth.uid()
        and ('av_' || case a when 11 then 'kurt' when 12 then 'kaplan' when 13 then 'boga' else 'ejder' end) = any(owned)) then
    raise exception 'Bu avatar sana ait değil';
  end if;
  if fr is not null and fr <> '' and not public.is_admin_eff() and not exists (select 1 from public.wallet where id = auth.uid() and fr = any(owned)) then
    raise exception 'Bu çerçeve sana ait değil';
  end if;
  insert into public.profile_looks(id, avatar, photo, frame, updated_at) values (auth.uid(), a, p, nullif(fr, ''), now())
  on conflict (id) do update set avatar = excluded.avatar, photo = excluded.photo, frame = excluded.frame, updated_at = now();
end $$;
grant execute on function public.set_my_look(smallint, text, text) to authenticated;
