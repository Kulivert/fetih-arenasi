-- Fetih Arenası v2.48: altın, cüzdan, mağaza, çerçeve ve özel avatarlar
-- ÖNCE supabase-v247.sql çalışmış olmalı. Supabase > SQL Editor'da bir kez çalıştır.

-- 1) Profil görünümü: çerçeve + 15 avatar
alter table public.profile_looks drop constraint if exists profile_looks_avatar_check;
alter table public.profile_looks add constraint profile_looks_avatar_check check (avatar is null or (avatar between 0 and 14));
alter table public.profile_looks add column if not exists frame text;

-- 2) Mağaza kataloğu (fiyatlar sunucuda tutulur)
create table if not exists public.shop_items (id text primary key, price int not null check (price >= 0), kind text not null);
alter table public.shop_items enable row level security;
insert into public.shop_items(id, price, kind) values
  ('jk4', 900, 'jk'), ('jk5', 900, 'jk'),
  ('fr_gumus', 120, 'fr'), ('fr_altin', 200, 'fr'), ('fr_ates', 300, 'fr'), ('fr_gok', 400, 'fr'), ('fr_elmas', 500, 'fr'),
  ('av_kurt', 250, 'av'), ('av_kaplan', 250, 'av'), ('av_boga', 250, 'av'), ('av_ejder', 400, 'av')
on conflict (id) do update set price = excluded.price, kind = excluded.kind;

-- 3) Cüzdan
create table if not exists public.wallet (
  id uuid primary key references auth.users(id) on delete cascade,
  gold int not null default 100 check (gold >= 0),
  owned text[] not null default '{}',
  equipped jsonb not null default '{}',
  day date,
  earned_today int not null default 0,
  updated_at timestamptz not null default now()
);
create table if not exists public.wallet_log (
  uid uuid not null references auth.users(id) on delete cascade,
  key text not null,
  at timestamptz not null default now(),
  primary key (uid, key)
);
alter table public.wallet enable row level security;
alter table public.wallet_log enable row level security;
-- doğrudan erişim yok; yalnızca aşağıdaki fonksiyonlar

create or replace function public.my_wallet() returns json
language plpgsql security definer set search_path = public as $$
declare w public.wallet;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;   -- ilk açılışta 100 altın hediye
  select * into w from public.wallet where id = auth.uid();
  return json_build_object('gold', w.gold, 'owned', w.owned, 'equipped', w.equipped);
end $$;

-- Altın kazanma: kind = match | task | tier; k = tekrar engelleyen benzersiz anahtar (isteğe bağlı)
-- Maç altını günde en fazla 400.
create or replace function public.gold_earn(kind text, amt int, k text default null) returns json
language plpgsql security definer set search_path = public as $$
declare w public.wallet; mx int; v_add int; today date := (now() at time zone 'Europe/Istanbul')::date;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  mx := case kind when 'match' then 70 when 'task' then 30 when 'tier' then 300 else 0 end;
  if mx = 0 or amt is null or amt <= 0 then raise exception 'Geçersiz istek'; end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid() for update;
  if w.day is distinct from today then w.day := today; w.earned_today := 0; end if;
  v_add := least(amt, mx);
  if k is not null then
    insert into public.wallet_log(uid, key) values (auth.uid(), left(k, 60)) on conflict do nothing;
    if not found then return json_build_object('gold', w.gold, 'added', 0, 'dup', true); end if;
  end if;
  if kind = 'match' then
    v_add := least(v_add, greatest(0, 400 - w.earned_today));
    w.earned_today := w.earned_today + v_add;
  end if;
  w.gold := w.gold + v_add;
  update public.wallet set gold = w.gold, day = w.day, earned_today = w.earned_today, updated_at = now() where id = auth.uid();
  return json_build_object('gold', w.gold, 'added', v_add, 'capped', (kind = 'match' and v_add = 0));
end $$;

create or replace function public.shop_buy(item text) returns json
language plpgsql security definer set search_path = public as $$
declare w public.wallet; pr int;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid() for update;
  select price into pr from public.shop_items where id = item;
  if pr is null then raise exception 'Ürün bulunamadı'; end if;
  if item = any(w.owned) then raise exception 'Bu ürüne zaten sahipsin'; end if;
  if w.gold < pr then raise exception 'Yetersiz altın'; end if;
  update public.wallet set gold = gold - pr, owned = array_append(owned, item), updated_at = now()
    where id = auth.uid() returning * into w;
  return json_build_object('gold', w.gold, 'owned', w.owned, 'equipped', w.equipped);
end $$;

-- Kullanılan kozmetik (renk, bayrak, efekt, müzik): ileride kullanılacak
create or replace function public.set_equipped(slot text, item text) returns void
language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if slot not in ('rc', 'bay', 'fx', 'mu') then raise exception 'Geçersiz alan'; end if;
  if item is not null and item <> '' and not exists (select 1 from public.wallet where id = auth.uid() and item = any(owned)) then
    raise exception 'Bu ürün sana ait değil';
  end if;
  update public.wallet set equipped = case when item is null or item = '' then equipped - slot else equipped || jsonb_build_object(slot, item) end, updated_at = now()
    where id = auth.uid();
end $$;

-- 4) Profil resmi: özel avatar ve çerçeve sahiplik kontrolü
drop function if exists public.set_my_look(smallint, text);
create or replace function public.set_my_look(a smallint, p text, fr text default null) returns void
language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if a is not null and (a < 0 or a > 14) then raise exception 'Geçersiz avatar'; end if;
  if p is not null and (length(p) > 40000 or p not like 'data:image/jpeg;base64,%') then raise exception 'Geçersiz fotoğraf'; end if;
  if a is not null and a >= 11 and not exists (
      select 1 from public.wallet where id = auth.uid()
        and ('av_' || case a when 11 then 'kurt' when 12 then 'kaplan' when 13 then 'boga' else 'ejder' end) = any(owned)) then
    raise exception 'Bu avatar sana ait değil';
  end if;
  if fr is not null and fr <> '' and not exists (select 1 from public.wallet where id = auth.uid() and fr = any(owned)) then
    raise exception 'Bu çerçeve sana ait değil';
  end if;
  insert into public.profile_looks(id, avatar, photo, frame, updated_at) values (auth.uid(), a, p, nullif(fr, ''), now())
  on conflict (id) do update set avatar = excluded.avatar, photo = excluded.photo, frame = excluded.frame, updated_at = now();
end $$;

drop function if exists public.get_looks(uuid[]);
create or replace function public.get_looks(ids uuid[])
returns table(id uuid, avatar smallint, photo text, frame text)
language sql security definer stable set search_path = public as $$
  select l.id, l.avatar,
    case when l.id = auth.uid()
           or exists (select 1 from public.my_friends() f where f.id = l.id and f.rel = 'friend')
         then l.photo else null end,
    l.frame
  from public.profile_looks l
  where l.id = any(ids) and auth.uid() is not null
  limit 200
$$;

grant execute on function public.my_wallet() to authenticated;
grant execute on function public.gold_earn(text, int, text) to authenticated;
grant execute on function public.shop_buy(text) to authenticated;
grant execute on function public.set_equipped(text, text) to authenticated;
grant execute on function public.set_my_look(smallint, text, text) to authenticated;
grant execute on function public.get_looks(uuid[]) to authenticated;
