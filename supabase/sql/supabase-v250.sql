-- Fetih Arenası v2.50: fetih efektleri ve zafer müzikleri (mağaza ürünleri)
-- supabase-v248.sql çalışmış olmalı. Supabase > SQL Editor'da bir kez çalıştır.
insert into public.shop_items(id, price, kind) values
  ('fx_alev', 250, 'fx'), ('fx_yildiz', 250, 'fx'), ('fx_simsek', 300, 'fx'), ('fx_konfeti', 200, 'fx'),
  ('mu_mehter', 300, 'mu'), ('mu_epik', 300, 'mu'), ('mu_nese', 200, 'mu'), ('mu_canlar', 250, 'mu')
on conflict (id) do update set price = excluded.price, kind = excluded.kind;
