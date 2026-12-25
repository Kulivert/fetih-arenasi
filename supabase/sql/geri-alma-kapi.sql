-- misafir-kapi.sql'i geri alır. Eski misafir-kayit fonksiyonuna dönmeden ÖNCE çalıştır.
-- Önce fonksiyon etkisizleştirilir (auth.users üzerinde yetki istemez), sonra tetikleyici silinmeye çalışılır.
-- Silme yetkisi yoksa tetikleyici durur ama hiçbir şey yapmaz. Yeniden açmak için misafir-kapi.sql yeniden çalıştırılır.
begin;
create or replace function public.hesap_kapisi()
returns trigger language plpgsql security definer set search_path to 'public'
as $function$ begin return null; end $function$;
revoke all on function public.hesap_kapisi() from public, anon, authenticated;
do $sil$
begin
  drop trigger if exists misafir_kapi on auth.users;
exception when insufficient_privilege then
  raise notice 'Tetikleyici silinemedi, etkisiz halde duruyor';
end
$sil$;
commit;
-- Kontrol: ilk sütun true olmalı. İkincisi false ise tetikleyici duruyor ama etkisiz, sorun değil.
select (select prosrc !~* 'raise' from pg_proc where oid = 'public.hesap_kapisi()'::regprocedure) as kapi_etkisiz,
       not exists (select 1 from pg_trigger where tgrelid = 'auth.users'::regclass and tgname = 'misafir_kapi') as tetikleyici_silindi;
