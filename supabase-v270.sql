-- Fetih Arenası v3.15: joker ürünleri (tamamı kalıcı satın alma)
-- supabase-v248.sql çalışmış olmalı. Supabase > SQL Editor'da bir kez çalıştır.
insert into public.shop_items(id, price, kind) values
  ('jk4', 900, 'jk'), ('jk5', 900, 'jk'), ('jk7', 500, 'jk'), ('jk8', 900, 'jk'),
  ('jk9', 700, 'jk'), ('jk11', 900, 'jk'), ('jk13', 500, 'jk'), ('jk16', 700, 'jk'),
  ('jk17', 500, 'jk'), ('jk18', 700, 'jk')
on conflict (id) do update set price = excluded.price, kind = excluded.kind;
