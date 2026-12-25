// Fetih Arenası – misafir hesabı oluşturma (e-posta gerektirmez)
import { createClient } from "npm:@supabase/supabase-js@2.121.0";

// Sınırlar: [süre (sn), en çok hesap]. Bir istek kendi ağının ve genel sınırın hepsine birden uymalı.
const DK10 = 600, GUN = 86400;
const AG: Record<string, number[][]> = {
  v4: [[DK10, 10], [GUN, 30]], // mobil operatörde, okulda ve yurtta çok kişi aynı IPv4 adresini paylaşır
  v6: [[GUN, 10]], // tek ev ya da tek telefon (/64)
  yok: [[DK10, 10], [GUN, 100]], // adresi bilinmeyenlerin hepsi birlikte
};
// Genel üst sınır: adrese bakmaz.
const GENEL = [[DK10, 100], [GUN, 2000]];
// Bot doğrulaması (Cloudflare Turnstile): TURNSTILE_SECRET tanımlıysa zorunludur. Oyunun jeton gönderen sürümü yayılmadan tanımlanmaz.
const BOT_ANAHTAR = Deno.env.get("TURNSTILE_SECRET") ?? "";
const BOT_ADRES = "https://challenges.cloudflare.com/turnstile/v0/siteverify";
const GOVDE = BOT_ANAHTAR ? 4096 : 2048; // istek boyutu (bayt), jeton en çok 2.048 karakter
const BEKLE = 4000, HESAP_BEKLE = 10000; // veritabanı ve hesap servisi bekleme süresi (ms), toplamı biletin 30 saniyelik süresinden kısa kalmalı

const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (b: unknown, s = 200, h: Record<string, string> = {}) =>
  new Response(JSON.stringify(b), { status: s, headers: { ...cors, "Content-Type": "application/json", ...h } });
const hata = (m: string, s: number, bekle = 0, kod?: string) => json({ error: m, kod }, s, bekle ? { "Retry-After": String(bekle) } : {});
const ALINMIS = "Bu kullanıcı adı alınmış. Başka bir ad dene.";
const KAPALI = "Misafir kaydı şu an yapılamıyor. Birkaç dakika sonra tekrar dene ya da Google ile giriş yap.";

// Gövdeyi en çok GOVDE bayt okur. Büyükse null döner; Content-Length'e güvenilmez, gelen bayt sayılır.
async function govdeOku(req: Request): Promise<Uint8Array | null> {
  if (Number(req.headers.get("content-length") ?? 0) > GOVDE) return null;
  const top = new Uint8Array(GOVDE);
  let n = 0;
  if (req.body) {
    const r = req.body.getReader();
    for (;;) {
      const { done, value } = await r.read();
      if (done) break;
      if (n + value.length > GOVDE) { r.cancel().catch(() => {}); return null; }
      top.set(value, n);
      n += value.length;
    }
  }
  return top.subarray(0, n);
}

function v4(p: number[]): { tur: string; ad: string } | null {
  const [a, b] = p;
  // iç ağ, yerel ve ayrılmış adresler gerçek bir oyuncudan gelemez
  if (a === 0 || a === 10 || a === 127 || a >= 224 || (a === 100 && b >= 64 && b < 128) || (a === 169 && b === 254) ||
    (a === 172 && b >= 16 && b < 32) || (a === 192 && b === 168)) return null;
  return { tur: "v4", ad: p.join(".") };
}

