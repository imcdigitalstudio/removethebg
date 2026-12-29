// Shared payment and credit logic for the /api functions.
// Razorpay keys come from Netlify environment variables (never from code):
//   RAZORPAY_KEY_ID      public key id (rzp_live_...)
//   RAZORPAY_KEY_SECRET  secret, only readable on Netlify's servers
// Credits live in the Netlify Blobs store "credits":
//   pay/<paymentId>        -> { code }                         one record per paid Razorpay payment
//   code/<CODE>            -> { credits, expires, pack, ... }  one record per credit code
//   spend/<CODE>/<n>       -> { at }                           one record per credit used (n = 1..credits)
import { getStore } from "@netlify/blobs";
import { randomInt } from "node:crypto";

// Prices are set here on the server, so the browser cannot change what a pack costs.
// Amounts are in the smallest unit: paise for INR, cents for USD. A USD pack gives the same credits and validity
// as the INR pack with the same id. Keep these in step with RTBG.config.packs in source/src/assets/js/site.js.
export const PACKS = {
  p5: { credits: 5, months: 1, INR: 9900, USD: 299, label: "5 credits" },
  p50: { credits: 50, months: 1, INR: 49900, USD: 1499, label: "50 credits" },
  p500: { credits: 500, months: 6, INR: 299900, USD: 7900, label: "500 credits" },
  p1000: { credits: 1000, months: 12, INR: 499900, USD: 12900, label: "1,000 credits" },
};

// Dollar prices stay switched off until Razorpay allows international cards on the account.
// To switch them on: Netlify > Project configuration > Environment variables, set USD_PRICES to "on", then redeploy
// (the build reads it too, to show the dollar prices and the currency buttons).
export const usdOn = () => ["on", "1", "true", "yes"].includes((Netlify.env.get("USD_PRICES") || "").trim().toLowerCase());

// dates in India time, for daily counts
export const indiaDay = (t = Date.now()) => new Date(t + 5.5 * 3600e3).toISOString().slice(0, 10);

export const store = () => getStore({ name: "credits", consistency: "strong" });

export const json = (data, status = 200) => Response.json(data, { status, headers: { "cache-control": "no-store" } });

function keys() {
  const id = (Netlify.env.get("RAZORPAY_KEY_ID") || "").trim(), secret = (Netlify.env.get("RAZORPAY_KEY_SECRET") || "").trim(); // ignore stray spaces from copy-paste
  if (!id || !secret) throw new Error("Payments are not configured yet.");
  return { id, secret };
}

export async function razorpay(path, init = {}) {
  const { id, secret } = keys();
  const res = await fetch("https://api.razorpay.com/v1" + path, {
    ...init,
    headers: { authorization: "Basic " + Buffer.from(id + ":" + secret).toString("base64"), "content-type": "application/json", ...(init.headers || {}) },
  });
  const body = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error((body.error && body.error.description) || "Razorpay error " + res.status);
  return body;
}

export const keyId = () => keys().id;

// Codes like RTBG-7K2M-9XQ4: no 0/O/1/I so they are easy to read out and type.
const ALPHA = "23456789ABCDEFGHJKLMNPQRSTUVWXYZ";
export function newCode() {
  let s = "";
  for (let i = 0; i < 8; i++) s += ALPHA[randomInt(ALPHA.length)];
  return "RTBG-" + s.slice(0, 4) + "-" + s.slice(4);
}
export const cleanCode = c => String(c || "").toUpperCase().replace(/[^A-Z0-9]/g, "").replace(/^RTBG/, "").replace(/^(.{4})(.{4})$/, "RTBG-$1-$2");
export const validCode = c => /^RTBG-[2-9A-HJ-NP-Z]{4}-[2-9A-HJ-NP-Z]{4}$/.test(c);

async function used(code) {
  const { blobs } = await store().list({ prefix: `spend/${code}/` });
  return blobs.length;
}

