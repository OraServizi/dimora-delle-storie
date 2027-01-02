#!/usr/bin/env python3
"""Genera /storie (il Libro delle Storie) e le pagine degli articoli /storie/<slug>."""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storie_data import CAPITOLI, ARTICOLI, IN_ARRIVO
import logodraw as LD

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.dimoradellestorie.com"
e = html.escape

loft = open(f"{SITE}/loft-dell-antiquario.html", encoding="utf-8").read()
HERO_START = loft.find('  <section style="position:relative;min-height:min(640px,78vh)')
FOOT_START = loft.find('  <footer')
HEAD_END = loft.find('</head>')
assert HERO_START > 0 and FOOT_START > 0

def absolutize(s):
    s = s.replace('src="img/', 'src="/img/').replace('href="img/', 'href="/img/')
    s = s.replace('url(fonts/', 'url(/fonts/').replace('href="fonts/', 'href="/fonts/')
    return s

def head(title, desc, canonical, og_img, jsonld, og_type="website"):
    h = re.sub(r'<style id="galleria">.*?</style>\n?', '', loft[:HEAD_END], flags=re.S)
    h = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', h, flags=re.S)
    h = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{e(desc)}">', h)
    h = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="{canonical}">', h)
    h = re.sub(r'<meta property="og:type".*?<meta property="og:locale" content="it_IT">',
               f'<meta property="og:type" content="{og_type}"><meta property="og:title" content="{e(title)}">'
               f'<meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{BASE}{og_img}">'
               f'<meta property="og:locale" content="it_IT">', h, flags=re.S)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>',
               '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + '</script>', h, flags=re.S)
    return h

BODY_OPEN = loft[HEAD_END:HERO_START]   # </head><body> + wrapper + pollen
FOOT = loft[FOOT_START:]

def header_html():
    return '''    <header style="position:relative;display:flex;flex-wrap:wrap;gap:20px;justify-content:space-between;align-items:center;padding:32px clamp(20px,4.5vw,64px)">
      <a href="/" aria-label="Dimora delle Storie — home" style="display:inline-flex;min-height:44px;align-items:center"><img src="/img/logo-icona.svg" alt="" style="height:52px;width:auto"></a>
      <nav class="topnav" style="display:flex;flex-wrap:wrap;gap:28px;align-items:center;font-size:13px;letter-spacing:.06em;padding:12px 28px;border-radius:999px;background:rgba(239,232,220,.08);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);border:1px solid rgba(255,255,255,.18)">
        <a href="/" style="text-decoration:none">Home</a><a href="/#dimore" style="text-decoration:none">Dimore</a><a href="/la-dimora" style="text-decoration:none">La casa</a><a href="/storie" style="text-decoration:none">Storie</a><a href="/tempio-pausania" style="text-decoration:none">Tempio</a><a href="/#prenota" style="text-decoration:none">Contatti</a>
      </nav>
    </header>'''

SERIF = "font-family:'Bodoni Moda',Georgia,serif"
CORN = '<span class="corner tl" aria-hidden="true"></span><span class="corner tr" aria-hidden="true"></span><span class="corner bl" aria-hidden="true"></span><span class="corner br" aria-hidden="true"></span>'
CORNER_CSS = '.corner{position:absolute;width:21%;aspect-ratio:1;background:url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 120 120\'%3E%3Cdefs%3E%3ClinearGradient id=\'g\' x1=\'0\' y1=\'0\' x2=\'1\' y2=\'1\'%3E%3Cstop offset=\'0\' stop-color=\'%23FBE7B0\'/%3E%3Cstop offset=\'.22\' stop-color=\'%23D9A851\'/%3E%3Cstop offset=\'.45\' stop-color=\'%23F6D995\'/%3E%3Cstop offset=\'.7\' stop-color=\'%23B07F33\'/%3E%3Cstop offset=\'1\' stop-color=\'%236E4818\'/%3E%3C/linearGradient%3E%3CradialGradient id=\'r\' cx=\'.35\' cy=\'.35\' r=\'.7\'%3E%3Cstop offset=\'0\' stop-color=\'%23FFF4D2\'/%3E%3Cstop offset=\'.5\' stop-color=\'%23D4A24C\'/%3E%3Cstop offset=\'1\' stop-color=\'%235E3D12\'/%3E%3C/radialGradient%3E%3Cfilter id=\'s\' x=\'-20%25\' y=\'-20%25\' width=\'160%25\' height=\'160%25\'%3E%3CfeDropShadow dx=\'2\' dy=\'3\' stdDeviation=\'2.2\' flood-color=\'%23000\' flood-opacity=\'.6\'/%3E%3C/filter%3E%3C/defs%3E%3Cg filter=\'url(%23s)\'%3E%3Cpath d=\'M0 0H116L104 12H52L12 52V104L0 116Z\' fill=\'url(%23g)\' stroke=\'%235E3D12\' stroke-width=\'1.2\'/%3E%3Cpath d=\'M7 7H98M7 7V98\' stroke=\'%23FFF1C8\' stroke-opacity=\'.55\' stroke-width=\'1.4\' fill=\'none\'/%3E%3Cpath d=\'M100 9L50 9L9 50L9 100\' stroke=\'%236E4818\' stroke-opacity=\'.7\' stroke-width=\'1.1\' fill=\'none\'/%3E%3Cpath d=\'M22 22L30 16L38 22L30 28ZM22 22L16 30L22 38L28 30Z\' fill=\'%237A531C\' fill-opacity=\'.55\'/%3E%3Cpath d=\'M44 14Q52 18 60 14M14 44Q18 52 14 60\' stroke=\'%237A531C\' stroke-opacity=\'.6\' stroke-width=\'1.2\' fill=\'none\'/%3E%3Ccircle cx=\'16\' cy=\'16\' r=\'4.2\' fill=\'url(%23r)\' stroke=\'%235E3D12\' stroke-width=\'.8\'/%3E%3Ccircle cx=\'84\' cy=\'6.5\' r=\'3\' fill=\'url(%23r)\'/%3E%3Ccircle cx=\'6.5\' cy=\'84\' r=\'3\' fill=\'url(%23r)\'/%3E%3C/g%3E%3C/svg%3E") no-repeat center/contain;z-index:3;pointer-events:none}.corner.tl{top:-1px;left:-1px}.corner.tr{top:-1px;right:-1px;transform:scaleX(-1)}.corner.bl{bottom:-1px;left:-1px;transform:scaleY(-1)}.corner.br{bottom:-1px;right:-1px;transform:scale(-1,-1)}\n'

# ------------------------------------------------------------------ pagine del libro
def cap(cid):
    return next(c for c in CAPITOLI if c["id"] == cid)

def page(inner, cls=""):
    return {"html": inner, "cls": cls}

