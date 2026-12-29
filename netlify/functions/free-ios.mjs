// POST /api/free-ios  { device: "<id kept in the iPhone's keychain>", dc: "<DeviceCheck token, base64>", check?: true }
// Free trial for the RemoveTheBG iPhone app: 3 photos per iPhone, with no email or phone number
// (Apple does not want apps to ask for personal details that the app doesn't need).
// Locks: the app's keychain id (stays after the app is deleted), Apple DeviceCheck when it is switched on
// (see netlify/lib/apple.mjs), and at most 3 trials per network (IP) per day.
// The website's free trial (/api/free) is not changed by this.
import { createHmac } from "node:crypto";
import { store, newCode, balance, indiaDay, json } from "../lib/credits.mjs";
import { deviceCheckOn, dcUsed, dcMark } from "../lib/apple.mjs";

export const config = { path: "/api/free-ios", rateLimit: { windowLimit: 10, windowSize: 60, aggregateBy: ["ip", "domain"] } };

const PER_IP_PER_DAY = 3, VALID_DAYS = 30;
const freeCredits = () => Math.min(10, Math.max(1, parseInt(Netlify.env.get("FREE_CREDITS") || "3", 10) || 3));
const hash = (kind, v) => createHmac("sha256", (Netlify.env.get("RAZORPAY_KEY_SECRET") || "") + "|rtbg-" + kind).update(String(v || "none")).digest("hex").slice(0, 32);
export const cleanDevice = d => /^[a-f0-9]{32}$/.test(String(d || "")) ? String(d) : "";
export const cleanDc = t => /^[A-Za-z0-9+/=]{100,8000}$/.test(String(t || "")) ? String(t) : "";
const USED = { ok: false, used: true, error: "This iPhone has already used its 3 free photos. Buy a credit pack to keep going.", code: "already_used" };

// deps is for tests: { dcOn, dcUsed, dcMark }
export async function freeIos(ip, device, token, check, deps = {}) {
  const on = deps.dcOn !== undefined ? deps.dcOn : deviceCheckOn();
  const used = deps.dcUsed || dcUsed, mark = deps.dcMark || dcMark;
  if (!device) return { ok: false, error: "Please close the app and try again.", code: "bad_device" };
  if (on && !token) return { ok: false, error: "This iPhone could not be checked. Please update iOS and try again.", code: "bad_device" };
  const s = store(), dk = `free/ios/${device}`;
  if (await s.get(dk)) return check ? { ok: true, available: false, code: "already_used" } : USED;
  if (on) {
    let u;
    try { u = await used(token); } catch (e) { return { ok: false, error: "Could not check this iPhone with Apple. Please try again.", code: "devicecheck" }; }
    if (u) return check ? { ok: true, available: false, code: "already_used" } : USED;
  }
  if (check) return { ok: true, available: true };
  const day = indiaDay(), ipk = hash("free-ios", ip);
  const { blobs: ipToday } = await s.list({ prefix: `free/iosip/${day}/${ipk}/` });
  if (ipToday.length >= PER_IP_PER_DAY) return { ok: false, error: "Free photos for today have been used on this network. Please try tomorrow or buy a pack.", code: "ip_limit" };
  const { modified } = await s.setJSON(dk, { at: Date.now() }, { onlyIfNew: true });
  if (!modified) return USED;
  if (on) {
    try { await mark(token); } catch (e) { await s.delete(dk); return { ok: false, error: "Could not check this iPhone with Apple. Please try again.", code: "devicecheck" }; }
  }
  for (let i = 0; i < 5; i++) {
    const code = newCode();
    const { modified: m } = await s.setJSON(`code/${code}`, { credits: freeCredits(), expires: Date.now() + VALID_DAYS * 86400e3, pack: "free", note: "free trial (iPhone app)", email: "", contact: "", created: Date.now() }, { onlyIfNew: true });
    if (m) {
      await Promise.all([s.setJSON(dk, { at: Date.now(), code }), s.set(`free/iosip/${day}/${ipk}/${Date.now().toString(36)}${Math.random().toString(36).slice(2, 6)}`, "1")]);
      return { ok: true, code, ...(await balance(code)) };
    }
  }
  await s.delete(dk);
  return { ok: false, error: "Could not start the free trial. Please try again.", code: "server_error" };
}

export default async (req, context) => {
  if (req.method !== "POST") return json({ error: "Use POST" }, 405);
  try {
    const body = await req.json().catch(() => ({}));
    const ip = (context && context.ip) || req.headers.get("x-nf-client-connection-ip") || "";
    const r = await freeIos(ip, cleanDevice(body.device), cleanDc(body.dc), !!body.check);
    return json(r, r.ok ? 200 : (r.code === "bad_device" ? 400 : r.code === "devicecheck" ? 502 : 429));
  } catch (e) {
    return json({ ok: false, error: "Could not start the free trial. Please try again.", code: "server_error" }, 502);
  }
};
