-- v2.88: engellenen hesap yonetime tek mesaj gonderebilir (tablo izinlerinden bagimsiz)
create or replace function public.contact_blocked(n text, t text) returns void
language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then raise exception 'Giriş gerekli'; end if;
  if t is null or length(trim(t)) < 3 then raise exception 'Mesaj boş'; end if;
  if exists (select 1 from public.feedback where uid = auth.uid() and kind = 'itiraz') then
    raise exception 'Zaten mesaj gönderdin';
  end if;
  insert into public.feedback(uid, nick, kind, msg)
  values (auth.uid(), left(coalesce(n,''), 16), 'itiraz', left(trim(t), 600));
end $$;
grant execute on function public.contact_blocked(text, text) to authenticated;
