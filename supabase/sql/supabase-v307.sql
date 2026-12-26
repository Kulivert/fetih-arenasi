-- Fetih Arenası v307: küfürlü kullanıcı adları alınamaz (26 Aralık 2026).
-- Bir kez çalıştır, tekrar çalıştırmak güvenlidir. Mevcut adlara, altınlara ve hesaplara dokunmaz.
--
-- Yapılanlar:
--   1) nick_temiz: oyundaki nkBad() ile aynı yeni kural. Harf oyunlarını da çözer (SİKEN, s1k3n, s.i.k.e.n, siiiken).
--      "Aşık", "Işık Eren", "Sıkı", "Götür", "Askerim", "Şehitler" gibi normal adlar serbesttir.
--   2) Denetim artık yalnızca ad seçilirken ya da değiştirilirken yapılır. Eski kural (profiles_nick_temiz) satır her güncellendiğinde
--      çalışıyordu; liste genişleyince eski adı listeye takılan oyuncunun profili hiç kaydedilemezdi.

create or replace function public.nick_temiz(n text)
returns boolean language plpgsql immutable set search_path = public as $$
declare
  -- süslü ve Kiril harfler; kalıplarda S = ş, I = noktasız ı, O = ö, C = ç
  a constant text := 'âîûşıöçğüаеоркхутмнісѕјԁɡαειοκρτυχνᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘʀꜱᴛᴜᴠᴡʏᴢłøđ@$€!|';
  b constant text := 'aiuSIOCguaeopkxytmhicsjdgaeiokptuxvabcdefghijklmnoprstuvwyzlodaseii';
  kufur constant text := 's[iI]k(er|en|ey|ec|t[iI]r|i[sS])|sik(em|ic|ik|im|iy|it|ie|ii|in[ie]|t[iI]|d[iI]|me|mi|se|sin|ler|ko|ben|kaf|esi|il(esi|m[iI]S))| sik(i|t|m|ip|in|inde|inden|li|siz|sok)? | s[iI]?kt[iI]*r| sk(er[iI]?m|ec[ae]m|ey[iI]m|mek|t[iI]+m)|s[iI]kd[iI]r|s[iI]q(er|en|ey|i[sS]|t[iI]r|im)| [zx][iI]k(er[iI]m|ey|t[iI]r|i+[sSmk] )| g[iI]b(er[iI]m|t[iI]|mek|ey|[iI][sS] )| (has+)?s[iI]tt[iI]r |hsktr| S(ikt[iI]r|[iI]k(er |ey[iI]m|en |i[sS] ))|[^t]orospu| oros(p|b|top)| orus[pb]| ors[pb]| oropsu|[^i]yarr+a+[kgq]| yarr+a+[mn]| yara[kq]( |l[iI]|lar|s[iI]z|[iI]m|t)| yarag[iI]|(dal|at|kara|koca)yara[kq]| y[ae]?rr[ae]?k|[ aeiIou]amc[iIu][kg]| amc[iI] |am[iI]?na(ko[^r]|go|so)|am[iI]na [kg]oy(a[rcy]|[iI]*m)| amI(na|n|n[iI]|s[iI]n[aiI]) | amInogl| am(k|salak|yala|dele|biti |q |s[iI]k)|[aeiIouOntkygv]amk |(ral|ter|ler|lar)amk | awk | aq |anan[iI](n[iI]? ?am[iI]|n[iI]?am|s[iI]k|z[iI]s[iI]k|z[iI]n ?am[iI])|anas[iI]n[iI]n ?am[iI]| anan[iI](z[iI])? |avrad[iI]n| koy[iI]+m | sok(ay[iI]m|ar[iI]m|am )|[kg]odu(g|gu|u)?mun |pezeve[nk]| pezo |yavu?[sS]a[kg]|kah[pb]e| kanc[iI]k|surtu[kg]| [gk]ava[td] | gavat|kaltak|keva[sS]e|fahi[sS]e|[^e]kerh?ane|genelev( |ler|ci|de)|[kg]ulampara| ib[iI]?ne| ipne|[iI]bne | puSt( |lar|luk|um|un|t)| pust( |lar|luk)|g[oO]tver| gtver| g[oO]t | g[oO]t(e?lek|[oO][sS] |cu |un[ue] |unde|s[iI]k|lala|une?(ko|gir|sok))| gOt(?!ur|z|eb|al|h)| piC| pic( |ler |lik )|pickuru| oC( |ocu)| Cuk | [td]a[sS]+a(k( |l[iI]|lar|s[iI]z)|g[iI]( |[mn]))|dalta[sS]+ak| porn|[^as]porno|pornhub| seks(?!en|e[kg]|iyon|an|tan)|seks | sex(?!ta|to)|(grup|oral|anal|cam)sex|sev[iI](Sel[iI]m|[sS]me[kl ])|[^yk]azg[iI]n| azd[iI](m |r([ae]n|[iI]c[iI]))| abazan|ma[sS]turb|otuzbirc|tecavuz|pedo(f|ph)il|subyanc[iI]| oglanc[iI] | va[jg][iI]na|[kc]l[iI]tor[iI]s| sakso(?!f|n)|es[ck]ort| domal( |[ae]n|t|d[iI]|m|s)| malafat|e[sS]og?l?u?l?e[sS]e[kg]|itoglu ?it| [sS]erefs[iI]z| hays[iI]yets[iI]z| c[iI]b[iI]l+[iI]yets| namus+uz| ger[iI]zekal| [vw]eled[iI]?z[iI]na|dumbuk|dey+us| godo[sS]| bok( |tan|cu |lu |lar|yiyen|um )| bombok| os+ur(u|g|m|a| )|s[iI][cC](ar[iI]m|ay[iI]m)| s[iI][cC](t[iI][mnkg]|m[iI]k)|d[oO]l[iI]sraf| [sS][iI]ll[iI]k |fuck|fuxk|phuck| fcuk| fuk(er)? |motherf|madafaka| shit(?!ak)|(bul+|hol+y|dog|horse|dip)shit|bitch|biatch| pus+y |as+hole|arsehole|(blow|hand)job|cumshot|creampie|gangbang|xvideos|xhamster|redtube|brazzers|onlyfans|faggot|nigger|nigga| hitler|(adolf|heil|hayl) ?hitler|erot[iI][kc]|hentai|whore| bastard(s|o)? | (dick|cock|cunt|slut|twat|milf|tits|boobs?|rapist|anal|anus|cum|wanker|xnxx|dildo|penis) ';
  tam constant text := '^(aq|o[cC]|pi[cC]|g[oO]t|s[iI]k|sik([iI]|en|er([iI]m)?|ey[iI]m|i[sSkm]|ici|t[iI]r(git)?)|pu[sS]t|kaSar|orospu(cocugu)?|yarak|amc[iI]k|[iI][bp]ne|pezevenk|surtuk|yav[sS]ak|kah[pb]e|kaltak|gavat|ta[sS]ak|fahi[sS]e|azg[iI]n|porno(cu)?|fuck)$';
  serbest constant text := '(?:sikke(?= |ci|li|ler|m |si|den |de )| sikender| (?:(?:oz|gun|ay)?[iI]|a|ba|be|de|deg[iI]|e|ek|fa|ka|ke|kla|k[iI]|mu|p|p[iI]|ten|tev|tok|ant[iI]tok)[sS][iI]k)';
  sik constant text := 'S[iI]k(?!t[iI]r|er |ey[iI]m|en |i[sS] )';
  bir constant text := '(^|[^0-9])31 ?(c[iı]|[cç]ek(en|er)?)($|[^a-zçğıöşü])';
  h text := btrim(n); k text; u text; l text; t text; s text; j text; x text;
