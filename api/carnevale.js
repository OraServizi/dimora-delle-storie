// Riceve una richiesta di soggiorno per Carnevale e la invia via email alla Dimora.
// Usa le stesse variabili d'ambiente di api/storia.js. Date e limiti: tenere allineati a tools/carnevale.py.
const nodemailer = require("nodemailer");

const DAL = "2027-02-04", AL = "2027-02-10", MIN = 3;
const DIMORE = { // nome, ospiti massimi, prezzo a notte, pulizia
  loft: ["Loft dell'Antiquario", 2, 150, 35], suite: ["Suite del Viaggiatore", 2, 120, 35],
  latteria: ["Antica Latteria 1930", 2, 150, 35], intera: ["La Dimora intera", 4, 255, 50],
};
const riga = (v, n) => String(v || "").replace(/\s+/g, " ").trim().slice(0, n);
const it = (s) => s.split("-").reverse().join("/");

module.exports = async (req, res) => {
  if (req.method !== "POST") { res.setHeader("Allow", "POST"); return res.status(405).json({ ok: false }); }
  let b = req.body;
  if (typeof b === "string") { try { b = JSON.parse(b); } catch { b = {}; } }
  b = b || {};
  if (b.sito) return res.status(200).json({ ok: true }); // antispam: campo nascosto compilato

  const d = {
    nome: riga(b.nome, 80), email: riga(b.email, 120), telefono: riga(b.telefono, 30), altri: riga(b.altri, 200),
    messaggio: String(b.messaggio || "").replace(/\r/g, "").trim().slice(0, 1500),
    arrivo: riga(b.arrivo, 10), partenza: riga(b.partenza, 10), ospiti: parseInt(b.ospiti, 10) || 0,
  };
  const dimora = Object.prototype.hasOwnProperty.call(DIMORE, b.dimora) ? DIMORE[b.dimora] : null;
  const data = /^\d{4}-\d{2}-\d{2}$/;
  const notti = data.test(d.arrivo) && data.test(d.partenza) ? Math.round((Date.parse(d.partenza) - Date.parse(d.arrivo)) / 864e5) : 0;
  const errori = [];
  if (!dimora) errori.push("dimora");
  if (!(notti >= MIN) || d.arrivo < DAL || d.partenza > AL) errori.push("date");
  if (dimora && (d.ospiti < 1 || d.ospiti > dimora[1])) errori.push("ospiti");
  if (!d.nome) errori.push("nome");
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(d.email)) errori.push("email");
  if (!/\d{5,}/.test(d.telefono.replace(/\D/g, ""))) errori.push("telefono");
  if (!b.regole || !b.privacy) errori.push("consensi");
  if (errori.length) return res.status(400).json({ ok: false, errori });

  const { SMTP_HOST = "authsmtp.securemail.pro", SMTP_PORT = "465", SMTP_USER, STORIE_TO } = process.env;
  const SMTP_PASS = process.env.SMTP_PASS || process.env.CLIENT_KEY;
  if (!SMTP_USER || !SMTP_PASS) return res.status(503).json({ ok: false, errore: "invio non configurato" });

  const totale = dimora[2] * notti + dimora[3];
  const testo = [
    "Nuova richiesta per Carnevale, da confermare.", "",
    `Dimora: ${dimora[0]}`, `Dal ${it(d.arrivo)} al ${it(d.partenza)}: ${notti} notti`, `Ospiti: ${d.ospiti}`,
    `Prezzo indicato sul sito: ${totale} € (${dimora[2]} € a notte + ${dimora[3]} € di pulizia)`, "",
    `Nome: ${d.nome}`, `Email: ${d.email}`, `Telefono: ${d.telefono}`, `Altri ospiti: ${d.altri || "non indicati"}`,
    "", "Messaggio:", d.messaggio || "nessuno", "", "Regole della casa e informativa: accettate.",
    "", "Le date sono bloccate in Magellano: dopo la conferma va inserita la prenotazione a mano.",
    "Per rispondere all'ospite basta rispondere a questa email.",
  ].join("\n");

  try {
    const t = nodemailer.createTransport({ host: SMTP_HOST, port: Number(SMTP_PORT), secure: Number(SMTP_PORT) === 465, auth: { user: SMTP_USER, pass: SMTP_PASS } });
    await t.sendMail({
      from: `"Dimora delle Storie, sito" <${SMTP_USER}>`, to: STORIE_TO || SMTP_USER, replyTo: `"${d.nome.replace(/["\\]/g, "")}" <${d.email}>`,
      subject: `Carnevale: ${dimora[0]}, ${it(d.arrivo)}-${it(d.partenza)}, ${d.nome}`, text: testo,
    });
    return res.status(200).json({ ok: true });
  } catch (e) {
    console.error("invio richiesta carnevale fallito", e && e.message);
    return res.status(502).json({ ok: false, errore: "invio non riuscito" });
  }
};