pages = []
# 0 copertina
pages.append(page('''<div class="cover-frame"><img src="/img/logo-chiaro.svg" alt="" class="cover-logo">
<h2 class="cover-title-img"><img src="/img/titolo-libro-oro.webp" alt="Il Libro delle Storie" width="1400" height="371"></h2>
<p class="cover-sub">Tempio Pausania · Gallura</p><span class="cover-hint">Aprite il libro</span></div>'''+CORN, "cover"))
# 1 ex libris
pages.append(page('''<div class="exlibris"><img src="/img/logo-icona.svg" alt="" width="64" height="64">
<p class="ex-k">Ex libris</p><p class="ex-t">Questo libro appartiene a chi passa da Tempio e ha voglia di ascoltarne le storie.</p>
<p class="ex-s">Sfogliatelo con un clic sul bordo delle pagine, con le frecce della tastiera o dall'indice qui accanto.</p></div>'''))
# 2 indice (compilato dopo, servono i numeri di pagina)
pages.append(None)
INDEX_POS = 2
cap_page = {}
art_page = {}
for c in CAPITOLI:
    cap_page[c["id"]] = len(pages)
    pages.append(page(f'''<div class="opener"><span class="op-n">Capitolo {c["n"]}</span><h2 class="op-t">{e(c["titolo"])}</h2>
<span class="op-rule" aria-hidden="true"></span><p class="op-i">{e(c["intro"])}</p></div>''', "opener-page"))
    if c["id"] == "dimore":
        pages.append(page('''<div class="pg"><span class="pg-k">Le tre case</span><h3 class="pg-t">Dove abitano le storie</h3>
<ul class="pg-list"><li><a href="/loft-dell-antiquario">Loft dell'Antiquario</a><span>Velluto blu · peonie · vetro</span></li>
<li><a href="/suite-del-viaggiatore">Suite del Viaggiatore</a><span>Sabbia · oro · sala da tè</span></li>
<li><a href="/antica-latteria-1930">Antica Latteria 1930</a><span>Granito · legno · vasca d'epoca</span></li></ul>
<p class="pg-p">Tre dimore in una residenza del 1930, nel cuore del centro storico di Tempio Pausania.</p></div>'''))
    for a in [a for a in ARTICOLI if a["cap"] == c["id"]]:
        art_page[a["slug"]] = len(pages)
        pages.append(page(f'''<article class="pg"><span class="pg-k">{e(c["titolo"])} · {e(a["data_it"])}</span>
<h3 class="pg-t"><a href="/storie/{a["slug"]}">{e(a["titolo"])}</a></h3><p class="pg-st">{e(a["sottotitolo"])}</p>
<p class="pg-p dropcap">{e(a["estratto"])}</p><a class="pg-more" href="/storie/{a["slug"]}">Leggi la storia →</a></article>'''))
    if c["id"] == "ospiti":
        pages.append(page('''<div class="pg foglio"><span class="pg-k">Le storie degli ospiti · il vostro foglio</span>
<h3 class="pg-t">Scrivi la tua storia</h3><p class="pg-st">Questa pagina è ancora bianca: aspetta voi.</p>
<p class="pg-p">Un ricordo del soggiorno, una passeggiata tra le piazze di granito, una giornata sul Limbara, una poesia nata nella sala da tè. Scrivetela qui: la leggeremo con cura e le più belle entreranno in questo capitolo.</p>
<span class="foglio-righe" aria-hidden="true"></span>
<a class="pg-more" href="/scrivi-la-tua-storia" data-foglio>Prendi la penna →</a></div>'''))
    for t, d in IN_ARRIVO.get(c["id"], []):
        pages.append(page(f'''<div class="pg soon"><span class="pg-k">{e(c["titolo"])} · prossimamente</span>
<h3 class="pg-t">{e(t)}</h3><p class="pg-p">{e(d)}</p><span class="soon-seal" aria-hidden="true">In arrivo</span></div>'''))
# pagina finale
pages.append(page('''<div class="pg end"><span class="pg-k">Continua…</span><h3 class="pg-t">Le pagine si scrivono ogni settimana</h3>
<p class="pg-p">Nuove storie su Tempio, la Gallura, la poesia e la lingua gallurese. E la prossima, magari, la vivete voi.</p>
<a class="pg-more" href="/scrivi-la-tua-storia">Scrivi la tua storia →</a></div>'''))
if len(pages) % 2 == 0:   # la quarta di copertina deve stare sul retro di un foglio
    pages.append(page('<div class="pg blank" aria-hidden="true"></div>'))
pages.append(page('<div class="cover-frame back"><img src="/img/logo-icona.svg" alt="" class="cover-logo small"><p class="cover-sub">dimoradellestorie.com</p></div>'+CORN, "cover back-cover"))

idx = '<div class="pg"><span class="pg-k">Indice</span><h3 class="pg-t">Capitoli</h3><ol class="toc">'
for c in CAPITOLI:
    idx += f'<li><button type="button" data-go="{cap_page[c["id"]]}"><span class="toc-n">{c["n"]}</span><span class="toc-t">{e(c["titolo"])}</span><span class="toc-p">{cap_page[c["id"]]}</span></button></li>'
idx += '</ol></div>'
pages[INDEX_POS] = page(idx)

N = len(pages)
def face(i):
    p = pages[i]
    num = f'<span class="folio">{i}</span>' if 0 < i < N - 1 and "blank" not in p["html"] else ""
    side = "recto" if i % 2 == 0 else "verso"
    return f'<div class="face {side} {p["cls"]}" data-p="{i}">{p["html"]}{num}</div>'

