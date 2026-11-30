// Dati riservati della guida ospiti (Wi-Fi), solo con la chiave del link personale.
// GET /api/guida?k=CHIAVE  →  { ok, wifi: { rete, password } }
// Variabili su Vercel: GUIDA_CHIAVE (una o più chiavi separate da virgola), GUIDA_WIFI_RETE, GUIDA_WIFI_PASSWORD
module.exports = (req, res) => {
  const k = String((req.query && req.query.k) || "").trim();
  const chiavi = String(process.env.GUIDA_CHIAVE || "").split(",").map((s) => s.trim()).filter(Boolean);
  res.setHeader("Cache-Control", "no-store");
  res.setHeader("X-Robots-Tag", "noindex");
  if (!k || !chiavi.includes(k)) return res.status(403).json({ ok: false });
  return res.status(200).json({
    ok: true,
    wifi: { rete: process.env.GUIDA_WIFI_RETE || "Dimora delle Storie", password: process.env.GUIDA_WIFI_PASSWORD || "" },
  });
};
