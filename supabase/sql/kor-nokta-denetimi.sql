-- Salt okunur kör nokta denetimi (19 Aralık 2026): hiçbir şeyi değiştirmez. Supabase SQL Editor'da çalıştırıp sonucu bana yapıştır.
-- 1 tablo: RLS, kural sayısı, anon/oyuncu yetkileri (S okuma, I ekleme, U güncelleme, D silme), realtime yayını.
-- 2 kural: tüm RLS kuralları. 3 görünüm: görünümler ve security_invoker. 4 fonksiyon: tüm fonksiyonlar, DEFINER/invoker, kimin çağırabildiği, depoda olup olmadığı.
-- 5 tanım: depoda olmayan ya da aynı adla birden fazla olan fonksiyonların tam metni. 6 tetikleyici: tablolardaki tetikleyiciler.
with depo(ad) as (values
  ('block_player'),('contact_blocked'),('daily_login'),('delete_my_account'),('friend_request'),('friend_respond'),
  ('get_levels'),('get_looks'),('gold_earn'),('gold_penalty'),('is_admin'),('is_admin_eff'),('match_join'),
  ('match_result'),('my_blocks'),('my_wallet'),('my_xp'),('nick_temiz'),('profiles_play_secs'),('report_match'),
  ('report_match4'),('set_admin_mode'),('set_equipped'),('set_my_look'),('shop_buy'),('streak_claim'),
  ('touch_seen'),('unblock_player'),('wallet_admin_freeze'),('xp_earn'),('xp_level')),
fn as (
  select p.oid, p.proname::text as ad, pg_get_function_identity_arguments(p.oid) as args, p.prosecdef as definer,
         coalesce(array_to_string(p.proconfig, ','), '') as ayar,
         has_function_privilege('anon', p.oid, 'execute') as anon_x,
         has_function_privilege('authenticated', p.oid, 'execute') as oyuncu_x,
         count(*) over (partition by p.proname) as kac,
         p.proname::text in (select ad from depo) as depoda
    from pg_proc p join pg_namespace n on n.oid = p.pronamespace
   where n.nspname = 'public' and p.prokind = 'f'
     and not exists (select 1 from pg_depend d where d.objid = p.oid and d.deptype = 'e')),
tb as (
  select c.oid, c.relname::text as ad, c.relkind, c.relrowsecurity as rls
    from pg_class c join pg_namespace n on n.oid = c.relnamespace
   where n.nspname = 'public' and c.relkind in ('r','p','v','m'))
select '1 tablo' as bolum, t.ad,
       concat_ws(' | ',
         case t.relkind when 'v' then 'GÖRÜNÜM' when 'm' then 'MAT. GÖRÜNÜM' else case when t.rls then 'RLS açık' else 'RLS KAPALI' end end,
         'kural: ' || (select count(*) from pg_policies pp where pp.schemaname = 'public' and pp.tablename = t.ad),
         'anon: ' || concat(case when has_table_privilege('anon', t.oid, 'select') then 'S' end, case when has_table_privilege('anon', t.oid, 'insert') then 'I' end,
                            case when has_table_privilege('anon', t.oid, 'update') then 'U' end, case when has_table_privilege('anon', t.oid, 'delete') then 'D' end),
         'oyuncu: ' || concat(case when has_table_privilege('authenticated', t.oid, 'select') then 'S' end, case when has_table_privilege('authenticated', t.oid, 'insert') then 'I' end,
                              case when has_table_privilege('authenticated', t.oid, 'update') then 'U' end, case when has_table_privilege('authenticated', t.oid, 'delete') then 'D' end),
         case when exists (select 1 from pg_publication_tables pt where pt.pubname = 'supabase_realtime' and pt.schemaname = 'public' and pt.tablename = t.ad) then 'realtime' end) as bilgi
  from tb t
union all
select '2 kural', pp.tablename || ' · ' || pp.policyname,
       concat_ws(' | ', pp.cmd, array_to_string(pp.roles, ','), nullif(pp.permissive, 'PERMISSIVE'),
                 'using: ' || coalesce(pp.qual, '-'), 'check: ' || coalesce(pp.with_check, '-'))
  from pg_policies pp where pp.schemaname = 'public'
union all
select '3 görünüm', t.ad,
       concat_ws(' | ', 'security_invoker: ' || coalesce((select o.option_value from pg_class c, pg_options_to_table(c.reloptions) o where c.oid = t.oid and o.option_name = 'security_invoker'), 'yok'),
                 pg_get_viewdef(t.oid, true))
  from tb t where t.relkind in ('v','m')
union all
select '4 fonksiyon', f.ad || '(' || f.args || ')',
       concat_ws(' | ', case when f.definer then 'DEFINER' else 'invoker' end, nullif(f.ayar, ''),
                 'anon: ' || f.anon_x, 'oyuncu: ' || f.oyuncu_x, case when f.depoda then 'depoda' else 'DEPODA YOK' end,
                 case when f.ad = 'report_match' and f.args like '%jsonb, %jsonb%' then case when (select prosrc from pg_proc where oid = f.oid) like '%katilim%' then 'v288 hâli' else 'ESKİ HÂLİ' end end)
  from fn f
union all
select '5 tanım', f.ad || '(' || f.args || ')', pg_get_functiondef(f.oid)
  from fn f where not f.depoda or f.kac > 1
union all
select '6 tetikleyici', c.relname || ' · ' || tg.tgname,
       concat_ws(' | ', pg_get_triggerdef(tg.oid), case when pr.proname::text in (select ad from depo) then 'depoda' else 'DEPODA YOK' end)
  from pg_trigger tg join pg_class c on c.oid = tg.tgrelid join pg_namespace n on n.oid = c.relnamespace join pg_proc pr on pr.oid = tg.tgfoid
 where n.nspname = 'public' and not tg.tgisinternal
order by 1, 2;