leaves = ""
for k in range(N // 2):
    leaves += f'<div class="leaf" data-k="{k}" style="z-index:{N//2-k}"><div class="side front">{face(2*k)}</div><div class="side back">{face(2*k+1)}</div></div>'
deck = "".join(f'<div class="dpage">{face(i)}<span class="shade" aria-hidden="true"></span><span class="back" aria-hidden="true"></span></div>' for i in range(N))

BOOK_CSS = r'''
.book-wrap::before{content:'';position:absolute;inset:-6% -14%;background:radial-gradient(50% 50% at 50% 52%,rgba(3,5,16,.82),rgba(3,5,16,.45) 55%,rgba(3,5,16,0) 75%);pointer-events:none;z-index:0}
.book,.deck{z-index:1}.book-shadow{z-index:1;bottom:-34px;height:56px;background:radial-gradient(50% 50% at 50% 50%,rgba(0,0,0,.85),rgba(0,0,0,0))}
.storie-main .indice-seo{background:rgba(6,9,26,.55);padding:40px;border-radius:4px;backdrop-filter:blur(2px)}
.corner{position:absolute;width:21%;aspect-ratio:1;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 120'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='1' y2='1'%3E%3Cstop offset='0' stop-color='%23FBE7B0'/%3E%3Cstop offset='.22' stop-color='%23D9A851'/%3E%3Cstop offset='.45' stop-color='%23F6D995'/%3E%3Cstop offset='.7' stop-color='%23B07F33'/%3E%3Cstop offset='1' stop-color='%236E4818'/%3E%3C/linearGradient%3E%3CradialGradient id='r' cx='.35' cy='.35' r='.7'%3E%3Cstop offset='0' stop-color='%23FFF4D2'/%3E%3Cstop offset='.5' stop-color='%23D4A24C'/%3E%3Cstop offset='1' stop-color='%235E3D12'/%3E%3C/radialGradient%3E%3Cfilter id='s' x='-20%25' y='-20%25' width='160%25' height='160%25'%3E%3CfeDropShadow dx='2' dy='3' stdDeviation='2.2' flood-color='%23000' flood-opacity='.6'/%3E%3C/filter%3E%3C/defs%3E%3Cg filter='url(%23s)'%3E%3Cpath d='M0 0H116L104 12H52L12 52V104L0 116Z' fill='url(%23g)' stroke='%235E3D12' stroke-width='1.2'/%3E%3Cpath d='M7 7H98M7 7V98' stroke='%23FFF1C8' stroke-opacity='.55' stroke-width='1.4' fill='none'/%3E%3Cpath d='M100 9L50 9L9 50L9 100' stroke='%236E4818' stroke-opacity='.7' stroke-width='1.1' fill='none'/%3E%3Cg fill='none' stroke='%237A531C' stroke-opacity='.65' stroke-width='1.1'%3E%3Ccircle cx='30' cy='24' r='3.4'/%3E%3Ccircle cx='24' cy='30' r='3.4'/%3E%3Ccircle cx='36' cy='30' r='3.4'/%3E%3Ccircle cx='30' cy='36' r='3.4'/%3E%3C/g%3E%3Ccircle cx='30' cy='30' r='1.8' fill='%23FFF1C8' fill-opacity='.7'/%3E%3Cpath d='M44 14Q52 18 60 14M14 44Q18 52 14 60' stroke='%237A531C' stroke-opacity='.6' stroke-width='1.2' fill='none'/%3E%3Ccircle cx='16' cy='16' r='4.2' fill='url(%23r)' stroke='%235E3D12' stroke-width='.8'/%3E%3Ccircle cx='84' cy='6.5' r='3' fill='url(%23r)'/%3E%3Ccircle cx='6.5' cy='84' r='3' fill='url(%23r)'/%3E%3C/g%3E%3C/svg%3E") no-repeat center/contain;z-index:3;pointer-events:none}.corner.tl{top:-1px;left:-1px}.corner.tr{top:-1px;right:-1px;transform:scaleX(-1)}.corner.bl{bottom:-1px;left:-1px;transform:scaleY(-1)}.corner.br{bottom:-1px;right:-1px;transform:scale(-1,-1)}
@media (max-width:440px){.topnav{gap:16px!important;padding:10px 16px!important;font-size:12px!important}}
.storie-main{padding:12px clamp(16px,4.5vw,64px) 96px;display:flex;flex-direction:column;align-items:center;gap:28px}
.book-wrap{position:relative;width:min(1120px,100%,calc((100svh - 230px)*1.48));min-width:min(680px,100%)}
.book{position:relative;cursor:pointer;width:100%;aspect-ratio:1.48/1;perspective:2600px;transition:transform .9s cubic-bezier(.6,.05,.25,1)}
.book.closed-front{transform:translateX(-25%)}.book.closed-back{transform:translateX(25%)}
.leaf{position:absolute;top:0;left:50%;width:50%;height:100%;transform-origin:left center;transform-style:preserve-3d;transition:transform 1.15s cubic-bezier(.55,.08,.25,1)}
.leaf.flipped{transform:rotateY(-180deg)}
.leaf .side{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden}
.leaf .side.back{transform:rotateY(180deg)}
.face{position:absolute;inset:0;overflow:hidden;color:#1E2235;background:#F2EADC;
 background-image:radial-gradient(120% 90% at 50% 40%,rgba(255,255,255,.35),rgba(0,0,0,0) 60%),url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .45 0 0 0 0 .38 0 0 0 0 .28 0 0 0 .09 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
 padding:clamp(22px,4.2%,52px) clamp(22px,7%,64px);box-sizing:border-box;display:flex;flex-direction:column}
.face.recto{border-radius:2px 6px 6px 2px;box-shadow:inset 26px 0 40px -22px rgba(60,45,25,.38)}
.face.verso{border-radius:6px 2px 2px 6px;box-shadow:inset -26px 0 40px -22px rgba(60,45,25,.38)}
.face::after{content:"";position:absolute;inset:0;pointer-events:none;box-shadow:inset 0 0 70px rgba(120,95,60,.16)}
.face.cover{overflow:visible;color:#E2B76A;background-color:#121B52;background-image:radial-gradient(90% 70% at 28% 22%,rgba(170,185,240,.16),rgba(18,27,82,0) 60%),radial-gradient(120% 100% at 50% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,.45) 100%),url("/img/velluto.jpg");background-size:auto,auto,cover;background-position:center;box-shadow:inset 10px 0 18px -8px rgba(0,0,0,.6),inset 0 0 0 1px rgba(226,183,106,.25),0 34px 70px rgba(0,0,0,.75),0 6px 18px rgba(0,0,0,.55)}
.face.cover{filter:brightness(1.12) saturate(1.08)}
.face.back-cover{background-position:center,center,30% 70%}
.face.cover::after{box-shadow:inset 0 0 90px rgba(0,0,0,.45)}
.cover-frame{position:absolute;inset:7%;border:1px solid rgba(226,183,106,.55);outline:1px solid rgba(226,183,106,.25);outline-offset:6px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:14px;padding:6%}
.cover-logo{width:42%;max-width:190px;filter:drop-shadow(0 2px 6px rgba(0,0,0,.5))}.cover-logo.small{width:22%}
.cover-kicker{margin:0;font-size:clamp(9px,1.1vw,12px);letter-spacing:.34em;text-transform:uppercase;opacity:.8}
.cover-title{position:relative;margin:0;'''+SERIF+''';font-weight:600;font-size:clamp(20px,3.1vw,40px);line-height:1.2;letter-spacing:.1em;text-transform:uppercase;font-variation-settings:'opsz' 11;
 background:linear-gradient(180deg,#FFF4D2 0%,#F6DA9A 16%,#E0B465 34%,#9C6A26 50%,#6E4818 54%,#B8893F 62%,#F2CF84 80%,#FBE7B0 90%,#B07F33 100%);background-size:100% 1.2em;background-repeat:repeat-y;
 -webkit-background-clip:text;background-clip:text;color:transparent;
 filter:drop-shadow(0 -.5px 0 rgba(255,246,220,.55)) drop-shadow(0 1px 0 #7A531C) drop-shadow(0 1px 0 #5E3D12) drop-shadow(0 1.5px 0 #3E280C) drop-shadow(0 7px 9px rgba(0,0,0,.6))}
.cover-title-img{margin:2px 0 0;width:92%;line-height:0}.cover-title-img img{width:100%;height:auto;filter:drop-shadow(0 1px 0 rgba(40,24,6,.6)) drop-shadow(0 7px 9px rgba(0,0,0,.55))}
.cover-title::after{content:attr(data-t);position:absolute;inset:0;white-space:pre-line;color:transparent;-webkit-text-stroke:.5px rgba(255,240,200,.35);pointer-events:none}
.cover-sub{margin:0;font-size:clamp(9px,1vw,12px);letter-spacing:.28em;text-transform:uppercase;color:rgba(239,232,220,.7)}
.cover-hint{margin-top:10px;font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:rgba(239,232,220,.85);animation:hintp 2.6s ease-in-out infinite}
@keyframes hintp{0%,100%{opacity:.35}50%{opacity:1}}
.exlibris,.opener{margin:auto;text-align:center;display:flex;flex-direction:column;align-items:center;gap:14px;max-width:34ch}
.ex-k,.op-n,.pg-k{margin:0;font-size:clamp(9px,.9vw,11px);letter-spacing:.3em;text-transform:uppercase;color:#9A7434;font-weight:500}
.ex-t{margin:0;'''+SERIF+''';font-style:italic;text-transform:uppercase;letter-spacing:.07em;font-size:clamp(12px,1.25vw,16px);line-height:1.6;font-variation-settings:'opsz' 11}
.ex-s{margin:0;font-size:clamp(11px,1vw,13px);line-height:1.6;color:#5A5650}
.op-t{margin:0;'''+SERIF+''';font-weight:400;font-size:clamp(22px,3vw,40px);letter-spacing:.08em;text-transform:uppercase;line-height:1.15;font-variation-settings:'opsz' 11}
.op-rule{width:64px;height:1px;background:#B8893F;position:relative}.op-rule::before{content:"";position:absolute;left:50%;top:50%;width:7px;height:7px;background:#B8893F;transform:translate(-50%,-50%) rotate(45deg)}
.op-i{margin:0;font-size:clamp(12px,1.15vw,15px);line-height:1.7;color:#4A4740}
.opener-page{background-image:radial-gradient(70% 55% at 50% 50%,rgba(18,27,82,.06),rgba(0,0,0,0) 70%),url("/img/peonia-base.jpg");background-size:auto,140%;background-position:center,center;background-blend-mode:normal,soft-light}
.opener-page.face{background-color:#EFE6D6}
.pg{display:flex;flex-direction:column;gap:12px;height:100%}
.pg-t{margin:0;'''+SERIF+''';font-weight:400;font-size:clamp(17px,2vw,27px);line-height:1.25;letter-spacing:.06em;text-transform:uppercase;font-variation-settings:'opsz' 11}
.pg-t a{text-decoration:none;color:inherit}.pg-t a:hover{color:#7A5A22}
.pg-st{margin:0;'''+SERIF+''';font-style:italic;text-transform:uppercase;letter-spacing:.07em;font-size:clamp(11px,1.05vw,14px);color:#5A5650;font-variation-settings:'opsz' 11}
.pg-p{margin:0;font-size:clamp(12px,1.15vw,15px);line-height:1.75;color:#33302B}
.dropcap::first-letter{float:left;'''+SERIF+''';font-size:3.4em;line-height:.85;padding:4px 8px 0 0;color:#9A7434}
.pg-more{margin-top:auto;align-self:flex-start;font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:#121B52;text-decoration:none;border-bottom:1px solid #B8893F;padding-bottom:3px;min-height:24px}
.pg-list{list-style:none;margin:6px 0;padding:0}.pg-list li{display:flex;flex-direction:column;gap:2px;padding:12px 0;border-top:1px solid rgba(30,34,53,.14)}
.pg-list a{'''+SERIF+''';font-size:clamp(14px,1.4vw,18px);letter-spacing:.06em;text-transform:uppercase;color:#121B52;text-decoration:none;font-variation-settings:'opsz' 11}
.pg-list span{font-size:12px;color:#6A655C;letter-spacing:.04em}
.toc{list-style:none;margin:8px 0 0;padding:0}.toc li{border-top:1px solid rgba(30,34,53,.14)}
.toc button{all:unset;cursor:pointer;display:grid;grid-template-columns:3ch 1fr auto;gap:14px;align-items:baseline;width:100%;padding:clamp(10px,1.3vw,15px) 0;box-sizing:border-box;min-height:44px}
.toc button:hover .toc-t,.toc button:focus-visible .toc-t{color:#7A5A22}.toc button:focus-visible{outline:2px solid #B8893F;outline-offset:2px}
.toc-n{'''+SERIF+''';color:#9A7434;font-size:14px}.toc-t{'''+SERIF+''';font-size:clamp(14px,1.45vw,19px);letter-spacing:.07em;text-transform:uppercase;font-variation-settings:'opsz' 11}
.toc-p{font-size:12px;color:#6A655C}
.soon .pg-t{color:#5A5650}.soon-seal{margin-top:auto;align-self:flex-end;width:86px;height:86px;border-radius:50%;display:grid;place-items:center;text-align:center;font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:#7A2E2A;border:1.5px solid rgba(122,46,42,.6);box-shadow:inset 0 0 0 4px rgba(242,234,220,1),inset 0 0 0 5px rgba(122,46,42,.4);transform:rotate(-12deg);opacity:.75}
.foglio .foglio-righe{flex:1;min-height:60px;margin:4px 0 8px;background:repeating-linear-gradient(180deg,rgba(0,0,0,0) 0,rgba(0,0,0,0) 27px,rgba(18,27,82,.16) 27px,rgba(18,27,82,.16) 28px);border-left:1px solid rgba(160,60,50,.35);margin-left:-4px}
.folio{position:absolute;bottom:clamp(10px,2.4%,22px);left:0;right:0;text-align:center;font-size:11px;letter-spacing:.14em;color:#8A8478;'''+SERIF+'''}
.book-ui{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:center}
.bk-btn{all:unset;cursor:pointer;min-height:44px;min-width:44px;box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:0 20px;border-radius:999px;border:1px solid rgba(255,255,255,.2);background:rgba(239,232,220,.06);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#EFE8DC}
.bk-btn:hover{border-color:rgba(226,183,106,.6)}.bk-btn:focus-visible{outline:2px solid #E2B76A;outline-offset:3px}
.bk-btn[aria-pressed="true"]{border-color:#E2B76A;color:#E2B76A}
.bk-count{font-size:12px;letter-spacing:.14em;color:rgba(239,232,220,.7);min-width:9ch;text-align:center}
.click-l,.click-r{position:absolute;top:0;bottom:0;width:50%;z-index:200;cursor:pointer;background:none;border:0;padding:0}
.click-l{left:0;cursor:w-resize}.click-r{right:0;cursor:e-resize}
.book a,.book button{position:relative;z-index:300}
.book-shadow{position:absolute;left:4%;right:4%;bottom:-26px;height:40px;background:radial-gradient(50% 50% at 50% 50%,rgba(0,0,0,.55),rgba(0,0,0,0));filter:blur(6px);pointer-events:none}
.deck{display:none}.deck-hint{display:none}
@media (max-width:820px){
 .book,.book-shadow,.click-l,.click-r{display:none}
 .deck{display:block;position:relative;width:min(86%,420px);margin:0 auto 26px;aspect-ratio:.7/1;perspective:1600px;touch-action:pan-y;user-select:none;-webkit-user-select:none}
 .deck::before,.deck::after{content:"";position:absolute;inset:0;border-radius:4px;background:#E9E0CF;box-shadow:0 14px 26px rgba(0,0,0,.45);transform:translate(5px,5px)}
 .deck::after{transform:translate(2.5px,2.5px);background:#EFE7D8;box-shadow:none}
 .dpage{position:absolute;inset:0;z-index:1;visibility:hidden;transform-origin:left center}
 .dpage.on{visibility:visible;will-change:transform}
 .dpage>.back{position:absolute;inset:0;z-index:60;border-radius:4px;visibility:hidden;background:linear-gradient(90deg,rgba(0,0,0,.24) 0%,rgba(0,0,0,.05) 30%,rgba(0,0,0,0) 78%,rgba(0,0,0,.1) 100%),#E6DCC8}
 .dpage.retro>.back{visibility:visible}
 .dpage .face{background-image:none;box-shadow:inset 14px 0 18px -12px rgba(0,0,0,.35)}
 .dpage .face.cover{background-image:radial-gradient(90% 70% at 28% 22%,rgba(170,185,240,.16),rgba(18,27,82,0) 60%),radial-gradient(120% 100% at 50% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,.45) 100%),url("/img/velluto.jpg");filter:none}
 .dpage .face.cover::after{background:rgba(190,205,255,.05)}
 .dpage .face.opener-page{background-image:radial-gradient(70% 55% at 50% 50%,rgba(18,27,82,.06),rgba(0,0,0,0) 70%),url("/img/peonia-base.jpg")}
 .dpage .shade{position:absolute;inset:0;z-index:50;pointer-events:none;border-radius:4px;background:linear-gradient(90deg,rgba(30,20,8,.34) 0%,rgba(30,20,8,.1) 45%,rgba(30,20,8,.2) 100%);opacity:0}
 .dpage.on .shade{will-change:opacity}
 .dpage[inert] .face{overflow:hidden}
 .dpage a{-webkit-user-drag:none}
 body::after{animation:none}
 .storie-main{overflow-x:clip}
 .pollen-layer{mix-blend-mode:normal;z-index:1}.book-wrap{z-index:2}
 .bk-btn{backdrop-filter:none;-webkit-backdrop-filter:none}
 .deck-hint{display:block;text-align:center;font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:rgba(239,232,220,.6);margin:-8px 0 14px}
 .dpage .face{border-radius:4px;padding:28px 24px}
 .deck::before,.deck::after{z-index:0}
 .pg-p{font-size:14px}.pg-t{font-size:20px}.op-t{font-size:26px}.cover-title{font-size:30px}
}
@media (prefers-reduced-motion:reduce){.leaf,.book{transition:none}.cover-hint{animation:none}}
.indice-seo{width:min(1120px,100%);border-top:1px solid rgba(239,232,220,.12);padding-top:40px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr));gap:28px}
.indice-seo h2{margin:0 0 8px;'''+SERIF+''';font-weight:400;font-size:15px;letter-spacing:.12em;text-transform:uppercase;color:rgba(239,232,220,.7);font-variation-settings:'opsz' 11}
.indice-seo a{color:#EFE8DC;text-decoration:none}.indice-seo a:hover{color:#E2B76A}
.indice-seo p{margin:6px 0 0;font-size:14px;line-height:1.6;color:rgba(239,232,220,.66)}
'''

AUDIO_JS = r'''
const Sound=(()=>{let ctx=null,noise=null,bus=null,piano=null;
const hz=m=>440*Math.pow(2,(m-69)/12);
function get(){if(!ctx){const C=window.AudioContext||window.webkitAudioContext;if(!C)return null;ctx=new C();
 const len=ctx.sampleRate*1.5;noise=ctx.createBuffer(1,len,ctx.sampleRate);const d=noise.getChannelData(0);for(let i=0;i<len;i++)d[i]=Math.random()*2-1;}
 if(ctx.state==='suspended')ctx.resume();return ctx;}
/* --- fruscio di carta: tanti piccoli granelli di rumore filtrato, niente risonanze --- */
function grain(c,t,dur,f,q,g,dest){const s=c.createBufferSource();s.buffer=noise;const bp=c.createBiquadFilter();bp.type='bandpass';bp.frequency.value=f;bp.Q.value=q;
 const e=c.createGain();e.gain.setValueAtTime(0.0001,t);e.gain.exponentialRampToValueAtTime(g,t+0.002);e.gain.exponentialRampToValueAtTime(0.0001,t+dur);
 s.connect(bp).connect(e).connect(dest);s.start(t,Math.random()*1.3,dur+0.02);}
function flip(strength=1){const c=get();if(!c)return;const t0=c.currentTime+0.01;
 const out=c.createGain();out.gain.value=0.9*strength;const lp=c.createBiquadFilter();lp.type='lowpass';lp.frequency.value=5200;lp.Q.value=0.2;
 const hp=c.createBiquadFilter();hp.type='highpass';hp.frequency.value=180;out.connect(lp).connect(hp).connect(c.destination);
 // soffio d'aria del foglio che si solleva
 const s=c.createBufferSource();s.buffer=noise;const air=c.createBiquadFilter();air.type='lowpass';air.Q.value=0.1;
 air.frequency.setValueAtTime(380,t0);air.frequency.linearRampToValueAtTime(1100,t0+0.32);air.frequency.linearRampToValueAtTime(420,t0+0.7);
 const ag=c.createGain();ag.gain.setValueAtTime(0.0001,t0);ag.gain.exponentialRampToValueAtTime(0.11,t0+0.18);ag.gain.exponentialRampToValueAtTime(0.0001,t0+0.75);
 s.connect(air).connect(ag).connect(out);s.start(t0,Math.random(),0.8);
 // fruscio granulare (la carta che struscia)
 const D=0.5;let t=t0;while(t<t0+D){const x=(t-t0)/D;const env=Math.sin(Math.PI*Math.min(1,x*1.15))**1.4;
  grain(c,t,0.006+Math.random()*0.022,900+Math.random()*2600,0.5+Math.random()*0.5,0.0001+0.06*env*(0.35+Math.random()*0.65),out);
  t+=0.004+Math.random()*0.011;}
 // il foglio che si posa: piccolo colpo sordo + due crepitii
 const tl=t0+0.6;const th=c.createBufferSource();th.buffer=noise;const tlp=c.createBiquadFilter();tlp.type='lowpass';tlp.frequency.value=420;
 const tg=c.createGain();tg.gain.setValueAtTime(0.0001,tl);tg.gain.exponentialRampToValueAtTime(0.22,tl+0.006);tg.gain.exponentialRampToValueAtTime(0.0001,tl+0.09);
 th.connect(tlp).connect(tg).connect(out);th.start(tl,Math.random(),0.12);
 for(let i=0;i<3;i++)grain(c,tl+0.01+i*0.018*Math.random(),0.01,1500+Math.random()*1500,0.6,0.035,out);}
/* --- pianoforte verticale: note sintetizzate con corde, martelletto in feltro e riverbero di stanza --- */
function reverb(c){const len=c.sampleRate*2.6,ir=c.createBuffer(2,len,c.sampleRate);
 for(let ch=0;ch<2;ch++){const d=ir.getChannelData(ch);for(let i=0;i<len;i++){const x=i/len;d[i]=(Math.random()*2-1)*Math.pow(1-x,3.2)*(i<c.sampleRate*0.012?0.3:1);}}
 const cv=c.createConvolver();cv.buffer=ir;return cv;}
function note(c,dest,m,t,vel,dur){const f=hz(m);const reg=Math.max(0,Math.min(1,(m-36)/48));
 const felt=c.createBiquadFilter();felt.type='lowpass';felt.frequency.value=700+vel*2600+reg*900;felt.Q.value=0.4;felt.connect(dest);
 const B=0.00028;const base=4.2-reg*2.6;
 for(let k=1;k<=7;k++){const o=c.createOscillator();o.type='sine';o.frequency.value=f*k*Math.sqrt(1+B*k*k);o.detune.value=(Math.random()-.5)*3;
  const g=c.createGain();const a=vel*0.22/Math.pow(k,1.15)*(k===2?0.8:1);const tau=Math.max(0.25,base/(0.7+0.45*k));
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(a,t+0.005);g.gain.setTargetAtTime(a*0.45,t+0.005,0.12);g.gain.setTargetAtTime(0.00001,t+0.12,tau);
  g.gain.setTargetAtTime(0.00001,t+dur,0.18);o.connect(g).connect(felt);o.start(t);o.stop(t+dur+1.4);}
 const h=c.createBufferSource();h.buffer=noise;const hl=c.createBiquadFilter();hl.type='lowpass';hl.frequency.value=900+reg*1200;
 const hg=c.createGain();hg.gain.setValueAtTime(0.0001,t);hg.gain.exponentialRampToValueAtTime(0.012*vel,t+0.002);hg.gain.exponentialRampToValueAtTime(0.0001,t+0.035);
 h.connect(hl).connect(hg).connect(felt);h.start(t,Math.random(),0.05);}
function startPiano(){const c=get();if(!c||piano)return;
 const master=c.createGain();master.gain.value=0.0001;master.gain.exponentialRampToValueAtTime(0.55,c.currentTime+2.5);master.connect(c.destination);
 const dry=c.createGain();dry.gain.value=0.75;const wet=c.createGain();wet.gain.value=0.42;const rv=reverb(c);
 const bus=c.createGain();bus.connect(dry).connect(master);bus.connect(rv).connect(wet).connect(master);
 // Re maggiore, tempo lento: D – Bm – Gmaj7 – A(sus4→A)
 const prog=[{lh:[38,45,50,54],ct:[74,78,81]},{lh:[35,42,50,54],ct:[74,78,83]},{lh:[31,43,50,54],ct:[74,78,79,83]},{lh:[33,45,49,52],ct:[73,76,81]},
             {lh:[38,45,50,54],ct:[78,81,86]},{lh:[35,42,50,54],ct:[74,79,83]},{lh:[31,43,50,54],ct:[71,74,79]},{lh:[33,45,50,52],ct:[74,76,81]}];
 const scale=[69,71,73,74,76,78,79,81,83,85,86];const pat=[0,1,2,3,2,1,2,1];
 const e8=60/66/2;let bar=0,next=c.currentTime+0.3,mel=78,stop=false;
 function schedBar(t){const ch=prog[bar%prog.length];const human=()=>(Math.random()-.5)*0.018;
  pat.forEach((ix,i)=>note(c,bus,ch.lh[ix],t+i*e8+human(),0.26+(i===0?0.08:0)+Math.random()*0.05,i===0?e8*8:e8*2.2));
  const rest=(bar%8===7)&&Math.random()<0.6;if(!rest){
   const slots=[0,2,3,4,6].filter((s,j)=>j===0||Math.random()<0.45);
   slots.forEach((s,j)=>{let target;if(j===0){target=ch.ct.reduce((a,b)=>Math.abs(b-mel)<Math.abs(a-mel)?b:a);}
     else{const i=scale.indexOf(mel);const step=[-2,-1,-1,1,1,2][Math.floor(Math.random()*6)];target=scale[Math.max(0,Math.min(scale.length-1,(i<0?5:i)+step))];}
     mel=target;const len=(slots[j+1]??8)-s;note(c,bus,mel,t+s*e8+human()+0.01,0.34+Math.random()*0.12,len*e8*1.1);});}
  bar++;}
 const iv=setInterval(()=>{if(stop)return;while(next<c.currentTime+1.2){schedBar(next);next+=e8*8;}},250);
 piano={stop(){stop=true;clearInterval(iv);const t=c.currentTime;master.gain.cancelScheduledValues(t);master.gain.setValueAtTime(master.gain.value,t);
  master.gain.exponentialRampToValueAtTime(0.0001,t+1.8);setTimeout(()=>master.disconnect(),2200);}};}
function stopPiano(){if(piano){piano.stop();piano=null;}}
return{flip,startAmb:startPiano,stopAmb:stopPiano};})();
'''

BOOK_JS = r'''
(function(){
const store={get:k=>{try{return localStorage.getItem(k)}catch(e){return null}},set:(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}}};
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
let sfx=store.get('dds-sfx')!=='0';let ambOn=false;
const bSfx=document.getElementById('bk-sfx'),bAmb=document.getElementById('bk-amb');
const syncBtns=()=>{bSfx.setAttribute('aria-pressed',sfx);bAmb.setAttribute('aria-pressed',ambOn);bAmb.querySelector('span').textContent=ambOn?'Pianoforte: sì':'Pianoforte: no';bSfx.querySelector('span').textContent=sfx?'Pagine: suono sì':'Pagine: suono no';};
bSfx.onclick=()=>{sfx=!sfx;store.set('dds-sfx',sfx?'1':'0');syncBtns();if(sfx)Sound.flip(.8);};
bAmb.onclick=()=>{ambOn=!ambOn;ambOn?Sound.startAmb():Sound.stopAmb();syncBtns();};
syncBtns();
const book=document.querySelector('.book');const leaves=[...book.querySelectorAll('.leaf')];const L=leaves.length;
const count=document.getElementById('bk-count');let cur=0;
function layout(){leaves.forEach((lf,k)=>{lf.classList.toggle('flipped',k<cur);});
 book.classList.toggle('closed-front',cur===0);book.classList.toggle('closed-back',cur===L);
 leaves.forEach((lf,k)=>{const vis=(k===cur-1)||(k===cur);lf.querySelectorAll('.side').forEach((s,j)=>{const show=(j===1&&k===cur-1)||(j===0&&k===cur);s.inert=!show;});});
 const l=cur*2-1,r=cur*2;count.textContent=cur===0?'Copertina':(cur===L?'Fine':(l+'–'+r));
 document.getElementById('bk-prev').disabled=cur===0;document.getElementById('bk-next').disabled=cur===L;}
function zfix(k,forward){const lf=leaves[k];lf.style.zIndex=L+5;setTimeout(()=>{leaves.forEach((x,j)=>{x.style.zIndex=j<cur?j+1:L-j;});},reduce?0:600);}
function go(to,withSound=true){to=Math.max(0,Math.min(L,to));if(to===cur)return;const fwd=to>cur;const steps=Math.abs(to-cur);
 let i=0;const step=()=>{const k=fwd?cur:cur-1;cur+=fwd?1:-1;zfix(k,fwd);layout();if(sfx&&withSound)Sound.flip(steps>1?.7:1);i++;if(i<steps)setTimeout(step,reduce?0:170);};step();}
const deck=document.querySelector('.deck');const dpages=[...deck.querySelectorAll('.dpage')];const NP=dpages.length;let last=0;
const isDeck=()=>getComputedStyle(book).display==='none';
/* telefono: solo la pagina aperta e le due vicine sono attive; ogni giro muove un unico foglio, fotogramma per fotogramma */
const shades=dpages.map(p=>p.querySelector('.shade'));let anim=null;
function setAng(i,a){const pg=dpages[i];pg.style.transform=a?'rotateY('+a.toFixed(2)+'deg)':'none';pg.classList.toggle('retro',a<-90);shades[i].style.opacity=a?Math.sin(-a*Math.PI/180).toFixed(3):0;}
function dpaint(){dpages.forEach((pg,i)=>{const on=Math.abs(i-last)<=1;pg.classList.toggle('on',on);pg.style.zIndex=i===last?4:(i===last+1?3:2);if(pg.style.transform!=='none')setAng(i,0);pg.inert=i!==last;});}
function lift(i,under){dpages[under].classList.add('on');dpages.forEach((pg,j)=>{pg.style.zIndex=j===i?6:(j===under?5:2);});dpages[i].classList.add('on');}
function finish(){if(!anim)return;cancelAnimationFrame(anim.id);anim=null;dpaint();}
function turn(i,from,to,ms){if(reduce){dpaint();return;}const an=anim={id:0};let t0=null;
 const tick=t=>{if(anim!==an)return;if(t0===null)t0=t;const k=Math.min(1,(t-t0)/ms);const e=1-Math.pow(1-k,3);setAng(i,from+(to-from)*e);if(k<1)an.id=requestAnimationFrame(tick);else finish();};an.id=requestAnimationFrame(tick);}
function deckUI(){count.textContent=last===0?'Copertina':(last===NP-1?'Fine':(last+' / '+(NP-2)));
 document.getElementById('bk-prev').disabled=last===0;document.getElementById('bk-next').disabled=last===NP-1;}
function deckGo(i,snd=true){finish();i=Math.max(0,Math.min(NP-1,i));if(i===last)return;const fwd=i>last,old=last;last=i;
 if(fwd){lift(old,i);turn(old,0,-180,620);}else{lift(i,old);setAng(i,-180);turn(i,-180,0,620);}
 if(sfx&&snd)Sound.flip(.9);deckUI();}
let x0=null,y0=0,dx=0,dir=0,pgI=-1,W=1,lock=null,angD=0,rafD=0,vx=0,xp=0,tp=0,swiped=0;
const dragPaint=()=>{rafD=0;if(pgI>=0)setAng(pgI,angD);};
deck.addEventListener('touchstart',ev=>{if(ev.touches.length>1){dragEnd(true);return;}const t=ev.touches[0];x0=xp=t.clientX;y0=t.clientY;tp=ev.timeStamp;dx=0;vx=0;dir=0;pgI=-1;lock=null;W=deck.clientWidth;},{passive:true});
deck.addEventListener('touchmove',ev=>{if(x0===null)return;const t=ev.touches[0];const dy=t.clientY-y0;
 if(lock===null){const mx=t.clientX-x0;if(Math.abs(mx)<=8&&Math.abs(dy)<=8)return;lock=Math.abs(mx)>Math.abs(dy)?'x':'y';if(lock==='x'){finish();dir=mx<0?1:-1;x0=t.clientX;
  if(dir>0&&last<NP-1){pgI=last;lift(last,last+1);}else if(dir<0&&last>0){pgI=last-1;setAng(pgI,-180);lift(pgI,last);}}}
 if(lock!=='x'||pgI<0)return;dx=t.clientX-x0;const dt=ev.timeStamp-tp;if(dt>0){vx=.6*(t.clientX-xp)/dt+.4*vx;xp=t.clientX;tp=ev.timeStamp;}
 const f=Math.max(0,Math.min(1,-dx*dir/W));angD=dir>0?-180*f:-180*(1-f);if(!rafD)rafD=requestAnimationFrame(dragPaint);},{passive:true});
function dragEnd(cancel){if(x0===null)return;x0=null;if(lock==='x')swiped=Date.now();if(pgI<0)return;const i=pgI;pgI=-1;if(rafD){cancelAnimationFrame(rafD);rafD=0;}
 const f=Math.max(0,Math.min(1,-dx*dir/W)),v=-vx*dir;const ok=!cancel&&v>-.3&&(f>.22||v>.35);const to=(ok===(dir>0))?-180:0;
 if(ok){last+=dir;if(sfx)Sound.flip(.9);deckUI();}turn(i,angD,to,Math.max(220,520*Math.abs(to-angD)/180));}
deck.addEventListener('touchend',()=>dragEnd(false));deck.addEventListener('touchcancel',()=>dragEnd(true));
deck.addEventListener('click',ev=>{if(Date.now()-swiped<350){ev.preventDefault();ev.stopPropagation();}},true);
deck.addEventListener('click',ev=>{if(ev.target.closest('a,button'))return;const r=deck.getBoundingClientRect();deckGo(ev.clientX<r.left+r.width*.35?last-1:last+1);});
dpaint();
function openPage(p,snd=true){if(isDeck())deckGo(p,snd);else go(Math.floor((p+1)/2),snd);}
document.getElementById('bk-prev').onclick=()=>isDeck()?deckGo(last-1):go(cur-1);
document.getElementById('bk-next').onclick=()=>isDeck()?deckGo(last+1):go(cur+1);
book.addEventListener('click',ev=>{if(ev.target.closest('a,button'))return;const r=book.getBoundingClientRect();const mid=r.left+r.width/2;go(ev.clientX<mid?cur-1:cur+1);});
document.addEventListener('keydown',ev=>{if(ev.target.closest('input,textarea'))return;const d=isDeck();
 if(ev.key==='ArrowRight')d?deckGo(last+1):go(cur+1);if(ev.key==='ArrowLeft')d?deckGo(last-1):go(cur-1);});
document.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',ev=>{ev.stopPropagation();openPage(+b.dataset.go);}));
layout();if(isDeck())deckUI();
addEventListener('resize',()=>{isDeck()?deckUI():layout();});
const h=location.hash.match(/^#p(\d+)$/);if(h)setTimeout(()=>openPage(+h[1],false),400);
})();
'''

def storie_page():
    title = "Il Libro delle Storie — storie di Tempio Pausania e della Gallura | Dimora delle Storie"
    desc = "Il Libro delle Storie della Dimora: articoli su Tempio Pausania, la Gallura, la poesia e la lingua gallurese, da sfogliare come un libro."
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Il Libro delle Storie",
          "url": f"{BASE}/storie", "inLanguage": "it-IT",
          "publisher": {"@type": "LodgingBusiness", "name": "Dimora delle Storie", "url": BASE},
          "blogPost": [{"@type": "BlogPosting", "headline": a["titolo"], "url": f"{BASE}/storie/{a['slug']}", "datePublished": a["data"]} for a in ARTICOLI]}
    h = head(title, desc, f"{BASE}/storie", "/img/peonia-base.jpg", ld)
    h += f"<style>{BOOK_CSS}</style>\n"
    seo = '<section class="indice-seo" aria-label="Indice delle storie">'
    for c in CAPITOLI:
        arts = [a for a in ARTICOLI if a["cap"] == c["id"]]
        seo += f'<div><h2>{c["n"]} · {e(c["titolo"])}</h2>'
        if arts:
            for a in arts:
                seo += f'<p><a href="/storie/{a["slug"]}">{e(a["titolo"])}</a> — {e(a["estratto"])}</p>'
        else:
            seo += f'<p>{e(c["intro"])} Prime storie in arrivo.</p>'
        seo += '</div>'
    seo += '</section>'
    body = f'''  <section style="position:relative;overflow:hidden">
{header_html()}
    <div style="position:relative;text-align:center;padding:8px clamp(20px,4.5vw,64px) 8px;display:flex;flex-direction:column;align-items:center;gap:12px">
      <span style="font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:#8FA2E6">Storie di Tempio · Gallura · Poesia</span>
      <h1 style="margin:0;{SERIF};font-weight:400;font-size:clamp(24px,3.4vw,46px);line-height:1.15;text-transform:uppercase;letter-spacing:.08em;font-variation-settings:'opsz' 11">Il Libro delle <em style="color:#E2B76A">Storie</em></h1>
    </div>
  </section>
  <main class="storie-main">
    <div class="book-wrap">
      <div class="book closed-front" role="region" aria-label="Il Libro delle Storie, da sfogliare">
        {leaves}
      </div>
      <div class="book-shadow" aria-hidden="true"></div>
      <div class="deck" role="region" aria-label="Il Libro delle Storie, da sfogliare">{deck}</div>
      <span class="deck-hint">Sfogliate con il dito o toccate il bordo della pagina</span>
    </div>
    <div class="book-ui">
      <button type="button" class="bk-btn" id="bk-prev" aria-label="Pagina precedente">←</button>
      <span class="bk-count" id="bk-count" aria-live="polite">Copertina</span>
      <button type="button" class="bk-btn" id="bk-next" aria-label="Pagina successiva">→</button>
      <button type="button" class="bk-btn" id="bk-sfx" aria-pressed="true"><span>Pagine: suono sì</span></button>
      <button type="button" class="bk-btn" id="bk-amb" aria-pressed="false"><span>Pianoforte: no</span></button>
    </div>
    {seo}
  </main>
'''
    while '<img src="/img/logo-chiaro.svg" alt="" class="cover-logo">' in body:
        body = body.replace('<img src="/img/logo-chiaro.svg" alt="" class="cover-logo">', LD.svg(cls="cover-logo", start=0.6), 1)
    h += f"<style>{LD.CSS}</style>\n"
    foot = FOOT.replace('</body>', f'<script>{AUDIO_JS}{BOOK_JS}</script>\n{LD.JS}</body>')
    return absolutize(h + BODY_OPEN + body + foot)

