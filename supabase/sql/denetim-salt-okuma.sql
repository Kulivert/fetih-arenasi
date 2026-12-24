-- Fetih Arenası – salt okunur güvenlik denetimi (24 Aralık 2026)
--
-- HİÇBİR ŞEYİ DEĞİŞTİRMEZ, yalnızca okur. Oyuncu adı, e-posta ya da şifre içermez.
-- Supabase > SQL Editor'da çalıştır, çıkan tek hücreyi olduğu gibi kopyalayıp gönder.
--
-- Satır başları: T tablo · K tablo kuralı (RLS) · G görünüm · F fonksiyon (içeriğinin özetiyle) · M depoda olmayan fonksiyonun metni · R tetikleyici · S sayı · Y varsayılan yetki
with fn as (
  select p.oid, p.proname::text as ad, p.proname || '(' || pg_get_function_identity_arguments(p.oid) || ')' as imza, p.prosecdef, p.prosrc, p.proconfig,
         p.proname::text = any(array['badge_prizes','badge_rewards','bildirim_siniri','block_player','change_nick','claim_badges','claim_google_bonus','contact_blocked','daily_login',
           'delete_my_account','ensure_season','friend_board','friend_request','friend_respond','gen_pid','get_levels','get_looks','gold_earn','gold_penalty','gunun_gorevleri','handle_new_user',
           'is_admin','is_admin_eff','match_close','match_join','match_open','match_result','my_blocks','my_friends','my_pid','my_stats','my_wallet','my_xp','nick_free','nick_temiz','player_card',
           'player_info','profiles_nick_lock','profiles_pid_lock','profiles_pid_set','profiles_play_secs','protect_admin_block','rate_ok','report_match','report_match4','season_board','set_admin_mode',
           'set_equipped','set_my_look','set_my_nick','seviye_serbest','shop_buy','shop_buy_set','shop_deals_for','shop_set_check','shop_state','streak_claim','tier_of','touch_seen','touch_stat',
           'unblock_player','wallet_admin_freeze','xp_earn','xp_level']) as depoda
    from pg_proc p join pg_namespace n on n.oid = p.pronamespace
   where n.nspname = 'public' and p.prokind = 'f' and not exists (select 1 from pg_depend d where d.objid = p.oid and d.deptype = 'e')),
tb as (
  select c.oid, c.relname::text as ad, c.relkind, c.relrowsecurity as rls, c.reloptions
    from pg_class c join pg_namespace n on n.oid = c.relnamespace where n.nspname = 'public' and c.relkind in ('r','p','v','m')),
yetki as (
  select t.oid, r.rol, concat(case when has_table_privilege(r.rol, t.oid, 'select') then 'S' end, case when has_table_privilege(r.rol, t.oid, 'insert') then 'I' end,
           case when has_table_privilege(r.rol, t.oid, 'update') then 'U' end, case when has_table_privilege(r.rol, t.oid, 'delete') then 'D' end) as y
    from tb t cross join (values ('anon'), ('authenticated')) r(rol)),
mac as (  -- online maçların süresi: ilk katılım kaydından sonucun işlenmesine
  select extract(epoch from r.applied_at - j.ilk) as sn from public.match_results r
    join (select mid, min(at) as ilk from public.match_joins group by mid) j on j.mid = r.mid where r.applied_at > j.ilk),
