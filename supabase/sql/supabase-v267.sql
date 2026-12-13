-- v2.86: oyundan ayrilma cezasi bakiyeyi eksiye dusurebilir (en fazla 30 altin)
do $$ declare c record; begin
  for c in select conname from pg_constraint where conrelid='public.wallet'::regclass and contype='c' and pg_get_constraintdef(oid) ilike '%gold%' loop
    execute format('alter table public.wallet drop constraint %I', c.conname);
  end loop;
end $$;

create or replace function public.gold_penalty(amt int) returns json
language plpgsql security definer set search_path = public as $$
declare w public.wallet; v int;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if amt is null or amt <= 0 then raise exception 'Geçersiz istek'; end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid() for update;
  v := least(amt, 30);
  update public.wallet set gold = gold - v, updated_at = now() where id = auth.uid();
  return json_build_object('gold', w.gold - v, 'lost', v);
end $$;
grant execute on function public.gold_penalty(int) to authenticated;
