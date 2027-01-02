"""Carnevale tempiese: solo prenotazioni dirette su richiesta, minimo 3 notti.

In Magellano le notti di Carnevale sono bloccate per tutti (portali compresi): qui il sito
le propone «su richiesta». Per aggiornare prezzi, date o dimore esaurite basta cambiare
le costanti e rilanciare `python3 tools/prenota.py`.
Dopo ULTIMO_GIORNO avvisi e modulo spariscono da soli dalle pagine."""
import html, json
e = html.escape

ANNO = 2027
DAL, AL = "2027-02-04", "2027-02-10"      # prima notte / giorno di partenza dell'ultima
MIN_NOTTI = 3
PREZZI = {"loft": (160, 0), "suite": (145, 0), "latteria": (160, 0), "intera": (270, 0)}  # (a notte, pulizia a parte: 0 = compresa)
ESAURITE = []                              # es. ["loft"] quando il Loft è venduto
CAPARRA, CAUZIONE = 50, 200

SERIF = "font-family:'Bodoni Moda',Georgia,serif"

CSS = """
.heroimg{object-position:72% 50%}
.carn .credito,.credito{margin:0;padding:10px clamp(20px,4.5vw,64px) 0;font-size:11px;line-height:1.6;color:rgba(239,232,220,.55)}
.credito a{color:inherit}
.carn{padding:clamp(56px,7vw,96px) clamp(20px,4.5vw,64px) 0}
.carn .apri{max-width:820px;margin:0 0 clamp(40px,5vw,64px)}
.carn .apri .q{margin:0 0 22px;font-family:'Bodoni Moda',Georgia,serif;font-style:italic;font-size:clamp(18px,1.9vw,25px);line-height:1.5;color:#E2B76A;text-transform:uppercase;letter-spacing:.07em}
.carn .apri p{margin:0 0 18px;font-size:17px;line-height:1.8;color:rgba(239,232,220,.82)}
.carn h2,.richiesta h2{margin:0 0 16px;font-family:'Bodoni Moda',Georgia,serif;font-weight:400;font-size:clamp(22px,2.6vw,34px);line-height:1.25;text-transform:uppercase;letter-spacing:.08em}
.carn-dimore{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(250px,100%),1fr));gap:24px}
.carn-d{display:flex;flex-direction:column;border:1px solid rgba(239,232,220,.14);background:rgba(15,17,26,.55)}
.carn-d img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover}
.carn-d .c{display:flex;flex-direction:column;gap:8px;flex:1;padding:22px}
.carn-d .d{font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:rgba(239,232,220,.6)}
.carn-d h3{margin:0;font-family:'Bodoni Moda',Georgia,serif;font-weight:400;font-size:21px;text-transform:uppercase;letter-spacing:.08em}
.carn-d .p{margin:auto 0 0;padding-top:12px;font-size:12px;letter-spacing:.08em;line-height:1.6;text-transform:uppercase;color:rgba(239,232,220,.7)}
.carn-d .p b{display:block;font-family:'Bodoni Moda',Georgia,serif;font-weight:400;font-size:28px;letter-spacing:.04em;color:#EFE8DC}
.carn-d a{display:inline-flex;align-items:center;justify-content:center;min-height:48px;margin-top:8px;border-radius:999px;background:#D4A65A;color:#0F111A;text-decoration:none;font:500 12px 'Inter',system-ui,sans-serif;letter-spacing:.18em;text-transform:uppercase}
.carn-d a:hover{background:#E2B76A}
.carn-d.off{opacity:.5}
.regole{list-style:none;margin:28px 0 0;padding:0}
.regole li{padding:16px 0;border-top:1px solid rgba(239,232,220,.14);font-size:15px;line-height:1.7;color:rgba(239,232,220,.8)}
.regole b{display:block;margin-bottom:2px;font-weight:500;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#E2B76A}
.richiesta .due{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:0 18px}
.modulo input[type=tel],.modulo input[type=date]{display:block;width:100%;box-sizing:border-box;margin-top:8px;padding:14px 16px;min-height:55px;border:1px solid rgba(239,232,220,.22);border-radius:2px;background:rgba(5,7,20,.55);color:#EFE8DC;font:16px/1.6 'Inter',system-ui,sans-serif;letter-spacing:normal;color-scheme:dark}
.modulo textarea{min-height:120px!important}
.modulo .stima{margin:0 0 18px;padding:14px 16px;border-left:2px solid #D4A65A;background:rgba(5,7,20,.4);font-size:14px;line-height:1.7;color:#EFE8DC}
"""

