-- Fetih Arenası v303: kullanıcı adını değiştirmek 200 altın. İlk ad seçimi ücretsizdir.
-- v302'den sonra bir kez çalıştır, tekrar çalıştırmak güvenlidir. Mevcut adlar ve altınlar değişmez.

-- 1) Ad değiştirme: ad ve altın aynı işlemde yazılır, biri olmazsa diğeri de olmaz.
--    expect = oyuncunun ekranında gördüğü fiyat; uyuşmazsa değişiklik yapılmaz.
create or replace function public.change_nick(n text, expect int) returns json
language plpgsql security definer set search_path = public as $$
declare me uuid := auth.uid(); v text := trim(coalesce(n, '')); eski text; pr int := 200; g int;
begin
  if me is null then raise exception 'giris'; end if;
  if exists (select 1 from auth.users u where u.id = me and u.email like '%@misafir.fetiharenasi.app')
     and not exists (select 1 from auth.identities i where i.user_id = me and i.provider = 'google') then
    raise exception 'misafir_ad';
  end if;
  if char_length(v) < 3 then raise exception 'nick_kisa'; end if;
  if char_length(v) > 14 then raise exception 'nick_uzun'; end if;
  select nick into eski from public.profiles where id = me for update;
  if not found then raise exception 'giris'; end if;
  if v = eski then raise exception 'nick_ayni'; end if;
  if exists (select 1 from public.profiles where lower(nick) = lower(v) and id <> me) then raise exception 'nick_alinmis'; end if;
  if eski is null or public.is_admin_eff() then pr := 0; end if;
  if expect is distinct from pr then raise exception 'nick_fiyat'; end if;
  insert into public.wallet(id) values (me) on conflict (id) do nothing;
  select gold into g from public.wallet where id = me for update;
  if g < pr then raise exception 'Yetersiz altın'; end if;
  perform set_config('fa.nick', '1', true);
  update public.profiles set nick = v where id = me;
  perform set_config('fa.nick', '', true);
  if pr > 0 then update public.wallet set gold = gold - pr, updated_at = now() where id = me returning gold into g; end if;
  return json_build_object('nick', v, 'gold', g, 'paid', pr);
exception
  when unique_violation then raise exception 'nick_alinmis';
  when check_violation then raise exception 'nick_gecersiz';
end $$;
revoke all on function public.change_nick(text, int) from public, anon;
grant execute on function public.change_nick(text, int) to authenticated;

-- 2) Eski ad kaydı yalnızca ilk ad seçimi içindir.
create or replace function public.set_my_nick(n text)
returns void language plpgsql security definer set search_path to 'public' as $$
declare v text := trim(n); eski text;
begin
  if auth.uid() is null then raise exception 'giris'; end if;
  if char_length(v) < 3 then raise exception 'nick_kisa'; end if;
  if char_length(v) > 14 then raise exception 'nick_uzun'; end if;
  select nick into eski from public.profiles where id = auth.uid() for update;
  if eski = v then return; end if;
  if eski is not null then raise exception 'Kullanıcı adını değiştirmek 200 altın. Oyunu kapatıp yeniden aç.'; end if;
  if exists (select 1 from public.profiles where lower(nick) = lower(v) and id <> auth.uid()) then
    raise exception 'nick_alinmis';
  end if;
  update public.profiles set nick = v where id = auth.uid();
exception when unique_violation then
  raise exception 'nick_alinmis';
end $$;

-- 3) Tabloya doğrudan yazarak ücretsiz ad değiştirilemesin (SQL Editor ve yönetici serbest).
create or replace function public.profiles_nick_lock() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if new.nick is distinct from old.nick and old.nick is not null and auth.uid() is not null
     and coalesce(current_setting('fa.nick', true), '') <> '1' and not public.is_admin() then
    raise exception 'nick_kilitli';
  end if;
  return new;
end $$;
drop trigger if exists profiles_nick_lock on public.profiles;
create trigger profiles_nick_lock before update on public.profiles
for each row execute function public.profiles_nick_lock();

-- Kontrol: fiyat 200, ad_degistirme true, kilit 1 olmalı
select substring(pg_get_functiondef('public.change_nick(text, int)'::regprocedure) from 'pr int := ([0-9]+)')::int as fiyat,
       has_function_privilege('authenticated', 'public.change_nick(text, int)', 'execute') and not has_function_privilege('anon', 'public.change_nick(text, int)', 'execute') as ad_degistirme,
       (select count(*) from pg_trigger where tgname = 'profiles_nick_lock') as kilit;
