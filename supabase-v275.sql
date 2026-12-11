-- Fetih Arenası v3.68: Seviye (TP) sistemi
-- Supabase > SQL Editor'da bir kez çalıştır. Tekrar çalıştırmak güvenlidir.
-- Seviye n'den n+1'e geçmek için gereken TP: 100 + 50*(n-1)
-- Her seviye atlamada altın ödülü: 25 altın, her 5. seviyede 100 altın.

create table if not exists public.player_xp (
  id uuid primary key references auth.users(id) on delete cascade,
  xp int not null default 0 check (xp >= 0),
  lvl_paid int not null default 1,
  day date,
  xp_today int not null default 0,
  updated_at timestamptz not null default now()
);
alter table public.player_xp enable row level security;   -- doğrudan erişim yok

-- v274 çalışmamış olsa da sorun çıkmasın diye (aynı tanımlar)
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

create or replace function public.xp_level(x int) returns int
language plpgsql immutable as $$
declare l int := 1; need int := 100; r int := greatest(0, coalesce(x, 0));
begin
  while r >= need and l < 999 loop r := r - need; l := l + 1; need := 100 + 50 * (l - 1); end loop;
  return l;
end $$;

create or replace function public.my_xp() returns json
language plpgsql security definer set search_path = public as $$
declare p public.player_xp;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  insert into public.player_xp(id) values (auth.uid()) on conflict (id) do nothing;
  select * into p from public.player_xp where id = auth.uid();
  return json_build_object('xp', p.xp, 'level', public.xp_level(p.xp));
end $$;
grant execute on function public.my_xp() to authenticated;

-- kind: 'match' (maç başına en fazla 120, günde en fazla 1000) veya 'task' (en fazla 80, anahtar zorunlu)
create or replace function public.xp_earn(kind text, amt int, k text default null) returns json
language plpgsql security definer set search_path = public as $$
declare p public.player_xp; mx int; v_add int; l0 int; l1 int; i int; reward int := 0;
  today date := (now() at time zone 'Europe/Istanbul')::date;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  mx := case kind when 'match' then 120 when 'task' then 80 else 0 end;
  if mx = 0 or amt is null or amt <= 0 then raise exception 'Geçersiz istek'; end if;
  if kind = 'task' and k is null then raise exception 'Geçersiz istek'; end if;
  insert into public.player_xp(id) values (auth.uid()) on conflict (id) do nothing;
  select * into p from public.player_xp where id = auth.uid() for update;
  l0 := public.xp_level(p.xp);
  -- Yönetici modunda seviye değişmez
  if public.is_admin_eff() then
    return json_build_object('xp', p.xp, 'level', l0, 'added', 0, 'frozen', true);
  end if;
  if k is not null then
    insert into public.wallet_log(uid, key) values (auth.uid(), left('xp:' || k, 60)) on conflict do nothing;
    if not found then return json_build_object('xp', p.xp, 'level', l0, 'added', 0, 'dup', true); end if;
  end if;
  if p.day is distinct from today then p.day := today; p.xp_today := 0; end if;
  v_add := least(amt, mx);
  if kind = 'match' then
    v_add := least(v_add, greatest(0, 1000 - p.xp_today));
    p.xp_today := p.xp_today + v_add;
  end if;
  p.xp := p.xp + v_add;
  l1 := public.xp_level(p.xp);
  if l1 > p.lvl_paid then
    for i in (p.lvl_paid + 1)..l1 loop
      reward := reward + case when i % 5 = 0 then 100 else 25 end;
    end loop;
    insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
    update public.wallet set gold = gold + reward, updated_at = now() where id = auth.uid();
    p.lvl_paid := l1;
  end if;
  update public.player_xp set xp = p.xp, lvl_paid = p.lvl_paid, day = p.day, xp_today = p.xp_today, updated_at = now()
    where id = auth.uid();
  return json_build_object('xp', p.xp, 'level', l1, 'added', v_add, 'up', l1 > l0, 'reward', reward,
    'gold', (select gold from public.wallet where id = auth.uid()), 'capped', (kind = 'match' and v_add = 0));
end $$;
revoke all on function public.xp_earn(text, int, text) from public;
grant execute on function public.xp_earn(text, int, text) to authenticated;
