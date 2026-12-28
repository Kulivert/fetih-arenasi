-- Fetih Arenası: profil tablosu izin kontrolü (28 Aralık 2026)
-- HİÇBİR ŞEYİ DEĞİŞTİRMEZ, yalnızca okur. Oyuncu adı ya da e-posta göstermez, yalnızca izinleri listeler.
-- Supabase > SQL Editor'da çalıştır. "durum" sütununda DİKKAT varsa sonucu olduğu gibi gönder.

with kural as (
  select p.policyname, p.cmd, p.roles::text[] as rol, p.permissive, coalesce(p.qual, '-') as q, coalesce(p.with_check, '-') as c
    from pg_policies p where p.schemaname = 'public' and p.tablename = 'profiles'
), islev as (
  select f.oid, f.proname, pg_get_function_identity_arguments(f.oid) as arg, pg_get_function_result(f.oid) as don, f.prosrc
    from pg_proc f where f.pronamespace = 'public'::regnamespace and f.prokind = 'f'
     and (has_function_privilege('authenticated', f.oid, 'execute') or has_function_privilege('anon', f.oid, 'execute'))
     and f.prorettype <> 'trigger'::regtype
), t as (
  select 1 as sira, 'Satır güvenliği (RLS)' as konu, 'profiles' as ad, case when c.relrowsecurity then 'açık' else 'KAPALI' end as ayrinti,
         case when c.relrowsecurity then 'TAMAM' else 'DİKKAT' end as durum
    from pg_class c where c.oid = 'public.profiles'::regclass
  union all
  select 2, 'Okuma kuralı', k.policyname, k.cmd || ' | ' || array_to_string(k.rol, ',') || ' | ' || k.q,
         case when k.permissive = 'RESTRICTIVE' then 'TAMAM'
              when regexp_replace(k.q, '[\s()]|public\.|SELECT|ASuid|ASis_admin', '', 'g') in
                ('id=auth.uidORis_admin', 'is_adminORid=auth.uid', 'id=auth.uid', 'auth.uid=id', 'auth.uid=idORis_admin', 'is_admin', 'false') then 'TAMAM' else 'DİKKAT' end
    from kural k where k.cmd in ('SELECT', 'ALL')
  union all
  select 3, 'Yazma kuralı', k.policyname, k.cmd || ' | ' || array_to_string(k.rol, ',') || ' | ' || k.q || ' | ' || k.c, 'bilgi'
    from kural k where k.cmd not in ('SELECT')
  union all
  select 4, 'Okunabilir sütunlar', g.r, coalesce((select string_agg(a.attname, ', ' order by a.attnum) from pg_attribute a
           where a.attrelid = 'public.profiles'::regclass and a.attnum > 0 and not a.attisdropped
             and has_column_privilege(g.r, 'public.profiles', a.attname, 'select')), 'yok'),
         case when g.r = 'anon' and has_column_privilege('anon', 'public.profiles', 'email', 'select') then 'DİKKAT' else 'bilgi' end
    from (values ('anon'), ('authenticated')) g(r)
  union all
  select 5, 'E-posta içeren görünüm', v.viewname, 'authenticated okuyabiliyor', 'DİKKAT'
    from pg_views v where v.schemaname = 'public' and v.definition ~* 'email'
     and has_table_privilege('authenticated', format('%I.%I', v.schemaname, v.viewname), 'select')
  union all
  select 6, 'E-posta döndüren işlev', i.proname, i.don, 'DİKKAT' from islev i
   where i.don ~* 'email|profiles' or i.prosrc ~* '''e?-?mail''\s*,|\mto_jsonb?\s*\(\s*p\s*\)|select\s+(p\.)?email'
  union all
  select 7, 'E-posta sözcüğü geçen işlev', i.proname, i.arg, 'bilgi' from islev i where i.prosrc ~* 'email'
  union all
  select 8, 'Canlı yayın (realtime)', pt.pubname, 'profiles bu yayında, satır kuralları geçerli', 'bilgi'
    from pg_publication_tables pt where pt.schemaname = 'public' and pt.tablename = 'profiles'
)
select z.konu, z.ad, z.ayrinti, z.durum from (
  select 0 as sira, 'SONUÇ' as konu, 'E-posta başka oyunculara' as ad,
         case when exists (select 1 from t where t.durum = 'DİKKAT') then 'görünüyor olabilir, aşağıdaki DİKKAT satırlarına bak' else 'kapalı' end as ayrinti,
         case when exists (select 1 from t where t.durum = 'DİKKAT') then 'DİKKAT' else 'TAMAM' end as durum
  union all select t.sira, t.konu, t.ad, t.ayrinti, t.durum from t) z
order by z.sira, z.ad;