ARTICLE_CSS = '''
@media (max-width:440px){.topnav{gap:16px!important;padding:10px 16px!important;font-size:12px!important}}
.art{max-width:720px;margin:0 auto;padding:72px clamp(20px,4.5vw,64px) 96px;font-size:18px;line-height:1.85;color:rgba(239,232,220,.86)}
.art .lead{font-family:'Bodoni Moda',Georgia,serif;font-variation-settings:'opsz' 11;text-transform:uppercase;letter-spacing:.06em;font-size:clamp(16px,1.7vw,20px);line-height:1.75;color:#EFE8DC}
.art .lead::first-letter{float:left;font-size:3.6em;line-height:.8;padding:6px 10px 0 0;color:#E2B76A}
.art h2{font-family:'Bodoni Moda',Georgia,serif;font-variation-settings:'opsz' 11;font-weight:400;font-size:clamp(18px,1.9vw,23px);letter-spacing:.08em;text-transform:uppercase;color:#EFE8DC;margin:56px 0 8px}
.art p{margin:0 0 18px}.art ul{margin:0 0 18px;padding-left:20px}.art li{margin:0 0 10px}
.art a{color:#E2B76A;text-decoration-color:rgba(226,183,106,.4);text-underline-offset:3px}
.art strong{color:#EFE8DC;font-weight:500}
.art blockquote.versi{margin:28px 0 32px;padding:24px 28px;border-left:2px solid #D4A65A;background:rgba(9,12,32,.45)}
.art blockquote.versi p{margin:0 0 14px;line-height:1.75;font-family:'Bodoni Moda',Georgia,serif;font-style:italic;font-variation-settings:'opsz' 11}
.art blockquote.versi p:last-child{margin:0;color:rgba(239,232,220,.72)}
.art blockquote.versi em{font-family:'Bodoni Moda',Georgia,serif;font-variation-settings:'opsz' 11;font-size:1.05em;color:#EFE8DC}
.art .nota-trad{font-size:14px;font-style:italic;color:rgba(239,232,220,.55)}
.fonti{margin-top:64px;padding-top:24px;border-top:1px solid rgba(239,232,220,.14);font-size:14px;line-height:1.7;color:rgba(239,232,220,.6)}
.fonti h3{font-size:11px;letter-spacing:.28em;text-transform:uppercase;font-weight:500;margin:0 0 8px;color:rgba(239,232,220,.7)}
.fonti a{color:rgba(239,232,220,.75)}
.art-nav{display:flex;flex-wrap:wrap;gap:12px;margin-top:48px}
.art-nav a{min-height:44px;box-sizing:border-box;display:inline-flex;align-items:center;padding:0 24px;border-radius:999px;border:1px solid rgba(255,255,255,.2);font-size:12px;letter-spacing:.14em;text-transform:uppercase;text-decoration:none;color:#EFE8DC}
.art-nav a.gold{background:#D4A65A;color:#0F111A;border-color:#D4A65A}
.cv{margin-top:64px}
.art .cv h2{margin:0 0 20px}
.cv-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
@media (max-width:560px){.cv-grid{grid-template-columns:1fr}}
.art .cv-card{display:flex;flex-direction:column;gap:6px;padding:20px 22px;border:1px solid rgba(226,183,106,.3);border-radius:3px;background:rgba(9,12,32,.55);text-decoration:none;color:#EFE8DC;transition:border-color .3s,background .3s}
.art .cv-card:hover{border-color:#E2B76A;background:rgba(18,27,82,.6)}
.cv-card span{font-size:10px;letter-spacing:.26em;text-transform:uppercase;color:#8FA2E6}
.cv-card strong{font-family:'Bodoni Moda',Georgia,serif;font-variation-settings:'opsz' 11;font-weight:400;font-size:16px;line-height:1.35;letter-spacing:.07em;text-transform:uppercase;color:#EFE8DC}
.cv-card em{font-style:normal;font-size:14px;line-height:1.5;color:rgba(239,232,220,.65)}
.art .tab{overflow-x:auto;margin:0 0 20px}
.art table{text-transform:none;width:100%;border-collapse:collapse;font-size:16px;line-height:1.5}
.art th{text-align:left;font-size:11px;letter-spacing:.14em;text-transform:uppercase;font-weight:500;color:#8FA2E6;padding:10px 14px 10px 0;border-bottom:1px solid rgba(226,183,106,.35)}
.art td{text-transform:none;padding:12px 14px 12px 0;border-bottom:1px solid rgba(239,232,220,.14);vertical-align:top}.art td:first-child{color:#EFE8DC}
.dom{border-top:1px solid rgba(239,232,220,.14)}.dom details{border-bottom:1px solid rgba(239,232,220,.14)}
.dom summary{cursor:pointer;list-style:none;position:relative;padding:18px 32px 18px 0;min-height:44px;box-sizing:border-box;color:#EFE8DC;font-size:17px;line-height:1.5}
.dom summary::-webkit-details-marker{display:none}.dom summary::after{content:"+";position:absolute;right:4px;top:14px;color:#E2B76A;font-size:22px}.dom details[open] summary::after{content:"–"}
'''

