-- Fetih Arenası v2.81: kullanıcı adı kuralı sunucuda da geçerli olsun.
-- Oyun ve misafir kaydı zaten 3-14 karakter, harf/rakam/boşluk/_ . - kuralını uyguluyor.
-- Bu kısıt, oyunu atlayıp doğrudan sunucuya yazılan adları da durdurur:
-- 3-14 karakter dışı adlar ile < > " ' & / \ ` ve kontrol karakterleri reddedilir.
-- NOT VALID: mevcut kayıtlara dokunmaz, yalnızca yeni kayıt ve ad değişikliklerinde denetler.

do $$
begin
  if not exists (select 1 from pg_constraint where conname = 'profiles_nick_bicim') then
    alter table public.profiles add constraint profiles_nick_bicim
      check (nick is null or (char_length(btrim(nick)) between 3 and 14
                              and nick !~ '[<>"''&/\\`[:cntrl:]]'))
      not valid;
  end if;
end $$;

-- Kontrol (isteğe bağlı): kurala uymayan mevcut adları listeler. Boş dönerse sorun yok.
-- select id, nick from public.profiles
--  where nick is not null and not (char_length(btrim(nick)) between 3 and 14 and nick !~ '[<>"''&/\\`[:cntrl:]]');
