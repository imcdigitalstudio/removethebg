// GET /api/geo -> { country: "US" }  The visitor's country, from Netlify's own lookup (nothing is stored).
// Used only to pick the currency the prices are shown in when dollar prices are switched on.
import { json, usdOn } from "../lib/credits.mjs";

export const config = { path: "/api/geo", rateLimit: { windowLimit: 60, windowSize: 60, aggregateBy: ["ip", "domain"] } };

export default async (req, context) => {
  const country = (context && context.geo && context.geo.country && context.geo.country.code) || "";
  return json({ country, usd: usdOn() });
};
