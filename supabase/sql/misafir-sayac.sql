-- Fetih Arenası: misafir kaydı sayacı (Edge Function "misafir-kayit" kullanır).
-- Yer ayırma, hesabın açılması ve iptal tek kayıt üzerinden yürür:
--   bekliyor: yer ayrıldı, hesap henüz açılmadı (en çok 30 saniye geçerli, bu sürede sınıra sayılır)
--   acildi:   hesap açıldı, "at" hesabın açıldığı an
--   iptal:    hesap açılmadı ve bu biletle artık açılamaz, sınıra sayılmaz
-- Biletin numarası açılacak hesabın kimliğidir (auth.users.id), bir bilet en çok bir hesap açar.
-- Oyuncular bu fonksiyonları çağıramaz. Var olan veriyi silmez.
-- Google ile açılan hesaplar bu kurala hiç girmez. Tekrar çalıştırılabilir. Fonksiyonu yayınlamadan ÖNCE çalıştır.
begin;

alter table public.guest_signup_log add column if not exists bilet uuid;
alter table public.guest_signup_log add column if not exists durum text not null default 'acildi';
create unique index if not exists guest_signup_log_bilet on public.guest_signup_log(bilet);
-- Sayım yalnızca sınıra giren kayıtlara, temizlik yalnızca iptal kayıtlarına bakar.
create index if not exists guest_signup_log_sayim_ag on public.guest_signup_log(ip, at) where durum <> 'iptal';
create index if not exists guest_signup_log_sayim on public.guest_signup_log(at) where durum <> 'iptal';
create index if not exists guest_signup_log_iptal on public.guest_signup_log(at) where durum = 'iptal';

-- 1) Yer ayırır. k: adresin özeti. ag, genel: [[süre sn, en çok], ...]. ad: istenen kullanıcı adı
-- Yer varsa {"bilet": uuid}, yoksa {"dolu": "ag" | "genel", "sn": dolan süre}, ad alınmışsa {"alinmis": true} döner.
drop function if exists public.misafir_izin(text, jsonb, jsonb);
create or replace function public.misafir_izin(k text, ag jsonb, genel jsonb, ad text)
returns json
language plpgsql
set search_path to 'public'
set lock_timeout to '3s'
as $function$
declare
  t timestamptz;
  s jsonb;
  n bigint;
  y uuid := gen_random_uuid();
begin
  -- Eksik ya da bozuk sınır değeri "sınırsız" sayılmasın, işlem dursun.
  if coalesce(k, '') !~ '^[0-9a-f]{32}$' or jsonb_typeof(ag) is distinct from 'array' or jsonb_typeof(genel) is distinct from 'array'
     or jsonb_array_length(ag) < 1 or jsonb_array_length(genel) < 1 then
    raise exception 'Geçersiz istek';
  end if;
  for s in select * from jsonb_array_elements(ag || genel) loop
    if coalesce((s ->> 0)::int not between 1 and 86400 or (s ->> 1)::int < 1, true) then raise exception 'Geçersiz sınır'; end if;
  end loop;
  -- Kilit alındıktan sonraki sayım, önceki işlemlerin kaydını görmek zorunda. Bunu yalnızca bu yalıtım düzeyi sağlar.
  if current_setting('transaction_isolation') <> 'read committed' then raise exception 'Geçersiz yalıtım düzeyi'; end if;
  -- Bileti denetleyen tetikleyici yoksa ya da kapalıysa sınır korunamaz: yer verme.
  if not exists (select 1 from pg_trigger g join pg_class c on c.oid = g.tgrelid join pg_namespace a on a.oid = c.relnamespace
      where a.nspname = 'auth' and c.relname = 'users' and g.tgname = 'misafir_bilet' and g.tgenabled in ('O', 'A')) then
    raise exception 'Bilet denetimi kurulu değil';
  end if;
  -- Ad kilitten önce sorulur: alınmış ad kimseyi bekletmez ve kayıt bırakmaz.
  if char_length(coalesce(trim(ad), '')) not between 3 and 14 then raise exception 'Geçersiz ad'; end if;
  if public.nick_free(ad) is not true then return json_build_object('alinmis', true); end if;

  -- İptal kaydı, o biletin geç gelen isteği tanınsın diye 10 dakika tutulur (fonksiyon hesap isteğini 10 saniyede bırakır).
  -- Temizlik kilitten önce ve parça parça yapılır: her çağrı en çok 1 kayıt ekler, 100 kayıt siler, kimseyi bekletmez.
  t := clock_timestamp(); -- değişkene alınır: sorguya doğrudan yazılırsa indeks kullanılamaz
  delete from public.guest_signup_log g where g.ctid = any (array(
    select x.ctid from public.guest_signup_log x
      where x.durum = 'iptal' and x.at < t - interval '10 minutes'
      order by x.at limit 100 for update skip locked));

  perform pg_advisory_xact_lock(hashtext('misafir_izin'));
  t := clock_timestamp();
  delete from public.guest_signup_log g where g.durum <> 'iptal' and g.at < t - interval '24 hours';
  -- Süresi geçen bilet: tetikleyici artık kabul etmez. Hesap tam o anda açılıyorsa bu satır onun bitmesini bekler ve sonucunu görür.
  update public.guest_signup_log g set durum = 'iptal' where g.durum = 'bekliyor' and g.at < t - interval '30 seconds';
  for s in select * from jsonb_array_elements(ag) loop
    select count(*) into n from public.guest_signup_log g
      where g.ip = k and (g.durum = 'bekliyor' or (g.durum = 'acildi' and g.at > t - make_interval(secs => (s ->> 0)::int)));
    if n >= (s ->> 1)::int then return json_build_object('dolu', 'ag', 'sn', (s ->> 0)::int); end if;
  end loop;
  for s in select * from jsonb_array_elements(genel) loop
    select count(*) into n from public.guest_signup_log g
      where g.durum = 'bekliyor' or (g.durum = 'acildi' and g.at > t - make_interval(secs => (s ->> 0)::int));
    if n >= (s ->> 1)::int then return json_build_object('dolu', 'genel', 'sn', (s ->> 0)::int); end if;
  end loop;
  insert into public.guest_signup_log(ip, at, bilet, durum) values (k, t, y, 'bekliyor');
  return json_build_object('bilet', y);
