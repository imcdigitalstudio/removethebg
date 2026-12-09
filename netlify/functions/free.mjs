// POST /api/free  { device: "<random id saved in this browser>" }
// Free trial: gives a new visitor a credit code for 3 photos, once per device.
// Limits: 3 trials per network (IP) per day, and a daily total so Replicate costs stay small.
// Optional Netlify environment variables: FREE_CREDITS (default 3), FREE_DAILY_CAP (default 300 trials a day).
// Mobile networks in India often share one IP address, so the per-network limit is per day and not too strict.
import { createHmac } from "node:crypto";
import { store, newCode, balance, indiaDay, json } from "../lib/credits.mjs";

export const config = { path: "/api/free", rateLimit: { windowLimit: 6, windowSize: 60, aggregateBy: ["ip", "domain"] } };

const PER_IP_PER_DAY = 3, VALID_DAYS = 30;
const freeCredits = () => Math.min(10, Math.max(1, parseInt(Netlify.env.get("FREE_CREDITS") || "3", 10) || 3));
const dailyCap = () => Math.max(0, parseInt(Netlify.env.get("FREE_DAILY_CAP") || "300", 10) || 0);
const ipKey = ip => createHmac("sha256", (Netlify.env.get("RAZORPAY_KEY_SECRET") || "") + "|rtbg-free").update(String(ip || "none")).digest("hex").slice(0, 32);
const cleanDevice = d => /^[a-z0-9]{16,40}$/.test(String(d || "")) ? String(d) : "";

export async function freeClaim(ip, device) {
  if (!device) return { ok: false, error: "Please refresh the page and try again.", code: "bad_device" };
  const s = store(), day = indiaDay();
  if (await s.get(`free/dev/${device}`, { type: "json" })) return { ok: false, used: true, error: "This device has already used its free photos.", code: "already_used" };
  const ipk = ipKey(ip);
  const { blobs: ipToday } = await s.list({ prefix: `free/ip/${day}/${ipk}/` });
  if (ipToday.length >= PER_IP_PER_DAY) return { ok: false, error: "Free photos for today have been used on this network. Please try tomorrow or buy a pack.", code: "ip_limit" };
  const { blobs: today } = await s.list({ prefix: `free/day/${day}/` });
  if (today.length >= dailyCap()) return { ok: false, error: "Today's free photos are all taken. Please try tomorrow or buy a pack.", code: "daily_cap" };
  const { modified: first } = await s.setJSON(`free/dev/${device}`, { at: Date.now() }, { onlyIfNew: true });
  if (!first) return { ok: false, used: true, error: "This device has already used its free photos.", code: "already_used" };
  for (let i = 0; i < 5; i++) {
    const code = newCode();
    const { modified } = await s.setJSON(`code/${code}`, { credits: freeCredits(), expires: Date.now() + VALID_DAYS * 86400e3, pack: "free", note: "free trial", created: Date.now() }, { onlyIfNew: true });
    if (modified) {
      const tag = Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
      await Promise.all([
        s.setJSON(`free/dev/${device}`, { at: Date.now(), code }),
        s.set(`free/ip/${day}/${ipk}/${tag}`, "1"),
        s.set(`free/day/${day}/${tag}`, "1"),
      ]);
      return { ok: true, code, ...(await balance(code)) };
    }
  }
  await s.delete(`free/dev/${device}`);
  return { ok: false, error: "Could not start the free trial. Please try again.", code: "server_error" };
}

export default async (req, context) => {
  if (req.method !== "POST") return json({ error: "Use POST" }, 405);
  try {
    const { device } = await req.json().catch(() => ({}));
    const ip = (context && context.ip) || req.headers.get("x-nf-client-connection-ip") || "";
    const r = await freeClaim(ip, cleanDevice(device));
    return json(r, r.ok ? 200 : 429);
  } catch (e) {
    return json({ ok: false, error: "Could not start the free trial. Please try again.", code: "server_error" }, 502);
  }
};
