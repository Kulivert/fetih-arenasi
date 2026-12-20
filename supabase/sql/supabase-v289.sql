-- v289: Google ile giriş için kullanıcı adı kaydı (20 Aralık 2026)
-- Önce google-oncesi-kontrol.sql çıktısına göre hazırlandı. Güvenli: tekrar çalıştırılabilir, mevcut kayıtlara dokunmaz.
--
-- Sorun: handle_new_user yeni hesabın adını e-posta öncesinden türetiyordu.
--   * Google ile ilk kez giren biri hazır bir ad alırdı ve "Kullanıcı Adını Seç" ekranı hiç çıkmazdı.
--   * E-posta öncesi 3 karakterden kısa, 14 karakterden uzun ya da uygunsuz bir sözcükse
--     profiles_nick_bicim / profiles_nick_temiz kuralı kaydı reddederdi (hesap oluşmazdı).
-- Yapılanlar:
--   * Google hesabı için ad boş (NULL) bırakılır. Oyun adı seçtirir; seçilene kadar oyuncu hiçbir listede görünmez.
--   * E-posta ve misafir hesapları için ad her zaman 3-14 karakterde, temiz ve benzersiz üretilir.
--   * set_my_nick: 14 karakterden uzun adı sessizce kesmek yerine reddeder.

alter table public.profiles alter column nick drop not null;
alter table public.profiles alter column nick drop default;

create or replace function public.handle_new_user()
returns trigger language plpgsql security definer set search_path to 'public' as $$
declare
  nk text;
  gg boolean := coalesce(new.raw_app_meta_data ->> 'provider', '') = 'google'
                and coalesce(nullif(trim(new.raw_user_meta_data ->> 'nick'), ''), '') = '';
begin
  if gg then
    nk := null;
  else
    nk := nullif(trim(coalesce(new.raw_user_meta_data ->> 'nick', '')), '');
    if nk is null then
      nk := regexp_replace(split_part(coalesce(new.email, ''), '@', 1), '[^[:alnum:]_.-]', '', 'g');
    end if;
    nk := left(nk, 14);
    if char_length(nk) < 3 or not public.nick_temiz(nk) then
      nk := 'Oyuncu_' || substr(md5(new.id::text), 1, 4);
    end if;
    if exists (select 1 from public.profiles where lower(nick) = lower(nk)) then
      nk := left(nk, 10) || '_' || substr(md5(new.id::text), 1, 3);
    end if;
  end if;
  insert into public.profiles(id, email, nick, status)
  values (new.id, new.email, nk, 'approved')
  on conflict (id) do nothing;
  return new;
end $$;

create or replace function public.set_my_nick(n text)
returns void language plpgsql security definer set search_path to 'public' as $$
declare
  v text := trim(n);
begin
  if auth.uid() is null then raise exception 'giris'; end if;
  if char_length(v) < 3 then raise exception 'nick_kisa'; end if;
  if char_length(v) > 14 then raise exception 'nick_uzun'; end if;
  if exists (select 1 from public.profiles where lower(nick) = lower(v) and id <> auth.uid()) then
    raise exception 'nick_alinmis';
  end if;
  update public.profiles set nick = v where id = auth.uid();
exception when unique_violation then
  raise exception 'nick_alinmis';
end $$;

-- Ad seçmemiş (NULL) Google hesapları sezon sıralamasında "null" görünmesin (arkadaş ekleme zaten ada göre aranır, adsız hesap bulunamaz).
create or replace function public.season_board()
returns jsonb language plpgsql security definer set search_path to 'public' as $$
declare cur int := public.ensure_season(); se public.seasons;
begin
  if auth.uid() is null then raise exception 'giris'; end if;
  select * into se from public.seasons where id = cur;
  return jsonb_build_object('season', cur, 'season_end', se.ends_at, 'now', now(),
    'top', coalesce((select jsonb_agg(t order by t.rank) from (
        select row_number() over (order by s.cups desc, s.wins desc, s.uid) as rank,
               s.uid as id, p.nick, s.cups, public.tier_of(s.cups) as tier, s.wins, s.games
          from public.player_stats s join public.profiles p on p.id = s.uid
         where s.season = cur and s.games > 0 and p.nick is not null
         order by s.cups desc, s.wins desc, s.uid limit 10) t), '[]'::jsonb),
    'me', public.card_of(auth.uid()));
end $$;
