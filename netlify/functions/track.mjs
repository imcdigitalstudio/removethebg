// POST /api/track  { e: "view" | "remove" | "download" | "hd" }
// Counts visits and editor use for the owner's admin page. No cookies, no IP address or other personal data is stored.
import { store, json, indiaDay } from "../lib/credits.mjs";

const EVENTS = new Set(["view", "remove", "download", "hd"]);

export default async (req) => {
  if (req.method !== "POST") return json({ error: "Use POST" }, 405);
  const { e } = await req.json().catch(() => ({}));
  if (!EVENTS.has(e)) return json({ error: "Unknown event" }, 400);
  if (/bot|crawl|spider|slurp|preview|lighthouse|headless/i.test(req.headers.get("user-agent") || "")) return json({ ok: true });
  try {
    await store().set(`ev/${indiaDay()}/${e}/${Date.now().toString(36)}${Math.random().toString(36).slice(2, 8)}`, "1");
  } catch (x) { /* counting must never break the site */ }
  return json({ ok: true });
};