// Adresi tek biçime çevirir: IPv4 olduğu gibi, IPv6'nın yalnızca ilk 64 biti. IPv6 içinde taşınan IPv4 de IPv4 sayılır.
// Boş, bozuk, birden çok değerli ya da iç ağdan görünen başlıkta "yok" döner.
function ag(h: string | null): { tur: string; ad: string } {
  const yok = { tur: "yok", ad: "yok" }, s = (h ?? "").trim();
  if (/^\d{1,3}(\.\d{1,3}){3}$/.test(s)) {
    const p = s.split(".").map(Number);
    return (p.every((x) => x < 256) && v4(p)) || yok;
  }
  if (s.length > 45 || !s.includes(":") || !/^[0-9a-f:.]+$/i.test(s)) return yok;
  let ev: string;
  try { ev = new URL(`http://[${s}]/`).hostname.slice(1, -1); } catch { return yok; }
  const [bas, son] = ev.split("::"), B = bas ? bas.split(":") : [], S = son ? son.split(":") : [];
  const g = [...B, ...Array(8 - B.length - S.length).fill("0"), ...S].map((x) => parseInt(x, 16));
  const ic = (i: number) => v4([g[i] >> 8, g[i] & 255, g[i + 1] >> 8, g[i + 1] & 255]) || yok;
  const sifir = (i: number, j: number) => g.slice(i, j).every((x) => x === 0);
  if ((sifir(0, 5) && g[5] === 0xffff) || (g[0] === 0x64 && g[1] === 0xff9b && sifir(2, 6))) return ic(6);
  if (g[0] === 0x2002) return ic(1);
  if (g[0] >> 13 !== 1) return yok; // yalnızca internette kullanılan adresler (2000::/3)
  return { tur: "v6", ad: g.slice(0, 4).map((x) => x.toString(16)).join(":") + "::/64" };
}

// deno-lint-ignore no-explicit-any
type Yonetici = any;
// deno-lint-ignore no-explicit-any
type Cevap = { veri?: any; ariza?: string };

// Veritabanı fonksiyonunu bir kez çağırır, tekrar denemez. Yanıt alınamazsa nedenini "ariza" olarak döner.
async function cagir(db: Yonetici, ad: string, p: Record<string, unknown>): Promise<Cevap> {
  const sure = AbortSignal.timeout(BEKLE);
  let kod = "", ileti = "";
  try {
    const r = await db.rpc(ad, p).abortSignal(sure);
    if (!r.error) return { veri: r.data };
    kod = String(r.error.code ?? "");
    ileti = String(r.error.message ?? "").slice(0, 200);
  } catch (e) { ileti = e instanceof Error ? e.name : "hata"; }
  const ariza = sure.aborted ? "zaman-asimi" // yanıt gelmedi, işlem yapılmış da olabilir
    : kod === "PGRST202" || kod === "42883" ? "kurulu-degil"
    : kod === "42501" ? "yetki"
    : kod === "55P03" ? "kilit"
    : kod === "57014" ? "sorgu-suresi"
    : "gecici";
  console.error(ad, ariza, kod, ileti);
  return { ariza };
}

