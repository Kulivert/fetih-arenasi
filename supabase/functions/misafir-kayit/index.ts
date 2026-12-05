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

    const { data: free } = await admin.rpc("nick_free", { n: nick });
    if (free === false) return json({ error: "Bu kullanıcı adı alınmış. Başka bir ad dene." }, 409);

    const hex = [...new TextEncoder().encode(nick.toLocaleLowerCase("tr"))]
      .map((b) => b.toString(16).padStart(2, "0")).join("");
    const email = `m-${hex}@misafir.fetiharenasi.app`;

    const { error } = await admin.auth.admin.createUser({
      email, password, email_confirm: true, user_metadata: { nick, guest: true },
    });
    if (error) {
      const m = String(error.message || "");
      return json({ error: /already|exists|registered/i.test(m) ? "Bu kullanıcı adı alınmış. Başka bir ad dene." : "Hesap oluşturulamadı." }, 400);
    }
    return json({ ok: true });
  } catch (_e) {
    return json({ error: "İstek işlenemedi." }, 500);
  }
});
