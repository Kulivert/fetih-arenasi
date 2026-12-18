-- Fetih Arenası v287: misafir hesabı oluşturmaya sınır.
-- Edge Function "misafir-kayit" aynı bağlantıdan saatte en çok 10 misafir hesabı açtırır.
-- IP adresinin kendisi saklanmaz; gizli anahtarla alınmış özeti (geri çevrilemez) 24 saat tutulur.
-- Bu dosyayı çalıştırdıktan sonra misafir-kayit fonksiyonunu depodaki yeni koduyla yeniden yayınla.

create table if not exists public.guest_signup_log (
  ip text not null,
  at timestamptz not null default now()
);
create index if not exists guest_signup_log_ip_at on public.guest_signup_log (ip, at);

-- Kural yok: oyunculara (anon/authenticated) tamamen kapalı, yalnızca sunucu (service role) okur ve yazar.
alter table public.guest_signup_log enable row level security;
revoke all on table public.guest_signup_log from anon, authenticated;

-- Kontrol: aşağıdaki sorgu 0 satır döndürmeli (tabloya oyuncu kuralı yok).
select policyname from pg_policies where tablename = 'guest_signup_log';
