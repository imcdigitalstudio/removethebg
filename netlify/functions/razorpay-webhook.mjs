// POST /api/razorpay-webhook  (called by Razorpay, not by the browser)
// Backup delivery: if a customer's phone loses the connection right after paying, Razorpay tells us here
// and the credit code is created anyway. Set it up in Razorpay → Webhooks with the URL
// https://removethebg.com/api/razorpay-webhook, the events payment.captured and order.paid, and a secret
// that you also save in Netlify as RAZORPAY_WEBHOOK_SECRET.
import { createHmac, timingSafeEqual } from "node:crypto";
import { claim, json } from "../lib/credits.mjs";

export default async (req) => {
  if (req.method !== "POST") return json({ error: "Use POST" }, 405);
  const secret = (Netlify.env.get("RAZORPAY_WEBHOOK_SECRET") || "").trim();
  if (!secret) return json({ error: "Webhook secret is not set." }, 503);
  const raw = await req.text();
  const sig = req.headers.get("x-razorpay-signature") || "";
  const want = createHmac("sha256", secret).update(raw).digest("hex");
  if (sig.length !== want.length || !timingSafeEqual(Buffer.from(sig), Buffer.from(want))) return json({ error: "Bad signature" }, 401);
  let ev; try { ev = JSON.parse(raw); } catch (e) { return json({ error: "Bad body" }, 400); }
  const pay = ev && ev.payload && ev.payload.payment && ev.payload.payment.entity;
  if (!pay || !["payment.captured", "payment.authorized", "order.paid"].includes(ev.event)) return json({ ok: true, ignored: true });
  try {
    const r = await claim(pay.id); // safe to repeat: the same payment always gives the same code
    return json({ ok: true, code: r.ok ? r.code : null, note: r.ok ? undefined : r.error });
  } catch (e) {
    return json({ error: e.message }, 500); // Razorpay retries later
  }
};
