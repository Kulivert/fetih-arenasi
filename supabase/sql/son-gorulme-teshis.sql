-- Salt okunur teşhis: hiçbir şeyi değiştirmez. Supabase SQL Editor'da çalıştırıp sonuçları bana yapıştır.

-- 1) Arkadaş listesini ve son görülmeyi üreten fonksiyonların tanımı
select proname, pg_get_functiondef(oid) as tanim
from pg_proc
where pronamespace = 'public'::regnamespace and proname in ('my_friends', 'touch_seen');

-- 2) Son görülme kaç oyuncuda boş / eski
select count(*) as toplam,
       count(last_seen) as dolu,
       count(*) filter (where last_seen > now() - interval '1 day') as son_24_saat
from public.profiles;
