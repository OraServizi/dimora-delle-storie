#!/usr/bin/env python3
"""Versioni inglese, tedesca, francese e spagnola del sito: genera en/, de/, fr/, es/ dalle pagine italiane (idempotente).

- traduce testi, alt, etichette, dati strutturati e messaggi degli script con testi_<lingua>.py
- si ferma ed elenca i testi se ne trova uno non tradotto
- collega le lingue: hreflang, sitemap, menu della lingua nell'intestazione
Lo richiama seo.py, che è l'ultimo passaggio di tutti i generatori.
Uso: python3 -B tools/lingue.py
"""
from urllib.parse import quote
import datetime, glob, html, importlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.dimoradellestorie.com"
PAGINE = ["index", "loft-dell-antiquario", "suite-del-viaggiatore", "antica-latteria-1930", "la-dimora-intera", "la-dimora", "tempio-pausania", "cinque-giorni-in-gallura", "prenota"]
# indirizzi tradotti: Dimora intera, la casa, prenota (gli altri sono uguali in tutte le lingue)
SLUG = {"en": ("whole-house", "the-house", "book", "five-days-in-gallura"), "de": ("ganzes-haus", "das-haus", "buchen", "fuenf-tage-gallura"),
        "fr": ("maison-entiere", "la-maison", "reserver", "cinq-jours-en-gallura"), "es": ("casa-entera", "la-casa", "reservar", "cinco-dias-en-gallura")}
NOMI = {"it": "Italiano", "en": "English", "de": "Deutsch", "fr": "Français", "es": "Español"}
SCEGLI = {"it": "Lingua", "en": "Language", "de": "Sprache", "fr": "Langue", "es": "Idioma"}
LOCALE = {"en": "en_GB", "de": "de_DE", "fr": "fr_FR", "es": "es_ES"}
CARNEVALE = {"en": "Hello, I would like to ask about staying at Dimora delle Storie during the Tempio Carnival.",
             "de": "Guten Tag, ich möchte einen Aufenthalt in der Dimora delle Storie während des Karnevals von Tempio anfragen.",
             "fr": "Bonjour, je souhaite séjourner à la Dimora delle Storie pendant le carnaval de Tempio.",
             "es": "Hola, quisiera información para alojarme en la Dimora delle Storie durante el Carnaval de Tempio."}
def indirizzi(c):
    d = dict(zip(("la-dimora-intera", "la-dimora", "prenota", "cinque-giorni-in-gallura"), SLUG[c]))
    return {p: f"/{c}" + ("" if p == "index" else "/" + d.get(p, p)) for p in PAGINE}
