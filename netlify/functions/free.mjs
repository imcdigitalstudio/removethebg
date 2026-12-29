// POST /api/free  { device: "<random id saved in this browser>", fp: "<device fingerprint>", email, phone }
//      /api/free  { device, fp, check: true }  -> { ok: true, available } (is a free trial still possible here?)
// Free trial: gives a new visitor a credit code for 3 photos after they give their email and phone number.
// The email and phone are saved on the credit code, so they show in the admin page and its CSV export.
// Device lock: one free trial per device, whatever email or phone is typed. The device is known by
//   - a random id kept in the browser (local storage) and in a cookie set by this function, and
//   - a fingerprint of the device (screen, graphics chip, time zone, language and similar), sent as a hash and
//     joined with the visitor's mobile or Wi-Fi network block, so a private window or cleared browser still matches.
//     The fingerprint lock lasts FP_LOCK_DAYS, so two strangers with the same phone model on the same network
//     are not blocked for ever.
// Other limits: once per email and once per phone number, 3 trials per network (IP) per day.
// Optional Netlify environment variables: FREE_CREDITS (default 3), FREE_DAILY_CAP (trials a day for the whole
// site; not set or 0 = no cap, which is the owner's choice).
// Mobile networks in India often share one IP address, so the per-network limit is per day and not too strict.
import { createHmac } from "node:crypto";
import { store, newCode, balance, indiaDay, json } from "../lib/credits.mjs";

export const config = { path: "/api/free", rateLimit: { windowLimit: 10, windowSize: 60, aggregateBy: ["ip", "domain"] } };

const PER_IP_PER_DAY = 3, VALID_DAYS = 30, FP_LOCK_DAYS = 180, COOKIE = "rtbg_dev";
const freeCredits = () => Math.min(10, Math.max(1, parseInt(Netlify.env.get("FREE_CREDITS") || "3", 10) || 3));
const dailyCap = () => Math.max(0, parseInt(Netlify.env.get("FREE_DAILY_CAP") || "0", 10) || 0); // 0 = no cap
const hash = (kind, v) => createHmac("sha256", (Netlify.env.get("RAZORPAY_KEY_SECRET") || "") + "|rtbg-" + kind).update(String(v || "none")).digest("hex").slice(0, 32);
export const cleanDevice = d => /^[a-z0-9]{16,40}$/.test(String(d || "")) ? String(d) : "";
export const cleanFp = f => /^[a-f0-9]{32,64}$/.test(String(f || "")) ? String(f) : "";

// The network block an IP address belongs to: IPv4 a.b.x.x (/16), IPv6 the first 40 bits.
// Turning a phone's mobile data off and on usually gives a new address inside the same block.
export function netBlock(ip) {
  const t = String(ip || "").trim().replace(/^::ffff:/i, "");
  const v4 = /^(\d{1,3})\.(\d{1,3})\.\d{1,3}\.\d{1,3}$/.exec(t);
  if (v4) return "4:" + v4[1] + "." + v4[2];
  if (t.includes(":")) {
    let [a, b] = t.split("::");
    const head = a ? a.split(":") : [], tail = b !== undefined ? (b ? b.split(":") : []) : [];
    const full = b !== undefined ? [...head, ...Array(Math.max(0, 8 - head.length - tail.length)).fill("0"), ...tail] : head;
    const hex = full.slice(0, 3).map(x => (x || "0").padStart(4, "0").toLowerCase()).join("");
    return /^[0-9a-f]{12}$/.test(hex) ? "6:" + hex.slice(0, 10) : "";
  }
  return "";
}
export const cookieDevice = req => cleanDevice(((req && req.headers.get("cookie")) || "").split(/;\s*/).map(c => c.split("=")).find(([k]) => k === COOKIE)?.[1]);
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

// Lock keys for this device. The fingerprint key ages out after FP_LOCK_DAYS (see top).
function deviceKeys(device, cookie, fp, ip) {
  const keys = [];
  for (const d of new Set([device, cookie].filter(Boolean))) keys.push({ k: `free/dev/${d}` });
  const net = netBlock(ip);
  if (fp && net) keys.push({ k: `free/fp/${hash("fp", fp + "|" + net)}`, days: FP_LOCK_DAYS });
  return keys;
}
async function locked(s, keys) {
  const recs = await Promise.all(keys.map(x => s.get(x.k, { type: "json" })));
  return recs.some((r, i) => r && (!keys[i].days || Date.now() - (r.at || 0) < keys[i].days * 86400e3));
}
const USED = { ok: false, used: true, error: "This device has already used its 3 free photos. Buy a credit pack to keep going.", code: "already_used" };

