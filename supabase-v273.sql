-- v3.43: Günlük görev serisi ödülleri (3, 7, 14, 30 gün).
-- Tutarlar burada sabittir; istemci tutar gönderemez. Aynı eşik, ancak en az o gün sayısı kadar sonra tekrar alınabilir
-- (seri bozulup yeniden başlamadan aynı eşik ikinci kez alınamaz).

create table if not exists public.streak_claims (
  uid uuid not null,
  n int not null,
  last_day date not null,
  primary key (uid, n)
);
alter table public.streak_claims enable row level security;

create or replace function public.streak_claim(n int) returns json
language plpgsql security definer set search_path = public as $$
declare
  w public.wallet;
  today date := (now() at time zone 'Europe/Istanbul')::date;
  v_add int; prev date;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  v_add := case n when 3 then 50 when 7 then 120 when 14 then 300 when 30 then 700 else 0 end;
  if v_add = 0 then raise exception 'Geçersiz istek'; end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid() for update;
  select last_day into prev from public.streak_claims where uid = auth.uid() and streak_claims.n = streak_claim.n;
  if prev is not null and today - prev < n then
    return json_build_object('gold', w.gold, 'added', 0, 'dup', true);
  end if;
  insert into public.streak_claims(uid, n, last_day) values (auth.uid(), n, today)
    on conflict (uid, n) do update set last_day = excluded.last_day;
  update public.wallet set gold = gold + v_add, updated_at = now() where id = auth.uid() returning * into w;
  return json_build_object('gold', w.gold, 'added', v_add, 'n', n);
end $$;

revoke all on function public.streak_claim(int) from public;
grant execute on function public.streak_claim(int) to authenticated;
