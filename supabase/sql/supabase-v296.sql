-- Fetih Arenası v296: her sezon iki ay sürer. v295'ten sonra bir kez çalıştır, tekrar çalıştırmak güvenlidir.
--   * Sezon 1 (Anka): 1 Ocak - 1 Mart 2027. Sonraki sezonlar 1 Mart, 1 Mayıs, 1 Temmuz... (Türkiye saati 00:00).
--   * Anka koleksiyonu 1 Mart 2027'ye kadar satışta kalır.
-- Kupalara, rozetlere, altına ve oyuncu kayıtlarına dokunmaz.

do $$ begin
  if not exists (select 1 from information_schema.columns where table_schema = 'public' and table_name = 'shop_items' and column_name = 'to_at') then
    raise exception 'Önce supabase-v295.sql çalıştırılmalı';
  end if;
end $$;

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
              (s.ends_at at time zone 'Europe/Istanbul' + interval '2 months') at time zone 'Europe/Istanbul');
  end loop;
  return s.id;
end $$;

-- 1 Ocak'tan sonra çalıştırılırsa: bir aylık açılmış Sezon 1 iki aya uzatılır
update public.seasons set ends_at = timestamptz '2027-03-01 00:00:00+03'
 where not closed and starts_at = timestamptz '2027-01-01 00:00:00+03';

update public.shop_items set to_at = timestamptz '2027-03-01 00:00:00+03'
 where from_at = timestamptz '2027-01-01 00:00:00+03';

-- Kontrol: anka_urunu 4, satis_bitis 2027-03-01, sezon_suresi iki_ay olmalı
select (select count(*) from public.shop_items where to_at = timestamptz '2027-03-01 00:00:00+03') as anka_urunu,
       (select to_char(max(to_at) at time zone 'Europe/Istanbul', 'YYYY-MM-DD') from public.shop_items) as satis_bitis,
       case when pg_get_functiondef('public.ensure_season()'::regprocedure) like '%2 months%' then 'iki_ay' else 'bir_ay' end as sezon_suresi;
