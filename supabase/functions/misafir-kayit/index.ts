// Fetih Arenası – misafir hesabı oluşturma (e-posta gerektirmez)
import { createClient } from "npm:@supabase/supabase-js@2";

const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (b: unknown, s = 200) =>
  new Response(JSON.stringify(b), { status: s, headers: { ...cors, "Content-Type": "application/json" } });

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  if (req.method !== "POST") return json({ error: "Geçersiz istek." }, 405);
  try {
    const body = await req.json();
    const nick = String(body?.nick ?? "").trim();
    const password = String(body?.password ?? "");
    if (!/^[\p{L}\p{N} _.\-]{3,14}$/u.test(nick)) return json({ error: "Kullanıcı adı 3-14 harf/rakam olmalı." }, 400);
    if (password.length < 6 || password.length > 72) return json({ error: "Şifre en az 6 karakter olmalı." }, 400);

    const url = Deno.env.get("SUPABASE_URL")!;
    const key = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
    const admin = createClient(url, key, { auth: { persistSession: false, autoRefreshToken: false } });

    // Sınır kontrolü ile kullanıcı adı kontrolü aynı anda çalışır (hız için).
    // Aynı bağlantıdan günde en çok 10 yeni misafir hesabı (supabase-v287.sql). IP açık tutulmaz, gizli anahtarla özeti saklanır.
    // Adres önce Cloudflare'in yazdığı başlıktan okunur: x-forwarded-for'un başına istemci istediği değeri koyabilir.
    // Kayıt önce yazılır, sonra sayılır: aynı anda gelen istekler sınırı birlikte aşamaz. Hesap açılmazsa kayıt geri alınır.
    // Tablo henüz yoksa ya da IP bilinmiyorsa sınır uygulanmaz.
    const ip = (req.headers.get("cf-connecting-ip") ?? req.headers.get("x-forwarded-for") ?? req.headers.get("x-real-ip") ?? "").split(",")[0].trim();
    let geri = async () => {};
    const freeP = admin.rpc("nick_free", { n: nick });
    if (ip) {
      const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(key), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
      const sig = new Uint8Array(await crypto.subtle.sign("HMAC", k, new TextEncoder().encode(ip)));
      const iph = [...sig.slice(0, 16)].map((b) => b.toString(16).padStart(2, "0")).join("");
      const { data: row, error: le } = await admin.from("guest_signup_log").insert({ ip: iph }).select("at").single();
      if (!le && row) {
        geri = async () => { await admin.from("guest_signup_log").delete().eq("ip", iph).eq("at", row.at); };
        const since = new Date(Date.now() - 86400_000).toISOString();
        const { count, error: ce } = await admin.from("guest_signup_log").select("ip", { count: "exact", head: true }).eq("ip", iph).gte("at", since);
        if (!ce && (count ?? 0) > 10) {
          await geri();
          return json({ error: "Bu bağlantıdan bugün çok fazla misafir hesabı açıldı. Yarın tekrar dene ya da Google ile giriş yap." }, 429);
        }
      }
    }

    const { data: free } = await freeP;
    if (free === false) { await geri(); return json({ error: "Bu kullanıcı adı alınmış. Başka bir ad dene." }, 409); }

    const hex = [...new TextEncoder().encode(nick.toLocaleLowerCase("tr"))]
      .map((b) => b.toString(16).padStart(2, "0")).join("");
    const email = `m-${hex}@misafir.fetiharenasi.app`;

    const { error } = await admin.auth.admin.createUser({
      email, password, email_confirm: true, user_metadata: { nick, guest: true },
    });
    if (error) {
      await geri();
      const m = String(error.message || "");
      return json({ error: /already|exists|registered/i.test(m) ? "Bu kullanıcı adı alınmış. Başka bir ad dene." : "Hesap oluşturulamadı." }, 400);
    }
    // Bir günden eski kayıtların temizliği yanıtı bekletmesin.
    const bg = (async () => { await admin.from("guest_signup_log").delete().lt("at", new Date(Date.now() - 86400_000).toISOString()); })().catch(() => {});
    // deno-lint-ignore no-explicit-any
    const er = (globalThis as any).EdgeRuntime;
    if (er && er.waitUntil) er.waitUntil(bg); else await bg;
    return json({ ok: true });
  } catch (_e) {
    return json({ error: "İstek işlenemedi." }, 500);
  }
});
