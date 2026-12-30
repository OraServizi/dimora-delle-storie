#!/usr/bin/env python3
"""Genera /cinque-giorni-in-gallura: itinerario di 5 giorni con base a Tempio.
Usa come modello la pagina già pronta tempio-pausania.html (intestazione, piede, stili).
Traduzioni in testi_itinerario.py. Uso: python3 -B tools/itinerario.py"""
import html, json, os, re, subprocess, sys
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(SITE, "tools"))
import lingue
BASE, e = lingue.BASE, html.escape
SERIF = "font-family:'Bodoni Moda',Georgia,serif"
SLUG = "cinque-giorni-in-gallura"
TITOLO = "Cinque giorni in Gallura partendo da Tempio Pausania"
DESC = "Itinerario di cinque giorni in Gallura con una sola base: Tempio Pausania, Aggius, gli olivastri di Luras, il mare di Isola Rossa e Capo Testa."

GIORNI = [
    ("Giorno 1", "Tempio Pausania e le Fonti di Rinaggiu", "Tutto a piedi",
     "Si comincia senza auto: la Cattedrale di San Pietro, le chiese di granito, le vie lastricate. Nel pomeriggio la passeggiata alberata fino alle Fonti di Rinaggiu, la sera una suppa cuata con un bicchiere di Vermentino di Gallura."),
    ("Giorno 2", "Aggius e la Valle della Luna", "Aggius è a circa 6 km",
     "Un borgo di case in granito, noto per i tappeti tessuti a mano, con due musei: quello etnografico e quello del Banditismo. Poco fuori dal paese la Piana dei Grandi Sassi, detta Valle della Luna: rocce arrotondate dal vento e dalla pioggia, sparse in una valle aperta."),
    ("Giorno 3", "Il mare di Isola Rossa e Costa Paradiso", "Isola Rossa è a circa 35 minuti d'auto",
     "Isola Rossa è un antico villaggio di pescatori con una torre spagnola di granito rosso. Accanto, le dune e la sabbia chiara della Marinedda. Più a nord, tra le rocce rosa di Costa Paradiso, la piccola baia di Li Cossi, che si raggiunge a piedi."),
    ("Giorno 4", "Luras: dolmen e olivastri millenari", "Luras è a circa 10 km",
     "Intorno al paese ci sono quattro dolmen di circa cinquemila anni fa: quello di Ladas si raggiunge con un quarto d'ora di cammino. Verso il lago del Liscia crescono gli olivastri millenari, tra gli alberi più antichi d'Europa. Al ritorno, il Museo del Sughero di Calangianus."),
    ("Giorno 5", "Capo Testa, oppure il Limbara", "Santa Teresa Gallura è a circa 55 minuti d'auto",
     "Per chi vuole ancora mare: il promontorio di Capo Testa, con i graniti scolpiti dal vento, e la spiaggia bianca della Rena Bianca. Per chi preferisce la montagna: il Monte Limbara, alle spalle di Tempio, e il Nuraghe Majori, a circa 2 km dalla città."),
]
PRATICO = [
    ("Quando venire", "Maggio, giugno, settembre e ottobre sono i mesi più adatti per unire mare, borghi e cammino con calma."),
    ("Come muoversi", "Per questo itinerario serve l'auto: dall'aeroporto di Olbia a Tempio sono circa 50 km. Il primo giorno potete lasciarla ferma."),
    ("Dove dormire", "Sempre nello stesso posto: la Dimora delle Storie è nel centro storico, in piazza Eleonora d'Arborea. Ogni sera si cena in città a piedi."),
    ("Prima di partire", "Orari di musei e siti cambiano con la stagione: controllateli il giorno prima, oppure chiedete a noi."),
]
FAQ = [
    ("Conviene dormire a Tempio o sulla costa?", "Se volete solo spiaggia, conviene la costa. Se volete vedere anche borghi, dolmen, boschi e montagna, Tempio è al centro: il mare si raggiunge in giornata e la sera si torna in una città viva, fuori dalle zone balneari."),
    ("Si può fare l'itinerario in tre giorni?", "Sì: tenete Tempio, Aggius con la Valle della Luna e una giornata di mare. Luras e Capo Testa possono aspettare il prossimo viaggio."),
]
FONTI = [
    ("Sardegna Turismo — Aggius", "https://www.sardegnaturismo.it/it/esplora/aggius"),
    ("Sardegna Turismo — Piana dei Grandi Sassi", "https://www.sardegnaturismo.it/it/esplora/piana-dei-grandi-sassi"),
    ("Sardegna Turismo — Dolmen di Luras", "https://www.sardegnaturismo.it/it/esplora/dolmen-di-luras"),
    ("Italia.it — Luras", "https://www.italia.it/it/sardegna/luras"),
    ("Sardegna Turismo — Isola Rossa", "https://www.sardegnaturismo.it/it/esplora/spiaggia-longa-isola-rossa"),
    ("Sardegna Turismo — Li Cossi", "https://www.sardegnaturismo.it/it/esplora/li-cossi"),
    ("Sardegna Turismo — Santa Teresa Gallura", "https://www.sardegnaturismo.it/it/luoghi/nord-est/santa-teresa-gallura"),
]
CSS = '''
.t-hero video{z-index:0}.t-hero::after{z-index:0;background:linear-gradient(180deg,rgba(8,10,24,.6) 0%,rgba(8,10,24,.25) 30%,rgba(8,10,24,.6) 62%,rgba(8,10,24,.96) 100%)}.t-hero .t-title{gap:20px}.t-hero .t-sub{color:#EFE8DC}.t-hero .t-title .t-btn{margin-top:10px}
.g-row{display:grid;grid-template-columns:minmax(130px,200px) 1fr;gap:12px 40px;padding:40px 0;border-top:1px solid rgba(239,232,220,.14)}
.g-row .n{'''+SERIF+''';color:#E2B76A;font-size:18px;letter-spacing:.06em}
.g-row h3{margin:0 0 6px;'''+SERIF+''';font-weight:400;font-size:clamp(20px,2vw,26px);line-height:1.25;letter-spacing:.05em;text-transform:uppercase;font-variation-settings:'opsz' 11}
.g-row .km{margin:0 0 14px;font-size:14px;color:#AEBBEF}
.g-row .tx{margin:0;max-width:64ch;font-size:17px;line-height:1.8;color:rgba(239,232,220,.82)}
@media (max-width:600px){.g-row{grid-template-columns:1fr;padding:30px 0}}
'''
def page():
    url = f"{BASE}/{SLUG}"
    ld = [{"@context": "https://schema.org", "@type": "TouristTrip", "name": TITOLO, "url": url, "description": DESC,
           "itinerary": {"@type": "ItemList", "itemListElement": [
               {"@type": "ListItem", "position": i + 1, "item": {"@type": "TouristAttraction", "name": g[1]}} for i, g in enumerate(GIORNI)]}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
               {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in FAQ]}]
    m = lingue.senza_lingue(open(f"{SITE}/tempio-pausania.html", encoding="utf-8").read())
    header = re.search(r"    <header.*?</header>", m, re.S).group(0).replace(' aria-current="page"', "")
    for a, b in ((r"<title>.*?</title>", f"<title>{e(TITOLO)}</title>"),
                 (r'(<meta (?:name="description"|property="og:description") content=")[^"]*"', rf'\g<1>{e(DESC)}"'),
                 (r'(<meta property="og:title" content=")[^"]*"', rf'\g<1>{e(TITOLO)}"'),
                 (r'(<meta property="og:image" content=")[^"]*"', rf'\g<1>{BASE}/img/tempio-drone.jpg"'),
                 (r'(<link rel="canonical" href="|<meta property="og:url" content=")[^"]*"', rf'\g<1>{url}"')):
        m = re.sub(a, b, m, flags=re.S)
    m = re.sub(r'(<script type="application/ld\+json">).*?</script>', lambda x: x.group(1) + json.dumps(ld, ensure_ascii=False) + "</script>", m, count=1, flags=re.S)
    m = m.replace("</head>", f'<style id="itinerario">{CSS}</style>\n</head>', 1)
    giorni = "".join(f'<article class="g-row"><span class="n">{e(n)}</span><div><h3>{e(t)}</h3><p class="km">{e(k)}</p><p class="tx">{e(d)}</p></div></article>' for n, t, k, d in GIORNI)
    prat = "".join(f'<div class="t-row"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in PRATICO)
    faq = "".join(f'<details class="t-faq"><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in FAQ)
    fonti = " · ".join(f'<a href="{u}" rel="noopener">{e(t)}</a>' for t, u in FONTI)
    body = f'''  <section class="t-hero">
    <video autoplay muted loop playsinline preload="metadata" poster="/img/tempio-drone.jpg" aria-label="Il centro storico di Tempio Pausania"><source src="/img/tempio-drone.mp4" type="video/mp4"></video>
{header}
    <div class="t-title">
      <h1 class="t-h1">Cinque giorni in Gallura</h1>
      <p class="t-sub">Borghi, dolmen e mare partendo da Tempio Pausania</p>
      <a class="t-btn" href="/prenota">Verifica disponibilità</a>
    </div>
  </section>
  <section class="t-sec">
    <h2>Una sola base, tutta la Gallura</h2>
    <p class="lead">Niente valigie da rifare ogni giorno. Si dorme nel centro storico di Tempio, tra il Monte Limbara e la costa, e ogni mattina si parte in una direzione diversa.</p>
    <div>{giorni}</div>
  </section>
  <div class="t-band"><section class="t-sec">
    <h2>Informazioni pratiche</h2>
    <div class="t-rows">{prat}</div>
  </section></div>
  <section class="t-sec">
    <h2>Domande frequenti</h2>
    <div class="t-faqs">{faq}</div>
  </section>
  <section class="t-sec t-final">
    <h2>La vostra base a Tempio</h2>
    <p class="lead" style="margin:0;text-align:center">Tre dimore in una residenza del 1930, nel cuore del centro storico. Prenotando qui si prenota direttamente con noi.</p>
    <a class="t-btn" href="/prenota">Verifica disponibilità</a>
    <a href="/tempio-pausania">Cosa vedere a Tempio Pausania</a>
  </section>
  <section class="t-sec t-src"><p>Fonti: {fonti}</p></section>
'''
    a, b = m.index('  <section class="t-hero">'), m.index("  <footer")
    return m[:a] + body + m[b:]

if __name__ == "__main__":
    open(f"{SITE}/{SLUG}.html", "w", encoding="utf-8").write(page())
    subprocess.run([sys.executable, "-B", os.path.join(SITE, "tools", "seo.py")], check=True)
