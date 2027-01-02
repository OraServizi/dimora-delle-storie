"""Orientamento: menu completo, barra che resta in alto, percorso («Home › Alloggi › Loft»), indice delle pagine lunghe e mappa nel piede.

Le voci stanno tutte in MENU: per aggiungere una pagina basta una riga. Viene lanciato da seo.py, prima delle lingue.
«solo_it» segna le pagine che esistono solo in italiano: nelle altre lingue la voce non compare.
Ogni blocco è tra commenti <!--nv:…-->: a ogni giro si toglie e si rimette, quindi si può rilanciare quante volte si vuole.
"""
import html, json, os, re, unicodedata

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.dimoradellestorie.com"
WA = "https://wa.me/393791656864"
e = html.escape
S = True  # solo in italiano

# gruppo: (titolo, pagina principale, [(indirizzo, testo, dettaglio, solo_it)])
MENU = [
    ("Alloggi", "/#dimore", [
        ("/loft-dell-antiquario", "Loft dell'Antiquario", "Ultimo piano, 45 mq, 2 ospiti", 0),
        ("/suite-del-viaggiatore", "Suite del Viaggiatore", "Primo piano, 25 mq, 2 ospiti", 0),
        ("/antica-latteria-1930", "Antica Latteria 1930", "Due livelli, 38 mq, 2 ospiti", 0),
        ("/la-dimora-intera", "La Dimora intera", "Loft e Suite insieme, 4 ospiti", 0),
        ("/la-dimora", "La casa e la sala da tè", "", 0),
    ]),
    ("Tempio e Gallura", "/tempio-pausania", [
        ("/tempio-pausania", "Cosa vedere a Tempio", "", 0),
        ("/storie/spiagge-vicino-a-tempio-pausania", "Le spiagge più vicine", "", S),
        ("/cinque-giorni-in-gallura", "Cinque giorni in Gallura", "", 0),
        ("/storie/tempio-in-un-weekend", "Tempio in un weekend", "", S),
        ("/storie/dove-dormire-a-tempio-pausania", "Dove dormire: zone e prezzi", "", S),
        ("/storie/carnevale-di-tempio-pausania-2027", "Il Carnevale 2027", "", S),
    ]),
    ("Storie", "/storie", [
        ("/storie", "Il Libro delle Storie", "", 0),
        ("/storie/leggenda-dell-antiquario", "La leggenda dell'Antiquario", "", S),
        ("/storie/suppa-cuata-zuppa-gallurese", "La suppa cuata", "", S),
        ("/scrivi-la-tua-storia", "Scrivete la vostra storia", "", S),
    ]),
    ("Prenotare e contatti", "/prenota", [
        ("/prenota", "Verificate le date", "", 0),
        ("/carnevale", "Prenotare per il Carnevale", "", S),
        (WA, "WhatsApp", "", 0),
        ("tel:+393791656864", "+39 379 165 6864", "", 0),
        ("mailto:info@dimoradellestorie.com", "info@dimoradellestorie.com", "", 0),
    ]),
]
BARRA = [("/#dimore", "Alloggi"), ("/tempio-pausania", "Tempio"), ("/storie", "Storie"), ("/#prenota", "Contatti")]
GUIDE = {u for u, *_ in MENU[1][2]}
NOMI = {u: t for _, _, v in MENU for u, t, *_ in v}
CON_INDICE = {"/tempio-pausania", "/storie/natale-a-tempio-pausania"} | {u for u in GUIDE if u.startswith("/storie/")}