// Is a free trial still possible on this device? (asked before the email form is shown)
export async function freeCheck(ip, device, cookie, fp) {
  if (await locked(store(), deviceKeys(device, cookie, fp, ip))) return { ok: true, available: false, code: "already_used" };
  return { ok: true, available: true };
}

export async function freeClaim(ip, device, email, phone, cookie = "", fp = "") {
  if (!device) return { ok: false, error: "Please refresh the page and try again.", code: "bad_device" };
  if (!email) return { ok: false, error: "Please enter a valid email address.", code: "bad_email" };
  if (!phone) return { ok: false, error: "Please enter a valid mobile number (10 digits, or +country code for other countries).", code: "bad_phone" };
  const s = store(), day = indiaDay();
  const ek = `free/email/${hash("email", email)}`, pk = `free/phone/${hash("phone", phone)}`;
  const dkeys = deviceKeys(device, cookie, fp, ip);
  const [dev, em, ph] = await Promise.all([locked(s, dkeys), s.get(ek), s.get(pk)]);
  if (dev || em || ph) return USED;
  const ipk = hash("free", ip);
  const { blobs: ipToday } = await s.list({ prefix: `free/ip/${day}/${ipk}/` });
  if (ipToday.length >= PER_IP_PER_DAY) return { ok: false, error: "Free photos for today have been used on this network. Please try tomorrow or buy a pack.", code: "ip_limit" };
  const cap = dailyCap();
  if (cap) {
    const { blobs: today } = await s.list({ prefix: `free/day/${day}/` });
    if (today.length >= cap) return { ok: false, error: "Today's free photos are all taken. Please try tomorrow or buy a pack.", code: "daily_cap" };
  }
  // claim the device keys, email and phone; if two requests race for the same one, only the first wins.
  // An old fingerprint record (past FP_LOCK_DAYS) is replaced.
  const won = [];
  const undo = () => Promise.all(won.map(x => s.delete(x)));
  for (const x of dkeys) {
    let { modified } = await s.setJSON(x.k, { at: Date.now() }, { onlyIfNew: true });
    if (!modified && x.days) { const old = await s.get(x.k, { type: "json" }); if (old && Date.now() - (old.at || 0) >= x.days * 86400e3) { await s.setJSON(x.k, { at: Date.now() }); modified = true; } }
    if (!modified) { await undo(); return USED; }
    won.push(x.k);
  }
  for (const k of [ek, pk]) {
    const { modified } = await s.setJSON(k, { at: Date.now() }, { onlyIfNew: true });
    if (!modified) { await undo(); return USED; }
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
  await undo();
  return { ok: false, error: "Could not start the free trial. Please try again.", code: "server_error" };
}

// Keeps the browser's device id in a cookie too (2 years), so clearing local storage alone does not reset it.
const withCookie = (res, device) => {
  if (device) res.headers.append("set-cookie", `${COOKIE}=${device}; Max-Age=63072000; Path=/api; Secure; HttpOnly; SameSite=Lax`);
  return res;
};

export default async (req, context) => {
  if (req.method !== "POST") return json({ error: "Use POST" }, 405);
  try {
    const body = await req.json().catch(() => ({}));
    const ip = (context && context.ip) || req.headers.get("x-nf-client-connection-ip") || "";
    const device = cleanDevice(body.device), cookie = cookieDevice(req), fp = cleanFp(body.fp);
    // the cookie's id wins, so a browser that cleared local storage keeps its old id
    const id = cookie || device;
    if (body.check) return withCookie(json(await freeCheck(ip, device, cookie, fp)), id);
    const r = await freeClaim(ip, device, cleanEmail(body.email), cleanPhone(body.phone), cookie, fp);
    return withCookie(json(r, r.ok ? 200 : (r.code === "bad_email" || r.code === "bad_phone" || r.code === "bad_device") ? 400 : 429), id);
  } catch (e) {
    return json({ ok: false, error: "Could not start the free trial. Please try again.", code: "server_error" }, 502);
  }
};
