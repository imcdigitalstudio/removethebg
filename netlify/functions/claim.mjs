// POST /api/claim  { paymentId: "pay_..." }
// Checks the payment with Razorpay and returns the credit code for it (creating it the first time).
// Used right after checkout, and to recover a code from a payment ID.
import { claim, json } from "../lib/credits.mjs";

export default async (req) => {
  if (req.method !== "POST") return json({ error: "Use POST" }, 405);
  try {
    const { paymentId } = await req.json().catch(() => ({}));
    const r = await claim(String(paymentId || "").trim());
    return json(r, r.ok ? 200 : 400);
  } catch (e) {
    return json({ ok: false, error: e.message }, 502);
  }
};