TESTI = {  # le voci uguali in tutte le lingue o già tradotte altrove non servono qui
    "en": {"Menu": "Menu", "Alloggi": "Places to stay", "Tempio e Gallura": "Tempio and Gallura", "Storie": "Stories", "Prenotare e contatti": "Booking and contacts",
           "Ultimo piano, 45 mq, 2 ospiti": "Top floor, 45 sqm, 2 guests", "Primo piano, 25 mq, 2 ospiti": "First floor, 25 sqm, 2 guests", "Due livelli, 38 mq, 2 ospiti": "Two levels, 38 sqm, 2 guests",
           "Loft e Suite insieme, 4 ospiti": "Loft and Suite together, 4 guests", "La Dimora intera": "The whole house", "La casa e la sala da tè": "The house and the tea room",
           "Cosa vedere a Tempio": "Things to do in Tempio", "Cinque giorni in Gallura": "Five days in Gallura", "Il Libro delle Storie": "The Book of Stories", "Verificate le date": "Check your dates",
           "In questa pagina": "On this page", "Apri il menu": "Open the menu", "Chiudi": "Close", "Tutte le pagine": "All pages", "Percorso": "Breadcrumb", "Menu del sito": "Site menu", "Contatti": "Contact", "Prenota": "Book"},
    "de": {"Menu": "Menü", "Alloggi": "Unterkünfte", "Tempio e Gallura": "Tempio und Gallura", "Storie": "Geschichten", "Prenotare e contatti": "Buchung und Kontakt",
           "Ultimo piano, 45 mq, 2 ospiti": "Oberstes Geschoss, 45 m², 2 Gäste", "Primo piano, 25 mq, 2 ospiti": "Erster Stock, 25 m², 2 Gäste", "Due livelli, 38 mq, 2 ospiti": "Zwei Ebenen, 38 m², 2 Gäste",
           "Loft e Suite insieme, 4 ospiti": "Loft und Suite zusammen, 4 Gäste", "La Dimora intera": "Das ganze Haus", "La casa e la sala da tè": "Das Haus und der Teesalon",
           "Cosa vedere a Tempio": "Sehenswertes in Tempio", "Cinque giorni in Gallura": "Fünf Tage in der Gallura", "Il Libro delle Storie": "Das Buch der Geschichten", "Verificate le date": "Verfügbarkeit prüfen",
           "In questa pagina": "Auf dieser Seite", "Apri il menu": "Menü öffnen", "Chiudi": "Schließen", "Tutte le pagine": "Alle Seiten", "Percorso": "Navigationspfad", "Menu del sito": "Hauptmenü", "Contatti": "Kontakt", "Prenota": "Buchen"},
    "fr": {"Menu": "Menu", "Alloggi": "Logements", "Tempio e Gallura": "Tempio et la Gallura", "Storie": "Histoires", "Prenotare e contatti": "Réservation et contact",
           "Ultimo piano, 45 mq, 2 ospiti": "Dernier étage, 45 m², 2 personnes", "Primo piano, 25 mq, 2 ospiti": "Premier étage, 25 m², 2 personnes", "Due livelli, 38 mq, 2 ospiti": "Deux niveaux, 38 m², 2 personnes",
           "Loft e Suite insieme, 4 ospiti": "Loft et Suite ensemble, 4 personnes", "La Dimora intera": "La maison entière", "La casa e la sala da tè": "La maison et le salon de thé",
           "Cosa vedere a Tempio": "Que voir à Tempio", "Cinque giorni in Gallura": "Cinq jours en Gallura", "Il Libro delle Storie": "Le Livre des Histoires", "Verificate le date": "Vérifier les dates",
           "In questa pagina": "Sur cette page", "Apri il menu": "Ouvrir le menu", "Chiudi": "Fermer", "Tutte le pagine": "Toutes les pages", "Percorso": "Fil d'Ariane", "Menu del sito": "Menu du site", "Contatti": "Contact", "Prenota": "Réserver"},
    "es": {"Menu": "Menú", "Alloggi": "Alojamientos", "Tempio e Gallura": "Tempio y Gallura", "Storie": "Historias", "Prenotare e contatti": "Reservas y contacto",
           "Ultimo piano, 45 mq, 2 ospiti": "Última planta, 45 m², 2 personas", "Primo piano, 25 mq, 2 ospiti": "Primera planta, 25 m², 2 personas", "Due livelli, 38 mq, 2 ospiti": "Dos niveles, 38 m², 2 personas",
           "Loft e Suite insieme, 4 ospiti": "Loft y Suite juntos, 4 personas", "La Dimora intera": "La casa entera", "La casa e la sala da tè": "La casa y el salón de té",
           "Cosa vedere a Tempio": "Qué ver en Tempio", "Cinque giorni in Gallura": "Cinco días en Gallura", "Il Libro delle Storie": "El Libro de las Historias", "Verificate le date": "Comprobar fechas",
           "In questa pagina": "En esta página", "Apri il menu": "Abrir el menú", "Chiudi": "Cerrar", "Tutte le pagine": "Todas las páginas", "Percorso": "Ruta de navegación", "Menu del sito": "Menú del sitio", "Contatti": "Contacto", "Prenota": "Reservar"},
}
UGUALI = ["WhatsApp", "+39 379 165 6864", "info@dimoradellestorie.com", "Home", "Tempio"]

