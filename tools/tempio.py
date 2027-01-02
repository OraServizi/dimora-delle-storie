#!/usr/bin/env python3
"""Genera /tempio-pausania: video del drone (in arrivo) + guida della città."""
import os, sys, json, io, contextlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import storie as S  # riusa testa, menu, piede e stili

SITE, BASE, e, SERIF = S.SITE, S.BASE, S.e, S.SERIF
VIDEO = "/img/tempio-drone.mp4"           # da caricare quando arriva il file
HAS_VIDEO = os.path.exists(SITE + VIDEO)

VEDERE = [
    ("La Cattedrale di San Pietro", "Interamente in blocchi di granito, è il cuore religioso della città. Nata all'inizio del Duecento, fu ampliata e rifatta tra il 1832 e il 1839, quando venne riconsacrata. Dentro, altari e pulpito in marmo in stile barocco genovese. Si affaccia su piazza San Pietro, a pochi minuti a piedi dalla Dimora."),
    ("L'Oratorio del Rosario", "Proprio di fronte alla Cattedrale, con la facciata di granito, eretto probabilmente tra il XIII e il XIV secolo. Secondo la tradizione sorge dove in età romana c'era un tempio dedicato a Castore e Polluce: una delle ipotesi sull'origine del nome della città."),
    ("La chiesa di Santa Croce", "Accanto alla Cattedrale, di origine duecentesca: con lei e con l'Oratorio forma il principale complesso religioso di Tempio, tutto raccolto intorno alla stessa piazza. A dicembre la sua facciata si accende con il videomapping di Natale."),
    ("La chiesa del Purgatorio", "Nella piccola piazza omonima, è legata a una storia di sangue e di penitenza: secondo la tradizione la fece costruire nel Seicento un nobile della famiglia Misorro per espiare le sue colpe. Le sue iniziali, si racconta, sono ancora incise nella pietra."),
    ("San Francesco e Nostra Signora del Pilar", "La chiesa e il convento di San Francesco (1543-48) sono considerati la prima testimonianza rinascimentale della Sardegna. Poco lontano, la chiesa del Pilar, del Seicento, ha invece un'aria tutta spagnola."),
    ("Piazza Gallura e il Palazzo Pes di Villamarina", "La piazza del Municipio, dove un tempo sorgeva il convento delle Cappuccine, è il salotto della città. Vi si affaccia il palazzo settecentesco dei marchesi Pes di Villamarina, oggi sede della Curia e del Museum Templense, il museo diocesano."),
    ("La casa di Nino di Gallura", "Nella via che porta il suo nome, i resti di una residenza medievale che la tradizione attribuisce a Nino Visconti, giudice di Gallura nel Duecento e amico di Dante, che lo incontra nell'VIII canto del Purgatorio: «giudice Nin gentil»."),
    ("Il Teatro del Carmine", "Il piccolo, elegante teatro cittadino in stile liberty, costruito alla fine degli anni Venti. Sulla stessa piazza, nell'ex collegio degli Scolopi, il museo dedicato al tenore tempiese Bernardo De Muro (1881-1955), a ingresso libero."),
    ("Piazza Faber", "Dedicata a Fabrizio De André, che visse a lungo nella campagna di Tempio, alla tenuta dell'Agnata. L'installazione colorata della piazza è stata progettata insieme a Renzo Piano, suo amico."),
    ("La stazione e le tele di Giuseppe Biasi", "La stazione ferroviaria, costruita tra il 1929 e il 1931, è uno degli edifici più curiosi della città: nella sala d'aspetto, rivestita in legno, erano state collocate le tele di Giuseppe Biasi, il maggiore pittore sardo del Novecento, con scene di vita di paese. Da qui parte il Trenino Verde per Palau."),
    ("Le Fonti di Rinaggiu e il Parco delle Rimembranze", "In fondo al viale alberato di Fonte Nuova, una passeggiata di pochi minuti: le sorgenti di acqua oligominerale, note già in epoca romana, hanno reso Tempio famosa per le sue acque. Lungo la strada, il Parco delle Rimembranze: ogni leccio ricorda un tempiese caduto nella Grande Guerra."),
    ("I palazzi di granito", "Facciate in blocchi di pietra grigia e strade lastricate: per questo Tempio è la «Città di pietra». Al tramonto, con i lampioni accesi, la pietra prende un colore caldo. La Dimora stessa è un palazzetto di granito del 1930."),
]
DINTORNI = [
    ("Il Nuraghe Majori", "A circa 2 km dalla città, lungo la statale per Palau, in mezzo a un bosco di sughere e lecci: è il nuraghe meglio conservato di Tempio, abitato tra il 1400 e il 900 a.C. Da metà aprile a ottobre, nella sala più grande, vive una colonia di minuscoli pipistrelli; dalla terrazza del bastione si abbraccia tutta la valle (ingresso a pagamento)."),
    ("Monte Limbara", "Alle spalle della città. La cima di Punta Balistreri arriva a 1.359 metri; il sentiero «la sommità», lungo 12 km, attraversa i boschi e il giardino del Pavari. D'estate, lungo il Rio Pisciaroni, ci sono le piscine naturali; d'inverno, a volte, la neve sulle creste."),
    ("Monte Pulchiana", "Un grande inselberg di granito che si alza isolato nella campagna: monumento naturale, uno dei paesaggi più fotografati della Gallura."),
    ("Il mare della Gallura", "Badesi e Isola Rossa sono a circa 35 chilometri, Vignola Mare a 43, Palau e Santa Teresa Gallura entro un'ora d'auto: la mattina si sceglie la costa, la sera si torna al fresco della collina.", "/storie/spiagge-vicino-a-tempio-pausania", "Le spiagge più vicine →"),
    ("Carrasciali Timpiesu", "A febbraio il Carnevale storico tempiese, con i carri allegorici e il processo a Re Giorgio, riempie le piazze del centro: ogni anno conta circa centomila presenze.", "/carnevale", "Dormire al Carnevale →"),
]
QUANDO = [
    ("Inverno", "A dicembre le luci e il mercatino di Natale sul granito; a febbraio il Carnevale. Aria fresca di collina e sere da passare al caldo, con una tazza di tè."),
    ("Primavera", "La stagione migliore per camminare: le giornate si allungano, i sentieri del Limbara sono verdi e il centro è tranquillo, prima della folla estiva della costa."),
    ("Estate", "A 566 metri di quota, Tempio è più fresca della costa: di giorno il mare, la sera il centro. A metà luglio, il festival internazionale del folklore."),
    ("Autunno", "Giornate ancora miti, la vendemmia nelle vigne della Gallura e i boschi del Limbara senza caldo: il periodo più quieto dell'anno."),
]
GIRO = [
    ("Mattina", "Dalla Dimora, in piazza Eleonora d'Arborea, si sale a piazza San Pietro: Cattedrale, Oratorio del Rosario e Santa Croce. Poi la chiesa del Purgatorio, la casa di Nino di Gallura e le vie lastricate fino a piazza Gallura."),
    ("Pranzo", "Suppa cuata e Vermentino in uno dei locali del centro."),
    ("Pomeriggio", "Teatro del Carmine e museo Bernardo De Muro, poi piazza Faber e la passeggiata nel viale di Fonte Nuova, tra i lecci del Parco delle Rimembranze, fino alle Fonti di Rinaggiu."),
    ("Sera", "Il centro con le luci sul granito e, per chiudere, una tazza di tè nella sala del pianoforte della Dimora."),
]
FAQ = [
    ("Cosa vedere a Tempio Pausania in un giorno?", "La Cattedrale di San Pietro con l'Oratorio del Rosario e Santa Croce, la chiesa del Purgatorio, piazza Gallura, il Teatro del Carmine, piazza Faber e, nel pomeriggio, la passeggiata fino alle Fonti di Rinaggiu. Con l'auto, a pochi minuti, c'è anche il Nuraghe Majori."),
    ("Quanto tempo serve per visitare Tempio Pausania?", "Il centro storico si vede bene in una giornata a piedi. Con due o tre notti si aggiungono il Nuraghe Majori, il Monte Limbara e una giornata al mare."),
    ("Il centro storico si gira a piedi?", "Sì: le chiese, i palazzi di granito, il Teatro del Carmine e piazza Faber sono a pochi minuti l'uno dall'altro. Anche le Fonti di Rinaggiu si raggiungono a piedi lungo il viale di Fonte Nuova."),
    ("Quando andare a Tempio Pausania?", "In ogni stagione: a febbraio per il Carnevale, a dicembre per le luci di Natale, in primavera e in autunno per camminare sul Limbara. D'estate è una base più fresca della costa."),
    ("Cosa si mangia a Tempio Pausania?", "La suppa cuata, il piatto simbolo della Gallura: pane raffermo, formaggio e brodo di pecora, a strati e cotti al forno. Da accompagnare con un bicchiere di Vermentino di Gallura; a Natale, i papassini con l'uva passa e le mandorle."),
    ("Quanto dista il mare da Tempio Pausania?", "Le spiagge più vicine, Badesi e Isola Rossa, sono a circa 35 chilometri, 35-40 minuti in auto. Vignola Mare è a 43 chilometri, circa 45 minuti. Palau, Porto Pollo e Santa Teresa Gallura si raggiungono entro un'ora."),
    ("Dove dormire per visitare Tempio?", "Nel centro storico, per avere tutto a piedi. La Dimora delle Storie è in piazza Eleonora d'Arborea, con tre dimore per due persone ciascuna, o quattro con la Dimora intera."),
]
FONTI = [
    ("Sardegna Turismo — Tempio Pausania", "https://www.sardegnaturismo.it/it/esplora/tempio-pausania"),
    ("Sardegna Turismo — Cattedrale di San Pietro", "https://sardegnaturismo.it/en/node/14982"),
    ("Sardegna Turismo — Nuraghe Majori", "https://sardegnaturismo.it/en/explore/nuraghe-majori"),
    ("Sardegna Cultura — Museo Bernardo De Muro", "https://www.sardegnacultura.it/en/articles/tempio-pausania-museo-bernardo-de-muro"),
    ("Italia.it — Tempio Pausania", "https://www.italia.it/it/sardegna/tempio-pausania"),
    ("Idese, Ministero della Cultura — Tempio Pausania", "https://idese.cultura.gov.it/en/comune/tempio-pausania/"),
    ("Wikivoyage — Tempio Pausania", "https://it.wikivoyage.org/wiki/Tempio_Pausania"),
    ("Sardegna Cultura — La stazione ferroviaria di Tempio", "https://www.sardegnacultura.it/en/articles/tempio-pausania-stazione-ferroviaria"),
    ("FAI — Stazione di Tempio Pausania e Trenino Verde", "https://fondoambiente.it/luoghi/stazione-ferroviaria-e-sala-d-aspetto-con-officina"),
]
ARRIVO = [
    ("In aereo", "Olbia Costa Smeralda è l'aeroporto più vicino, a circa 50 km (poco meno di un'ora in auto). Alghero è a circa 100 km."),
    ("In nave", "I porti di Olbia e Golfo Aranci sono a meno di un'ora di strada."),
    ("In autobus", "La linea ARST 602 collega Olbia e Tempio in circa un'ora e venti: verificate gli orari sul sito ARST."),
]

