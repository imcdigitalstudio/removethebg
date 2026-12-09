// POST /api/cutout  { code: "RTBG-XXXX-XXXX", image: "data:image/jpeg;base64,..." }
// Removes the background on our server. Uses 1 credit per photo; the credit is given back if it fails.
// Needs the REPLICATE_API_TOKEN environment variable. Without it the site falls back to the on-device model.
import { spend, refund, balance, cleanCode, validCode, json } from "../lib/credits.mjs";

export const config = { path: "/api/cutout", rateLimit: { windowLimit: 20, windowSize: 60, aggregateBy: ["ip", "domain"] } };

const VERSION = "a029dff38972b5fda4ec5d75d7d1cd25aeff621d2cf4946a41055d7db66b80bc"; // 851-labs/background-remover (InSPyReNet, MIT)
const API = "https://api.replicate.com/v1";
const MAX_DATA = 4.5 * 1024 * 1024;
const MAX_SIDE = 8192, MAX_PIXELS = 50e6;

// Reads the real file type and size from the first bytes (never trusts the label), without decoding the picture.
export function sniff(b) {
  if (b.length > 24 && b.readUInt32BE(0) === 0x89504e47 && b.readUInt32BE(4) === 0x0d0a1a0a) return { type: "png", w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
  if (b.length > 4 && b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff) {
    let i = 2;
    while (i + 9 < b.length) {
      if (b[i] !== 0xff) { i++; continue; }
      const m = b[i + 1];
      if (m === 0xff) { i++; continue; }
      if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) return { type: "jpeg", h: b.readUInt16BE(i + 5), w: b.readUInt16BE(i + 7) };
      if (m === 0xd8 || m === 0x01 || (m >= 0xd0 && m <= 0xd7)) { i += 2; continue; }
      i += 2 + b.readUInt16BE(i + 2);
    }
    return { type: "jpeg", w: 0, h: 0 };
  }
  if (b.length > 30 && b.toString("ascii", 0, 4) === "RIFF" && b.toString("ascii", 8, 12) === "WEBP") {
    const f = b.toString("ascii", 12, 16);
    if (f === "VP8 ") return { type: "webp", w: b.readUInt16LE(26) & 0x3fff, h: b.readUInt16LE(28) & 0x3fff };
    if (f === "VP8L") { const v = b.readUInt32LE(21); return { type: "webp", w: (v & 0x3fff) + 1, h: ((v >> 14) & 0x3fff) + 1 }; }
    if (f === "VP8X") return { type: "webp", w: 1 + b.readUIntLE(24, 3), h: 1 + b.readUIntLE(27, 3) };
    return { type: "webp", w: 0, h: 0 };
  }
  return null;
}

async function run(token, image) {
  // Netlify stops functions after about 10 s, so finish (or give the credit back) before that.
  const end = Date.now() + 8000, left = () => Math.max(500, end - Date.now());
  const h = { authorization: `Bearer ${token}`, "content-type": "application/json", prefer: "wait=6" };
  let p = await (await fetch(`${API}/predictions`, { method: "POST", headers: h, signal: AbortSignal.timeout(left()), body: JSON.stringify({ version: VERSION, input: { image, background_type: "rgba", threshold: 0, format: "png" } }) })).json();
  while (p && (p.status === "starting" || p.status === "processing") && Date.now() < end - 1200) {
    await new Promise(r => setTimeout(r, 800));
    p = await (await fetch(p.urls.get, { headers: { authorization: `Bearer ${token}` }, signal: AbortSignal.timeout(left()) })).json();
  }
  if (!p || p.status !== "succeeded") throw new Error("The cutout service could not finish this photo in time.");
  const url = Array.isArray(p.output) ? p.output[0] : p.output;
  if (typeof url !== "string" || !/^https:\/\/[a-z0-9.-]*replicate\.delivery\//.test(url)) throw new Error("Unexpected answer from the cutout service.");
  const img = await fetch(url, { signal: AbortSignal.timeout(left()) });
  if (!img.ok) throw new Error("Could not read the finished cutout.");
  return Buffer.from(await img.arrayBuffer());
}

export default async (req) => {
  if (req.method !== "POST") return json({ error: "Use POST", code: "method_not_allowed" }, 405);
  const token = process.env.REPLICATE_API_TOKEN;
  if (!token) return json({ ok: false, fallback: true, error: "Server cutout is not switched on.", code: "unavailable" }, 503);
  try {
    const body = await req.json().catch(() => ({}));
    const code = cleanCode(body.code);
    const image = String(body.image || "");
    if (!validCode(code)) return json({ ok: false, error: "That credit code is not valid.", code: "bad_code" }, 400);
    const m = /^data:image\/(jpeg|png|webp);base64,([A-Za-z0-9+/=]+)$/.exec(image);
    if (!m) return json({ ok: false, error: "Send a JPG, PNG or WebP photo under 4 MB.", code: "bad_image" }, 415);
    if (image.length > MAX_DATA) return json({ ok: false, error: "Send a JPG, PNG or WebP photo under 4 MB.", code: "too_large" }, 413);
    const info = sniff(Buffer.from(m[2], "base64"));
    if (!info || info.type !== (m[1] === "jpeg" ? "jpeg" : m[1])) return json({ ok: false, error: "That file is not a real JPG, PNG or WebP photo.", code: "bad_image" }, 415);
    if (!info.w || !info.h || info.w > MAX_SIDE || info.h > MAX_SIDE || info.w * info.h > MAX_PIXELS) return json({ ok: false, error: "That photo is too large. Use one up to 8192 px and 50 megapixels.", code: "too_large" }, 413);
    const b = await balance(code);
    if (!b || b.left < 1) return json({ ok: false, error: b && b.expired ? "These credits have expired." : "No credits left on this code.", code: "no_credits" }, 402);
    const r = await spend(code, 1);
    if (!r.ok) return json({ ok: false, error: r.error, code: "no_credits" }, 402);
    try {
      const png = await run(token, image);
      return new Response(png, { status: 200, headers: { "content-type": "image/png", "cache-control": "private, no-store, max-age=0", "x-content-type-options": "nosniff", "x-credits-left": String(r.left) } });
    } catch (e) {
      await refund(code).catch(() => {});
      return json({ ok: false, fallback: true, error: e.message, code: "upstream" }, 502);
    }
  } catch (e) {
    return json({ ok: false, fallback: true, error: "The cutout service had a problem. Please try again.", code: "server_error" }, 502);
  }
};