// Oyuncunun ekranında üretilen jetonu Cloudflare'e sorar. Jeton tek kullanımlıktır.
async function insanMi(jeton: unknown): Promise<"evet" | "hayir" | "ariza"> {
  if (typeof jeton !== "string" || !jeton || jeton.length > 2048) return "hayir";
  // idempotency_key aynı kaldığı için yineleme jetonu "kullanılmış" yapmaz: yanıt koparsa bir kez daha sorulur.
  const govde = JSON.stringify({ secret: BOT_ANAHTAR, response: jeton, idempotency_key: crypto.randomUUID() });
  for (let i = 0; i < 2; i++) {
    try {
      const r = await fetch(BOT_ADRES, { method: "POST", headers: { "Content-Type": "application/json" }, signal: AbortSignal.timeout(BEKLE), body: govde });
      const j = await r.json();
      if (j?.success === true) return j.action === "misafir" ? "evet" : "hayir";
      const k: string[] = Array.isArray(j?.["error-codes"]) ? j["error-codes"].map(String) : [];
      if (j?.success === false && k.some((x) => /^(invalid|missing)-input-response$|^timeout-or-duplicate$/.test(x))) return "hayir";
      console.error("bot doğrulama", r.status, k.join(","));
      return "ariza";
    } catch (e) { console.error("bot doğrulama", e instanceof Error ? e.name : "hata"); }
  }
  return "ariza";
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  if (req.method !== "POST") return hata("Geçersiz istek.", 405);
  try {
    const ham = await govdeOku(req).catch(() => new Uint8Array());
    if (!ham) return hata("İstek çok büyük.", 413);
    // deno-lint-ignore no-explicit-any
    let body: any = null;
    try { body = JSON.parse(new TextDecoder("utf-8", { fatal: true }).decode(ham)); } catch { /* aşağıda 400 */ }
    if (!body || typeof body !== "object" || Array.isArray(body)) return hata("Geçersiz istek.", 400);
    const nick = typeof body.nick === "string" ? body.nick.trim() : "";
    const password = typeof body.password === "string" ? body.password : "";
    if (!/^[\p{L}\p{N} _.\-]{3,14}$/u.test(nick)) return hata("Kullanıcı adı 3-14 harf/rakam olmalı.", 400);
    if (password.length < 6 || password.length > 72) return hata("Şifre en az 6 karakter olmalı.", 400);

    const url = Deno.env.get("SUPABASE_URL")!;
    // Eski tür anahtar kaldırılırsa yeni tür gizli anahtara geçer.
    const key = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") || JSON.parse(Deno.env.get("SUPABASE_SECRET_KEYS") ?? "{}").default;
    const admin: Yonetici = createClient(url, key, {
      auth: { persistSession: false, autoRefreshToken: false },
      global: { fetch: (u: RequestInfo | URL, i?: RequestInit) => fetch(u, { ...i, signal: i?.signal ?? AbortSignal.timeout(HESAP_BEKLE) }) },
    });

    // Bot doğrulaması yer ayrılmadan önce yapılır: geçemeyen istek genel sınırdan yer harcamaz.
    if (BOT_ANAHTAR) {
      const d = await insanMi(body.dogrulama);
      if (d === "hayir") return hata("Doğrulama tamamlanamadı. Tekrar dene ya da Google ile giriş yap.", 403, 0, "bot-ret");
      if (d === "ariza") return hata(KAPALI, 503, 120, "bot-ariza");
    }

    // cf-connecting-ip yalnızca ek kısıtlama için okunur, güvenilir sayılmaz. x-forwarded-for ve x-real-ip hiç okunmaz.
    // Adres saklanmaz: yalnızca gizli anahtarla alınmış özeti sayaca yazılır, 24 saati geçenler sonraki kayıtta silinir.
    const a = ag(req.headers.get("cf-connecting-ip"));
    const hk = await crypto.subtle.importKey("raw", new TextEncoder().encode(key), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
    const oz = new Uint8Array(await crypto.subtle.sign("HMAC", hk, new TextEncoder().encode(a.ad)));
    const k = [...oz.slice(0, 16)].map((b) => b.toString(16).padStart(2, "0")).join("");

    // Sınır ve kullanıcı adı aynı anda sorulur (hız için).
    // misafir_izin kontrolü ve kaydı tek kilit altında yapar, yer varsa bilet verir. Yedek sayaç yoktur: bilet gelmeden hesap açılmaz.
    const [sayac, ad] = await Promise.all([
      cagir(admin, "misafir_izin", { k, ag: AG[a.tur], genel: GENEL }),
      cagir(admin, "nick_free", { n: nick }),
    ]);
    const izin = sayac.veri;
    const yer = typeof izin?.bilet === "string" && /^[0-9a-f-]{36}$/.test(izin.bilet) && izin.dolu === undefined;
    const dolu = (izin?.dolu === "ag" || izin?.dolu === "genel") && izin.bilet === undefined;
    if (sayac.ariza || (!yer && !dolu)) {
      if (!sayac.ariza) console.error("misafir_izin beklenmeyen yanıt");
      return hata(KAPALI, 503, 120, "sayac-" + (sayac.ariza ?? "beklenmeyen"));
    }
    if (dolu) {
      if (izin.dolu === "genel") return hata("Şu an çok fazla yeni misafir var. Biraz sonra tekrar dene ya da Google ile giriş yap.", 429, DK10);
      return izin.sn === GUN
        ? hata("Bu bağlantıdan bugün çok fazla misafir hesabı açıldı. Yarın tekrar dene ya da Google ile giriş yap.", 429, GUN)
        : hata("Bu bağlantıdan kısa sürede çok fazla misafir hesabı açıldı. 10 dakika sonra tekrar dene ya da Google ile giriş yap.", 429, DK10);
    }
    // Sonucu veritabanına sorar. "iptal": hesap açılmadı, yer geri verildi, bu biletle artık açılamaz. "acildi": hesap açılmış.
    // Yanıt gelmezse bilet 30 saniye dolu sayılır, sonra kendiliğinden düşer.
    const bitir = () => cagir(admin, "misafir_bitir", { b: izin.bilet });

    // Buraya kadar hesap servisi çağrılmadı: ad sorgusu sonuçsuzsa hesap kesin açılmadı.
    if (ad.ariza || typeof ad.veri !== "boolean") {
      if (!ad.ariza) console.error("nick_free beklenmeyen yanıt");
      await bitir();
      return hata(KAPALI, 503, 120, "ad-" + (ad.ariza ?? "beklenmeyen"));
    }
    if (!ad.veri) { await bitir(); return hata(ALINMIS, 409); }

    const hex = [...new TextEncoder().encode(nick.toLocaleLowerCase("tr"))]
      .map((b) => b.toString(16).padStart(2, "0")).join("");
    // Hesabın kimliği biletin numarasıdır. Veritabanı hesabı açarken bileti aynı işlemde denetler ve açılış anını yazar.
    const { data, error } = await admin.auth.admin.createUser({
      id: izin.bilet, email: `m-${hex}@misafir.fetiharenasi.app`, password, email_confirm: true, user_metadata: { nick, guest: true },
    });
    if (error || !data?.user?.id) {
      const durum = Number(error?.status), kod = String(error?.code ?? "");
      console.error("createUser", error?.name ?? "beklenmeyen", durum, kod);
      // Hata yanıtı hesabın açılmadığını göstermez: bağlantı koparsa Deno isteği kendiliğinden bir kez daha gönderir, ikincisi "kayıtlı" yanıtını alır.
      const son = await bitir();
      if (son.veri === "acildi") return json({ ok: true }); // bu istek hesabı açmış, yalnızca yanıtı kaybolmuş
      if (son.veri !== "iptal") return hata(KAPALI, 503, 120, "hesap-belirsiz");
      if (/^(email|user_already)_exists$/.test(kod) || (durum === 422 && /already|exists|registered/i.test(String(error?.message)))) return hata(ALINMIS, 409);
      // Aynı ad tam o anda başkasına açıldıysa hesap servisi "kayıtlı" yerine 500 döner: oyuncuya doğru iletiyi göstermek için ad yeniden sorulur.
      if (durum >= 500 && (await cagir(admin, "nick_free", { n: nick })).veri === false) return hata(ALINMIS, 409);
      return durum === 400 || durum === 422 ? hata("Hesap oluşturulamadı.", 400) : hata(KAPALI, 503, 120, "hesap-acilmadi");
    }
    // Hesap servisi verilen kimliği kullanmadıysa bilet denetlenmemiştir: sınır korunamaz, hesap geri alınır.
    if (data.user.id !== izin.bilet) {
      console.error("hesap kimliği biletle aynı değil");
      await admin.auth.admin.deleteUser(data.user.id);
      await bitir();
      return hata(KAPALI, 503, 120, "kimlik-farkli");
    }
    return json({ ok: true });
  } catch (e) {
    console.error("misafir-kayit:", e instanceof Error ? e.name : "hata");
    return hata("İstek işlenemedi.", 500);
  }
});
