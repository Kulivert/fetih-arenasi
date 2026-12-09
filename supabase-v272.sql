-- v3.27: Günlük giriş ödülü (7 günlük döngü). Türkiye saatiyle gün 00.00-24.00 arasıdır.
-- Her gün girilirse seri sürer; bir gün atlanırsa seri 1. güne döner. 7. günden sonra döngü başa sarar.
-- Ödül tutarlarını değiştirmek için aşağıdaki rw dizisini düzenleyip bu dosyayı yeniden çalıştırın.

alter table public.wallet add column if not exists login_day date;
alter table public.wallet add column if not exists login_streak int not null default 0;

create or replace function public.daily_login() returns json
language plpgsql security definer set search_path = public as $$
declare
  w public.wallet;
  today date := (now() at time zone 'Europe/Istanbul')::date;
  rw int[] := array[10, 10, 15, 15, 20, 20, 50];
  pos int; v_add int := 0; v_claimed boolean := false;
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid() for update;
  if w.login_day = today then
    pos := ((greatest(w.login_streak, 1) - 1) % 7) + 1;
  else
    if w.login_day = today - 1 then w.login_streak := w.login_streak + 1; else w.login_streak := 1; end if;
    pos := ((w.login_streak - 1) % 7) + 1;
    v_add := rw[pos]; v_claimed := true;
    update public.wallet
      set gold = gold + v_add, login_day = today, login_streak = w.login_streak, updated_at = now()
      where id = auth.uid() returning * into w;
  end if;
  return json_build_object('claimed', v_claimed, 'added', v_add, 'gold', w.gold,
                           'streak', w.login_streak, 'pos', pos, 'rewards', to_json(rw));
end $$;

revoke all on function public.daily_login() from public;
grant execute on function public.daily_login() to authenticated;
