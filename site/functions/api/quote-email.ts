// Cloudflare Pages Function: email a quote PDF made by /tools/quote-maker/ to the visitor.
// GET  /api/quote-email  -> { enabled, siteKey } so the page only shows the form when configured.
// POST /api/quote-email  -> { email, launch, token, filename, pdf (base64) }
//
// Environment (Cloudflare Pages > Settings > Variables and secrets):
//   RESEND_API_KEY      secret  Resend API key (sending access)
//   TURNSTILE_SECRET    secret  Cloudflare Turnstile secret key
//   TURNSTILE_SITE_KEY  plain   Turnstile site key (public)
//   MAIL_FROM           plain   e.g. "Quotation Maker Pro <quotes@mail.quotationmaker.pro>"
//   RESEND_AUDIENCE_ID  plain   optional: Resend audience for "tell me when the app launches"
//
// Abuse limits: Turnstile on every send, same-site origin only, PDF only (checked by magic bytes),
// 2.5 MB cap, fixed email text (the only visitor text in the email is a cleaned file name).

interface Env {
  RESEND_API_KEY?: string;
  TURNSTILE_SECRET?: string;
  TURNSTILE_SITE_KEY?: string;
  MAIL_FROM?: string;
  RESEND_AUDIENCE_ID?: string;
}
type Ctx = { request: Request; env: Env };

const ALLOWED_ORIGIN = /^https:\/\/(quotationmaker\.pro|[a-z0-9-]+\.qmp-growth\.pages\.dev)$/;
const EMAIL = /^[^\s@<>()",;:]{1,64}@[a-z0-9.-]{1,180}\.[a-z]{2,24}$/i;
const MAX_PDF_B64 = 3_500_000; // ~2.5 MB of PDF

const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });

const enabled = (env: Env) => !!(env.RESEND_API_KEY && env.TURNSTILE_SECRET && env.TURNSTILE_SITE_KEY && env.MAIL_FROM);

export const onRequestGet = ({ env }: Ctx) => json({ enabled: enabled(env), siteKey: enabled(env) ? env.TURNSTILE_SITE_KEY : null });

export const onRequestPost = async ({ request, env }: Ctx) => {
  if (!enabled(env)) return json({ error: 'Email is not set up yet.' }, 503);
  const origin = request.headers.get('origin') || '';
  if (!ALLOWED_ORIGIN.test(origin)) return json({ error: 'Bad origin.' }, 403);
  if (Number(request.headers.get('content-length') || 0) > MAX_PDF_B64 + 20_000) return json({ error: 'The PDF is too large to email.' }, 413);

  let b: { email?: string; launch?: boolean; token?: string; filename?: string; pdf?: string; country?: string };
  try { b = await request.json(); } catch { return json({ error: 'Bad request.' }, 400); }
  const email = String(b.email || '').trim().toLowerCase();
  if (!EMAIL.test(email)) return json({ error: 'Please check the email address.' }, 400);
  const pdf = String(b.pdf || '');
  if (!pdf.startsWith('JVBER') || pdf.length > MAX_PDF_B64 || !/^[A-Za-z0-9+/=]+$/.test(pdf)) return json({ error: 'The PDF could not be read.' }, 400);
  const filename = (String(b.filename || 'Quote').replace(/[^\w .-]/g, '').replace(/\s+/g, ' ').trim().slice(0, 60) || 'Quote') + '.pdf';

  // Bot check
  const tv = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
    method: 'POST',
    body: new URLSearchParams({ secret: env.TURNSTILE_SECRET!, response: String(b.token || ''), remoteip: request.headers.get('cf-connecting-ip') || '' }),
  }).then((r) => r.json() as Promise<{ success: boolean }>).catch(() => ({ success: false }));
  if (!tv.success) return json({ error: 'The robot check failed. Please try again.' }, 403);

  const html = `<!doctype html><html><body style="font-family:Arial,Helvetica,sans-serif;color:#1b2421;line-height:1.5">
<p>Hi,</p>
<p>Your quote <strong>${filename.replace(/[<>&]/g, '')}</strong> is attached as a PDF.</p>
<p>Need another one? The free quote maker remembers your business details on the device you used:
<a href="https://quotationmaker.pro/tools/quote-maker/">quotationmaker.pro/tools/quote-maker</a></p>
${b.launch ? '<p>We will also email you once when the Quotation Maker Pro Android app launches. You can unsubscribe from that email at any time.</p>' : ''}
<p style="color:#6b7b75;font-size:12px">You received this because this address was entered on quotationmaker.pro to receive a quote PDF. If that wasn't you, you can ignore this email; nothing else will be sent.</p>
</body></html>`;

  const send = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { authorization: `Bearer ${env.RESEND_API_KEY}`, 'content-type': 'application/json' },
    body: JSON.stringify({ from: env.MAIL_FROM, to: [email], subject: `Your quote PDF: ${filename}`, html, attachments: [{ filename, content: pdf }] }),
  });
  if (!send.ok) return json({ error: 'Sending failed. Please download the PDF instead.' }, 502);

  if (b.launch && env.RESEND_AUDIENCE_ID) {
    await fetch(`https://api.resend.com/audiences/${env.RESEND_AUDIENCE_ID}/contacts`, {
      method: 'POST',
      headers: { authorization: `Bearer ${env.RESEND_API_KEY}`, 'content-type': 'application/json' },
      body: JSON.stringify({ email, unsubscribed: false }),
    }).catch(() => null);
  }
  return json({ ok: true });
};
