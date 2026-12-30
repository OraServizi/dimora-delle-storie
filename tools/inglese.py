#!/usr/bin/env python3
"""Versione inglese del sito: genera en/*.html dalle pagine italiane (idempotente).

- traduce testi, alt, etichette, dati strutturati e messaggi degli script con inglese_testi.py
- si ferma ed elenca i testi se ne trova uno non tradotto
- collega le due lingue: hreflang, sitemap, scelta IT / EN nell'intestazione
Lo richiama seo.py, che è l'ultimo passaggio di tutti i generatori.
Uso: python3 -B tools/inglese.py
"""
import datetime, glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inglese_testi import T, META, JS

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.dimoradellestorie.com"
# pagina italiana -> indirizzo inglese
PAGINE = {"index": "", "loft-dell-antiquario": "loft-dell-antiquario", "suite-del-viaggiatore": "suite-del-viaggiatore",
          "antica-latteria-1930": "antica-latteria-1930", "la-dimora-intera": "whole-house", "la-dimora": "the-house",
          "tempio-pausania": "tempio-pausania", "prenota": "book"}
IT = {p: "/" if p == "index" else "/" + p for p in PAGINE}
EN = {p: "/en" + ("/" + s if s else "") for p, s in PAGINE.items()}
ATTR = r'(alt|title|aria-label|placeholder|data-cap)'
WA = "https://wa.me/393791656864?text=Hello%2C%20I%20would%20like%20to%20ask%20about%20staying%20at%20Dimora%20delle%20Storie%20during%20the%20Tempio%20Carnival."
CSS = ('<style id="lingua-css">.lingua{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;box-sizing:border-box;'
       "font:500 13px 'Inter',system-ui,sans-serif;letter-spacing:.12em;color:#EFE8DC;text-decoration:none}.lingua:hover{color:#E2B76A}"
       ".destra{display:flex;align-items:center;gap:8px}"
       "@media(max-width:700px){.destra{order:2;margin-left:auto}}</style>")
mancanti = {}
leggi = lambda p: open(os.path.join(SITE, p), encoding="utf-8").read()
def scrivi(p, s):
    p = os.path.join(SITE, p); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(s)

def tr(t, dove):
    k = " ".join(html.unescape(t).split())
    if not re.search(r"[A-Za-zÀ-ÿ]{2}", k): return None
    if k in T: return T[k]
    if " — " in k:                                   # "Loft dell'Antiquario — Il letto"
        parti = [T.get(x.strip()) for x in k.split(" — ")]
        if all(parti): return ", ".join(parti)
    mancanti.setdefault(k, dove); return None

def testo(m, dove):
    t = m.group(1); n = tr(t, dove)
    if n is None: return m.group(0)
    a, b = re.match(r"\s*", t).group(), re.search(r"\s*$", t).group()
    return ">" + a + html.escape(n, quote=False) + b + "<"

def dati(x, dove, chiave=None):
    if isinstance(x, dict): return {k: dati(v, dove, k) for k, v in x.items()}
    if isinstance(x, list): return [dati(v, dove, chiave) for v in x]
    if isinstance(x, str):
        if chiave == "description": return META[dove][1]
        if chiave in ("name", "text", "touristType"): return tr(x, dove) or x
        if chiave in ("url", "target"): return link(x)
    return x

def link(u):
    for p in sorted(PAGINE, key=len, reverse=True):
        for radice in (BASE, ""):
            i = radice + (IT[p] if p != "index" else "")
            if u == i or (p == "index" and u == radice + "/" and (radice or u == "/")): return radice + EN[p]
            if p == "index" and u.startswith(radice + "/#"): return radice + "/en" + u[len(radice) + 1:]
    return u

def nome(p): return "en/index.html" if p == "index" else f"en/{PAGINE[p]}.html"

def alternate(p):
    return (f'<!--lingue--><link rel="alternate" hreflang="it" href="{BASE}{IT[p]}"><link rel="alternate" hreflang="en" href="{BASE}{EN[p]}">'
            f'<link rel="alternate" hreflang="x-default" href="{BASE}{EN[p]}">{CSS}<!--/lingue-->')

def senza_scelta(s):
    s = re.sub(r'<!--ln--><span class="destra">.*?</a><!--/ln-->', '', s, flags=re.S)
    return s.replace('<!--ln2--></span><!--/ln2-->', '')

def scelta(s, href, codice, etichetta):
    """Link all'altra lingua accanto al pulsante Prenota."""
    s = senza_scelta(s)
    n = f'<!--ln--><span class="destra"><a class="lingua" href="{href}" hreflang="{codice}" lang="{codice}" aria-label="{etichetta}">{codice.upper()}</a><!--/ln-->'
    s, k = re.subn(r'(<!--pb-->)?(<a class="btn-prenota"[^>]*>[^<]*</a>)', lambda m: (m.group(1) or "") + n + m.group(2) + '<!--ln2--></span><!--/ln2-->', s, count=1)
    assert k == 1, "pulsante Prenota non trovato"
    return s

