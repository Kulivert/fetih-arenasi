// Telefon bildirimleri: public.bildirim_kuyruk'ta bekleyenleri Firebase'e (FCM HTTP v1) iletir.
// Veritabanı uyandırır (supabase-v313.sql, bildirim_uyar). İstekten hiçbir bilgi okunmaz: ne gideceğine yalnızca kuyruk karar verir.
// Gerekli gizli ayar (Supabase > Edge Functions > Secrets):
//   FCM_HESAP   Firebase hizmet hesabının JSON dosyasının tamamı
// Verify JWT bu fonksiyonda KAPALI olmalı.
import { createClient } from "npm:@supabase/supabase-js@2.121.0";

type Is = { token: string; tur: string; baslik: string; metin: string; veri: Record<string, string>; ttl: number };
type Hesap = { project_id: string; client_email: string; private_key: string };

const b64u = (x: Uint8Array | string) => {
  const b = typeof x === "string" ? new TextEncoder().encode(x) : x;
  let s = "";
  for (const c of b) s += String.fromCharCode(c);
  return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
};

let erisim = { t: "", son: 0 };
export async function erisimAl(h: Hesap, yenile = false): Promise<string> {
  if (!yenile && erisim.t && Date.now() < erisim.son) return erisim.t;
  const an = Math.floor(Date.now() / 1000);
  const g = b64u(JSON.stringify({ alg: "RS256", typ: "JWT" })) + "." + b64u(JSON.stringify({
    iss: h.client_email, scope: "https://www.googleapis.com/auth/firebase.messaging", aud: "https://oauth2.googleapis.com/token", iat: an, exp: an + 3600,
  }));
  const der = Uint8Array.from(atob(h.private_key.replace(/-----[^-]+-----|\s/g, "")), (c) => c.charCodeAt(0));
  const k = await crypto.subtle.importKey("pkcs8", der, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["sign"]);
  const imza = new Uint8Array(await crypto.subtle.sign("RSASSA-PKCS1-v1_5", k, new TextEncoder().encode(g)));
  const r = await fetch("https://oauth2.googleapis.com/token", {
    method: "POST",
    headers: { "content-type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ grant_type: "urn:ietf:params:oauth:grant-type:jwt-bearer", assertion: g + "." + b64u(imza) }),
  });
  if (!r.ok) throw new Error("erişim alınamadı: " + r.status);
  const j = await r.json();
  erisim = { t: j.access_token, son: Date.now() + (Number(j.expires_in || 3600) - 120) * 1000 };
  return erisim.t;
}

const KANAL: Record<string, string> = { davet: "davet", istek: "arkadas", kabul: "arkadas", duyuru: "duyuru", deneme: "duyuru" };
export function ileti(i: Is) {
  const kanal = KANAL[i.tur] || "hatirlatma", veri: Record<string, string> = { tur: i.tur };
  for (const [a, v] of Object.entries(i.veri || {})) veri[a] = String(v);
  return { message: {
    token: i.token, data: veri, notification: { title: i.baslik, body: i.metin },
    android: { priority: i.tur === "davet" ? "HIGH" : "NORMAL", ttl: Math.max(1, i.ttl) + "s", collapse_key: kanal, notification: { channel_id: kanal, tag: kanal } },
  } };
}

// "ok": gitti, "olu": bu telefon artık kayıtlı değil (silinir), "hata": gitmedi
async function gonder(h: Hesap, i: Is): Promise<"ok" | "olu" | "hata"> {
  for (let d = 0; d < 2; d++) {
    try {
      const r = await fetch(`https://fcm.googleapis.com/v1/projects/${h.project_id}/messages:send`, {
        method: "POST",
        headers: { authorization: "Bearer " + await erisimAl(h, false), "content-type": "application/json" },
        body: JSON.stringify(ileti(i)),
      });
      if (r.ok) { await r.body?.cancel(); return "ok"; }
      const m = await r.text();
      if (/UNREGISTERED|SENDER_ID_MISMATCH/.test(m) || (r.status === 400 && /registration token/i.test(m))) return "olu";
      if (r.status === 401) { erisim.t = ""; continue; }
      if (r.status !== 429 && r.status < 500) { console.error("FCM", r.status, m.slice(0, 300)); return "hata"; }
    } catch (e) { if (d) console.error("FCM", String(e)); }
    await new Promise((ok) => setTimeout(ok, 1500));
  }
  return "hata";
}

async function bosalt(h: Hesap) {
  const key = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") || JSON.parse(Deno.env.get("SUPABASE_SECRET_KEYS") ?? "{}").default;
  const db = createClient(Deno.env.get("SUPABASE_URL")!, key, { auth: { persistSession: false, autoRefreshToken: false } });
  const bas = Date.now(), say = { ok: 0, olu: 0, hata: 0 };
  while (Date.now() - bas < 90e3) {
    const { data, error } = await db.rpc("bildirim_al", { p_n: 200 });
    if (error) throw new Error(error.message);
    if (!data?.n) break;
    const l: Is[] = data.l, olu: string[] = [];
    let s = 0;
    await Promise.all(Array.from({ length: 25 }, async () => {
      while (s < l.length) { const i = l[s++], c = await gonder(h, i); say[c]++; if (c === "olu") olu.push(i.token); }
    }));
    if (olu.length) await db.rpc("bildirim_olu", { p_tokenlar: olu });
  }
  if (say.ok + say.olu + say.hata) console.log("bildirim", JSON.stringify(say));
}

Deno.serve(async (req) => {
  if (req.method !== "POST") return new Response("yok", { status: 405 });
  // Anahtar eksik ya da bozuksa kuyruktan hiçbir şey alınmaz
  const ham = Deno.env.get("FCM_HESAP");
  if (!ham) return new Response("FCM_HESAP gizli ayarı yok", { status: 500 });
  let h: Hesap;
  try { h = JSON.parse(ham); await erisimAl(h); }
  catch (e) { console.error("FCM_HESAP", String(e)); return new Response("FCM_HESAP hatalı", { status: 500 }); }
  const is = bosalt(h).catch((e) => console.error("bildirim-gonder", String(e)));
  // deno-lint-ignore no-explicit-any
  (globalThis as any).EdgeRuntime?.waitUntil?.(is);
  return new Response("hazır");
});