def testi(lingua): return {**{u: u for u in UGUALI}, **TESTI[lingua]}

CSS = """<style>
.topnav .nv-m,.nv-b button{display:inline-flex;align-items:center;gap:10px;min-height:44px;margin:-10px 0;padding:0;border:0;background:none;color:#E2B76A;font:inherit;letter-spacing:inherit;text-transform:inherit;cursor:pointer}
.nv-m i,.nv-b i{display:block;width:17px;height:11px;border:solid currentColor;border-width:1.5px 0;box-sizing:border-box;position:relative}.nv-m i::after,.nv-b i::after{content:"";position:absolute;left:0;right:0;top:3.25px;height:1.5px;background:currentColor}
.topnav a{display:inline-flex;align-items:center;min-height:44px;margin:-10px 0}
.topnav a[aria-current]::after{bottom:7px}
#nv-d{width:100%;max-width:none;max-height:100dvh;margin:0;padding:0;border:0;border-bottom:1px solid rgba(226,183,106,.35);background:#0B1030;color:#EFE8DC;overflow:auto;overscroll-behavior:contain;text-transform:none}
#nv-d::backdrop{background:rgba(5,7,20,.72)}
#nv-d .su{position:sticky;top:0;display:flex;justify-content:space-between;align-items:center;padding:14px clamp(20px,4.5vw,64px);background:#0B1030;z-index:1}
#nv-d .su strong{font-family:'Bodoni Moda',Georgia,serif;font-variation-settings:'opsz' 11;font-weight:400;font-size:19px}
#nv-d .su button{min-height:44px;padding:0 20px;border:1px solid rgba(239,232,220,.3);border-radius:999px;background:none;color:#EFE8DC;font:400 15px 'Inter',system-ui,sans-serif;cursor:pointer}#nv-d .su button:hover{color:#E2B76A;border-color:#E2B76A}
.nv-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:36px clamp(24px,3vw,48px)}
#nv-d .nv-g{padding:14px clamp(20px,4.5vw,64px) 44px}
.nv-g h2{margin:0 0 8px!important;font-family:'Bodoni Moda',Georgia,serif!important;font-variation-settings:'opsz' 11;font-weight:400!important;font-size:18px!important;line-height:1.3!important;letter-spacing:.03em!important;text-transform:none!important;color:#E2B76A!important}
.nv-g ul{list-style:none;margin:0;padding:0}.nv-g li{margin:0}
.nv-g a{display:flex;flex-direction:column;justify-content:center;min-height:44px;padding:5px 0;box-sizing:border-box;font:400 16px/1.35 'Inter',system-ui,sans-serif;letter-spacing:0;text-transform:none;color:#EFE8DC;text-decoration:none;overflow-wrap:anywhere}
.nv-g a small{font-size:14px;color:rgba(239,232,220,.72)}.nv-g a:hover{color:#E2B76A}.nv-g a[aria-current]{color:#E2B76A}
@media (max-width:1000px){.nv-g{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:620px){.nv-g{grid-template-columns:1fr;gap:26px}}
.nv-b{position:fixed;inset:0 0 auto;z-index:90;display:flex;align-items:center;justify-content:space-between;gap:16px;padding:6px clamp(20px,4.5vw,64px);background:rgba(11,16,48,.96);border-bottom:1px solid rgba(239,232,220,.14);visibility:hidden;transform:translateY(-100%);transition:transform .25s,visibility .25s;font:400 15px 'Inter',system-ui,sans-serif}
.nv-b.su{visibility:visible;transform:none}.nv-b img{display:block;height:38px;width:auto}.nv-b>a:first-child{display:flex;align-items:center;min-height:44px}.nv-b button{margin:0;padding:0 10px;color:#EFE8DC}.nv-b button:hover{color:#E2B76A}
.nv-b .nv-p{display:inline-flex;align-items:center;min-height:44px;padding:0 24px;border-radius:999px;background:#D4A65A;color:#0F111A;font-weight:500;text-decoration:none}.nv-b .nv-p:hover{background:#E2B76A}
.nv-c{position:relative;z-index:2;padding:0 clamp(20px,4.5vw,64px)}.nv-c ol{list-style:none;display:flex;flex-wrap:wrap;margin:0;padding:0;font:400 14px/1.4 'Inter',system-ui,sans-serif;letter-spacing:0;text-transform:none;color:#EFE8DC;text-shadow:0 1px 6px #080a18,0 0 2px #080a18}
.nv-c li{display:inline-flex;align-items:center;min-height:32px;margin:0}.nv-c li+li::before{content:"›";margin:0 9px;color:#E2B76A}.nv-c a{display:inline-flex;align-items:center;min-height:32px;color:inherit;text-decoration:none}.nv-c a:hover{color:#E2B76A}
.nv-i{max-width:720px;margin:0 0 44px;border-block:1px solid rgba(226,183,106,.35);text-transform:none}.nv-i summary{display:flex;align-items:center;justify-content:space-between;min-height:52px;cursor:pointer;list-style:none;color:#E2B76A;font:400 16px 'Inter',system-ui,sans-serif;letter-spacing:0}.nv-i summary::-webkit-details-marker{display:none}.nv-i summary::after{content:"+";font-size:22px}.nv-i[open] summary::after{content:"–"}
.nv-i ul{list-style:none;margin:0!important;padding:0 0 14px!important}.nv-i li{margin:0!important}.nv-i a{display:flex;align-items:center;min-height:44px;font:400 16px/1.4 'Inter',system-ui,sans-serif;letter-spacing:0;color:#EFE8DC!important;text-decoration:none}.nv-i a:hover{color:#E2B76A!important}
@media (min-width:700px){.nv-i ul{columns:2;column-gap:36px}.nv-i li{break-inside:avoid}}
.nv-f{grid-column:1/-1;padding-bottom:36px;border-bottom:1px solid rgba(239,232,220,.12)}
#nv-d *,.nv-b *,.nv-c *,.nv-i *,.nv-f *{text-transform:none!important}
.t-hero .topnav,.t-hero .lingua summary{background:rgba(11,16,48,.72)!important}
:target{scroll-margin-top:76px}h2[id],section[id]{scroll-margin-top:76px}
@media (max-width:700px){.topnav{width:100%;box-sizing:border-box;justify-content:space-between!important}.topnav a[href$="#prenota"]{display:none}}
@media (min-width:701px) and (max-width:900px){.brand b{display:none}.topnav{gap:16px!important;padding-inline:18px!important}.topnav a[href$="#prenota"]{display:none}header:has(.topnav){gap:12px!important}}
@media (prefers-reduced-motion:reduce){.nv-b{transition:none}}
</style>"""