# dimora legata a ogni storia (le altre storie rimandano a tutte e tre)
DIMORA_DI = {
    "leggenda-dell-antiquario": [("/loft-dell-antiquario", "Loft dell'Antiquario", "Il loft di velluto blu all'ultimo piano")],
    "leggenda-del-viaggiatore": [("/suite-del-viaggiatore", "Suite del Viaggiatore", "Sabbia e oro, affacciata sulla sala da tè")],
    "leggenda-della-latteria": [("/antica-latteria-1930", "Antica Latteria 1930", "Granito a vista e la vasca con i piedini")],
    "leggenda-della-sala-da-te": [("/la-dimora", "La casa", "Il palazzetto del 1930, la sala da tè e il pianoforte")],
}
TRE_DIMORE = [("/loft-dell-antiquario", "Loft dell'Antiquario", "Velluto blu all'ultimo piano"),
              ("/suite-del-viaggiatore", "Suite del Viaggiatore", "Sabbia e oro, sulla sala da tè"),
              ("/antica-latteria-1930", "Antica Latteria 1930", "Granito a vista, dal 1930")]

def continua(a):
    """Fine storia: dove dormire, altre due storie e la guida di Tempio, per non lasciare il lettore senza strada."""
    dim = DIMORA_DI.get(a["slug"], TRE_DIMORE)
    altre = [x for x in sorted(ARTICOLI, key=lambda x: x["data"], reverse=True) if x["slug"] != a["slug"]]
    # prima una storia di un altro capitolo (più varietà), poi la più recente rimasta
    scelte = [x for x in altre if x["cap"] != a["cap"]][:1]
    scelte += [x for x in altre if x not in scelte][:2 - len(scelte)]
    def card(href, k, t, d):
        return f'<a class="cv-card" href="{href}"><span>{e(k)}</span><strong>{e(t)}</strong><em>{e(d)}</em></a>'
    dimore = "".join(card(h, "Dormire qui", t, d) for h, t, d in dim)
    storie = "".join(card("/storie/" + x["slug"], "Leggi anche", x["titolo"], x["sottotitolo"]) for x in scelte)
    guida = card("/tempio-pausania", "Tempio Pausania", "Cosa vedere in città", "Il centro di granito e i dintorni")
    return ('    <nav class="cv" aria-label="Continua il viaggio"><h2>Continua il viaggio</h2>\n'
            f'      <div class="cv-grid">{dimore}{storie}{guida}</div></nav>')

