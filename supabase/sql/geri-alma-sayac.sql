-- misafir-sayac.sql'i geri alır. Genelde GEREKMEZ: eski fonksiyon misafir-sayac.sql kuruluyken de çalışır.
-- Yalnızca geri-alma-kapi.sql çalıştırıldıktan ve eski misafir-kayit fonksiyonuna dönüldükten SONRA kullan.
-- misafir_izin de silinir: tetikleyici etkisizken yeni fonksiyon açık kalırsa sınır korunmaz, silinince yeni fonksiyon kayıt açmaz.
-- Kayıtlar silinmez. Yeniden kurmak için misafir-sayac.sql yeniden çalıştırılır.
begin;
do $on$
begin
  if exists (select 1 from pg_trigger t join pg_proc p on p.oid = t.tgfoid
      where t.tgrelid = 'auth.users'::regclass and t.tgname = 'misafir_kapi' and p.prosrc ~* 'raise') then
    raise exception 'Önce geri-alma-kapi.sql çalıştırılmalı';
  end if;
end
$on$;
drop function if exists public.misafir_izin(text, jsonb, jsonb, text);
drop function if exists public.misafir_bitir(uuid);
create or replace function public.misafir_bilet()
returns trigger language plpgsql security definer set search_path to 'public'
as $function$ begin return null; end $function$;
revoke all on function public.misafir_bilet() from public, anon, authenticated;
do $sil$
begin
  drop trigger if exists misafir_bilet on auth.users;
exception when insufficient_privilege then
  raise notice 'Tetikleyici silinemedi, etkisiz halde duruyor';
end
$sil$;
notify pgrst, 'reload schema';
commit;
-- Kontrol: true, true olmalı.
select to_regprocedure('public.misafir_izin(text,jsonb,jsonb,text)') is null as sayac_kapali,
       (select prosrc !~* 'raise' from pg_proc where oid = 'public.misafir_bilet()'::regprocedure) as denetim_etkisiz;