def senza_lingue(s): return senza_scelta(re.sub(r'<!--lingue-->.*?<!--/lingue-->\n?', '', s, flags=re.S))

def solo_italiane():
    """Alcune pagine nascono copiando il modello di un'altra: qui si toglie ciò che riguarda la lingua di quella."""
    for f in glob.glob(f"{SITE}/*.html") + glob.glob(f"{SITE}/storie/*.html"):
        rel = os.path.relpath(f, SITE)
        if rel[:-5] not in PAGINE:
            s = leggi(rel); n = senza_lingue(s)
            if n != s: scrivi(rel, n)

def italiana(p):
    s = senza_lingue(leggi(p + ".html"))
    s = s.replace("</head>", alternate(p) + "\n</head>", 1)
    s = scelta(s, EN[p], "en", "English version")
    scrivi(p + ".html", s); return s

def inglese(p, s):
    s = senza_scelta(s)
    fuori = []                                       # script, stili e commenti: messi da parte durante la traduzione
    def via(m): fuori.append(m.group(0)); return f"\x00{len(fuori) - 1}\x00"
    s = re.sub(r'<(script|style|title)\b.*?</\1>|<!--.*?-->', via, s, flags=re.S)
    s = s.replace('lang="it"', 'lang="en"', 1)
    # il titolo sulla copertina disegnata del libro resta in italiano
    s = re.sub(r"(?<=>)([^<>\x00]+)(?=<)", lambda m: testo(re.match(r">(.*)<", ">" + m.group(1) + "<", re.S), p)[1:-1], s)
    s = re.sub(r"\b" + ATTR + r'="([^"]*)"', lambda m: f'{m.group(1)}="{html.escape(tr(m.group(2), p) or html.unescape(m.group(2)))}"', s)
    t, d = (html.escape(x) for x in META[p])
    for a, v in (('name="description"', d), ('property="og:title"', t), ('property="og:description"', d), ('name="twitter:title"', t), ('name="twitter:description"', d), ('property="og:locale"', "en_GB")):
        s = re.sub(rf'(<meta {a} content=")[^"]*"', lambda m: m.group(1) + v + '"', s)
    s = s.replace(f'<link rel="canonical" href="{BASE}{IT[p]}">', f'<link rel="canonical" href="{BASE}{EN[p]}">')
    s = re.sub(r'(<meta property="og:url" content=")[^"]*"', lambda m: m.group(1) + BASE + EN[p] + '"', s)
    s = s.replace('href="/carnevale"', f'href="{WA}"')
    s = re.sub(r'<a href="([^"]*)"|\b(href|action)="([^"]*)"', lambda m: (f'<a href="{link(m.group(1))}"' if m.group(1) is not None else f'{m.group(2)}="{m.group(3) if m.group(3).startswith(BASE) else link(m.group(3))}"'), s)
    s = re.sub(r'\b(src|href|poster)="(img|fonts)/', r'\1="/\2/', s)
    def torna(m):
        b = fuori[int(m.group(1))]
        if b.startswith('<script type="application/ld+json"'):
            return re.sub(r">(.*)<", lambda x: ">" + json.dumps(dati(json.loads(x.group(1)), p), ensure_ascii=False) + "<", b, flags=re.S)
        if b.startswith("<script"):
            for a, c in JS: b = b.replace(a, c)
            b = re.sub(r'"url": "(/[^"]*)"', lambda x: f'"url": "{link(x.group(1))}"', b)
            b = b.replace("poster='img/", "poster='/img/")
        if b.startswith("<title"): return f"<title>{t}</title>"
        if b.startswith("<style"):
            b = re.sub(r"url\((['\"]?)(img|fonts)/", r"url(\1/\2/", b).replace('a[href="/"]', 'a[href="/en"]')
        return b
    s = re.sub(r"url\((['\"]?)(img|fonts)/", r"url(\1/\2/", s)
    s = re.sub("\x00(\\d+)\x00", torna, s)
    s = scelta(s, IT[p], "it", "Versione italiana")
    scrivi(nome(p), s); return s

def sitemap():
    sm, oggi = leggi("sitemap.xml"), datetime.date.today().isoformat()
    for p in PAGINE:
        if f"<loc>{BASE}{EN[p]}</loc>" not in sm:
            sm = sm.replace("</urlset>", f"  <url><loc>{BASE}{EN[p]}</loc><lastmod>{oggi}</lastmod></url>\n</urlset>")
    scrivi("sitemap.xml", sm)

def main():
    solo_italiane()
    for p in PAGINE: inglese(p, italiana(p))
    if mancanti:
        sys.exit("Testi senza traduzione, da aggiungere in tools/inglese_testi.py:\n" + "\n".join(f"[{v}] {k}" for k, v in mancanti.items()))
    sitemap()

if __name__ == "__main__":
    for t, d in META.values(): assert len(t) <= 62 and len(d) <= 160, (len(t), len(d), t)
    main(); print("inglese ok")
