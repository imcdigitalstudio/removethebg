// Apple checks for the RemoveTheBG iPhone app. Used only by /api/apple-claim and /api/free-ios;
// the website's own payments (Razorpay) do not use this file.
//
// 1. In-app purchases. The app sends the purchase exactly as StoreKit 2 gave it (a JWS: three base64url
//    parts, signed by Apple). verifyAppleJws() checks the signature and the certificate chain up to
//    Apple Root CA - G3, which is pinned here by its SHA-256 fingerprint (Apple's list:
//    support.apple.com/149945, read Dec 29 2026). No Apple key or Netlify setting is needed for this.
// 2. DeviceCheck (optional). With DEVICECHECK_KEY_ID, DEVICECHECK_TEAM_ID and DEVICECHECK_KEY_P8 set in
//    Netlify, the free trial is also marked on Apple's side for the iPhone itself, which stays marked even
//    after the app is deleted. Without them, the free trial is locked by the app's own id in the iPhone's
//    keychain.
import { X509Certificate, createPrivateKey, verify as cverify, sign as csign, randomUUID } from "node:crypto";

export const APPLE_ROOT_G3_SHA256 = "63:34:3A:BF:B8:9A:6A:03:EB:B5:7E:9B:3F:5F:A7:BE:7C:4F:5C:75:6F:30:17:B3:A8:C4:88:C3:65:3E:91:79";

// Apple marks its App Store signing certificates with these extension ids.
const OID_LEAF = Buffer.from("060a2a864886f76364060b01", "hex"); // 1.2.840.113635.100.6.11.1 (App Store receipt signing)
const OID_MID = Buffer.from("060a2a864886f76364060201", "hex"); // 1.2.840.113635.100.6.2.1  (Apple WWDR intermediate)

export const BUNDLE_ID = "com.imcdigitalstudio.removethebg";

// Product ids made in App Store Connect -> credits. Credits bought in the app never expire (Apple rule 3.1.1).
export const APPLE_PACKS = {
  "com.imcdigitalstudio.removethebg.credits5": 5,
  "com.imcdigitalstudio.removethebg.credits50": 50,
  "com.imcdigitalstudio.removethebg.credits500": 500,
  "com.imcdigitalstudio.removethebg.credits1000": 1000,
};

const b64url = s => Buffer.from(String(s).replace(/-/g, "+").replace(/_/g, "/"), "base64");
const toB64url = b => Buffer.from(b).toString("base64").replace(/=+$/, "").replace(/\+/g, "-").replace(/\//g, "_");

// Checks a StoreKit 2 signed transaction and returns its payload, or throws with a plain reason.
// opts.roots (fingerprints) and opts.now are for tests only.
export function verifyAppleJws(jws, opts = {}) {
  const roots = opts.roots || [APPLE_ROOT_G3_SHA256];
  const now = opts.now || Date.now();
  const parts = String(jws || "").split(".");
  if (parts.length !== 3 || parts.some(p => !/^[A-Za-z0-9_-]+$/.test(p))) throw new Error("not_jws");
  let header, payload;
  try { header = JSON.parse(b64url(parts[0]).toString("utf8")); payload = JSON.parse(b64url(parts[1]).toString("utf8")); }
  catch (e) { throw new Error("not_jws"); }
  if (header.alg !== "ES256" || !Array.isArray(header.x5c) || header.x5c.length < 3) throw new Error("bad_header");
  const certs = header.x5c.slice(0, 3).map(c => new X509Certificate(Buffer.from(c, "base64")));
  const [leaf, mid, root] = certs;
  if (!roots.includes(root.fingerprint256)) throw new Error("unknown_root");
  if (!root.verify(root.publicKey) || !mid.verify(root.publicKey) || !leaf.verify(mid.publicKey)) throw new Error("bad_chain");
  if (!mid.checkIssued(root) || !leaf.checkIssued(mid)) throw new Error("bad_chain");
  if (!leaf.raw.includes(OID_LEAF) || !mid.raw.includes(OID_MID)) throw new Error("not_app_store_cert");
  // the certificates must have been valid when Apple signed (and the intermediate and root still today)
  const signed = Number(payload.signedDate) || now;
  for (const [c, t] of [[leaf, signed], [mid, signed], [root, signed]]) {
    if (t < Date.parse(c.validFrom) || t > Date.parse(c.validTo)) throw new Error("cert_expired");
  }
  const ok = cverify("sha256", Buffer.from(parts[0] + "." + parts[1]), { key: leaf.publicKey, dsaEncoding: "ieee-p1363" }, b64url(parts[2]));
  if (!ok) throw new Error("bad_signature");
  return payload;
}

// What a verified purchase is worth, or an error code.
export function checkPurchase(p, bundleId = BUNDLE_ID) {
  if (p.bundleId !== bundleId) return { error: "wrong_app" };
  const per = APPLE_PACKS[p.productId];
  if (!per) return { error: "unknown_product" };
  if (p.type && p.type !== "Consumable") return { error: "unknown_product" };
  if (p.revocationDate) return { error: "refunded" };
  if (!/^\d{1,30}$/.test(String(p.transactionId || ""))) return { error: "bad_transaction" };
  const qty = Math.min(10, Math.max(1, parseInt(p.quantity, 10) || 1));
  return { credits: per * qty, transactionId: String(p.transactionId), productId: p.productId, environment: p.environment || "", price: Number(p.price) || 0, currency: p.currency || "" };
}

/* ---------- DeviceCheck ---------- */
export function deviceCheckOn() {
  return !!((Netlify.env.get("DEVICECHECK_KEY_ID") || "").trim() && (Netlify.env.get("DEVICECHECK_TEAM_ID") || "").trim() && (Netlify.env.get("DEVICECHECK_KEY_P8") || "").trim());
}
function dcJwt() {
  const kid = Netlify.env.get("DEVICECHECK_KEY_ID").trim(), iss = Netlify.env.get("DEVICECHECK_TEAM_ID").trim();
  const pem = Netlify.env.get("DEVICECHECK_KEY_P8").trim().replace(/\\n/g, "\n");
  const head = toB64url(JSON.stringify({ alg: "ES256", kid })), body = toB64url(JSON.stringify({ iss, iat: Math.floor(Date.now() / 1000) }));
  const sig = csign("sha256", Buffer.from(head + "." + body), { key: createPrivateKey(pem), dsaEncoding: "ieee-p1363" });
  return head + "." + body + "." + toB64url(sig);
}
async function dc(path, token, extra = {}) {
  const res = await fetch("https://api.devicecheck.apple.com/v1/" + path, {
    method: "POST", signal: AbortSignal.timeout(6000),
    headers: { authorization: "Bearer " + dcJwt(), "content-type": "application/json" },
    body: JSON.stringify({ device_token: token, transaction_id: randomUUID(), timestamp: Date.now(), ...extra }),
  });
  const text = await res.text();
  if (res.status !== 200) throw new Error("devicecheck_" + res.status);
  return text;
}
// true when Apple says this iPhone already had its free photos
export async function dcUsed(token) {
  const text = await dc("query_two_bits", token);
  if (/failed to find bit state/i.test(text)) return false;
  try { return JSON.parse(text).bit0 === true; } catch (e) { return false; }
}
export const dcMark = token => dc("update_two_bits", token, { bit0: true, bit1: false });

