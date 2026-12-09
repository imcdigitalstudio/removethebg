// POST /api/claim  { paymentId: "pay_..." }
// Checks the payment with Razorpay and returns the credit code for it (creating it the first time).
// Used right after checkout, and to recover a code from a payment ID.
import { claim, json } from "../lib/credits.mjs";

export const config = { path: "/api/claim", rateLimit: { windowLimit: 15, windowSize: 60, aggregateBy: ["ip", "domain"] } };

export default async (req) => {
  if (req.method !== "POST") return json({ error: "Use POST" }, 405);
  try {
    const { paymentId } = await req.json().catch(() => ({}));
    const id = String(paymentId || "").trim();
    if (!/^pay_[A-Za-z0-9]{6,40}$/.test(id)) return json({ ok: false, error: "That does not look like a Razorpay payment ID (it starts with pay_).", code: "bad_payment_id" }, 400);
    const r = await claim(id);
    return json(r, r.ok ? 200 : 400);
  } catch (e) {
    return json({ ok: false, error: "Could not check the payment. Please try again.", code: "server_error" }, 502);
  }
};
