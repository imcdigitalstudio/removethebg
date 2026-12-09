// POST /api/balance  { codes: ["RTBG-XXXX-XXXX", ...] }
// Returns credits left for each known code.
import { balance, cleanCode, validCode, json } from "../lib/credits.mjs";

export const config = { path: "/api/balance", rateLimit: { windowLimit: 40, windowSize: 60, aggregateBy: ["ip", "domain"] } };

export default async (req) => {
  if (req.method !== "POST") return json({ error: "Use POST" }, 405);
  try {
    const { codes } = await req.json().catch(() => ({}));
    const list = [...new Set((Array.isArray(codes) ? codes : []).slice(0, 20).map(cleanCode))].filter(validCode);
    const out = [];
    for (const c of list) { const b = await balance(c); if (b) out.push(b); }
    return json({ codes: out, left: out.reduce((a, b) => a + b.left, 0) });
  } catch (e) {
    return json({ error: "Could not check the balance. Please try again.", code: "server_error" }, 502);
  }
};
