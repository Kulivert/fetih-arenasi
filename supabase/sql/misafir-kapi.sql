-- Fetih Arenası: yeni hesap kapısı. SON ADIM: önce misafir-sayac.sql, sonra yeni misafir-kayit fonksiyonu, deneme başarılıysa bu dosya.
-- Bundan sonra yeni hesap iki yolla açılır: Google ile ya da misafir-kayit fonksiyonunun geçerli biletiyle.
-- Yalnızca YENİ hesapta çalışır: var olan hesapların girişi, şifre yenileme ve misafirin Google'a bağlanması etkilenmez.
-- Sağlayıcı raw_app_meta_data'dan okunur, onu yalnızca Auth yazar. raw_user_meta_data'yı oyuncu yazabildiği için bakılmaz.
-- Google hesabında fonksiyon hiç çağrılmaz (koşul tetikleyicinin üzerinde), buradaki bir arıza Google kaydını durduramaz.
-- Yan etki: Supabase panelindeki "Add user" ile de hesap açılamaz. Geri alma: geri-alma-kapi.sql. Tekrar çalıştırılabilir.
begin;

do $on$
begin
  if to_regprocedure('public.misafir_izin(text,jsonb,jsonb,text)') is null
     or not exists (select 1 from pg_trigger where tgrelid = 'auth.users'::regclass and tgname = 'misafir_bilet' and tgenabled in ('O', 'A')) then
    raise exception 'Önce misafir-sayac.sql çalıştırılmalı';
  end if;
end
$on$;

create or replace function public.hesap_kapisi()
returns trigger
language plpgsql
security definer
set search_path to 'public'
set lock_timeout to '3s'
as $function$
begin
  if lower(coalesce(new.email, '')) not like '%@misafir.fetiharenasi.app' then
    raise exception 'Yeni hesap yalnızca Google ya da misafir girişiyle açılır';
  end if;
  -- misafir_bilet tetikleyicisi adı gereği önce çalışır. Bileti bu işlemde "acildi" yapmış olmalı.
  if not exists (select 1 from public.guest_signup_log g
      where g.bilet = new.id and g.durum = 'acildi' and g.at >= transaction_timestamp()) then
    raise exception 'Misafir bileti yok';
  end if;
  return null;
end
$function$;
revoke all on function public.hesap_kapisi() from public, anon, authenticated;

do $kur$
begin
  if not exists (select 1 from pg_trigger where tgrelid = 'auth.users'::regclass and tgname = 'misafir_kapi') then
    create trigger misafir_kapi after insert on auth.users
      for each row when (coalesce(new.raw_app_meta_data ->> 'provider', '') <> 'google')
      execute function public.hesap_kapisi();
  end if;
end
$kur$;
commit;

-- Kontrol: true olmalı.
select exists (select 1 from pg_trigger where tgrelid = 'auth.users'::regclass and tgname = 'misafir_kapi' and tgenabled in ('O', 'A')) as kapi_acik;
