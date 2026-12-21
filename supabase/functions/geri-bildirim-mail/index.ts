// Geri bildirim e-postası: feedback tablosuna yeni satır eklenince (Database Webhook) yöneticiye e-posta gönderir.
// Oyuncular hiçbir e-posta adresi görmez. Alıcı adres yalnızca bu fonksiyonun gizli ayarlarındadır.
// Gerekli gizli ayarlar (Supabase > Edge Functions > geri-bildirim-mail > Secrets):
//   BREVO_API_KEY  Brevo API anahtarı
//   HOOK_SECRET    Webhook başlığındaki "x-hook-secret" değeriyle aynı, kendi seçtiğin uzun rastgele metin
//   MAIL_TO        Yeni geri bildirimin geleceği adres
//   MAIL_FROM      Gönderen adres (Brevo'da doğrulanmış olmalı), örn. support@fetiharenasi.com
// Verify JWT bu fonksiyonda KAPALI olmalı (istek Supabase'in kendi webhook'undan gelir, gizli başlıkla doğrulanır).

const esc = (s: unknown) =>
  String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c] as string));

const KIND: Record<string, string> = { oneri: "Öneri", talep: "Talep", hata: "Hata", begeni: "Beğeni", oyuncu: "Oyuncu bildirimi" };

Deno.serve(async (req) => {
  const secret = Deno.env.get("HOOK_SECRET") || "";
  if (!secret || req.headers.get("x-hook-secret") !== secret) return new Response("yetkisiz", { status: 401 });

  let body: any;
  try { body = await req.json(); } catch { return new Response("geçersiz", { status: 400 }); }
  if (body?.type !== "INSERT" || body?.table !== "feedback" || !body?.record) return new Response("atlandı", { status: 200 });

  const r = body.record;
  const kind = KIND[String(r.kind)] || String(r.kind || "Geri bildirim");
  const nick = String(r.nick || "(adsız)");
  const subject = `Fetih Arenası: ${kind} · ${nick}`.slice(0, 120);
  const html = `<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.5">
<p><b>${esc(kind)}</b> · ${esc(nick)}</p>
<p style="white-space:pre-wrap;border-left:3px solid #f2b01e;padding-left:10px">${esc(r.msg)}</p>
<p style="color:#666;font-size:12px">${esc(r.created_at || "")} · hesap kimliği: ${esc(r.uid || "-")}</p></div>`;

  const key = Deno.env.get("BREVO_API_KEY"), to = Deno.env.get("MAIL_TO"), from = Deno.env.get("MAIL_FROM");
  if (!key || !to || !from) return new Response("ayar eksik", { status: 500 });

  const res = await fetch("https://api.brevo.com/v3/smtp/email", {
    method: "POST",
    headers: { "api-key": key, "content-type": "application/json", accept: "application/json" },
    body: JSON.stringify({
      sender: { name: "Fetih Arenası", email: from },
      to: [{ email: to }],
      subject,
      htmlContent: html,
    }),
  });
  if (!res.ok) return new Response("e-posta gönderilemedi: " + res.status, { status: 502 });
  return new Response("ok", { status: 200 });
});
