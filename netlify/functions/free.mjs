// POST /api/free  { device: "<random id saved in this browser>", email, phone }
// Free trial: gives a new visitor a credit code for 3 photos after they give their email and phone number.
// The email and phone are saved on the credit code, so they show in the admin page and its CSV export.
// Limits: once per device, once per email, once per phone number, 3 trials per network (IP) per day,
// and a daily total so Replicate costs stay small.
// Optional Netlify environment variables: FREE_CREDITS (default 3), FREE_DAILY_CAP (default 300 trials a day).
// Mobile networks in India often share one IP address, so the per-network limit is per day and not too strict.
import { createHmac } from "node:crypto";
import { store, newCode, balance, indiaDay, json } from "../lib/credits.mjs";

export const config = { path: "/api/free", rateLimit: { windowLimit: 6, windowSize: 60, aggregateBy: ["ip", "domain"] } };

const PER_IP_PER_DAY = 3, VALID_DAYS = 30;
const freeCredits = () => Math.min(10, Math.max(1, parseInt(Netlify.env.get("FREE_CREDITS") || "3", 10) || 3));
const dailyCap = () => Math.max(0, parseInt(Netlify.env.get("FREE_DAILY_CAP") || "300", 10) || 0);
const hash = (kind, v) => createHmac("sha256", (Netlify.env.get("RAZORPAY_KEY_SECRET") || "") + "|rtbg-" + kind).update(String(v || "none")).digest("hex").slice(0, 32);
const cleanDevice = d => /^[a-z0-9]{16,40}$/.test(String(d || "")) ? String(d) : "";

// "name@shop.in" -> lower case; anything odd -> ""
export const cleanEmail = e => {
  const t = String(e || "").trim().toLowerCase();
  return t.length <= 120 && /^[a-z0-9._%+-]+@[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}$/.test(t) ? t : "";
};
// Indian mobile: 10 digits starting 6-9 (with or without +91 / 0) -> "+91XXXXXXXXXX".
// Other countries: must start with + and have 8-15 digits -> "+<digits>".
export const cleanPhone = p => {
  const raw = String(p || "").trim(), d = raw.replace(/\D/g, "");
  if (/^(91|0)?[6-9]\d{9}$/.test(d) && !(raw.startsWith("+") && !d.startsWith("91"))) return "+91" + d.slice(-10);
  if (raw.startsWith("+") && /^\d{8,15}$/.test(d) && !d.startsWith("91")) return "+" + d;
  return "";
};

export async function freeClaim(ip, device, email, phone) {
  if (!device) return { ok: false, error: "Please refresh the page and try again.", code: "bad_device" };
  if (!email) return { ok: false, error: "Please enter a valid email address.", code: "bad_email" };
  if (!phone) return { ok: false, error: "Please enter a valid mobile number (10 digits, or +country code for other countries).", code: "bad_phone" };
  const s = store(), day = indiaDay();
  const used = { ok: false, used: true, error: "You have already used your free photos. Our 50-photo pack is ₹499.", code: "already_used" };
  const ek = `free/email/${hash("email", email)}`, pk = `free/phone/${hash("phone", phone)}`;
  const [dev, em, ph] = await Promise.all([s.get(`free/dev/${device}`, { type: "json" }), s.get(ek), s.get(pk)]);
  if (dev || em || ph) return used;
  const ipk = hash("free", ip);
  const { blobs: ipToday } = await s.list({ prefix: `free/ip/${day}/${ipk}/` });
  if (ipToday.length >= PER_IP_PER_DAY) return { ok: false, error: "Free photos for today have been used on this network. Please try tomorrow or buy a pack.", code: "ip_limit" };
  const { blobs: today } = await s.list({ prefix: `free/day/${day}/` });
  if (today.length >= dailyCap()) return { ok: false, error: "Today's free photos are all taken. Please try tomorrow or buy a pack.", code: "daily_cap" };
  // claim device, email and phone; if two people race for the same one, only the first wins
  const claims = [[`free/dev/${device}`, { at: Date.now() }], [ek, { at: Date.now() }], [pk, { at: Date.now() }]];
  const won = [];
  for (const [k, v] of claims) {
    const { modified } = await s.setJSON(k, v, { onlyIfNew: true });
    if (!modified) { await Promise.all(won.map(x => s.delete(x))); return used; }
    won.push(k);
  }
  for (let i = 0; i < 5; i++) {
    const code = newCode();
    const { modified } = await s.setJSON(`code/${code}`, { credits: freeCredits(), expires: Date.now() + VALID_DAYS * 86400e3, pack: "free", note: "free trial", email, contact: phone, created: Date.now() }, { onlyIfNew: true });
    if (modified) {
      const tag = Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
      await Promise.all([
        ...won.map(k => s.setJSON(k, { at: Date.now(), code })),
        s.set(`free/ip/${day}/${ipk}/${tag}`, "1"),
        s.set(`free/day/${day}/${tag}`, "1"),
      ]);
      return { ok: true, code, ...(await balance(code)) };
    }
  }
  await Promise.all(won.map(k => s.delete(k)));
  return { ok: false, error: "Could not start the free trial. Please try again.", code: "server_error" };
}

export default async (req, context) => {
  if (req.method !== "POST") return json({ error: "Use POST" }, 405);
  try {
    const { device, email, phone } = await req.json().catch(() => ({}));
    const ip = (context && context.ip) || req.headers.get("x-nf-client-connection-ip") || "";
    const r = await freeClaim(ip, cleanDevice(device), cleanEmail(email), cleanPhone(phone));
    return json(r, r.ok ? 200 : (r.code === "bad_email" || r.code === "bad_phone" || r.code === "bad_device") ? 400 : 429);
  } catch (e) {
    return json({ ok: false, error: "Could not start the free trial. Please try again.", code: "server_error" }, 502);
  }
};
