// POST /api/apple-claim  { jws: "<StoreKit 2 signed transaction>" }
// For the RemoveTheBG iPhone app: turns an Apple in-app purchase into a credit code, once per purchase.
// The purchase is checked against Apple's signature (netlify/lib/apple.mjs), never trusted from the app.
// Safe to call again for the same purchase: it returns the same code. Credits bought in the app never expire.
// The website's Razorpay payments do not use this.
import { store, newCode, balance, json } from "../lib/credits.mjs";
import { verifyAppleJws, checkPurchase } from "../lib/apple.mjs";

export const config = { path: "/api/apple-claim", rateLimit: { windowLimit: 20, windowSize: 60, aggregateBy: ["ip", "domain"] } };

const NEVER = 100 * 365 * 86400e3; // "never expires": 100 years

export async function appleClaim(jws, opts = {}) {
  let p;
  try { p = verifyAppleJws(jws, opts); } catch (e) { return { ok: false, error: "This purchase could not be checked with Apple.", code: e.message }; }
  const c = checkPurchase(p, opts.bundleId);
  if (c.error) return { ok: false, error: c.error === "refunded" ? "This purchase was refunded." : "This purchase is not a RemoveTheBG credit pack.", code: c.error };
  const s = store(), key = `apple/${c.transactionId}`;
  const done = await s.get(key, { type: "json" });
  if (done) return { ok: true, code: done.code, ...(await balance(done.code)) };
  let code;
  for (let i = 0; i < 5; i++) {
    code = newCode();
    const { modified } = await s.setJSON(`code/${code}`, {
      credits: c.credits, expires: Date.now() + NEVER, pack: "apple", note: "iPhone app " + c.productId.split(".").pop() + (c.environment === "Sandbox" ? " (test purchase)" : ""),
      paymentId: "apple_" + c.transactionId, amount: c.environment === "Sandbox" ? 0 : Math.round(c.price / 10), currency: c.currency,
      email: "", contact: "", created: Date.now(),
    }, { onlyIfNew: true });
    if (modified) break;
    code = null;
  }
  if (!code) return { ok: false, error: "Could not create a code. Please try again.", code: "server_error" };
  const { modified } = await s.setJSON(key, { code }, { onlyIfNew: true });
  if (!modified) { // another request for the same purchase won the race: use its code
    const first = await s.get(key, { type: "json" });
    await s.delete(`code/${code}`);
    code = first.code;
  }
  return { ok: true, code, ...(await balance(code)) };
}

export default async (req) => {
  if (req.method !== "POST") return json({ error: "Use POST" }, 405);
  try {
    const { jws } = await req.json().catch(() => ({}));
    if (typeof jws !== "string" || jws.length > 20000) return json({ ok: false, error: "No purchase was sent.", code: "bad_request" }, 400);
    const r = await appleClaim(jws);
    return json(r, r.ok ? 200 : 400);
  } catch (e) {
    return json({ ok: false, error: "Could not check the purchase. Please try again.", code: "server_error" }, 502);
  }
};