export async function balance(code) {
  const rec = await store().get(`code/${code}`, { type: "json" });
  if (!rec) return null;
  const spent = await used(code);
  const expired = Date.now() > rec.expires;
  return { code, total: rec.credits, used: spent, left: expired ? 0 : Math.max(0, rec.credits - spent), expires: rec.expires, expired, pack: rec.pack };
}

// Uses `count` credits. Each use is its own create-once record, so two downloads at the same
// moment can never both take the same credit.
export async function spend(code, count = 1) {
  const s = store();
  const rec = await s.get(`code/${code}`, { type: "json" });
  if (!rec) return { ok: false, error: "That credit code was not found." };
  if (Date.now() > rec.expires) return { ok: false, error: "These credits have expired." };
  let n = await used(code), got = 0;
  while (got < count && n < rec.credits) {
    n++;
    const { modified } = await s.setJSON(`spend/${code}/${String(n).padStart(5, "0")}`, { at: Date.now() }, { onlyIfNew: true });
    if (modified) got++;
  }
  if (got < count) return { ok: false, used: got, error: got ? `Only ${got} credit(s) were left.` : "No credits left on this code." };
  return { ok: true, used: got, left: rec.credits - n };
}

// Turns a Razorpay payment into a credit code, once. Safe to call again for the same payment:
// it returns the same code. The payment is always checked with Razorpay, never trusted from the browser.
export async function claim(paymentId) {
  if (!/^pay_[A-Za-z0-9]{8,30}$/.test(paymentId || "")) return { ok: false, error: "That doesn't look like a Razorpay payment ID." };
  const s = store();
  const done = await s.get(`pay/${paymentId}`, { type: "json" });
  if (done) return { ok: true, code: done.code, ...(await balance(done.code)) };

  let pay = await razorpay(`/payments/${paymentId}`);
  if (!pay.order_id) return { ok: false, error: "This payment was not made on removethebg.com." };
  const order = await razorpay(`/orders/${pay.order_id}`);
  const pack = PACKS[order.notes && order.notes.pack];
  if (!pack || order.notes.site !== "removethebg") return { ok: false, error: "This payment was not for a RemoveTheBG credit pack." };
  if (pay.status === "authorized") {
    try { pay = await razorpay(`/payments/${paymentId}/capture`, { method: "POST", body: JSON.stringify({ amount: pay.amount, currency: pay.currency }) }); }
    catch (e) { pay = await razorpay(`/payments/${paymentId}`); } // already captured by a parallel request
  }
  if (pay.status !== "captured") return { ok: false, error: "This payment is not complete (status: " + pay.status + ")." };
  if (pay.amount !== order.amount || pay.currency !== order.currency) return { ok: false, error: "Payment amount does not match the pack." };

  let code;
  for (let i = 0; i < 5; i++) {
    code = newCode();
    const expires = Date.now() + pack.months * 30 * 86400e3 + 86400e3; // whole months plus one day's grace
    const { modified } = await s.setJSON(`code/${code}`, {
      credits: pack.credits, expires, pack: order.notes.pack, paymentId, orderId: order.id, amount: pay.amount, currency: pay.currency,
      email: pay.email || "", contact: pay.contact || "", created: Date.now(),
    }, { onlyIfNew: true });
    if (modified) break;
    code = null;
  }
  if (!code) return { ok: false, error: "Could not create a code. Please contact support with your payment ID." };
  const { modified } = await s.setJSON(`pay/${paymentId}`, { code }, { onlyIfNew: true });
  if (!modified) { // another request for the same payment won the race: use its code
    const first = await s.get(`pay/${paymentId}`, { type: "json" });
    await s.delete(`code/${code}`);
    code = first.code;
  }
  return { ok: true, code, ...(await balance(code)) };
}

// Gives back the most recent credit use (when the server could not finish the job).
export async function refund(code) {
  const s = store();
  const n = await used(code);
  if (n > 0) await s.delete(`spend/${code}/${String(n).padStart(5, "0")}`);
}
