// POST /api/cutout  { code: "RTBG-XXXX-XXXX", image: "data:image/jpeg;base64,..." }
// Removes the background on our server. Uses 1 credit per photo; the credit is given back if it fails.
// Needs the REPLICATE_API_TOKEN environment variable. Without it the site falls back to the on-device model.
import { spend, refund, balance, cleanCode, validCode, json } from "../lib/credits.mjs";

const VERSION = "a029dff38972b5fda4ec5d75d7d1cd25aeff621d2cf4946a41055d7db66b80bc"; // 851-labs/background-remover (InSPyReNet, MIT)
const API = "https://api.replicate.com/v1";
const MAX_DATA = 4.5 * 1024 * 1024;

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
  if (req.method !== "POST") return json({ error: "Use POST" }, 405);
  const token = process.env.REPLICATE_API_TOKEN;
  if (!token) return json({ ok: false, fallback: true, error: "Server cutout is not switched on." }, 503);
  try {
    const body = await req.json().catch(() => ({}));
    const code = cleanCode(body.code);
    const image = String(body.image || "");
    if (!validCode(code)) return json({ ok: false, error: "That credit code is not valid." }, 400);
    if (!/^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/.test(image) || image.length > MAX_DATA) return json({ ok: false, error: "Send a JPG, PNG or WebP photo under 4 MB." }, 400);
    const b = await balance(code);
    if (!b || b.left < 1) return json({ ok: false, error: b && b.expired ? "These credits have expired." : "No credits left on this code." }, 402);
    const r = await spend(code, 1);
    if (!r.ok) return json({ ok: false, error: r.error }, 402);
    try {
      const png = await run(token, image);
      return new Response(png, { status: 200, headers: { "content-type": "image/png", "cache-control": "no-store", "x-credits-left": String(r.left) } });
    } catch (e) {
      await refund(code).catch(() => {});
      return json({ ok: false, fallback: true, error: e.message }, 502);
    }
  } catch (e) {
    return json({ ok: false, fallback: true, error: e.message }, 502);
  }
};
