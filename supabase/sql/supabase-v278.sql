-- v278: 2v2 (takım) online maçlar için kupa raporu
-- ids = [kazanan takım oyuncu 1, kazanan takım oyuncu 2, kaybeden takım oyuncu 1, kaybeden takım oyuncu 2]
-- Yalnızca 4 gerçek oyunculu maçlarda çağrılır. Kazanan +20, kaybeden -15, maçtan ayrılan -15.
create or replace function public.report_match4(mid text, ids jsonb, gone jsonb default '[]'::jsonb)
returns jsonb
language plpgsql
security definer
set search_path to 'public'
as $function$
declare
  me uuid := auth.uid();
  hs uuid[] := '{}'; x jsonb; u uuid; i int;
  gl uuid[] := '{}'; pay jsonb; agree int; tdy date; hk text;
  lock_n int; cp public.player_stats; d int; b int; place int; lf boolean;
  nb text[]; code text; lim boolean; bef int;
begin
  if me is null then raise exception 'giris'; end if;
  if mid is null or char_length(mid) < 8 or char_length(mid) > 40 then raise exception 'mid'; end if;
  if jsonb_typeof(ids) <> 'array' or jsonb_array_length(ids) <> 4 then raise exception 'ids'; end if;
  for i in 0..3 loop
    x := ids -> i;
    if jsonb_typeof(x) <> 'string' then raise exception 'ids'; end if;
    u := (x #>> '{}')::uuid;
    if u = any(hs) then raise exception 'ids'; end if;
    hs := hs || u;
  end loop;
  if not (me = any(hs)) then raise exception 'ids'; end if;
  if jsonb_typeof(gone) = 'array' then
    for x in select * from jsonb_array_elements(gone) loop
      u := (x #>> '{}')::uuid;
      if u = any(hs) and not (u = any(gl)) then gl := gl || u; end if;
    end loop;
  end if;
  pay := jsonb_build_object('ids', ids, 'gone', coalesce((select jsonb_agg(g order by g) from unnest(gl) g), '[]'::jsonb));
  perform pg_advisory_xact_lock(hashtext(mid));
  insert into public.match_reports(mid, reporter, payload) values (mid, me, pay)
    on conflict on constraint match_reports_pkey do update set payload = excluded.payload;
  if exists (select 1 from public.match_results r where r.mid = report_match4.mid) then
    return jsonb_build_object('applied', true);
  end if;
  select count(*) into agree from public.match_reports r where r.mid = report_match4.mid and r.payload = pay;
  if agree < 2 then return jsonb_build_object('applied', false); end if;

  if exists (select 1 from public.match_results r where r.mid = report_match4.mid) then
    return jsonb_build_object('applied', true);
  end if;
  select string_agg(g::text, ',' order by g::text) into hk from unnest(hs) g;
  select count(*) into lock_n from public.match_results r
   where r.hset = hk and r.applied_at > now() - interval '24 hours';
  lim := lock_n >= 6;   -- aynı 4 oyuncu arasında 24 saatte en fazla 6 maç kupa verir
  insert into public.match_results(mid, hset, ids) values (mid, hk, ids);
  tdy := (now() at time zone 'Europe/Istanbul')::date;

  for i in 0..3 loop
    x := ids -> i;
    u := (x #>> '{}')::uuid; place := case when i < 2 then 0 else 2 end; lf := u = any(gl); b := 0;
    cp := public.touch_stat(u); bef := cp.cups;
    if lim then d := 0;
    elsif lf then d := -15;
    elsif place = 0 then d := 20;
    else d := -15;
    end if;
    if not lim and place = 0 and not lf then
      cp.streak := cp.streak + 1;
      if cp.streak >= 5 then b := b + 10; elsif cp.streak >= 3 then b := b + 5; end if;
      if cp.last_win_day is distinct from tdy then b := b + 10; cp.last_win_day := tdy; end if;
      cp.wins := cp.wins + 1; cp.total_wins := cp.total_wins + 1;
      cp.best_streak := greatest(cp.best_streak, cp.streak);
    elsif not lim then
      cp.streak := 0;
    end if;
    cp.games := cp.games + 1; cp.total_games := cp.total_games + 1;
    d := d + b;
    update public.player_stats set
      cups = greatest(0, cp.cups + d), wins = cp.wins, games = cp.games, streak = cp.streak,
      best_streak = cp.best_streak, last_win_day = cp.last_win_day, total_games = cp.total_games,
      total_wins = cp.total_wins, best_cups = greatest(cp.best_cups, greatest(0, cp.cups + d))
     where uid = u returning * into cp;

    nb := '{}';
    for code in select c from (values
        ('ilk_oyun', cp.total_games >= 1), ('ilk_zafer', cp.total_wins >= 1),
        ('g10', cp.total_wins >= 10), ('g50', cp.total_wins >= 50), ('g100', cp.total_wins >= 100),
        ('o25', cp.total_games >= 25), ('o100', cp.total_games >= 100),
        ('seri3', cp.best_streak >= 3), ('seri5', cp.best_streak >= 5),
        ('bronz', cp.best_cups >= 1100), ('gumus', cp.best_cups >= 1250), ('altin', cp.best_cups >= 1400),
        ('elmas', cp.best_cups >= 1600), ('efsane', cp.best_cups >= 1800)
      ) t(c, ok) where ok loop
      insert into public.badges(uid, code, season) values (u, code, 0) on conflict do nothing;
      if found then nb := nb || code; end if;
    end loop;
    insert into public.match_players(mid, uid, place, delta, bonus, cups_before, cups_after, streak, left_game, new_badges)
      values (mid, u, place, d, b, bef, cp.cups, cp.streak, lf, nb);
  end loop;
  return jsonb_build_object('applied', true);
end $function$;

grant execute on function public.report_match4(text, jsonb, jsonb) to authenticated;
