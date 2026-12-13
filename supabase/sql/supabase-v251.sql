-- Fetih Arenası v2.51: takım rengi ve bayrak (mağaza ürünleri)
-- supabase-v248.sql çalışmış olmalı. Supabase > SQL Editor'da bir kez çalıştır.
insert into public.shop_items(id, price, kind) values
  ('rc_mor', 150, 'rc'), ('rc_turuncu', 150, 'rc'), ('rc_turkuaz', 150, 'rc'), ('rc_pembe', 150, 'rc'),
  ('rc_altin', 200, 'rc'), ('rc_gece', 200, 'rc'),
  ('bay_kartal', 200, 'bay'), ('bay_aslan', 200, 'bay'), ('bay_kurt', 200, 'bay'),
  ('bay_kaplan', 200, 'bay'), ('bay_boga', 200, 'bay'), ('bay_ejder', 250, 'bay')
on conflict (id) do update set price = excluded.price, kind = excluded.kind;