JS = """<script>(()=>{const d=document.getElementById('nv-d'),b=document.querySelector('.nv-b');if(!d)return;
document.querySelectorAll('[data-nv]').forEach(x=>x.onclick=()=>{d.showModal();document.documentElement.style.overflow='hidden';d.scrollTop=0});
d.addEventListener('close',()=>document.documentElement.style.overflow='');
d.addEventListener('click',e=>{if(e.target===d||e.target.closest('a,.chiudi'))d.close()});
const g=()=>{const s=scrollY>420;b.classList.toggle('su',s)};addEventListener('scroll',g,{passive:true});g();
if(innerWidth>=700)document.querySelectorAll('.nv-i').forEach(x=>x.open=true)})()</script>"""

def blocco(nome, x): return f"<!--nv:{nome}-->{x}<!--/nv:{nome}-->"
def solo(x, it): return f"<!--soloit-->{x}<!--/soloit-->" if it else x
def togli(s):
    s = re.sub(r"<!--nv:(\w+)-->.*?<!--/nv:\1-->\n?", "", s, flags=re.S)
    return re.sub(r'(<h2) id="nv-[^"]*"', r"\1", s)
def senza_solo_it(s): return re.sub(r"<!--soloit-->.*?<!--/soloit-->", "", s, flags=re.S)

def gruppi(qui):
    def voce(u, t, d, it):
        cur = ' aria-current="page"' if u == qui else ""
        return solo(f'<li><a href="{u}"{cur}>{e(t, quote=False)}' + (f"<small>{e(d)}</small>" if d else "") + "</a></li>", it)
    return '<div class="nv-g">' + "".join(f"<div><h2>{e(t)}</h2><ul>" + "".join(voce(*x) for x in v) + "</ul></div>" for t, _, v in MENU) + "</div>"

