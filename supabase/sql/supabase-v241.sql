-- Oyuncu toplam oynama süresi (saniye). Tek seferde çalıştır.
alter table public.profiles add column if not exists play_secs integer not null default 0;

create or replace function public.profiles_play_secs() returns trigger
language plpgsql as $$
begin
  if old.last_seen is not null and new.last_seen is not null
     and new.last_seen > old.last_seen
     and new.last_seen - old.last_seen < interval '150 seconds' then
    new.play_secs := coalesce(old.play_secs,0)
      + least(extract(epoch from (new.last_seen - old.last_seen)), 90)::int;
  end if;
  return new;
end $$;

drop trigger if exists profiles_play_secs on public.profiles;
create trigger profiles_play_secs before update on public.profiles
for each row execute function public.profiles_play_secs();
