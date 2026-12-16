-- Fetih Arenası v2.85: hesap silinince maç kayıtları da silinsin.
-- delete_my_account, hesap silme sırasında yalnızca auth.users satırını siliyordu; diğer tablolar bağlantı (CASCADE) ile temizleniyordu.
-- match_players, match_reports ve streak_claims tablolarında kullanıcıya bağlantı olmadığı için kayıtları kalıyordu.
-- Fonksiyon aynı kalır, yalnızca bu üç tablodan kullanıcının satırları silinir. Başka tablo bu üç tabloya bağlı değildir.

create or replace function public.delete_my_account()
returns void language plpgsql security definer set search_path to 'public', 'auth' as $$
begin
  if auth.uid() is null then raise exception 'not authenticated'; end if;
  delete from public.match_players where uid = auth.uid();
  delete from public.match_reports where reporter = auth.uid();
  delete from public.streak_claims where uid = auth.uid();
  delete from auth.users where id = auth.uid();
end $$;

-- Hesabı daha önce silinmiş oyunculardan kalan kayıtları da temizle (profili artık olmayan kimlikler).
delete from public.match_players mp where not exists (select 1 from auth.users u where u.id = mp.uid);
delete from public.match_reports mr where not exists (select 1 from auth.users u where u.id = mr.reporter);
delete from public.streak_claims sc where not exists (select 1 from auth.users u where u.id = sc.uid);