def percorso(qui, titolo):
    if qui in GUIDE and qui != "/tempio-pausania": su = ("/tempio-pausania", "Tempio e Gallura")
    elif qui.startswith("/storie/") or qui == "/scrivi-la-tua-storia": su = ("/storie", "Storie")
    elif qui in {u for u, *_ in MENU[0][2]}: su = ("/#dimore", "Alloggi")
    else: su = None
    passi = [("/", "Home")] + ([su] if su else []) + [(qui, "Prenota" if qui == "/prenota" else NOMI.get(qui, titolo))]
    li = "".join(f'<li><a href="{u}">{e(t, quote=False)}</a></li>' for u, t in passi[:-1]) + f'<li aria-current="page"><span>{e(passi[-1][1], quote=False)}</span></li>'
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": t, "item": BASE + u} for i, (u, t) in enumerate(passi)]}
    return f'<nav class="nv-c" aria-label="Percorso"><ol>{li}</ol></nav><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'

def ancora(t):
    t = unicodedata.normalize("NFKD", html.unescape(re.sub("<.*?>", "", t))).encode("ascii", "ignore").decode().lower()
    return "nv-" + re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:50]

def indice(s):
    a = s.find("</header>"); z = s.find("<footer"); voci = []
    def h(m):
        if "Continua il viaggio" in m.group(2): return m.group(0)
        i = ancora(m.group(2)); voci.append((i, m.group(2))); return f'<h2 id="{i}"{m.group(1)}>{m.group(2)}</h2>'
    corpo = re.sub(r"<h2([^>]*)>(.*?)</h2>", h, s[a:z], flags=re.S)
    x = blocco("indice", '<details class="nv-i"><summary>In questa pagina</summary><ul>' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in voci) + "</ul></details>")
    return s[:a] + re.sub(r'(?=<h2 id="nv-)', lambda m: x, corpo, count=1) + s[z:]

def applica(s, p):
    s = togli(s)
    qui = "/" if p == "index.html" else "/" + p[:-5]
    titolo = html.unescape(re.sub(r"<.*?>", " ", re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1))).strip()
    sez = "/#dimore" if qui in {u for u, *_ in MENU[0][2]} else "/tempio-pausania" if qui in GUIDE else "/storie" if qui.startswith("/storie") else ""
    barra = '<button class="nv-m" type="button" data-nv aria-haspopup="dialog" aria-label="Apri il menu"><i></i><span>Menu</span></button>' + "".join(
        f'<a href="{u}" style="text-decoration: none"{" aria-current=" + chr(34) + "true" + chr(34) if u == sez else ""}>{t}</a>' for u, t in BARRA)
    if qui == "/": barra = barra.replace('"/#', '"#')
    s, n = re.subn(r'(<nav class="topnav"[^>]*>).*?(</nav>)', lambda m: m.group(1) + barra + m.group(2), s, count=1, flags=re.S); assert n == 1, p
    if qui != "/": s = s.replace("</header>", "</header>" + blocco("percorso", percorso(qui, titolo)), 1)
    if qui in CON_INDICE: s = indice(s)
    s = re.sub(r"(<footer[^>]*>)", lambda m: m.group(1) + blocco("mappa", f'<nav class="nv-f" aria-label="Tutte le pagine">{gruppi(qui)}</nav>'), s, count=1)
    pulsante = "" if qui == "/prenota" else '<a class="nv-p" href="/prenota">Prenota</a>'
    fisso = (f'<div class="nv-b"><a href="/" aria-label="Dimora delle Storie — torna alla home"><img src="/img/logo-icona.svg" alt=""></a>'
             f'<button type="button" data-nv aria-haspopup="dialog" aria-label="Apri il menu"><i></i><span>Menu</span></button>{pulsante}</div>'
             f'<dialog id="nv-d" aria-label="Menu del sito"><div class="su"><strong>Dimora delle Storie</strong><button class="chiudi" type="button">Chiudi</button></div>{gruppi(qui)}</dialog>{JS}')
    s = s.replace("</body>", blocco("menu", fisso) + "</body>", 1)
    return s.replace("</head>", blocco("stile", CSS) + "\n</head>", 1)
