-- Fetih Arenası v3.20: joker slotu ürünleri
-- supabase-v248.sql çalışmış olmalı. Supabase > SQL Editor'da bir kez çalıştır.
insert into public.shop_items(id, price, kind) values
  ('jks1', 800, 'jk'), ('jks2', 800, 'jk'), ('jks3', 700, 'jk')
on conflict (id) do update set price = excluded.price, kind = excluded.kind;