def article_page(a):
    c = cap(a["cap"])
    url = f"{BASE}/storie/{a['slug']}"
    title = f"{a['titolo']} — {a['sottotitolo']} | Dimora delle Storie"
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["titolo"], "description": a["descrizione"],
          "datePublished": a["data"], "dateModified": a.get("aggiornato", a["data"]), "inLanguage": "it-IT", "mainEntityOfPage": url,
          "image": f"{BASE}{a['img']}", "articleSection": c["titolo"],
          "author": {"@type": "Organization", "name": "Dimora delle Storie", "url": BASE},
          "publisher": {"@type": "LodgingBusiness", "name": "Dimora delle Storie", "url": BASE,
                        "address": {"@type": "PostalAddress", "streetAddress": "Piazza Eleonora d'Arborea 6", "postalCode": "07029", "addressLocality": "Tempio Pausania", "addressRegion": "SS", "addressCountry": "IT"}},
          "about": {"@type": "City", "name": "Tempio Pausania"}}
    faq = a.get("faq", [])
    if faq:
        ld = [ld, {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]}]
    domande = ('<h2>Domande frequenti</h2>\n<div class="dom">' + "".join(
        f'<details><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in faq) + '</div>') if faq else ""
    h = head(title, a["descrizione"], url, a["img"], ld, "article") + f"<style>{ARTICLE_CSS}</style>\n"
    pnum = art_page[a["slug"]]
    fonti = "".join(f'<li><a href="{u}" rel="noopener">{e(t)}</a></li>' for t, u in a["fonti"])
    body = f'''  <section style="position:relative;min-height:min(560px,70vh);overflow:hidden;display:flex;flex-direction:column">
    <img src="{a['img']}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.55">
    <div aria-hidden="true" style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,17,26,.75) 0%,rgba(15,17,26,.35) 40%,rgba(15,17,26,1) 100%)"></div>
{header_html()}
    <div style="position:relative;flex:1;display:flex;flex-direction:column;justify-content:flex-end;gap:14px;padding:0 clamp(20px,4.5vw,64px) 48px;max-width:960px">
      <span style="font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:#8FA2E6"><a href="/storie" style="text-decoration:none">Il Libro delle Storie</a> · Capitolo {c["n"]} · {e(c["titolo"])}</span>
      <h1 style="margin:0;{SERIF};font-weight:400;font-size:clamp(24px,3.6vw,50px);line-height:1.18;text-transform:uppercase;letter-spacing:.07em;font-variation-settings:'opsz' 11">{e(a["titolo"])}</h1>
      <p style="margin:0;{SERIF};font-style:italic;text-transform:uppercase;letter-spacing:.07em;font-size:clamp(13px,1.35vw,16px);color:rgba(239,232,220,.8);font-variation-settings:'opsz' 11">{e(a["sottotitolo"])}</p>
      <span style="font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:rgba(239,232,220,.55)"><time datetime="{a['data']}">{e(a["data_it"])}</time></span>
    </div>
  </section>
  <main class="art">
{a["corpo"]}
{domande}
{continua(a)}
    <div class="art-nav"><a class="gold" href="/prenota">Verifica disponibilità</a><a href="https://wa.me/393791656864">Scrivici su WhatsApp</a><a href="/storie#p{pnum}">Torna al libro</a></div>
    {('<aside class="fonti"><h3>Fonti</h3><ul>' + fonti + '</ul></aside>') if fonti else ''}
  </main>
'''
    return absolutize(h + BODY_OPEN + body + FOOT)

os.makedirs(f"{SITE}/storie", exist_ok=True)
open(f"{SITE}/storie.html", "w", encoding="utf-8").write(storie_page())
for a in ARTICOLI:
    open(f"{SITE}/storie/{a['slug']}.html", "w", encoding="utf-8").write(article_page(a))
print("pagine libro:", N, "fogli:", N // 2, "articoli:", art_page)

import subprocess as _sp; os.environ.get("SALTA_SEO") or _sp.run([sys.executable, "-B", os.path.join(SITE, "tools", "seo.py")], check=True, stdout=_sp.DEVNULL)  # ultimo passaggio SEO