AVVISO_CSS = (".carn-avviso{display:flex;flex-wrap:wrap;gap:10px 24px;align-items:center;justify-content:space-between;margin:0 0 28px;padding:18px 24px;"
              "border:1px solid rgba(226,183,106,.45);background:rgba(212,166,90,.08);font-size:14px;line-height:1.7;color:#EFE8DC}"
              ".carn-avviso a{color:#E2B76A;font-size:12px;letter-spacing:.16em;text-transform:uppercase;white-space:nowrap}")

def avviso():
    """Riga sopra calendari e ricerca: spiega perché le date di Carnevale risultano occupate."""
    return (f'<!--carn--><style>{AVVISO_CSS}</style><div class="carn-avviso" data-fino="{AL}"><span>Carnevale tempiese, 4-10 febbraio {ANNO}: '
            f'si prenota solo su richiesta, minimo {MIN_NOTTI} notti.</span><a href="/carnevale">Prezzi e richiesta →</a></div>'
            "<script>document.querySelectorAll('.carn-avviso').forEach(x=>{if(new Date()>=new Date(x.dataset.fino+'T00:00'))x.remove()})</script><!--/carn-->")

def dati(alloggi):
    """Costanti usate dagli script di /prenota e /carnevale."""
    return json.dumps({"dal": DAL, "al": AL, "min": MIN_NOTTI, "esaurite": ESAURITE,
                       "prezzi": {k: list(v) for k, v in PREZZI.items()},
                       "max": {k: v[2] for k, v in alloggi.items()}, "nomi": {k: v[3] for k, v in alloggi.items()}}, ensure_ascii=False)

FORM_JS = r"""<script>(()=>{const C=__DATI__,f=document.getElementById('form-carnevale');if(!f)return;f.t.value=Date.now();
const W='__WA__',st=document.getElementById('stima'),wa=document.getElementById('wa-carn'),es=document.getElementById('esito'),b=f.querySelector('button');
if(new Date()>=new Date(C.al+'T00:00')){f.innerHTML='<p class="esito">Le richieste per questo Carnevale sono chiuse. <a href="/prenota" style="color:#E2B76A">Cercate altre date →</a></p>';document.querySelectorAll('.carn-d a').forEach(a=>a.remove());return}
const it=s=>s.split('-').reverse().join('/'),notti=()=>f.arrivo.value&&f.partenza.value?Math.round((Date.parse(f.partenza.value)-Date.parse(f.arrivo.value))/864e5):0;
const errore=()=>{const k=f.dimora.value,n=notti();if(!f.arrivo.value||!f.partenza.value)return 'Indicate arrivo e partenza.';
  if(f.arrivo.value<C.dal||f.partenza.value>C.al)return 'Le date di Carnevale vanno dal '+it(C.dal)+' al '+it(C.al)+'.';
  if(n<C.min)return 'A Carnevale il soggiorno minimo è di '+C.min+' notti.';if(+f.ospiti.value>C.max[k])return C.nomi[k]+' ospita al massimo '+C.max[k]+' persone.';return ''};
const agg=()=>{const k=f.dimora.value,n=notti(),er=errore();const p=C.prezzi[k];
  st.textContent=er||(n+' notti a '+C.nomi[k]+': '+(p[0]*n+p[1]).toLocaleString('it-IT')+' € in tutto, pulizia inclusa, esclusa l\'eventuale imposta di soggiorno.');
  const m='Buongiorno, vorrei chiedere la disponibilità per Carnevale: '+C.nomi[k]+(er?'':', dal '+it(f.arrivo.value)+' al '+it(f.partenza.value)+', '+f.ospiti.value+' ospiti')+'.';wa.href=W+'?text='+encodeURIComponent(m)};
const q=new URLSearchParams(location.search);if(q.get('dimora') in C.prezzi)f.dimora.value=q.get('dimora');
for(const k of ['arrivo','partenza']){const v=q.get(k);if(v&&v>=C.dal&&v<=C.al)f[k].value=v}if(/^[1-4]$/.test(q.get('ospiti')||''))f.ospiti.value=q.get('ospiti');
f.addEventListener('input',agg);agg();
document.querySelectorAll('.carn-d a[data-k]').forEach(a=>a.addEventListener('click',()=>{f.dimora.value=a.dataset.k;agg()}));
f.addEventListener('submit',async ev=>{ev.preventDefault();es.textContent='';const er=errore();if(er){es.textContent=er;return}
  if(!f.nome.value.trim()||!f.telefono.value.trim()||!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email.value.trim())){es.textContent='Servono nome, email e telefono.';return}
  if(!f.regole.checked||!f.privacy.checked){es.textContent='Per inviare la richiesta accettate le regole della casa e l\'informativa.';return}
  b.disabled=true;b.textContent='Invio in corso…';
  try{const d={};for(const k of ['nome','email','telefono','dimora','arrivo','partenza','ospiti','altri','messaggio','sito'])d[k]=f[k].value;d.t=+f.t.value;d.regole=f.regole.checked;d.privacy=f.privacy.checked;
    const r=await fetch('/api/carnevale',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)}),j=await r.json().catch(()=>({}));if(!r.ok||!j.ok)throw 0;
    f.innerHTML='<div class="grazie"><h2>Richiesta ricevuta</h2><p>Grazie. La leggiamo di persona e vi rispondiamo al più presto con la conferma o un\'alternativa. La prenotazione è valida solo dopo la nostra conferma e la caparra.</p></div>';f.scrollIntoView({behavior:'smooth',block:'center'})}
  catch(x){es.innerHTML='Non siamo riusciti a inviare la richiesta. Scriveteci su <a href="'+wa.href+'" style="color:#E2B76A">WhatsApp</a>.';b.disabled=false;b.textContent='Invia la richiesta'}})})();</script>"""

