-- Sezon kontrolü (yalnızca okur, hiçbir şeyi değiştirmez).
-- Sezon öncesinin sunucuda ne zaman bittiğini ve yeni sezonun nasıl açıldığını gösterir.
select json_build_object(
  'sezonlar', (select json_agg(to_jsonb(s) order by s.id) from public.seasons s),
  'oyuncu_sezonlari', (select json_agg(x) from (select season, count(*) as oyuncu, max(cups) as en_yuksek from public.player_stats group by season order by season) x),
  'fonksiyon', (select string_agg(pg_get_functiondef(p.oid), E'\n') from pg_proc p join pg_namespace n on n.oid = p.pronamespace
                 where n.nspname = 'public' and p.prokind = 'f' and p.proname = 'ensure_season')
) as sonuc;
