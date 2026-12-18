-- v286: Görev ve lig ödüllerine sunucu sınırı (18 Aralık 2026)
-- Sorun: gold_earn('task'/'tier') ve xp_earn('task') her yeni anahtarla tekrar çağrılabiliyordu;
-- doğrudan çağrı yapan biri sınırsız altın/TP üretebiliyordu.
-- Çözüm:
--   * Görev altını: anahtar zorunlu, günde en fazla 50 (oyundaki gibi: 3 x 10 + 20).
--   * Görev TP'si: günde en fazla 125 (3 x 25 + 50).
--   * Lig ödülü: yalnızca bilinen lig anahtarları (t:bronz … t:efsane), tutar sunucuda sabit, her lig bir kez.
--   * Maç ödülleri değişmedi (günde 400 altın, 1000 TP).
-- Oyun tarafında değişiklik gerekmez; normal oyuncu bu sınırlara hiç takılmaz.

alter table public.wallet     add column if not exists task_today int not null default 0;
alter table public.player_xp  add column if not exists task_today int not null default 0;

create or replace function public.gold_earn(kind text, amt int, k text default null) returns json
language plpgsql security definer set search_path = public as $$
declare w public.wallet; mx int; v_add int; today date := (now() at time zone 'Europe/Istanbul')::date;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  mx := case kind when 'match' then 70 when 'task' then 30 when 'tier' then 300 else 0 end;
  if mx = 0 or amt is null or amt <= 0 then raise exception 'Geçersiz istek'; end if;
  if kind in ('task', 'tier') and k is null then raise exception 'Geçersiz istek'; end if;
  if kind = 'tier' then
    amt := case k when 't:bronz' then 50 when 't:gumus' then 100 when 't:altin' then 150
                  when 't:elmas' then 200 when 't:efsane' then 250 else 0 end;
    if amt = 0 then raise exception 'Geçersiz istek'; end if;
  end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid() for update;
  if w.day is distinct from today then w.day := today; w.earned_today := 0; w.task_today := 0; end if;
  v_add := least(amt, mx);
  if k is not null then
    insert into public.wallet_log(uid, key) values (auth.uid(), left(k, 60)) on conflict do nothing;
    if not found then return json_build_object('gold', w.gold, 'added', 0, 'dup', true); end if;
  end if;
  if kind = 'match' then
    v_add := least(v_add, greatest(0, 400 - w.earned_today));
    w.earned_today := w.earned_today + v_add;
  elsif kind = 'task' then
    v_add := least(v_add, greatest(0, 50 - w.task_today));
    w.task_today := w.task_today + v_add;
  end if;
  w.gold := w.gold + v_add;
  update public.wallet set gold = w.gold, day = w.day, earned_today = w.earned_today, task_today = w.task_today,
    updated_at = now() where id = auth.uid();
  return json_build_object('gold', w.gold, 'added', v_add, 'capped', (kind = 'match' and v_add = 0));
end $$;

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
  if public.is_admin_eff() then
    return json_build_object('xp', p.xp, 'level', l0, 'added', 0, 'frozen', true);
  end if;
  if k is not null then
    insert into public.wallet_log(uid, key) values (auth.uid(), left('xp:' || k, 60)) on conflict do nothing;
    if not found then return json_build_object('xp', p.xp, 'level', l0, 'added', 0, 'dup', true); end if;
  end if;
  if p.day is distinct from today then p.day := today; p.xp_today := 0; p.task_today := 0; end if;
  v_add := least(amt, mx);
  if kind = 'match' then
    v_add := least(v_add, greatest(0, 1000 - p.xp_today));
    p.xp_today := p.xp_today + v_add;
  else
    v_add := least(v_add, greatest(0, 125 - p.task_today));
    p.task_today := p.task_today + v_add;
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
  update public.player_xp set xp = p.xp, lvl_paid = p.lvl_paid, day = p.day, xp_today = p.xp_today,
    task_today = p.task_today, updated_at = now() where id = auth.uid();
  return json_build_object('xp', p.xp, 'level', l1, 'added', v_add, 'up', l1 > l0, 'reward', reward,
    'gold', (select gold from public.wallet where id = auth.uid()), 'capped', (kind = 'match' and v_add = 0));
end $$;

revoke all on function public.gold_earn(text, int, text) from public;
grant execute on function public.gold_earn(text, int, text) to authenticated;
revoke all on function public.xp_earn(text, int, text) from public;
grant execute on function public.xp_earn(text, int, text) to authenticated;
