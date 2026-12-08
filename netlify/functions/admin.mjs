// POST /api/admin  (owner only)  header x-admin-key: the ADMIN_PASSWORD saved in Netlify
// { action: "summary" | "lookup" | "grant" | "csv", ... }
import { timingSafeEqual } from "node:crypto";
import { store, json, balance, newCode, cleanCode, validCode, indiaDay } from "../lib/credits.mjs";

function authed(req) {
  const want = (Netlify.env.get("ADMIN_PASSWORD") || "").trim(), got = (req.headers.get("x-admin-key") || "").trim();
  if (want.length < 8) return false;
  const a = Buffer.from(want), b = Buffer.from(got);
  return a.length === b.length && timingSafeEqual(a, b);
}

async function allCodes() {
  const s = store();
  const [{ blobs: codes }, { blobs: spends }] = await Promise.all([s.list({ prefix: "code/" }), s.list({ prefix: "spend/" })]);
  const used = {};
  for (const b of spends) { const c = b.key.split("/")[1]; used[c] = (used[c] || 0) + 1; }
  const rows = await Promise.all(codes.map(async b => {
    const r = await s.get(b.key, { type: "json" }); if (!r) return null;
    const code = b.key.slice(5), u = used[code] || 0, expired = Date.now() > r.expires;
    return { code, created: r.created, pack: r.pack, credits: r.credits, used: u, left: expired ? 0 : Math.max(0, r.credits - u), expires: r.expires, expired,
      amount: r.amount || 0, currency: r.currency || "", paymentId: r.paymentId || "", email: r.email || "", contact: r.contact || "", note: r.note || "" };
  }));
  return rows.filter(Boolean).sort((a, b) => b.created - a.created);
}

export default async (req) => {
  if (req.method !== "POST") return json({ error: "Use POST" }, 405);
  if (!authed(req)) { await new Promise(r => setTimeout(r, 600)); return json({ error: (Netlify.env.get("ADMIN_PASSWORD") || "").trim().length < 8 ? "Set ADMIN_PASSWORD (8+ characters) in Netlify first." : "Wrong password." }, 401); }
  const body = await req.json().catch(() => ({}));
  const s = store();
  try {
    if (body.action === "summary") {
      const n = Math.min(60, Math.max(1, +body.days || 14)), codes = await allCodes(), days = [];
      for (let i = 0; i < n; i++) {
        const day = indiaDay(Date.now() - i * 86400e3);
        const { blobs } = await s.list({ prefix: `ev/${day}/` });
        const row = { day, view: 0, remove: 0, download: 0, hd: 0, sales: 0, INR: 0, USD: 0 };
        for (const b of blobs) { const e = b.key.split("/")[2]; if (e in row) row[e]++; }
        for (const c of codes) if (c.paymentId && indiaDay(c.created) === day) { row.sales++; if (c.currency in row) row[c.currency] += c.amount / 100; }
        days.push(row);
      }
      const paid = codes.filter(c => c.paymentId);
      const totals = { codes: codes.length, sales: paid.length, INR: paid.filter(c => c.currency === "INR").reduce((a, c) => a + c.amount / 100, 0), USD: paid.filter(c => c.currency === "USD").reduce((a, c) => a + c.amount / 100, 0), creditsLeft: codes.reduce((a, c) => a + c.left, 0) };
      return json({ days, totals, codes: codes.slice(0, 200) });
    }
    if (body.action === "lookup") {
      const q = String(body.q || "").trim();
      let code = null;
      if (/^pay_/.test(q)) { const p = await s.get(`pay/${q}`, { type: "json" }); code = p && p.code; if (!code) return json({ error: "No credit code for that payment ID yet. The customer can enter it on the My credits page to claim it." }, 404); }
      else code = cleanCode(q);
      if (!validCode(code)) return json({ error: "Enter a code like RTBG-XXXX-XXXX or a payment ID like pay_XXXX." }, 400);
      const rec = await s.get(`code/${code}`, { type: "json" });
      if (!rec) return json({ error: "Code not found." }, 404);
      return json({ code, ...rec, ...(await balance(code)) });
    }
    if (body.action === "grant") {
      const credits = Math.round(+body.credits), months = [1, 3, 6, 12].includes(+body.months) ? +body.months : 1;
      if (!(credits >= 1 && credits <= 5000)) return json({ error: "Credits must be between 1 and 5000." }, 400);
      for (let i = 0; i < 5; i++) {
        const code = newCode();
        const { modified } = await s.setJSON(`code/${code}`, { credits, expires: Date.now() + months * 30 * 86400e3 + 86400e3, pack: "gift", note: String(body.note || "").slice(0, 120), created: Date.now() }, { onlyIfNew: true });
        if (modified) return json({ ok: true, code, ...(await balance(code)) });
      }
      return json({ error: "Could not create a code, try again." }, 500);
    }
    if (body.action === "csv") {
      const cols = ["code", "created", "pack", "credits", "used", "left", "expires", "amount", "currency", "paymentId", "email", "contact", "note"];
      const cell = v => { const t = String(v ?? ""); return /[",\n]/.test(t) ? '"' + t.replace(/"/g, '""') + '"' : t; };
      const rows = (await allCodes()).map(r => cols.map(c => c === "created" || c === "expires" ? new Date(r[c]).toISOString() : c === "amount" ? (r.amount / 100).toFixed(2) : r[c]).map(cell).join(","));
      return new Response([cols.join(","), ...rows].join("\n") + "\n", { headers: { "content-type": "text/csv; charset=utf-8", "cache-control": "no-store" } });
    }
    return json({ error: "Unknown action" }, 400);
  } catch (e) {
    return json({ error: e.message }, 500);
  }
};
