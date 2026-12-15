-- Fetih Arenası v2.82: kullanıcı adı filtresi sunucuda da geçerli olsun (Google Play kullanıcı içeriği kuralı).
-- Oyundaki nkBad() ile aynı kural. NOT VALID: mevcut kayıtlara dokunmaz, yalnızca yeni kayıt ve ad değişikliklerinde denetler.

create or replace function public.nick_temiz(n text)
returns boolean language plpgsql immutable set search_path = public as $$
declare a text; b text; c text;
begin
  if n is null then return true; end if;
  a := translate(lower(translate(n, 'İIĞÜŞÖÇ', 'iiğüşöç')), 'ığüşöç', 'igusoc');
  a := regexp_replace(a, '[[:space:]_.-]', '', 'g');
  b := regexp_replace(translate(a, '013457@$', 'oieastas'), '(.)\1+', '\1', 'g');
  c := regexp_replace(regexp_replace(a, '[0-9]', '', 'g'), '(.)\1+', '\1', 'g');
  if b ~ '(orospu|orspu|yarak|amcik|aminako|sikerim|siktir|sikis|sikik|pezevenk|yavsak|kahpe|surtuk|gavat|kaltak|ibne|gotveren|gotlek|ananisik|fuck|shit|bitch|pusy|porn|hitler)' then
    return false;
  end if;
  if b in ('amk','aq','oc','pic','got','sik','sikim','sex','seks','pust')
     or c in ('amk','aq','oc','pic','got','sik','sikim','sex','seks','pust') then
    return false;
  end if;
  return true;
end $$;

do $$
begin
  if not exists (select 1 from pg_constraint where conname = 'profiles_nick_temiz') then
    alter table public.profiles add constraint profiles_nick_temiz
      check (public.nick_temiz(nick)) not valid;
  end if;
end $$;

-- İsteğe bağlı: kurala uymayan mevcut adlar
-- select id, nick from public.profiles where not public.nick_temiz(nick);
