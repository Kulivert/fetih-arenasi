-- Fetih Arenası v314: "Yeni sezon başladı" bildiriminin metni değişti. v313'ten sonra bir kez çalıştır, tekrar çalıştırmak güvenlidir.
-- Başka hiçbir şey değişmez; bildirim saatleri ve kuralları v313'teki gibidir.
begin;

-- Günlük hatırlatma. g: son girişten bu yana geçen gün (0: bugün girdi, bildirim gitmez).
--   1: seri ya da günlük ödül (haftada en fazla 3)   2, 4, 8: bir, üç ve yedi gün girmeyene çağrı   sonrası: gitmez
create or replace function public.bildirim_gunluk() returns int
language plpgsql security definer set search_path = public as $$
declare bugun date := (now() at time zone 'Europe/Istanbul')::date; basladi boolean; bitiyor int; n int;
begin
  perform pg_advisory_xact_lock(87013);
  select exists (select 1 from public.seasons where starts_at between now() - interval '24 hours' and now()) into basladi;
  select id into bitiyor from public.seasons where not closed and ends_at > now() + interval '24 hours' and ends_at <= now() + interval '48 hours' limit 1;
  with o as (
    select p.id, coalesce(w.login_streak, 0) as seri, w.login_day,
           bugun - greatest((coalesce(p.last_seen, p.created_at) at time zone 'Europe/Istanbul')::date, w.login_day) as g
      from public.profiles p left join public.wallet w on w.id = p.id
     where coalesce(p.status, '') <> 'blocked'
       and exists (select 1 from public.bildirim_cihaz c where c.uid = p.id and c.hatir)
       and not exists (select 1 from public.bildirim_kuyruk k where k.uid = p.id and k.at > now() - interval '20 hours' and k.tur in ('seri', 'odul', 'geri', 'sezon'))
  ), s as (
    select o.*, case
        when g between 1 and 30 and basladi then 'sezon1'
        when g between 1 and 30 and bitiyor is not null and exists (select 1 from public.player_stats t where t.uid = o.id and t.season = bitiyor and t.games > 0) then 'sezon2'
        when g = 1 and (select count(*) from public.bildirim_kuyruk k where k.uid = o.id and k.tur in ('seri', 'odul') and k.at > now() - interval '7 days') < 3
          then case when seri >= 3 and login_day = bugun - 1 then 'seri' else 'odul' end
        when g = 2 then 'geri1' when g = 4 then 'geri3' when g = 8 then 'geri7' end as m
      from o
  )
  insert into public.bildirim_kuyruk (uid, tur, baslik, metin, son)
  select id, rtrim(m, '1237'),
         case m when 'sezon1' then 'Yeni sezon başladı' when 'sezon2' then 'Sezonun bitmesine 1 gün kaldı'
                when 'seri' then seri || ' günlük serin bu gece bitiyor' when 'odul' then 'Günlük ödülün hazır'
                when 'geri1' then 'Kalen seni bekliyor' when 'geri3' then 'Üç gündür sefere çıkmadın' else 'Haritada yerin hâlâ hazır' end,
         case m when 'sezon1' then 'Yeni sezonun ilk fetihlerini sen yap.' when 'sezon2' then 'Sıralamadaki yerini yükseltmek için son şansın.'
                when 'seri' then 'Serini korumak için bugün oyuna gir.' when 'odul' then 'Bugünkü altınını almayı unutma.'
                when 'geri1' then 'Bugün bir fetih yapmaya ne dersin?' when 'geri3' then 'Bir maç yap, bilgini yeniden konuştur.' else 'Ordun toplandı, komutanını bekliyor.' end,
         now() + interval '3 hours'
    from s where m is not null;
  get diagnostics n = row_count;
  if n > 0 then perform public.bildirim_uyar(); end if;
  return n;
end $$;

revoke all on function public.bildirim_gunluk() from public, anon, authenticated;
commit;

-- Kontrol: TAMAM yazmalı
select 'Yeni sezon metni' as kontrol, case when pg_get_functiondef('public.bildirim_gunluk()'::regprocedure) like '%Yeni sezonun ilk fetihlerini sen yap.%'
    and not has_function_privilege('authenticated', 'public.bildirim_gunluk()', 'execute') then 'TAMAM' else 'HATA' end as sonuc;