URL = {"it": {p: "/" if p == "index" else "/" + p for p in PAGINE}, **{c: indirizzi(c) for c in SLUG}}
IT = URL["it"]
L, T, META, JS = "en", {}, {}, []                    # lingua in lavorazione
ATTR = r'(alt|title|aria-label|placeholder|data-cap)'
CSS = ('<style id="lingua-css">.lingua{position:relative;flex:none}.lingua summary{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:0 14px;border:1px solid rgba(239,232,220,.3);border-radius:999px;box-sizing:border-box;cursor:pointer;list-style:none;'
       "font:400 14px 'Inter',system-ui,sans-serif;color:#EFE8DC}.lingua svg{width:17px;height:17px;flex:none}.lingua .breve{display:none}.lingua summary::-webkit-details-marker{display:none}.lingua summary::after{content:'';width:5px;height:5px;margin-top:-3px;border:solid currentColor;border-width:0 1px 1px 0;transform:rotate(45deg)}"
       ".lingua summary:hover,.lingua a:hover{color:#E2B76A}.lingua ul{position:absolute;top:100%;right:0;z-index:60;margin:4px 0 0;padding:8px 0;list-style:none;min-width:148px;background:#0B1030;border:1px solid rgba(239,232,220,.22);border-radius:6px}"
       ".lingua li{margin:0}.lingua ul a{display:flex;align-items:center;min-height:44px;padding:0 18px;font:400 15px 'Inter',system-ui,sans-serif;letter-spacing:0;text-transform:none;color:#EFE8DC;text-decoration:none}.lingua a[aria-current]{color:#E2B76A}"
       ".destra{display:flex;align-items:center;gap:12px}header:has(.lingua){z-index:20}"
       ".lingue-pie{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:0 24px;border-top:1px solid rgba(239,232,220,.12);padding-top:16px}.lingue-pie a{display:inline-flex;align-items:center;min-height:44px;color:inherit;text-decoration:none}.lingue-pie a:hover,.lingue-pie a[aria-current]{color:#E2B76A}"
       ":is([lang=de],[lang=fr],[lang=es]) .topnav{white-space:nowrap}"
       "@media(max-width:1180px){:is([lang=de],[lang=fr],[lang=es]) .topnav{gap:12px!important;padding-left:16px!important;padding-right:16px!important;letter-spacing:.02em!important}:is([lang=de],[lang=fr],[lang=es]) .destra{gap:8px}}"
       "@media(max-width:700px){:is([lang=de],[lang=fr],[lang=es]) header .topnav{gap:clamp(8px,2.6vw,13px)!important;padding-left:8px!important;padding-right:8px!important;font-size:clamp(10.5px,2.95vw,12px)!important;letter-spacing:0!important}}"
       "@media(max-width:1180px){.lingua .intero{display:none}.lingua .breve{display:inline}}"
       "@media(max-width:700px){.destra{order:2;margin-left:auto;gap:8px}.lingua summary{min-height:40px;padding:0 12px}}</style>")
MONDO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c5 5.5 5 12.5 0 18M12 3c-5 5.5-5 12.5 0 18"/></svg>'
CHIUDI = "<script>document.addEventListener('click',e=>document.querySelectorAll('.lingua[open]').forEach(d=>d.contains(e.target)||d.removeAttribute('open')));document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('.lingua[open]').forEach(d=>d.removeAttribute('open'))})</script>"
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
            if u == i or (p == "index" and u == radice + "/" and (radice or u == "/")): return radice + URL[L][p]
            if p == "index" and u.startswith(radice + "/#"): return radice + "/" + L + u[len(radice) + 1:]
    return u

def nome(p): return f"{L}/index.html" if p == "index" else URL[L][p][1:] + ".html"

def alternate(p):
    return ("<!--lingue-->" + "".join(f'<link rel="alternate" hreflang="{c}" href="{BASE}{u[p]}">' for c, u in URL.items())
            + f'<link rel="alternate" hreflang="x-default" href="{BASE}{URL["en"][p]}">{CSS}<!--/lingue-->')

def senza_scelta(s):
    s = re.sub(r'<!--lp-->.*?<!--/lp-->', '', s, flags=re.S)
    s = re.sub(r'<!--ln--><span class="destra">.*?<!--/ln-->', '', s, flags=re.S)
    return s.replace('<!--ln2--></span><!--/ln2-->', '')

def scelta(s, p, qui):
    """Menu della lingua accanto al pulsante Prenota."""
    s = senza_scelta(s)
    link_a = lambda c, u: f'<a href="{u[p]}" hreflang="{c}" lang="{c}"{" aria-current=" + chr(34) + "true" + chr(34) if c == qui else ""}>{NOMI[c]}</a>'
    voci = "".join(f'<li>{link_a(c, u)}</li>' for c, u in URL.items())
    n = f'<!--ln--><span class="destra"><details class="lingua"><summary aria-label="{SCEGLI[qui]}: {NOMI[qui]}">{MONDO}<span class="intero">{NOMI[qui]}</span><span class="breve">{qui.upper()}</span></summary><ul>{voci}</ul></details><!--/ln-->'
    s, k = re.subn(r'(<!--pb-->)?(<a class="btn-prenota"[^>]*>[^<]*</a>)', lambda m: (m.group(1) or "") + n + m.group(2) + '<!--ln2--></span><!--/ln2-->', s, count=1)
    pie = f'<!--lp--><nav class="lingue-pie" aria-label="{SCEGLI[qui]}">' + "".join(link_a(c, u) for c, u in URL.items()) + f"</nav>{CHIUDI}<!--/lp-->"
    assert "</footer>" in s; s = s.replace("</footer>", pie + "</footer>", 1)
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
    s = scelta(s, p, "it")
    scrivi(p + ".html", s); return s

