-- Fetih Arenası v2.90: konuşma ve emoji paketleri (mağaza ürünleri)
-- supabase-v248.sql çalışmış olmalı. Supabase > SQL Editor'da bir kez çalıştır.
insert into public.shop_items(id, price, kind) values
  ('sp1', 150, 'sp'), ('sp2', 200, 'sp'), ('sp3', 200, 'sp'),
  ('sp4', 250, 'sp'), ('sp5', 250, 'sp'), ('sp6', 150, 'sp'),
  ('em1', 300, 'em'), ('em2', 300, 'em')
on conflict (id) do update set price = excluded.price, kind = excluded.kind;