def corpo(alloggi, schede, wa):
    carte = ""
    for k, (notte, pul) in PREZZI.items():
        off = k in ESAURITE
        carte += (f'<article class="carn-d{" off" if off else ""}"><img src="{schede[k][0]}" alt="{e(alloggi[k][3])}, Dimora delle Storie" loading="lazy"><div class="c">'
                  f'<span class="d">{e(schede[k][1])}</span><h3>{e(alloggi[k][3])}</h3><p class="p"><b>€ {notte} a notte</b>{MIN_NOTTI} notti: € {notte * MIN_NOTTI + pul}, pulizia inclusa</p>'
                  + ('<p class="p">Esaurita per Carnevale</p>' if off else f'<a href="#richiesta" data-k="{k}">Richiedi</a>') + '</div></article>')
    opz = "".join(f'<option value="{k}">{e(alloggi[k][3])}</option>' for k in PREZZI if k not in ESAURITE)
    regole = [("Ospiti dichiarati", "Prima della conferma chiediamo il nome di ogni ospite. All'arrivo vi accogliamo di persona e verifichiamo i documenti di tutti."),
              ("Solo chi è registrato", "Loft, Suite e Latteria ospitano al massimo 2 persone, la Dimora intera 4. Non sono ammessi altri ospiti, neanche per una visita o per la notte."),
              ("Quiete dalle 23", "Siamo in un palazzo storico del centro: la festa è in piazza, in casa si riposa. Niente feste negli alloggi."),
              ("Niente fumo, niente animali", "In tutti gli alloggi è vietato fumare e non sono ammessi animali."),
              ("Caparra e cauzione", f"Caparra del {CAPARRA}% alla conferma e cauzione di {CAUZIONE} € prima dell'arrivo, con bonifico. La cauzione viene restituita dopo la partenza, se è tutto in ordine.")]
    lista = "".join(f"<li><b>{e(a)}</b>{e(b)}</li>" for a, b in regole)
    js = FORM_JS.replace("__DATI__", dati(alloggi)).replace("__WA__", wa)
    return f"""  <p class="credito">Foto: <a href="https://commons.wikimedia.org/wiki/File:Carnevale_a_Tempio_Pausania_(3300916955).jpg">Stefano Bussolon</a>, <a href="https://creativecommons.org/licenses/by/2.0/deed.it">CC BY 2.0</a>, ritagliata</p>
  <main class="carn">
    <div class="apri">
      <p class="q reveal">«La festa è in piazza, la quiete è in casa.»</p>
      <p class="reveal">Dal giovedì al martedì grasso, dal 4 al 9 febbraio {ANNO}, Tempio Pausania vive il Carrasciali Timpiesu: i carri allegorici, le maschere e il processo a Re Giorgio. La Dimora è nel centro storico: si esce di casa a piedi e si rientra quando si vuole.</p>
      <p class="reveal">Per quei giorni le nostre case si prenotano solo direttamente con noi, su richiesta, per almeno {MIN_NOTTI} notti. Leggiamo ogni richiesta di persona e vi rispondiamo con la conferma.</p>
      <p class="reveal"><a href="/storie/carnevale-di-tempio-pausania-2027" style="color:#E2B76A">Date, sfilate e maschere: la guida al Carnevale di Tempio 2027 →</a></p>
    </div>
    <h2 class="reveal">Le dimore a Carnevale</h2>
    <div class="carn-dimore">{carte}</div>
  </main>
  <section class="scrivi richiesta" id="richiesta">
    <div class="intro">
      <h2 class="reveal">Le regole della casa</h2>
      <p class="reveal">Sono le stesse per tutti, e servono a farvi trovare una casa tranquilla.</p>
      <ul class="regole reveal">{lista}</ul>
    </div>
    <form class="modulo reveal" id="form-carnevale" novalidate>
      <h2>La vostra richiesta</h2>
      <label>Dimora<select name="dimora">{opz}</select></label>
      <div class="due">
        <label>Arrivo<input type="date" name="arrivo" min="{DAL}" max="{AL}" value="{DAL}" required></label>
        <label>Partenza<input type="date" name="partenza" min="{DAL}" max="{AL}" value="2027-02-07" required></label>
      </div>
      <label>Ospiti<select name="ospiti"><option value="1">1 ospite</option><option value="2" selected>2 ospiti</option><option value="3">3 ospiti</option><option value="4">4 ospiti</option></select></label>
      <p class="stima" id="stima" aria-live="polite"></p>
      <label>Nome e cognome<input type="text" name="nome" required maxlength="80" autocomplete="name"></label>
      <div class="due">
        <label>Email<input type="email" name="email" required maxlength="120" autocomplete="email"></label>
        <label>Telefono<input type="tel" name="telefono" required maxlength="30" autocomplete="tel"></label>
      </div>
      <label>Nome degli altri ospiti<input type="text" name="altri" maxlength="200"></label>
      <label>Messaggio (facoltativo)<textarea name="messaggio" maxlength="1500"></textarea></label>
      <div class="hp" aria-hidden="true"><label>Non compilare<input type="text" name="sito" tabindex="-1" autocomplete="off"></label></div>
      <input type="hidden" name="t">
      <label class="check"><input type="checkbox" name="regole" required><span>Ho letto le regole della casa e le accetto anche per gli altri ospiti.</span></label>
      <label class="check"><input type="checkbox" name="privacy" required><span>Ho letto l'informativa qui sotto.</span></label>
      <button type="submit">Invia la richiesta</button>
      <p class="esito" id="esito" role="status" aria-live="polite"></p>
      <p class="privacy">Preferite scriverci? <a id="wa-carn" href="{wa}" style="color:#E2B76A">WhatsApp</a>. La richiesta non è una prenotazione: vale solo dopo la nostra conferma e la caparra.</p>
      <p class="privacy">Informativa: titolare del trattamento è Luca Cossu, Dimora delle Storie, Piazza Eleonora d'Arborea 6, 07029 Tempio Pausania (SS), info@dimoradellestorie.com. Usiamo i dati solo per rispondere alla richiesta e gestire l'eventuale soggiorno, e non li cediamo a terzi. Non inviate qui i documenti d'identità. Tutti i dettagli nella pagina <a href="/privacy" style="color:#E2B76A">Privacy</a>.</p>
    </form>
  </section>
{js}"""
