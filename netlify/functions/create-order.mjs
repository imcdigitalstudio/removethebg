// POST /api/create-order  { pack: "p5" | "p50" | "p500" | "p1000", currency?: "INR" | "USD" }
// INR by default. USD only while dollar prices are switched on (USD_PRICES, see netlify/lib/credits.mjs).
// Creates a Razorpay order for a credit pack. The price comes from the server, not the browser.
import { PACKS, razorpay, keyId, json, usdOn } from "../lib/credits.mjs";

export const config = { path: "/api/create-order", rateLimit: { windowLimit: 15, windowSize: 60, aggregateBy: ["ip", "domain"] } };

export default async (req) => {
  if (req.method !== "POST") return json({ error: "Use POST" }, 405);
  try {
    const { pack: id, currency: want } = await req.json().catch(() => ({}));
    const pack = PACKS[id];
    const currency = want === "USD" ? "USD" : "INR";
    if (currency === "USD" && !usdOn()) return json({ error: "Dollar prices are not available yet. Please pay in rupees.", code: "usd_off" }, 400);
    if (!pack || !pack[currency] || (pack.until && Date.now() > Date.parse(pack.until))) return json({ error: "Unknown credit pack.", code: "bad_pack" }, 400);
    const order = await razorpay("/orders", {
      method: "POST",
      body: JSON.stringify({ amount: pack[currency], currency, receipt: "rtbg_" + Date.now(), notes: { site: "removethebg", pack: id } }),
    });
    return json({ orderId: order.id, amount: order.amount, currency: order.currency, keyId: keyId(), label: pack.label, credits: pack.credits, months: pack.months });
  } catch (e) {
    return json({ error: "Could not start checkout. Please try again.", code: "server_error" }, 502);
  }
};
