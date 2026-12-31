-- Fetih Arenası v312: yeni yıl hediyesi. Bir kez çalıştır, tekrar çalıştırmak güvenlidir.
--   * Her oyuncu 1000 altını bir kez, oyundaki hediye düğmesine basınca alır.
--   * Hediye 8 Ocak 2027 00.00'a (Türkiye saati) kadar alınabilir, sonra kendiliğinden kapanır.
-- Çalıştırınca kimsenin altını hemen değişmez.
begin;

-- al = false: hediye duruyor mu diye bakar. al = true: hediyeyi verir.
create or replace function public.yil_hediyesi(al boolean default false) returns json
language plpgsql security definer set search_path = public as $$
declare
  me uuid := auth.uid();
  n constant int := 1000;
  k constant text := 'hediye:yil2027';
  g int;
begin
  if me is null then raise exception 'Giriş gerekli'; end if;
  -- Yönetici modunda cüzdan dondurulmuştur; hediye normal modda alınır
  if now() >= timestamptz '2027-01-08 00:00:00+03' or public.is_admin_eff()
     or exists (select 1 from public.wallet_log where uid = me and key = k) then
    return json_build_object('var', false, 'verildi', false);
  end if;
  if al is not true then return json_build_object('var', true, 'altin', n); end if;
  insert into public.wallet_log(uid, key) values (me, k) on conflict do nothing;
  if not found then return json_build_object('var', false, 'verildi', false); end if;
  insert into public.wallet(id) values (me) on conflict (id) do nothing;
  update public.wallet set gold = gold + n, updated_at = now() where id = me returning gold into g;
  return json_build_object('var', false, 'verildi', true, 'altin', n, 'gold', g);
end $$;
revoke all on function public.yil_hediyesi(boolean) from public, anon;
grant execute on function public.yil_hediyesi(boolean) to authenticated;

notify pgrst, 'reload schema';
commit;

-- Kontrol: TAMAM yazmalı
select 'Yeni yıl hediyesi' as kontrol,
       case when has_function_privilege('authenticated', 'public.yil_hediyesi(boolean)', 'execute')
             and not has_function_privilege('anon', 'public.yil_hediyesi(boolean)', 'execute')
             and now() < timestamptz '2027-01-08 00:00:00+03' then 'TAMAM' else 'HATA' end as sonuc;
