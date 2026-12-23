-- Fetih Arenası v304: lig ödülü denetimi
-- Sorun: gold_earn('tier') oyuncunun o lige ulaşıp ulaşmadığına bakmıyordu; istek atan hesap
--        hiç oynamadan bir kez 750 altın alabiliyordu.
-- Çözüm: ödül verilmeden önce player_stats.best_cups lig eşiğiyle karşılaştırılır.
--        Maç ve görev ödülleri, tutarlar ve sınırlar aynı kalır. Tekrar çalıştırmak zararsızdır.

create or replace function public.gold_earn(kind text, amt integer, k text default null::text)
returns json
language plpgsql
security definer
set search_path to 'public'
as $function$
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
    -- Ödül yalnızca o ligin kupasına gerçekten ulaşmış oyuncuya verilir
    if coalesce((select s.best_cups from public.player_stats s where s.uid = auth.uid()), 0) <
       (case k when 't:bronz' then 1100 when 't:gumus' then 1250 when 't:altin' then 1400
               when 't:elmas' then 1600 else 1800 end) then
      raise exception 'Geçersiz istek';
    end if;
  end if;
  insert into public.wallet(id) values (auth.uid()) on conflict (id) do nothing;
  select * into w from public.wallet where id = auth.uid() for update;
  if kind = 'match' then
    insert into public.play_days(uid, day) values (auth.uid(), today) on conflict do nothing;
    if w.match_at is not null and now() - w.match_at < interval '2 minutes' then
      return json_build_object('gold', w.gold, 'added', 0, 'wait', true);
    end if;
  end if;
  if w.day is distinct from today then w.day := today; w.earned_today := 0; w.task_today := 0; end if;
  v_add := least(amt, mx);
  if k is not null then
    insert into public.wallet_log(uid, key) values (auth.uid(), left(k, 60)) on conflict do nothing;
    if not found then return json_build_object('gold', w.gold, 'added', 0, 'dup', true); end if;
  end if;
  if kind = 'match' then
    v_add := least(v_add, greatest(0, 400 - w.earned_today));
    w.earned_today := w.earned_today + v_add;
    w.match_at := now();
  elsif kind = 'task' then
    v_add := least(v_add, greatest(0, 50 - w.task_today));
    w.task_today := w.task_today + v_add;
  end if;
  w.gold := w.gold + v_add;
  update public.wallet set gold = w.gold, day = w.day, earned_today = w.earned_today, task_today = w.task_today,
    match_at = w.match_at, updated_at = now() where id = auth.uid();
  return json_build_object('gold', w.gold, 'added', v_add, 'capped', (kind = 'match' and v_add = 0));
end $function$;

revoke all on function public.gold_earn(text, int, text) from public, anon;
grant execute on function public.gold_earn(text, int, text) to authenticated;

-- Kontrol: lig_denetimi true, yetki true olmalı. supheli_hesap: lige ulaşmadan lig ödülü almış hesap sayısı
select position('best_cups' in pg_get_functiondef('public.gold_earn(text, int, text)'::regprocedure)) > 0 as lig_denetimi,
       has_function_privilege('authenticated', 'public.gold_earn(text, int, text)', 'execute')
         and not has_function_privilege('anon', 'public.gold_earn(text, int, text)', 'execute') as yetki,
       (select count(distinct l.uid) from public.wallet_log l
          join (values ('t:bronz', 1100), ('t:gumus', 1250), ('t:altin', 1400), ('t:elmas', 1600), ('t:efsane', 1800)) e(k, c) on e.k = l.key
          left join public.player_stats s on s.uid = l.uid
         where coalesce(s.best_cups, 0) < e.c) as supheli_hesap;