CSS = '''
@media (max-width:440px){.topnav{gap:16px!important;padding:10px 16px!important;font-size:12px!important}}
.t-hero{position:relative;min-height:100svh;overflow:hidden;display:flex;flex-direction:column}
.t-hero video,.t-hero .t-ph{z-index:0;position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.t-ph{background:radial-gradient(60% 50% at 50% 45%,rgba(150,170,240,.16),rgba(0,0,0,0) 70%)}
.t-hero::after{content:"";z-index:0;position:absolute;inset:0;background:radial-gradient(60% 38% at 50% 62%,rgba(8,10,24,.55),rgba(8,10,24,0) 75%),linear-gradient(180deg,rgba(8,10,24,.6) 0%,rgba(8,10,24,.15) 30%,rgba(8,10,24,.4) 65%,rgba(11,14,34,.95) 100%);pointer-events:none}
.t-hero .t-h1,.t-hero .t-sub,.t-hero .t-k{text-shadow:0 2px 24px rgba(0,0,0,.55)}
.t-hero>*{position:relative;z-index:1}
.t-title{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;text-align:center;gap:16px;padding:0 20px 14vh}
.t-k{font-size:11px;letter-spacing:.32em;text-transform:uppercase;color:#8FA2E6}
.t-h1{margin:0;'''+SERIF+''';font-weight:400;font-size:clamp(30px,5.4vw,78px);line-height:1.1;letter-spacing:.1em;text-transform:uppercase;font-variation-settings:'opsz' 11;text-shadow:0 4px 40px rgba(0,0,0,.6)}
.t-sub{margin:0;'''+SERIF+''';font-style:italic;text-transform:uppercase;letter-spacing:.12em;font-size:clamp(12px,1.2vw,15px);color:rgba(239,232,220,.8);font-variation-settings:'opsz' 11}
.t-soon{font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:rgba(239,232,220,.5);border:1px solid rgba(239,232,220,.18);border-radius:999px;padding:8px 16px}
.t-scroll{width:1px;height:64px;background:linear-gradient(#E2B76A,rgba(226,183,106,0));margin-top:20px;animation:tScroll 2.4s ease-in-out infinite}
@keyframes tScroll{0%{transform:scaleY(0);transform-origin:top}50%{transform:scaleY(1);transform-origin:top}51%{transform-origin:bottom}100%{transform:scaleY(0);transform-origin:bottom}}
.t-sec{padding:clamp(80px,11vw,150px) clamp(20px,4.5vw,64px);max-width:1240px;margin:0 auto}
.t-sec h2{margin:0 0 14px;'''+SERIF+''';font-weight:400;font-size:clamp(22px,2.6vw,36px);letter-spacing:.09em;text-transform:uppercase;line-height:1.2;font-variation-settings:'opsz' 11}
.t-sec .lead{margin:0 0 48px;max-width:62ch;font-size:17px;line-height:1.8;color:rgba(239,232,220,.78)}
.t-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:1px;background:rgba(239,232,220,.12);border:1px solid rgba(239,232,220,.12)}
.t-card{background:rgba(9,12,32,.72);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);padding:34px 30px;display:flex;flex-direction:column;gap:12px;transition:background .5s}
.t-card:hover{background:rgba(18,27,82,.78)}
.t-card .n{'''+SERIF+''';color:#E2B76A;font-size:14px;letter-spacing:.1em}
.t-card h3{margin:0;'''+SERIF+''';font-weight:400;font-size:19px;letter-spacing:.08em;text-transform:uppercase;font-variation-settings:'opsz' 11}
.t-card p{margin:0;font-size:15px;line-height:1.75;color:rgba(239,232,220,.74)}
.t-card .t-more{margin-top:auto;padding-top:6px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#E2B76A;text-decoration:none}
.t-band{background:linear-gradient(180deg,rgba(6,8,22,0),rgba(6,8,22,.75) 18%,rgba(6,8,22,.75) 82%,rgba(6,8,22,0))}
.t-rows{display:flex;flex-direction:column}
.t-row{display:grid;grid-template-columns:minmax(140px,220px) 1fr;gap:24px;padding:26px 0;border-top:1px solid rgba(239,232,220,.14)}
.t-row h3{margin:0;'''+SERIF+''';font-weight:400;font-size:16px;letter-spacing:.12em;text-transform:uppercase;color:#E2B76A}
.t-row p{margin:0;font-size:16px;line-height:1.75;color:rgba(239,232,220,.8)}
@media (max-width:600px){.t-row{grid-template-columns:1fr;gap:8px}}
.t-story{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(380px,100%),1fr));gap:40px;align-items:center}
.t-story a.card{display:block;text-decoration:none;padding:34px;border:1px solid rgba(226,183,106,.35);background:rgba(9,12,32,.7);border-radius:3px}
.t-story a.card span{font-size:11px;letter-spacing:.26em;text-transform:uppercase;color:#8FA2E6}
.t-story a.card strong{display:block;margin:12px 0;'''+SERIF+''';font-weight:400;font-size:22px;letter-spacing:.08em;text-transform:uppercase;font-variation-settings:'opsz' 11}
.t-story a.card em{font-style:normal;font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:#E2B76A}
.t-cards{display:flex;flex-direction:column;gap:14px}
.t-faqs{display:flex;flex-direction:column;border-top:1px solid rgba(239,232,220,.14)}
.t-faq{border-bottom:1px solid rgba(239,232,220,.14);padding:4px 0}
.t-faq summary{cursor:pointer;list-style:none;padding:20px 32px 20px 0;position:relative;'''+SERIF+''';font-size:16px;letter-spacing:.08em;text-transform:uppercase;font-variation-settings:'opsz' 11;min-height:44px;box-sizing:border-box}
.t-faq summary::-webkit-details-marker{display:none}
.t-faq summary::after{content:"+";position:absolute;right:4px;top:16px;color:#E2B76A;font-size:22px}
.t-faq[open] summary::after{content:"–"}
.t-faq p{margin:0 0 22px;max-width:70ch;font-size:16px;line-height:1.75;color:rgba(239,232,220,.8)}
.t-final{text-align:center;display:flex;flex-direction:column;align-items:center;gap:22px}
.t-final .frame{width:min(860px,100%);aspect-ratio:16/9;border:1px solid rgba(226,183,106,.4);outline:1px solid rgba(226,183,106,.15);outline-offset:8px;display:grid;place-items:center;
 background:linear-gradient(rgba(6,8,22,.55),rgba(6,8,22,.55)),url(/img/loft.jpg) center/cover}
.t-final .frame span{font-size:11px;letter-spacing:.26em;text-transform:uppercase;color:rgba(239,232,220,.75)}
.t-btn{text-decoration:none;background:#D4A65A;color:#0F111A!important;border-radius:999px;padding:18px 34px;font-size:13px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;min-height:44px;box-sizing:border-box;display:inline-flex;align-items:center}
.t-src{font-size:13px;line-height:1.7;color:rgba(239,232,220,.55);padding-top:0!important}
.t-src a{color:rgba(239,232,220,.7)}
@media (prefers-reduced-motion:reduce){.t-scroll{animation:none}}
'''