def tradotta(p, s):
    import navigazione
    s = navigazione.senza_solo_it(senza_scelta(s))
    fuori = []                                       # script, stili e commenti: messi da parte durante la traduzione
    def via(m): fuori.append(m.group(0)); return f"\x00{len(fuori) - 1}\x00"
    s = re.sub(r'<(script|style|title)\b.*?</\1>|<!--.*?-->', via, s, flags=re.S)
    s = s.replace('lang="it"', f'lang="{L}"', 1)
    # il titolo sulla copertina disegnata del libro resta in italiano
    s = re.sub(r"(?<=>)([^<>\x00]+)(?=<)", lambda m: testo(re.match(r">(.*)<", ">" + m.group(1) + "<", re.S), p)[1:-1], s)
    s = re.sub(r"\b" + ATTR + r'="([^"]*)"', lambda m: f'{m.group(1)}="{html.escape(tr(m.group(2), p) or html.unescape(m.group(2)))}"', s)
    t, d = (html.escape(x) for x in META[p])
    for a, v in (('name="description"', d), ('property="og:title"', t), ('property="og:description"', d), ('name="twitter:title"', t), ('name="twitter:description"', d), ('property="og:locale"', LOCALE[L])):
        s = re.sub(rf'(<meta {a} content=")[^"]*"', lambda m: m.group(1) + v + '"', s)
    s = s.replace(f'<link rel="canonical" href="{BASE}{IT[p]}">', f'<link rel="canonical" href="{BASE}{URL[L][p]}">')
    s = re.sub(r'(<meta property="og:url" content=")[^"]*"', lambda m: m.group(1) + BASE + URL[L][p] + '"', s)
    s = s.replace('href="/carnevale"', f'href="https://wa.me/393791656864?text={quote(CARNEVALE[L])}"')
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
            b = re.sub(r"url\((['\"]?)(img|fonts)/", r"url(\1/\2/", b).replace('a[href="/"]', f'a[href="/{L}"]')
        return b
    s = re.sub(r"url\((['\"]?)(img|fonts)/", r"url(\1/\2/", s)
    s = re.sub("\x00(\\d+)\x00", torna, s)
    s = scelta(s, p, L)
    scrivi(nome(p), s); return s

def sitemap():
    sm, oggi = leggi("sitemap.xml"), datetime.date.today().isoformat()
    for c in SLUG:
        for p in PAGINE:
            if f"<loc>{BASE}{URL[c][p]}</loc>" not in sm:
                sm = sm.replace("</urlset>", f"  <url><loc>{BASE}{URL[c][p]}</loc><lastmod>{oggi}</lastmod></url>\n</urlset>")
    scrivi("sitemap.xml", sm)

def main():
    global L, T, META, JS
    import testi_itinerario as itin, navigazione as nav
    solo_italiane()
    italiane = {p: italiana(p) for p in PAGINE}
    for L in SLUG:
        m = importlib.import_module("testi_" + L); T, META, JS = {**m.T, **itin.testi(L), **nav.testi(L)}, {**m.META, "cinque-giorni-in-gallura": itin.META[L]}, m.JS
        for t, d in META.values(): assert len(t) <= 62 and len(d) <= 160, (len(t), len(d), t)
        for p in PAGINE: tradotta(p, italiane[p])
        if mancanti:
            sys.exit(f"Testi senza traduzione, da aggiungere in tools/testi_{L}.py:\n" + "\n".join(f"[{v}] {k}" for k, v in mancanti.items()))
    sitemap()

if __name__ == "__main__":
    main(); print("lingue ok")
