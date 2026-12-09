// POST /api/spend  { code: "RTBG-XXXX-XXXX", count: 1 }
// Uses credits for HD downloads. The count of used credits is kept on the server.
import { spend, cleanCode, validCode, json } from "../lib/credits.mjs";

export const config = { path: "/api/spend", rateLimit: { windowLimit: 40, windowSize: 60, aggregateBy: ["ip", "domain"] } };

export default async (req) => {
  if (req.method !== "POST") return json({ error: "Use POST" }, 405);
  try {
    const body = await req.json().catch(() => ({}));
    const code = cleanCode(body.code);
    const count = Math.min(100, Math.max(1, parseInt(body.count, 10) || 1));
    if (!validCode(code)) return json({ ok: false, error: "That credit code is not valid.", code: "bad_code" }, 400);
    const r = await spend(code, count);
    return json(r, r.ok ? 200 : 402);
  } catch (e) {
    return json({ ok: false, error: "Could not use the credits. Please try again.", code: "server_error" }, 502);
  }
};
