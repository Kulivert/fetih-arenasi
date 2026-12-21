-- v293: Sezon 1, 1 Ocak 2027 00:00'da (Türkiye saati) başlar. Tekrar çalıştırılabilir.
--   * Sezon öncesi (sunucuda sezon 1) 4 Ocak yerine 1 Ocak'ta biter.
--   * Sonraki sezonlar her ayın 1'inde, Türkiye saatiyle 00:00'da başlar (eskiden gün kayıyordu).
-- Kupalara, rozetlere ve oyuncu kayıtlarına dokunmaz.

create or replace function public.ensure_season() returns integer
language plpgsql security definer set search_path to 'public' as $$
declare s public.seasons; r record; i int;
begin
  perform pg_advisory_xact_lock(87001);
  loop
    select * into s from public.seasons order by id desc limit 1;
    exit when s.ends_at > now();
    i := 0;
    for r in select uid from public.player_stats where season = s.id and games > 0
              order by cups desc, wins desc, uid limit 10 loop
      i := i + 1;
      insert into public.badges(uid, code, season) values (r.uid, 'sezon_top10', s.id) on conflict do nothing;
      if i <= 3 then insert into public.badges(uid, code, season) values (r.uid, 'sezon_top3', s.id) on conflict do nothing; end if;
      if i = 1 then insert into public.badges(uid, code, season) values (r.uid, 'sezon_sampiyon', s.id) on conflict do nothing; end if;
    end loop;
    insert into public.badges(uid, code, season)
      select uid, 'sezon_katilim', s.id from public.player_stats where season = s.id and games > 0
      on conflict do nothing;
    update public.seasons set closed = true where id = s.id;
    insert into public.seasons(id, starts_at, ends_at)
      values (s.id + 1, s.ends_at,
              (s.ends_at at time zone 'Europe/Istanbul' + interval '1 month') at time zone 'Europe/Istanbul');
  end loop;
  return s.id;
end $$;

update public.seasons set ends_at = timestamptz '2027-01-01 00:00:00+03'
 where id = 1 and not closed and now() < timestamptz '2027-01-01 00:00:00+03';

-- Kontrol: bitis_tr 2027-01-01 00:00 olmalı
select id as sezon, closed as kapandi, to_char(ends_at at time zone 'Europe/Istanbul', 'YYYY-MM-DD HH24:MI') as bitis_tr
  from public.seasons order by id desc limit 1;