begin
  if n is null then return true; end if;
  if h ~ '^Oyuncu_[0-9a-f]{3,4}(_[0-9a-f]{3})?$' then return true; end if; -- sunucunun ürettiği ad
  k := lower(translate(regexp_replace(normalize(h, NFKC), '([a-zçğıöşü])([A-ZÇĞİÖŞÜ])', '\1 \2', 'g'), 'İIĞÜŞÖÇ', 'iiğüşöç'));
  if k ~ bir then return false; end if;
  u := translate(regexp_replace(normalize(translate(k, a, b), NFKD), '[\u0300-\u036f]', '', 'g'), a, b);
  -- harf yerine yazılan rakamlar yalnızca içinde harf olan parçada çözülür
  select string_agg(case when p.w[1] ~ '[a-zSIOC]' then translate(p.w[1], '013457', 'oieast') else p.w[1] end, '' order by p.o) into l
    from regexp_matches(u, '[^ _.-]+|[ _.-]+', 'g') with ordinality as p(w, o);
  foreach t in array array[l, u] loop
    s := ' ' || btrim(regexp_replace(t, '[^a-zSIOC]+', ' ', 'g')) || ' ';
    j := replace(s, ' ', '');
    -- x: ad + noktalı parçaları birleşik (si.ken) + tek tek yazılan harfleri birleşik (s i k e n)
    x := s || ' ' || btrim(regexp_replace(regexp_replace(t, '[_.-]+(?=[a-zA-Z0-9][a-zA-Z0-9])', '', 'g'), '[^a-zSIOC]+', ' ', 'g')) || ' '
           || replace(replace(regexp_replace(s, ' ([a-zA-Z]{1,2})(?= )', '_\1_', 'g'), '__', ''), '_', ' ');
    x := regexp_replace(regexp_replace(x, serbest, ' #', 'g'), sik, '#', 'g');
    if x ~ kufur then return false; end if;
    x := regexp_replace(x, '([a-zA-Z])\1+', '\1', 'g');
    x := regexp_replace(regexp_replace(x, serbest, ' #', 'g'), sik, '#', 'g');
    if x ~ kufur or j ~ tam or regexp_replace(j, '([a-zA-Z])\1+', '\1', 'g') ~ tam then return false; end if;
  end loop;
  return true;
