-- Google ile giriş öncesi kontrol (19 Aralık 2026).
-- SALT OKUNUR: hiçbir tabloyu ya da fonksiyonu değiştirmez.
-- Supabase > SQL Editor'da çalıştır, sonucu (Export > CSV ya da tümünü kopyala) Claude'a yapıştır.
-- Amaç: yeni hesap açılınca çalışan tetikleyiciyi, profiles tablosunun kurallarını ve
-- kullanıcı adını okuyan fonksiyonları görmek. Google ile gelen hesapta başta kullanıcı adı yoktur.
with
tetik as (
  select 'tetikleyici'::text as tur,
         t.tgrelid::regclass::text || ' / ' || t.tgname as ad,
         pg_get_triggerdef(t.oid) || E'\n' || pg_get_functiondef(t.tgfoid) as bilgi
  from pg_trigger t
  where not t.tgisinternal
    and t.tgrelid in ('auth.users'::regclass, 'auth.identities'::regclass, 'public.profiles'::regclass)
),
sutun as (
  select 'sütun', table_name || '.' || column_name,
         data_type || case when is_nullable = 'NO' then ' not null' else '' end
                   || coalesce(' default ' || column_default, '')
  from information_schema.columns
  where table_schema = 'public' and table_name in ('profiles', 'profile_looks')
),
kisit as (
  select 'kısıt', conrelid::regclass::text || ' / ' || conname, pg_get_constraintdef(oid)
  from pg_constraint
  where conrelid in ('public.profiles'::regclass, 'public.profile_looks'::regclass)
),
dizin as (
  select 'dizin', tablename || ' / ' || indexname, indexdef
  from pg_indexes
  where schemaname = 'public' and tablename in ('profiles', 'profile_looks')
),
fonk as (
  select 'fonksiyon', p.proname, pg_get_functiondef(p.oid)
  from pg_proc p join pg_namespace n on n.oid = p.pronamespace
  where n.nspname = 'public' and p.prokind = 'f'
    and p.proname in ('set_my_nick', 'player_info', 'nick_free', 'my_stats', 'player_card',
                      'season_board', 'friend_board', 'my_friends', 'friend_request',
                      'delete_my_account', 'is_admin', 'touch_stat', 'get_levels',
                      'my_wallet', 'my_xp')
),
sayi as (
  select 'sayı', 'adı boş profil', count(*)::text
  from public.profiles where nick is null or btrim(nick) = ''
)
select * from tetik
union all select * from sutun
union all select * from kisit
union all select * from dizin
union all select * from fonk
union all select * from sayi
order by 1, 2;
