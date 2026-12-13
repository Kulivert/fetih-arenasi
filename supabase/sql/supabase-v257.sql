-- Fetih Arenası v2.57: yeni kilitli joker ürünleri (Çifte Saldırı, Kumar, İki Deneme)
-- supabase-v248.sql çalışmış olmalı. Supabase > SQL Editor'da bir kez çalıştır.
insert into public.shop_items(id, price, kind) values
  ('jk11', 900, 'jk'), ('jk12', 700, 'jk'), ('jk18', 700, 'jk')
on conflict (id) do update set price = excluded.price, kind = excluded.kind;