end $$;

create or replace function public.profiles_nick_kufur() returns trigger
language plpgsql set search_path = public as $$
begin
  if new.nick is null or public.nick_temiz(new.nick) then return new; end if;
  if tg_op = 'INSERT' then -- yeni hesap: kayıt yarıda kalmasın, oyuncu nötr bir adla başlasın
    new.nick := 'Oyuncu_' || substr(md5(new.id::text), 1, 3) || '_' || substr(md5(new.id::text), 4, 3);
  elsif new.nick is distinct from old.nick then
    raise exception 'nick_gecersiz' using errcode = 'check_violation';
  end if;
  return new;
end $$;
revoke all on function public.profiles_nick_kufur() from public, anon, authenticated;

begin;
drop trigger if exists profiles_nick_kufur on public.profiles;
create trigger profiles_nick_kufur before insert or update of nick on public.profiles
for each row execute function public.profiles_nick_kufur();
alter table public.profiles drop constraint if exists profiles_nick_temiz;
commit;

-- Kontrol: kufur_engelli true, normal_adlar_serbest true, denetim 1, eski_kural 0 olmalı.
-- mevcut_kufurlu_adlar: şu an kullanılan ve yeni kurala takılan adlar (boşsa yok). Bunlar kendiliğinden değişmez.
select (select bool_and(not public.nick_temiz(x)) from unnest(array['Azgın','orospu','siken','sikiş','sik','pornocu','amsiken','S1K3N','s.i.k.e.n','AMK','Piç']) x) as kufur_engelli,
       (select bool_and(public.nick_temiz(x)) from unnest(array['Işık Eren','Aşık İsmail','Klasik Enes','Askerim','Götür','Sıkıcı','Beşiktaşlı','Şehitler','Islam K','Ali1907']) x) as normal_adlar_serbest,
       (select count(*) from pg_trigger where tgname = 'profiles_nick_kufur' and not tgisinternal) as denetim,
       (select count(*) from pg_constraint where conname = 'profiles_nick_temiz') as eski_kural,
       (select string_agg(nick, ', ' order by nick) from public.profiles where not public.nick_temiz(nick)) as mevcut_kufurlu_adlar;