end
$function$;

-- 2) Hesap açılırken aynı işlemin içinde bileti "acildi" yapar. İptal edilmiş, kullanılmış ya da süresi geçmiş biletle hesap açılmaz.
create or replace function public.misafir_bilet()
returns trigger
language plpgsql
security definer
set search_path to 'public'
set lock_timeout to '3s'
as $function$
begin
  update public.guest_signup_log g set durum = 'acildi', at = clock_timestamp()
    where g.bilet = new.id and g.durum = 'bekliyor' and g.at >= clock_timestamp() - interval '30 seconds';
  if not found and exists (select 1 from public.guest_signup_log g where g.bilet = new.id) then
    raise exception 'Misafir bileti geçersiz';
  end if;
  return null;
end
$function$;

-- auth.users tablosunun sahibi başka bir rol olduğu için var olan tetikleyici silinip yeniden kurulmaz, yalnızca yoksa kurulur.
do $kur$
begin
  if not exists (select 1 from pg_trigger where tgrelid = 'auth.users'::regclass and tgname = 'misafir_bilet') then
    create trigger misafir_bilet after insert on auth.users
      for each row when (new.email like '%@misafir.fetiharenasi.app')
      execute function public.misafir_bilet();
  end if;
end
$kur$;

-- 3) Sonucu kesinleştirir: hesap açıldıysa 'acildi' döner. Açılmadıysa bileti iptal eder ve 'iptal' döner, bu biletle sonradan da hesap açılamaz.
create or replace function public.misafir_bitir(b uuid)
returns text
language plpgsql
set search_path to 'public'
set lock_timeout to '3s'
as $function$
declare
  d text;
begin
  update public.guest_signup_log g set durum = 'iptal' where g.bilet = b and g.durum = 'bekliyor';
  select g.durum into d from public.guest_signup_log g where g.bilet = b;
  return coalesce(d, 'yok');
end
$function$;

revoke all on function public.misafir_izin(text, jsonb, jsonb, text) from public, anon, authenticated;
revoke all on function public.misafir_bitir(uuid) from public, anon, authenticated;
revoke all on function public.misafir_bilet() from public, anon, authenticated;
grant execute on function public.misafir_izin(text, jsonb, jsonb, text) to service_role;
grant execute on function public.misafir_bitir(uuid) to service_role;

notify pgrst, 'reload schema';
commit;

-- Kontrol: true, true, false, true olmalı.
select to_regprocedure('public.misafir_izin(text,jsonb,jsonb,text)') is not null and to_regprocedure('public.misafir_bitir(uuid)') is not null as kuruldu,
       exists (select 1 from pg_trigger where tgrelid = 'auth.users'::regclass and tgname = 'misafir_bilet' and tgenabled in ('O', 'A')) as denetim_acik,
       has_function_privilege('anon', 'public.misafir_izin(text,jsonb,jsonb,text)', 'execute')
         or has_function_privilege('authenticated', 'public.misafir_izin(text,jsonb,jsonb,text)', 'execute')
         or has_function_privilege('anon', 'public.misafir_bitir(uuid)', 'execute')
         or has_function_privilege('authenticated', 'public.misafir_bitir(uuid)', 'execute') as oyuncu_cagirabilir,
       has_function_privilege('service_role', 'public.misafir_izin(text,jsonb,jsonb,text)', 'execute')
         and has_function_privilege('service_role', 'public.misafir_bitir(uuid)', 'execute') as sunucu_cagirabilir;
