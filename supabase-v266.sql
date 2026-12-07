-- v2.66: online oyundan ayrilma cezasi (en fazla 30 altin, bakiyeyi eksiye dusurmez)
create or replace function public.gold_penalty(amt int) returns json
language plpgsql security definer set search_path = public as $$
declare w public.wallet; v int;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if amt is null or amt <= 0 then raise exception 'Geçersiz istek'; end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid() for update;
  v := least(amt, 30, w.gold);
  update public.wallet set gold = gold - v, updated_at = now() where id = auth.uid();
  return json_build_object('gold', w.gold - v, 'lost', v);
end $$;
grant execute on function public.gold_penalty(int) to authenticated;