def page():
    title = "Cosa vedere a Tempio Pausania: centro storico e dintorni"
    desc = "Cosa vedere a Tempio Pausania, la Città di pietra ai piedi del Limbara: il centro storico a piedi, i dintorni, quando andare, come arrivare e dove dormire."
    ld = {"@context": "https://schema.org", "@type": "TouristDestination", "name": "Tempio Pausania",
          "url": f"{BASE}/tempio-pausania", "description": desc,
          "touristType": ["Cultura", "Natura", "Enogastronomia"],
          "includesAttraction": [{"@type": "TouristAttraction", "name": n} for n, *_ in VEDERE[:12]] + [{"@type": "TouristAttraction", "name": n} for n, *_ in DINTORNI[:3]]}
    ld = [ld, {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
          {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in FAQ]}]
    h = S.head(title, desc, f"{BASE}/tempio-pausania", "/img/loft.jpg", ld)
    h += f"<style>{CSS}</style>\n"
    if HAS_VIDEO:
        media = f'<video autoplay muted loop playsinline preload="metadata" poster="/img/tempio-drone.jpg" aria-label="Il centro storico di Tempio Pausania"><source src="{VIDEO}" type="video/mp4"></video>'
        soon = ""
    else:
        media = '<div class="t-ph" aria-hidden="true"></div>'
        soon = '<span class="t-soon">Il video del centro storico dal drone arriva presto</span>'
    def link(x):
        return f'<a class="t-more" href="{x[2]}">{e(x[3])}</a>' if len(x) > 2 else ""
    cards = "".join(f'<article class="t-card"><span class="n">{i+1:02d}</span><h3>{e(x[0])}</h3><p>{e(x[1])}</p>{link(x)}</article>' for i, x in enumerate(VEDERE))
    dint = "".join(f'<article class="t-card"><h3>{e(x[0])}</h3><p>{e(x[1])}</p>{link(x)}</article>' for x in DINTORNI)
    quando = "".join(f'<div class="t-row"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in QUANDO)
    arr = "".join(f'<div class="t-row"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in ARRIVO)
    giro = "".join(f'<div class="t-row"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in GIRO)
    faq = "".join(f'<details class="t-faq"><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in FAQ)
    leggi = [a for a in S.ARTICOLI if a["slug"] in ("dove-dormire-a-tempio-pausania", "spiagge-vicino-a-tempio-pausania", "carnevale-di-tempio-pausania-2027", "tempio-in-un-weekend", "suppa-cuata-zuppa-gallurese")]
    storie = "".join(f'<a class="card" href="/storie/{a["slug"]}"><span>Il Libro delle Storie</span><strong>{e(a["titolo"])}</strong><em>Leggi la storia →</em></a>' for a in leggi)
    fonti = " · ".join(f'<a href="{u}" rel="noopener">{e(t)}</a>' for t, u in FONTI)
    body = f'''  <section class="t-hero">
    {media}
{S.header_html()}
    <div class="t-title">
      <span class="t-k">Gallura · Sardegna</span>
      <h1 class="t-h1">Cosa vedere a Tempio Pausania</h1>
      <p class="t-sub">La Città di pietra ai piedi del Limbara</p>
      {soon}
      <span class="t-scroll" aria-hidden="true"></span>
    </div>
  </section>
  <section class="t-sec">
    <h2>Il centro storico: i luoghi da non perdere</h2>
    <p class="lead">Tempio sorge su un altopiano di granito a circa 566 metri, ai piedi del Monte Limbara, e conta circa 14 mila abitanti. Il centro storico si gira tutto a piedi partendo dalla Dimora, in piazza Eleonora d'Arborea: chiese medievali, palazzi nobiliari, piazze e fontane, quasi tutto a pochi minuti l'uno dall'altro.</p>
    <div class="t-grid">{cards}</div>
  </section>
  <div class="t-band"><section class="t-sec" id="dintorni">
    <h2>Nei dintorni: nuraghi, Limbara e mare</h2>
    <p class="lead">Tra montagna e mare: una base tranquilla per scoprire tutta la Gallura.</p>
    <div class="t-grid">{dint}</div>
    <p style="margin:36px 0 0"><a href="/cinque-giorni-in-gallura">Cinque giorni in Gallura: l'itinerario →</a></p>
  </section></div>
  <section class="t-sec">
    <h2>Un giorno a piedi nel centro</h2>
    <p class="lead">Un itinerario semplice per vedere il meglio della Città di pietra senza mai prendere l'auto.</p>
    <div class="t-rows">{giro}</div>
  </section>
  <section class="t-sec" id="quando">
    <h2>Quando andare</h2>
    <p class="lead">Tempio non ha una sola stagione: ognuna ha la sua ragione per venire.</p>
    <div class="t-rows">{quando}</div>
  </section>
  <section class="t-sec">
    <h2>Come arrivare</h2>
    <div class="t-rows">{arr}</div>
  </section>
  <section class="t-sec t-story">
    <div><h2>Dal Libro delle Storie</h2><p class="lead" style="margin:0">Le storie di Tempio, dei suoi personaggi e della Gallura, da sfogliare come un libro antico.</p></div>
    <div class="t-cards">{storie}</div>
  </section>
  <section class="t-sec">
    <h2>Domande frequenti</h2>
    <div class="t-faqs">{faq}</div>
  </section>
  <section class="t-sec t-final">
    <h2>Dalla città alla Dimora</h2>
    <div class="frame" aria-hidden="true"><span>Dal cielo della Gallura fino alla vostra stanza · video in arrivo</span></div>
    <p class="lead" style="margin:8px 0 0;text-align:center">Tre dimore in una residenza del 1930, nel cuore del centro storico.</p>
    <a class="t-btn" href="/prenota">Verifica disponibilità</a>
  </section>
  <section class="t-sec t-src"><p>Fonti: {fonti}</p></section>
'''
    return S.absolutize(h + S.BODY_OPEN + body + S.FOOT)

open(f"{SITE}/tempio-pausania.html", "w", encoding="utf-8").write(page())
print("tempio-pausania.html", "video:" , HAS_VIDEO)

import subprocess as _sp; os.environ.get("SALTA_SEO") or _sp.run([sys.executable, "-B", os.path.join(SITE, "tools", "seo.py")], check=True, stdout=_sp.DEVNULL)  # ultimo passaggio SEO