satir as (
  select 1 as b, t.ad as s, concat_ws(' ', 'T', t.ad, case t.relkind when 'v' then 'GÖRÜNÜM' when 'm' then 'MAT' else case when t.rls then 'rls' else 'RLS-YOK' end end,
         'kural=' || (select count(*) from pg_policies pp where pp.schemaname = 'public' and pp.tablename = t.ad),
         'anon=' || (select y from yetki y where y.oid = t.oid and y.rol = 'anon'), 'oyuncu=' || (select y from yetki y where y.oid = t.oid and y.rol = 'authenticated'),
         case when exists (select 1 from pg_publication_tables pt where pt.pubname = 'supabase_realtime' and pt.schemaname = 'public' and pt.tablename = t.ad) then 'realtime' end) as x from tb t
  union all
  select 2, pp.tablename || pp.policyname, concat_ws(' | ', 'K ' || pp.tablename || '.' || pp.policyname, pp.cmd, array_to_string(pp.roles, ','), nullif(pp.permissive, 'PERMISSIVE'),
         'using: ' || regexp_replace(coalesce(pp.qual, '-'), '\s+', ' ', 'g'), 'check: ' || regexp_replace(coalesce(pp.with_check, '-'), '\s+', ' ', 'g')) from pg_policies pp where pp.schemaname in ('public', 'storage', 'realtime')
  union all
  select 3, t.ad, concat_ws(' | ', 'G ' || t.ad, coalesce(array_to_string(t.reloptions, ','), 'ayar yok'), regexp_replace(pg_get_viewdef(t.oid, true), '\s+', ' ', 'g')) from tb t where t.relkind in ('v','m')
  union all
  select 4, f.imza, concat_ws(' ', 'F', f.imza, case when f.prosecdef then 'DEFINER' else 'invoker' end, case when f.prosecdef and not coalesce(array_to_string(f.proconfig, ',') like '%search_path=%', false) then 'SEARCH_PATH-YOK' end,
         'anon=' || has_function_privilege('anon', f.oid, 'execute')::int, 'oyuncu=' || has_function_privilege('authenticated', f.oid, 'execute')::int, left(md5(regexp_replace(f.prosrc, '\s+', ' ', 'g')), 12)) from fn f
  union all
  select 5, f.imza, 'M ' || pg_get_functiondef(f.oid) from fn f where not f.depoda
  union all
  select 6, c.relname || tg.tgname, 'R ' || pg_get_triggerdef(tg.oid) from pg_trigger tg join pg_class c on c.oid = tg.tgrelid join pg_namespace n on n.oid = c.relnamespace
   where not tg.tgisinternal and (n.nspname = 'public' or (n.nspname = 'auth' and c.relname = 'users'))
  union all
  select 7, v.k, 'S ' || v.k || ' = ' || coalesce(v.d::text, 'yok') from (values
    ('hesap', (select count(*)::text from auth.users)),
    ('e-postası doğrulanmamış hesap', (select count(*)::text from auth.users where email is not null and email_confirmed_at is null)),
    ('resim olmayan profil fotoğrafı', (select count(*)::text from public.profile_looks where photo is not null and photo !~ '^data:image/(webp|jpeg|png);base64,[A-Za-z0-9+/=]+$')),
    ('en uzun profil fotoğrafı (karakter)', (select max(length(photo))::text from public.profile_looks)),
    ('sonucu işlenen online maç', (select count(*)::text from public.match_results)),
    ('maç süresi: en kısa / %1 / %5 / orta (sn)', (select concat_ws(' / ', round(min(sn)), round(percentile_cont(.01) within group (order by sn)), round(percentile_cont(.05) within group (order by sn)), round(percentile_cont(.5) within group (order by sn))) from mac)),
    ('150 saniyeden kısa süren maç', (select count(*)::text from mac where sn < 150)),
    ('eksi altınlı cüzdan', (select count(*)::text from public.wallet where gold < 0)),
    ('en yüksek altın', (select max(gold)::text from public.wallet)),
    ('en yüksek TP', (select max(xp)::text from public.player_xp)),
    ('yönetici sayısı', (select count(*)::text from public.admins)),
    ('eski ödül yolunun son günü', (select max(d)::text from public.server_flags where k = 'eski_odul_son')),
    ('ödül güvenliği dosyası (v306) kurulu', (to_regprocedure('public.match_open(text)') is not null)::text),
    ('süreli seviye izni (v305) kurulu', (to_regclass('public.seviye_izni') is not null)::text),
    ('sürüm', current_setting('server_version'))) v(k, d)
  union all
  select 8, coalesce(n.nspname::text, '-') || a.defaclobjtype::text, concat_ws(' ', 'Y', coalesce(n.nspname::text, '-'), a.defaclobjtype::text, pg_get_userbyid(a.defaclrole), a.defaclacl::text) from pg_default_acl a left join pg_namespace n on n.oid = a.defaclnamespace where coalesce(n.nspname::text, 'public') = 'public'
)
select string_agg(x, E'\n' order by b, s) as sonuc from satir;
