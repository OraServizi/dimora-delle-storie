"""Testi tedeschi del sito: italiano = traduzione, una riga per testo. Usato da lingue.py.
I nomi propri uguali in tutte le lingue sono in testi_en.py (UGUALI)."""
from testi_en import UGUALI, JS as _EN

META = {
 'index': ('Ferienwohnungen in Tempio Pausania | Dimora delle Storie', 'Drei stilvolle Ferienunterkünfte in der Granit-Altstadt von Tempio Pausania, Nordsardinien. Wohnen in einem restaurierten Haus von 1930, direkt buchen.'),
 'loft-dell-antiquario': ("Loft dell'Antiquario, Ferienwohnung in Tempio Pausania", '45 m² Loft unter dem Dach in der Altstadt von Tempio Pausania, Sardinien: blauer Samt, Pfingstrosen, großes Bad. Für 2 Personen. Direkt buchen.'),
 'suite-del-viaggiatore': ('Suite del Viaggiatore, Suite in Tempio Pausania', '25 m² Suite in der Altstadt von Tempio Pausania, Sardinien: Sand und Gold, großes Bad, Zugang zum Teesalon. Für 2 Personen. Direkt buchen.'),
 'antica-latteria-1930': ('Antica Latteria 1930, Ferienhaus in Tempio Pausania', 'Ein echter Milchladen von 1930 in der Altstadt von Tempio Pausania, Sardinien: 38 m² auf zwei Ebenen, Granit, Badewanne auf Füßen. Für 2 Personen.'),
 'la-dimora-intera': ('Die ganze Dimora: Loft und Suite für 4 in Tempio Pausania', 'Loft und Suite zusammen für bis zu 4 Gäste in der Altstadt von Tempio Pausania, Sardinien. Ideal für Familien und Freunde.'),
 'la-dimora': ('Das Haus: ein Stadthaus von 1930 in Tempio Pausania', 'Ein kleines Stadthaus von 1930 in der Altstadt von Tempio Pausania, Nordsardinien, mit Teesalon, Klavier und Bibliothek.'),
 'tempio-pausania': ('Tempio Pausania, Sardinien: Sehenswürdigkeiten und Tipps', 'Was man in Tempio Pausania sehen sollte: Altstadt aus Granit, Kathedrale, Quellen von Rinaggiu, Nuraghe Majori und Monte Limbara. Mit Tagesrundgang.'),
 'prenota': ('Direkt buchen | Dimora delle Storie, Tempio Pausania', 'Buchen Sie direkt in der Dimora delle Storie in Tempio Pausania, Sardinien: Daten wählen und sofort sehen, welche Unterkünfte frei sind.'),
}

T = {t: t for t in UGUALI.split("|")}
T.update({
 'Dimore':
  'Unterkünfte',
 'La casa':
  'Das Haus',
 'Storie':
  'Geschichten',
 'Contatti':
  'Kontakt',
 'Prenota':
  'Buchen',
 'Dimora delle Storie — torna alla home':
  'Dimora delle Storie — zur Startseite',
 'Privacy':
  'Datenschutz',
 'Cookie':
  'Cookies',
 'Le altre dimore':
  'Die anderen Unterkünfte',
 'Disponibilità':
  'Verfügbarkeit',
 'Scegliete le vostre date':
  'Wählen Sie Ihre Daten',
 'Caricamento del calendario…':
  'Der Kalender wird geladen…',
 'Preferite parlarne con noi?':
  'Möchten Sie lieber mit uns sprechen?',
 'Servizi e dotazioni':
  'Ausstattung',
 'Una leggenda della Dimora':
  'Eine Legende der Dimora',
 'Anche nel Libro delle Storie →':
  'Auch im Buch der Geschichten →',
 'Galleria fotografica':
  'Fotogalerie',
 'Chiudi':
  'Schließen',
 'Foto precedente':
  'Vorheriges Foto',
 'Foto successiva':
  'Nächstes Foto',
 'La Dimora intera · 4 ospiti':
  'Die ganze Dimora · 4 Gäste',
 'La Dimora intera':
  'Die ganze Dimora',
 'Climatizzazione inverno/estate':
  'Klimaanlage und Heizung',
 'Bagno di 9 mq, linea cortesia Laura Biagiotti':
  'Bad mit 9 m², Pflegeserie Laura Biagiotti',
 'Biancheria in cotone, piumini invernali e primaverili':
  'Baumwollwäsche, Winter- und Übergangsdecken',
 'Carnevale tempiese, 4-10 febbraio 2027: si prenota solo su richiesta, minimo 3 notti.':
  'Karneval von Tempio, 4.–10. Februar 2027: Buchung nur auf Anfrage, mindestens 3 Nächte.',
 'Prezzi e richiesta →':
  'Preise und Anfrage →',
 'Eleganza e comfort':
  'Eleganz und Komfort',
 'nel cuore storico di':
  'im historischen Herzen von',
 'Arrivo':
  'Anreise',
 'Partenza':
  'Abreise',
 'Ospiti':
  'Gäste',
 '1 ospite':
  '1 Gast',
 '2 ospiti':
  '2 Gäste',
 '3 ospiti':
  '3 Gäste',
 '4 ospiti':
  '4 Gäste',
 'Verifica disponibilità':
  'Verfügbarkeit prüfen',
 'Seleziona data':
  'Datum wählen',
 'Benvenuti':
  'Willkommen',
 'Un rifugio nel cuore della':
  'Ein Refugium im Herzen der',
 'Città di pietra':
  'Stadt aus Stein',
 ', dove eleganza e storia si fondono. Una residenza del 1930 restaurata con amore: il comfort di oggi, il fascino di ieri.':
  ', in dem Eleganz und Geschichte verschmelzen. Ein liebevoll restauriertes Haus von 1930: der Komfort von heute, der Charme von gestern.',
 'Velluto blu · Peonie · Vetro':
  'Blauer Samt · Pfingstrosen · Glas',
 '01 — ULTIMO PIANO · 45 MQ':
  '01 — OBERSTES STOCKWERK · 45 M²',
 '«Tra le trame del passato, ogni oggetto sussurra una storia unica e irripetibile.»':
  '»Im Gewebe der Vergangenheit flüstert jeder Gegenstand eine einzigartige, unwiederholbare Geschichte.«',
 'Un unico ambiente con la zona notte separabile da una parete scorrevole, angolo cottura a induzione, bagno di 9 mq e le peonie blu della parete floreale. A pochi passi da Piazza Gallura.':
  'Ein offener Raum, dessen Schlafbereich sich mit einer Schiebewand abtrennen lässt, mit Induktionskochnische, 9 m² großem Bad und den blauen Pfingstrosen der Blumenwand. Nur wenige Schritte von der Piazza Gallura.',
 'Climatizzazione · 2 TV QLED 50" · Tavolo per 4 · 2 ospiti':
  'Klimaanlage · 2 QLED-Fernseher 50" · Tisch für 4 · 2 Gäste',
 'Scopri il loft →':
  'Das Loft entdecken →',
 '02 — PRIMO PIANO · 25 MQ':
  '02 — ERSTER STOCK · 25 M²',
 '«Ogni viaggio ci regala non solo nuove terre da scoprire, ma nuove dimensioni di noi stessi da esplorare.»':
  '»Jede Reise schenkt uns nicht nur neue Länder, sondern auch neue Seiten an uns selbst.«',
 "Sabbia e oro, arredi scelti con cura e un bagno di 9 mq: il punto d'appoggio ideale per scoprire Tempio e la Gallura, con accesso alla sala da tè e all'angolo lettura.":
  'Sand und Gold, sorgfältig ausgewählte Möbel und ein 9 m² großes Bad: der ideale Ausgangspunkt für Tempio und die Gallura, mit Zugang zum Teesalon und zur Leseecke.',
 'Scrivania · TV QLED 50" · Climatizzazione · 2 ospiti':
  'Schreibtisch · QLED-Fernseher 50" · Klimaanlage · 2 Gäste',
 'Scopri la suite →':
  'Die Suite entdecken →',
 'Velluto avorio · Ottone · Fiori':
  'Elfenbeinfarbener Samt · Messing · Blumen',
 "Granito · Legno · Vasca d'epoca":
  'Granit · Holz · Nostalgische Badewanne',
 '03 — DUE LIVELLI · 38 MQ':
  '03 — ZWEI EBENEN · 38 M²',
 "Nella palazzina di fronte, dove un tempo si vendeva davvero il latte: travi chiare, il granito della casa lasciato a vista, una vasca con i piedini e un comò d'epoca sotto il lampadario.":
  'Im kleinen Haus gegenüber, wo früher tatsächlich Milch verkauft wurde: helle Balken, der freigelegte Granit des Hauses, eine Badewanne auf Füßen und eine antike Kommode unter dem Kronleuchter.',
 'Vasca con i piedini · Giradischi · Climatizzazione · 2 ospiti':
  'Badewanne auf Füßen · Plattenspieler · Klimaanlage · 2 Gäste',
 'Scopri la latteria →':
  'Die Latteria entdecken →',
 'Gli esterni':
  'Außenansichten',
 "Due palazzetti, uno di fronte all'altro":
  'Zwei kleine Häuser, eines gegenüber dem anderen',
 "La Dimora e l'Antica Latteria si guardano attraverso un vicolo di granito del centro storico: facciate bianche, portoni azzurri, balconi in ferro battuto.":
  'Die Dimora und die Antica Latteria stehen sich an einer Granitgasse der Altstadt gegenüber: weiße Fassaden, hellblaue Haustüren, schmiedeeiserne Balkone.',
 'Scoprite la casa →':
  'Das Haus entdecken →',
 'La facciata della Dimora':
  'Die Fassade der Dimora',
 'Il vicolo':
  'Die Gasse',
 'La palazzina della Latteria, di fronte':
  'Das kleine Haus der Latteria gegenüber',
 'Il blog della Dimora':
  'Der Blog der Dimora',
 'Il Libro delle':
  'Das Buch der',
 "Un libro da sfogliare, con le storie di Tempio e della Gallura: piazze di granito, personaggi, poesia, lingua gallurese e gli appuntamenti dell'anno.":
  'Ein Buch zum Blättern mit den Geschichten von Tempio und der Gallura: Plätze aus Granit, Persönlichkeiten, Poesie, die Sprache der Gallura und die Termine des Jahres.',
 'Ultima storia · Dove dormire a Tempio Pausania':
  'Neueste Geschichte · Übernachten in Tempio Pausania',
 'Sfoglia il libro':
  'Im Buch blättern',
 "La «Città di pietra», nel cuore della Gallura. I porti di Olbia e Golfo Aranci e l'aeroporto di Olbia sono a meno di un'ora; Alghero e Porto Torres a circa un'ora e mezza.":
  'Die »Stadt aus Stein« im Herzen der Gallura. Die Häfen Olbia und Golfo Aranci und der Flughafen Olbia sind weniger als eine Stunde entfernt, Alghero und Porto Torres etwa anderthalb Stunden.',
 'Granito':
  'Granit',
 'Il centro storico è costruito in pietra grigia: case, piazze e chiese dello stesso colore della montagna.':
  'Die Altstadt ist aus grauem Stein gebaut: Häuser, Plätze und Kirchen in der Farbe des Berges.',
 'Sughero':
  'Kork',
 'Le sugherete che circondano la città e una tradizione artigiana che si respira ancora nelle botteghe.':
  'Die Korkeichenwälder rund um die Stadt und eine Handwerkstradition, die in den Werkstätten noch lebendig ist.',
 'La montagna alle spalle di Tempio: sentieri, fonti e panorami fino al mare.':
  'Der Berg hinter Tempio: Wanderwege, Quellen und Ausblicke bis zum Meer.',
 'Scopri la città →':
  'Die Stadt entdecken →',
 'La vostra storia':
  'Ihre Geschichte',
 'comincia qui.':
  'beginnt hier.',
 'Vi aspettiamo alla Dimora delle Storie, dove ogni soggiorno diventa parte della storia di Tempio Pausania. Prenotate direttamente con noi, su WhatsApp o al telefono.':
  'Wir freuen uns auf Sie in der Dimora delle Storie, wo jeder Aufenthalt Teil der Geschichte von Tempio Pausania wird. Buchen Sie direkt bei uns, per WhatsApp oder telefonisch.',
 'Scrivici su WhatsApp':
  'Schreiben Sie uns auf WhatsApp',
 "Il Loft dell'Antiquario: testiera in velluto blu e peonie dipinte, riflessa in un tavolo di vetro":
  "Das Loft dell'Antiquario: Kopfteil aus blauem Samt und gemalte Pfingstrosen, gespiegelt in einem Glastisch",
 'Casa vacanze':
  'Ferienwohnung',
 'Testiera in velluto blu notte e parete con peonie dipinte':
  'Kopfteil aus nachtblauem Samt und Wand mit gemalten Pfingstrosen',
 'Testiera in velluto avorio con cornici in ottone e parete con disegni botanici':
  'Kopfteil aus elfenbeinfarbenem Samt mit Messingrahmen und Wand mit botanischen Zeichnungen',
 "Camera con travi chiare, muro in granito a vista, vasca con piedini e comò d'epoca":
  'Schlafzimmer mit hellen Balken, Granitmauer, Badewanne auf Füßen und antiker Kommode',
 'Apri il Libro delle Storie':
  'Das Buch der Geschichten öffnen',
 'Ultimo piano · 45 mq · 2 ospiti · Tempio Pausania':
  'Oberstes Stockwerk · 45 m² · 2 Gäste · Tempio Pausania',
 '«Tra le trame del passato, ogni oggetto sussurra una storia unica e irripetibile, guardiano del tempo e delle storie che furono.»':
  '»Im Gewebe der Vergangenheit flüstert jeder Gegenstand eine einzigartige, unwiederholbare Geschichte, als Hüter der Zeit und all dessen, was einmal war.«',
 'Un unico ambiente elegante e accogliente, con la zona notte che si separa da una parete scorrevole, un angolo cottura con piastra a induzione e un bagno di 9 mq.':
  'Ein eleganter, einladender offener Raum mit einem Schlafbereich, der sich durch eine Schiebewand abtrennen lässt, einer Kochnische mit Induktionskochfeld und einem 9 m² großen Bad.',
 "La parete floreale di peonie blu, il velluto della testiera e le luci soffuse creano un'atmosfera calda per le sere a Tempio. Il loft è a pochi passi da Piazza Gallura e dal centro storico della «Città di pietra».":
  'Die Blumenwand mit blauen Pfingstrosen, der Samt des Kopfteils und das gedämpfte Licht schaffen eine warme Atmosphäre für die Abende in Tempio. Das Loft liegt nur wenige Schritte von der Piazza Gallura und der Altstadt der »Stadt aus Stein« entfernt.',
 'Letto matrimoniale e zona notte separabile':
  'Doppelbett und abtrennbarer Schlafbereich',
 'Angolo cottura a induzione, stoviglie e attrezzatura':
  'Induktionskochnische mit Geschirr und Küchenutensilien',
 'Tavolo da pranzo per 4 persone':
  'Esstisch für 4 Personen',
 'Divano, scrivania e 2 TV QLED da 50"':
  'Sofa, Schreibtisch und 2 QLED-Fernseher 50"',
 "Il calendario mostra in tempo reale le notti libere del Loft dell'Antiquario. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni.":
  "Der Kalender zeigt in Echtzeit die freien Nächte des Loft dell'Antiquario. Wählen Sie An- und Abreise und dann »Buchen«: Die Buchung wird im sicheren Portal der Dimora abgeschlossen, ohne Vermittlungsgebühren.",
 'Galleria · 13 foto':
  'Galerie · 13 Fotos',
 'Dentro il loft':
  'Im Loft',
 'Il letto e la parete di peonie':
  'Das Bett und die Wand mit den Pfingstrosen',
 'La zona giorno':
  'Der Wohnbereich',
 'La madia e la seconda TV':
  'Das Sideboard und der zweite Fernseher',
 'Il tavolo alla finestra':
  'Der Tisch am Fenster',
 "Il loft da un capo all'altro":
  'Das Loft von einem Ende zum anderen',
 "L'angolo cottura":
  'Die Kochnische',
 'Il caffè del mattino':
  'Der Kaffee am Morgen',
 'Scrivania e TV':
  'Schreibtisch und Fernseher',
 'Il bagno':
  'Das Bad',
 'Il lavabo e la doccia':
  'Waschbecken und Dusche',
 'La linea cortesia':
  'Die Pflegeprodukte',
 'Velluto e cotone':
  'Samt und Baumwolle',
 'Il riflesso nel tavolo':
  'Die Spiegelung im Tisch',
 "La leggenda dell'Antiquario":
  'Die Legende des Antiquars',
 'Nel cuore del centro storico di Tempio Pausania viveva un tempo un antiquario di nome Vittorio Sanna. Nato nel 1875 in una famiglia di commercianti legata da sempre alla città, era un uomo colto e affascinante, con un occhio acuto per il bello e una curiosità che non si spegneva mai.':
  'Mitten in der Altstadt von Tempio Pausania lebte einst ein Antiquar namens Vittorio Sanna. Er wurde 1875 in eine Kaufmannsfamilie geboren, die der Stadt seit jeher verbunden war: ein gebildeter, faszinierender Mann mit scharfem Blick für das Schöne und einer Neugier, die nie erlosch.',
 'Il suo negozio, in una delle vie più antiche della città, era uno scrigno del tempo: oggetti che raccontavano epoche passate e culture lontane, e clienti che arrivavano da tutta la Sardegna. Ma la sua vera passione erano le case antiche, e quando scoprì questo palazzetto di granito, se ne innamorò.':
  'Sein Geschäft in einer der ältesten Straßen der Stadt war eine Schatztruhe der Zeit: Gegenstände, die von vergangenen Epochen und fernen Kulturen erzählten, und Kunden aus ganz Sardinien. Seine wahre Leidenschaft aber galt alten Häusern, und als er dieses kleine Stadthaus aus Granit entdeckte, verliebte er sich auf der Stelle.',
 "Passò lunghi pomeriggi a restaurarne ogni angolo. Dipinse le pareti con colori ricchi e profondi, scelse il vetro, l'argento e il velluto blu, e fece dipingere una grande parete di peonie blu, il fiore all'occhiello della casa. Il loft all'ultimo piano divenne il suo rifugio: lì, tra i libri e i tesori, trovava ispirazione per le sue ricerche.":
  'Lange Nachmittage verbrachte er damit, jeden Winkel zu restaurieren. Er strich die Wände in satten, tiefen Farben, wählte Glas, Silber und blauen Samt und ließ eine große Wand mit blauen Pfingstrosen bemalen, das Glanzstück des Hauses. Das Loft im obersten Stockwerk wurde sein Rückzugsort: Dort, zwischen Büchern und Schätzen, fand er Inspiration für seine Forschungen.',
 "La dimora divenne presto un luogo d'incontro per artisti, scrittori e collezionisti. Si diceva che, tra un bicchiere di vino e una conversazione, Vittorio raccontasse la storia di ogni oggetto, portando i suoi ospiti in un viaggio attraverso il tempo.":
  'Bald wurde das Haus zum Treffpunkt für Künstler, Schriftsteller und Sammler. Man erzählte sich, dass Vittorio bei einem Glas Wein und guten Gesprächen die Geschichte jedes Gegenstands zum Besten gab und seine Gäste auf eine Reise durch die Zeit mitnahm.',
 "Soggiornare oggi alla Dimora delle Storie significa sentire l'eco di quei racconti: ogni stanza custodisce una storia, e la vostra è la prossima.":
  'Wer heute in der Dimora delle Storie wohnt, hört noch das Echo jener Erzählungen: Jedes Zimmer bewahrt eine Geschichte, und Ihre ist die nächste.',
 'Primo piano · 25 mq · 2 ospiti · Tempio Pausania':
  'Erster Stock · 25 m² · 2 Gäste · Tempio Pausania',
 "Una suite accogliente e moderna, pensata per chi ama esplorare il mondo senza rinunciare ai comfort: arredi scelti con cura nei toni della sabbia e dell'oro, e un bagno spazioso di 9 mq.":
  'Eine gemütliche, moderne Suite für alle, die gern die Welt entdecken und dabei nicht auf Komfort verzichten: sorgfältig ausgewählte Möbel in Sand- und Goldtönen und ein großzügiges Bad mit 9 m².',
 "È il punto d'appoggio perfetto per scoprire Tempio Pausania e la Gallura, con accesso all'area comune con angolo lettura e sala da tè.":
  'Der perfekte Ausgangspunkt, um Tempio Pausania und die Gallura zu entdecken, mit Zugang zum Gemeinschaftsbereich mit Leseecke und Teesalon.',
 'Scrivania per lavorare':
  'Schreibtisch zum Arbeiten',
 'Frigorifero con mini ghiacciaia':
  'Kühlschrank mit kleinem Eisfach',
 'TV QLED da 50"':
  'QLED-Fernseher 50"',
 "Accesso alla sala da tè e all'angolo lettura":
  'Zugang zum Teesalon und zur Leseecke',
 'Il calendario mostra in tempo reale le notti libere della Suite del Viaggiatore. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni.':
  'Der Kalender zeigt in Echtzeit die freien Nächte der Suite del Viaggiatore. Wählen Sie An- und Abreise und dann »Buchen«: Die Buchung wird im sicheren Portal der Dimora abgeschlossen, ohne Vermittlungsgebühren.',
 'Galleria · 8 foto':
  'Galerie · 8 Fotos',
 'Dentro la suite':
  'In der Suite',
 'La testiera sabbia e oro':
  'Das Kopfteil in Sand und Gold',
 'La camera e la scrivania':
  'Schlafzimmer und Schreibtisch',
 'Il letto':
  'Das Bett',
 'La scrivania dorata':
  'Der goldene Schreibtisch',
 'Il bagno oro e pietra':
  'Das Bad in Gold und Stein',
 'La doccia':
  'Die Dusche',
 'Il bagno e la porta blu':
  'Das Bad und die blaue Tür',
 'Il pouf senape':
  'Der senfgelbe Pouf',
 'La leggenda del Viaggiatore':
  'Die Legende des Reisenden',
 'Nella primavera del 1929 la diligenza da Terranova si fermò in piazza e ne scese un uomo con gli stivali impolverati, un binocolo al collo e un baule pieno di taccuini. Si chiamava Elia ed era un esploratore: aveva attraversato deserti e foreste, ma diceva di essere arrivato fin lì per una montagna sola, il Limbara.':
  'Im Frühjahr 1929 hielt die Postkutsche aus Terranova auf dem Platz, und ein Mann stieg aus: staubige Stiefel, ein Fernglas um den Hals und eine Truhe voller Notizbücher. Er hieß Elia und war Entdecker. Er hatte Wüsten und Wälder durchquert, doch hierher, so sagte er, sei er wegen eines einzigen Berges gekommen: des Limbara.',
 "A quei tempi il Limbara era popolato di mufloni, e nel cielo sopra le creste giravano falchi e grifoni. Elia partiva prima dell'alba, saliva tra i boschi e le rocce di granito e tornava al tramonto con il taccuino pieno di disegni: le corna a spirale dei mufloni, il volo radente dei falchi, le grandi ali dei grifoni che planavano sulla valle.":
  'Damals lebten am Limbara viele Mufflons, und am Himmel über den Graten kreisten Falken und Gänsegeier. Elia brach vor dem Morgengrauen auf, stieg durch Wälder und Granitfelsen hinauf und kehrte bei Sonnenuntergang mit einem Notizbuch voller Zeichnungen zurück: die gewundenen Hörner der Mufflons, der tiefe Flug der Falken, die weiten Schwingen der Geier, die über das Tal glitten.',
 "Vittorio Sanna gli aveva offerto la stanza al primo piano, quella che si affaccia sulla sala da tè. Elia la riempì di mappe, di piume raccolte lungo i sentieri e di schizzi appesi alle pareti, nei colori della montagna al tramonto: la sabbia del granito e l'oro della luce sulle creste. La sera scendeva nella sala da tè a raccontare, e ripeteva sempre la stessa frase: «Ogni viaggio ci regala non solo nuove terre da scoprire, ma nuove dimensioni di noi stessi da esplorare».":
  'Vittorio Sanna hatte ihm das Zimmer im ersten Stock angeboten, das zum Teesalon hin liegt. Elia füllte es mit Landkarten, mit Federn, die er am Wegesrand gesammelt hatte, und mit Skizzen an den Wänden, in den Farben des Berges bei Sonnenuntergang: der Sand des Granits und das Gold des Lichts auf den Graten. Abends ging er in den Teesalon hinunter und erzählte, und immer wiederholte er denselben Satz: »Jede Reise schenkt uns nicht nur neue Länder, sondern auch neue Seiten an uns selbst.«',
 'Al mattino, prima di salire, passava dalla latteria di Caterina per riempire la borraccia di latte fresco. Restò più a lungo di quanto avesse mai fatto altrove; poi un giorno ripartì, lasciando sul comodino la sua bussola e una riga sul taccuino: «Per chi passa di qui e ha ancora strada da fare». La stanza ha conservato i colori della montagna, ed è ancora il punto di partenza per chi vuole scoprire il Limbara e la Gallura.':
  'Morgens, vor dem Aufstieg, ging er in Caterinas Milchladen vorbei, um seine Feldflasche mit frischer Milch zu füllen. Er blieb länger als je an einem anderen Ort. Dann brach er eines Tages wieder auf und ließ auf dem Nachttisch seinen Kompass zurück und eine Zeile im Notizbuch: »Für alle, die hier vorbeikommen und noch einen Weg vor sich haben.« Das Zimmer hat die Farben des Berges bewahrt und ist noch heute der Ausgangspunkt für alle, die den Limbara und die Gallura entdecken möchten.',
 'Due livelli · 38 mq · 2 ospiti · Tempio Pausania':
  'Zwei Ebenen · 38 m² · 2 Gäste · Tempio Pausania',
 '«Il granito custodisce il fresco del mattino e il calore delle sere: qui il tempo scorre lento, come il latte versato a mano.»':
  '»Der Granit bewahrt die Kühle des Morgens und die Wärme der Abende: Hier fließt die Zeit langsam, wie von Hand eingeschenkte Milch.«',
 'Nella palazzina di fronte alla Dimora, dove nel 1930 si vendeva davvero il latte, con la stessa facciata bianca e lo stesso portone azzurro delle altre dimore.':
  'Im kleinen Haus gegenüber der Dimora, wo 1930 tatsächlich Milch verkauft wurde, mit derselben weißen Fassade und derselben hellblauen Haustür wie die anderen Unterkünfte.',
 'Al piano terra il granito della casa è rimasto a vista: un divano, il tavolo, un giradischi con i vinili e un angolo cottura con piastra a induzione e macchina del caffè. Nel bagno, uno specchio barocco incorniciato dalla pietra e una doccia con luci colorate.':
  'Im Erdgeschoss ist der Granit des Hauses sichtbar geblieben: ein Sofa, der Tisch, ein Plattenspieler mit Vinylplatten und eine Kochnische mit Induktionskochfeld und Kaffeemaschine. Im Bad ein barocker Spiegel, von Stein gerahmt, und eine Dusche mit farbigem Licht.',
 "Una scala bianca sale alla camera, sotto le travi di legno e il lampadario: il letto matrimoniale, un comò d'epoca, i fiori dipinti sulle pareti e, dietro una balaustra, la vasca con i piedini. Lo stile rustico ed elegante della Tempio di una volta.":
  'Eine weiße Treppe führt hinauf ins Schlafzimmer, unter Holzbalken und Kronleuchter: das Doppelbett, eine antike Kommode, gemalte Blumen an den Wänden und, hinter einer Balustrade, die Badewanne auf Füßen. Der rustikale und elegante Stil des alten Tempio.',
 'Camera matrimoniale al piano superiore':
  'Schlafzimmer mit Doppelbett im Obergeschoss',
 'Vasca freestanding con i piedini':
  'Freistehende Badewanne auf Füßen',
 'Doccia con luci colorate':
  'Dusche mit farbigem Licht',
 'Angolo cottura a induzione e macchina del caffè':
  'Induktionskochnische und Kaffeemaschine',
 'Giradischi e selezione di vinili':
  'Plattenspieler und Auswahl an Vinylplatten',
 'Biancheria da letto e da bagno, linea cortesia':
  'Bettwäsche, Handtücher und Pflegeprodukte',
 "Il calendario mostra in tempo reale le notti libere dell'Antica Latteria 1930. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni.":
  'Der Kalender zeigt in Echtzeit die freien Nächte der Antica Latteria 1930. Wählen Sie An- und Abreise und dann »Buchen«: Die Buchung wird im sicheren Portal der Dimora abgeschlossen, ohne Vermittlungsgebühren.',
 'Fuori':
  'Draußen',
 'La palazzina di fronte':
  'Das kleine Haus gegenüber',
 'La Latteria è nella palazzina proprio di fronte alla Dimora: facciata bianca, balcone in ferro battuto e portone azzurro, tra le case di granito del centro storico. Un ingresso tutto suo, a pochi passi dalla sala da tè.':
  'Die Latteria liegt im kleinen Haus direkt gegenüber der Dimora: weiße Fassade, schmiedeeiserner Balkon und hellblaue Haustür, zwischen den Granithäusern der Altstadt. Mit eigenem Eingang, nur wenige Schritte vom Teesalon.',
 'La facciata della Latteria':
  'Die Fassade der Latteria',
 'La Latteria nel vicolo':
  'Die Latteria in der Gasse',
 "L'angolo della palazzina":
  'Die Ecke des kleinen Hauses',
 'La chiave della Latteria':
  'Der Schlüssel der Latteria',
 'Galleria · 18 foto':
  'Galerie · 18 Fotos',
 'Dentro la Latteria':
  'In der Latteria',
 'La camera con la vasca':
  'Das Schlafzimmer mit der Badewanne',
 'Il soggiorno di granito':
  'Das Wohnzimmer aus Granit',
 'La scala e il lampadario':
  'Treppe und Kronleuchter',
 'Il mobile antico':
  'Das antike Möbelstück',
 'Il giradischi':
  'Der Plattenspieler',
 'I vinili':
  'Die Schallplatten',
 'Caffè e tè':
  'Kaffee und Tee',
 'La camera sotto le travi':
  'Das Schlafzimmer unter den Balken',
 'La vasca dietro la balaustra':
  'Die Badewanne hinter der Balustrade',
 'La vasca e il camino':
  'Badewanne und Kamin',
 'La vasca con i piedini':
  'Die Badewanne auf Füßen',
 'Un libro e un bicchiere di rosso':
  'Ein Buch und ein Glas Rotwein',
 'La nicchia di luce':
  'Die Lichtnische',
 'Lo specchio barocco':
  'Der barocke Spiegel',
 'Il lavabo':
  'Das Waschbecken',
 'La doccia a colori':
  'Die Dusche mit farbigem Licht',
 "L'angolo con la porta":
  'Die Ecke mit der Tür',
 'La leggenda della Latteria':
  'Die Legende der Latteria',
 "Nel 1930, nella palazzina di fronte al palazzetto dell'Antiquario, aprì la latteria di Caterina Pes. Ogni mattina, prima che le campane di San Pietro suonassero le sei, i carri scendevano dal Limbara con i bidoni ancora freddi della notte. Caterina li faceva entrare uno alla volta e li allineava contro la parete di granito, che d'estate teneva il latte fresco meglio di qualunque ghiacciaia.":
  '1930 eröffnete im kleinen Haus gegenüber dem des Antiquars der Milchladen von Caterina Pes. Jeden Morgen, bevor die Glocken von San Pietro sechs schlugen, kamen die Karren vom Limbara herunter, mit Kannen, die noch kalt von der Nacht waren. Caterina ließ sie eine nach der anderen hereintragen und reihte sie an der Granitwand auf, die im Sommer die Milch besser kühlte als jeder Eiskeller.',
 "Sul bancone c'erano un mestolo d'ottone, una bilancia e un grammofono. Caterina diceva che il latte si conserva meglio con la musica, e così la via si svegliava ogni giorno con un disco di canti galluresi. Le donne del vicinato arrivavano con le brocche, i bambini con le monete strette nel pugno, e Vittorio Sanna, l'antiquario, attraversava la piazza per la sua tazza di latte caldo, raccontando l'ultimo tesoro trovato.":
  'Auf der Theke standen eine Messingkelle, eine Waage und ein Grammophon. Caterina sagte, Milch halte sich mit Musik besser, und so erwachte die Straße jeden Tag mit einer Schallplatte voller Lieder aus der Gallura. Die Frauen der Nachbarschaft kamen mit ihren Krügen, die Kinder mit Münzen in der geschlossenen Faust, und Vittorio Sanna, der Antiquar, ging über den Platz, um seine Tasse warme Milch zu trinken und von seinem neuesten Fund zu erzählen.',
 'Al piano di sopra, sotto le travi di legno, Caterina aveva la sua stanza: un comò ereditato dalla nonna, un lampadario comprato a Sassari con i risparmi di un anno, e un sogno che raccontava a tutti: una vasca da bagno con i piedini, come quelle dei grandi alberghi del continente.':
  'Im Obergeschoss, unter den Holzbalken, hatte Caterina ihr Zimmer: eine Kommode, geerbt von der Großmutter, einen Kronleuchter, in Sassari mit den Ersparnissen eines Jahres gekauft, und einen Traum, von dem sie allen erzählte: eine Badewanne auf Füßen wie in den großen Hotels auf dem Festland.',
 "La latteria chiuse molti anni dopo, ma la pietra ha custodito tutto: il fresco del mattino, l'odore del legno, l'eco dei dischi. Oggi il giradischi suona di nuovo accanto al granito, un vecchio bidone del latte veglia sui libri del Limbara e, al piano di sopra, la vasca che Caterina aveva tanto sognato aspetta gli ospiti sotto il lampadario.":
  'Der Milchladen schloss viele Jahre später, doch der Stein hat alles bewahrt: die Kühle des Morgens, den Duft des Holzes, das Echo der Schallplatten. Heute spielt der Plattenspieler wieder neben dem Granit, eine alte Milchkanne wacht über die Bücher vom Limbara, und oben wartet die Badewanne, von der Caterina so sehr geträumt hatte, unter dem Kronleuchter auf die Gäste.',
 'La palazzina della Latteria':
  'Das kleine Haus der Latteria',
 'Di fronte alla Dimora, con la stessa facciata bianca e lo stesso portone azzurro: qui nel 1930 si vendeva davvero il latte.':
  'Gegenüber der Dimora, mit derselben weißen Fassade und derselben hellblauen Haustür: Hier wurde 1930 tatsächlich Milch verkauft.',
 'La Dimora, di fronte':
  'Die Dimora gegenüber',
 'Loft + Suite · 70 mq · fino a 4 ospiti':
  'Loft + Suite · 70 m² · bis zu 4 Gäste',
 "«Due storie sotto lo stesso tetto: il velluto blu dell'Antiquario e la sabbia e oro del Viaggiatore.»":
  '»Zwei Geschichten unter einem Dach: der blaue Samt des Antiquars und Sand und Gold des Reisenden.«',
 "Per chi viaggia in quattro, la Dimora si prenota tutta insieme: il Loft dell'Antiquario all'ultimo piano e la Suite del Viaggiatore al primo, due case complete con il proprio bagno, nello stesso palazzo del 1930 nel cuore del centro storico.":
  "Wer zu viert reist, kann die Dimora im Ganzen buchen: das Loft dell'Antiquario im obersten Stockwerk und die Suite del Viaggiatore im ersten Stock, zwei vollständige Unterkünfte mit eigenem Bad, im selben Haus von 1930 mitten in der Altstadt.",
 'È la soluzione per una famiglia, per due coppie di amici o per chi desidera la Dimora tutta per sé, con la tranquillità di non dividere la casa con altri ospiti.':
  'Die Lösung für eine Familie, für zwei befreundete Paare oder für alle, die die Dimora ganz für sich haben möchten, ohne das Haus mit anderen Gästen zu teilen.',
 'Scoprite la casa':
  'Das Haus entdecken',
 'Ultimo piano · 45 mq · 2 ospiti':
  'Oberstes Stockwerk · 45 m² · 2 Gäste',
 'Primo piano · 25 mq · 2 ospiti':
  'Erster Stock · 25 m² · 2 Gäste',
 'Le date per la Dimora intera':
  'Die Termine für die ganze Dimora',
 'Il calendario mostra le notti in cui Loft e Suite sono liberi insieme. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni.':
  'Der Kalender zeigt die Nächte, in denen Loft und Suite gleichzeitig frei sind. Wählen Sie An- und Abreise und dann »Buchen«: Die Buchung wird im sicheren Portal der Dimora abgeschlossen, ohne Vermittlungsgebühren.',
 'La facciata della Dimora delle Storie, Tempio Pausania':
  'Die Fassade der Dimora delle Storie, Tempio Pausania',
 "Loft dell'Antiquario, la parete delle peonie blu":
  "Loft dell'Antiquario, die Wand mit den blauen Pfingstrosen",
 'Suite del Viaggiatore, la testiera sabbia e oro':
  'Suite del Viaggiatore, das Kopfteil in Sand und Gold',
 '«Ogni pietra di questo palazzetto racconta una storia, un legame con la città che lo circonda.»':
  '»Jeder Stein dieses kleinen Stadthauses erzählt eine Geschichte, eine Verbindung zu der Stadt, die es umgibt.«',
 'Un palazzetto del 1930':
  'Ein Stadthaus von 1930',
 'Nel centro storico di Tempio Pausania, a pochi passi da Piazza Gallura, una residenza del 1930 restaurata con cura per unire il comfort di oggi al fascino della casa di una volta.':
  'In der Altstadt von Tempio Pausania, nur wenige Schritte von der Piazza Gallura: ein Haus von 1930, sorgfältig restauriert, um den Komfort von heute mit dem Charme eines alten Hauses zu verbinden.',
 "Tre dimore indipendenti, il Loft dell'Antiquario, la Suite del Viaggiatore e, nella palazzina di fronte, l'Antica Latteria 1930, e al centro della casa uno spazio comune: la sala da tè.":
  "Drei unabhängige Unterkünfte, das Loft dell'Antiquario, die Suite del Viaggiatore und im kleinen Haus gegenüber die Antica Latteria 1930, und im Herzen des Hauses ein gemeinsamer Raum: der Teesalon.",
 'La facciata':
  'Die Fassade',
 'La facciata chiara tra le case di granito, i balconi in ferro battuto e il portone azzurro: è la Tempio di pietra, la «Città di pietra», che si vede dalla finestra.':
  'Die helle Fassade zwischen den Granithäusern, die schmiedeeisernen Balkone und die hellblaue Haustür: Vom Fenster blickt man auf das steinerne Tempio, die »Stadt aus Stein«.',
 'Nella piazza adiacente ci sono parcheggi gratuiti.':
  'Auf dem angrenzenden Platz gibt es kostenlose Parkplätze.',
 'La facciata dalla via laterale':
  'Die Fassade von der Seitenstraße aus',
 'Il balcone fiorito':
  'Der blühende Balkon',
 'Il portone azzurro':
  'Die hellblaue Haustür',
 'La targa della Dimora':
  'Das Schild der Dimora',
 "La scala d'ingresso":
  'Die Eingangstreppe',
 'Tè · Poesia · Pianoforte':
  'Tee · Poesie · Klavier',
 'La sala da tè':
  'Der Teesalon',
 'Sala da tè':
  'Teesalon',
 "Al centro della Dimora c'è la stanza più amata della casa: il pianoforte verticale, il divano d'epoca a righe, la vetrina con i libri su Tempio e sulla Gallura e un tavolino per il tè e il caffè.":
  'In der Mitte der Dimora liegt der beliebteste Raum des Hauses: das Klavier, das antike gestreifte Sofa, die Vitrine mit Büchern über Tempio und die Gallura und ein Tischchen für Tee und Kaffee.',
 'È lo spazio comune degli ospiti, pensato per le ore lente: una tazza di tè, una poesia, una musica.':
  'Er ist der gemeinsame Raum der Gäste, gedacht für die langsamen Stunden: eine Tasse Tee, ein Gedicht, etwas Musik.',
 'Il tè':
  'Der Tee',
 'Il rito del pomeriggio':
  'Das Ritual am Nachmittag',
 "Un tavolino d'epoca con il servizio da tè e da caffè, le tazze di porcellana e il tempo che rallenta. Il momento giusto per scegliere un libro dalla vetrina o pianificare la giornata.":
  'Ein antikes Tischchen mit Tee- und Kaffeeservice, Porzellantassen und einer Zeit, die langsamer vergeht. Der richtige Moment, um ein Buch aus der Vitrine zu wählen oder den Tag zu planen.',
 'Il pianoforte':
  'Das Klavier',
 'Il cuore della sala':
  'Das Herz des Salons',
 "Il pianoforte verticale con i candelieri d'ottone è il centro della stanza. La musica è di casa a Tempio: qui è nato Gavino Gabriel, compositore e studioso dei canti della Gallura.":
  'Das Klavier mit den Messingleuchtern ist der Mittelpunkt des Raums. Musik ist in Tempio zu Hause: Hier wurde Gavino Gabriel geboren, Komponist und Erforscher der Gesänge der Gallura.',
 'La poesia':
  'Die Poesie',
 'Versi da leggere la sera':
  'Verse für den Abend',
 'La Gallura ha una tradizione poetica antica: a Tempio è nato Don Baignu, Gavino Pes, tra i grandi poeti sardi del Settecento. Nel Libro delle Storie un capitolo intero è dedicato alla poesia.':
  'Die Gallura hat eine alte Dichtertradition: In Tempio wurde Don Baignu geboren, Gavino Pes, einer der großen sardischen Dichter des 18. Jahrhunderts. Im Buch der Geschichten ist ein ganzes Kapitel der Poesie gewidmet.',
 'Il pianoforte verticale':
  'Das Klavier',
 'Note':
  'Noten',
 "L'angolo del tè e del caffè":
  'Die Ecke für Tee und Kaffee',
 'La leggenda della sala da tè':
  'Die Legende des Teesalons',
 "Il pianoforte verticale arrivò al palazzetto in un pomeriggio d'autunno, su un carro tirato dai buoi, avvolto nelle coperte di lana. Vittorio Sanna l'aveva scambiato a Sassari con una pendola del Settecento, e lo fece sistemare nella stanza al centro della casa, con due candelieri d'ottone accesi sul leggio.":
  'Das Klavier kam an einem Herbstnachmittag ins Haus, auf einem Ochsenkarren, in Wolldecken gehüllt. Vittorio Sanna hatte es in Sassari gegen eine Pendeluhr aus dem 18. Jahrhundert eingetauscht und ließ es im Raum in der Mitte des Hauses aufstellen, mit zwei brennenden Messingleuchtern am Notenpult.',
 "Da quel giorno la stanza ebbe un nome: la sala da tè. Ogni giovedì, quando il sole scendeva dietro le case di granito, Vittorio apriva la porta agli amici. Il tè si serviva nelle tazze di porcellana, qualcuno si sedeva al pianoforte e, tra una musica e l'altra, si leggevano poesie, in italiano e in gallurese, da un libro rilegato in pelle che stava sempre sul tavolino.":
  'Seit jenem Tag hatte der Raum einen Namen: der Teesalon. Jeden Donnerstag, wenn die Sonne hinter den Granithäusern unterging, öffnete Vittorio seinen Freunden die Tür. Der Tee wurde in Porzellantassen serviert, jemand setzte sich ans Klavier, und zwischen zwei Musikstücken wurden Gedichte gelesen, auf Italienisch und in der Sprache der Gallura, aus einem ledergebundenen Buch, das immer auf dem Tischchen lag.',
 "Caterina portava la panna della latteria per i dolci, Elia arrivava dal Limbara con gli stivali ancora impolverati e una storia nuova da raccontare. Si diceva che alla Dimora nessuna sera finisse senza una poesia letta ad alta voce e senza un'ultima nota di pianoforte lasciata sospesa nell'aria.":
  'Caterina brachte Sahne aus dem Milchladen für das Gebäck, Elia kam vom Limbara mit noch staubigen Stiefeln und einer neuen Geschichte. Man erzählte sich, dass in der Dimora kein Abend ohne ein laut gelesenes Gedicht und ohne eine letzte, in der Luft schwebende Klaviernote zu Ende ging.',
 'Oggi il pianoforte è ancora lì, accanto al divano a righe, e la vetrina custodisce i libri su Tempio e sulla Gallura. Basta sedersi con una tazza di tè, aprire una pagina a caso e lasciare che la casa racconti la sua storia.':
  'Noch heute steht das Klavier dort, neben dem gestreiften Sofa, und die Vitrine bewahrt die Bücher über Tempio und die Gallura. Setzen Sie sich einfach mit einer Tasse Tee hin, schlagen Sie irgendeine Seite auf und lassen Sie das Haus seine Geschichte erzählen.',
 'Il Libro delle Storie':
  'Das Buch der Geschichten',
 'Sfogliate le storie di Tempio e le poesie della Gallura con il pianoforte in sottofondo. E se avete una storia da raccontare, scrivetela per il Libro.':
  'Blättern Sie bei leiser Klaviermusik durch die Geschichten von Tempio und die Gedichte der Gallura. Und wenn Sie selbst eine Geschichte zu erzählen haben, schreiben Sie sie für das Buch.',
 'Apri il libro →':
  'Das Buch öffnen →',
 'Scrivi la tua storia':
  'Schreiben Sie Ihre Geschichte',
 'Dove dormire':
  'Übernachten',
 'Le dimore':
  'Die Unterkünfte',
 'Ultimo piano · 45 mq':
  'Oberstes Stockwerk · 45 m²',
 'Primo piano · 25 mq':
  'Erster Stock · 25 m²',
 'Due livelli · 38 mq':
  'Zwei Ebenen · 38 m²',
 'La Dimora delle Storie tra le case di granito del centro storico di Tempio Pausania':
  'Die Dimora delle Storie zwischen den Granithäusern der Altstadt von Tempio Pausania',
 'Gallura · Sardegna':
  'Gallura · Sardinien',
 'La Città di pietra ai piedi del Limbara':
  'Die Stadt aus Stein am Fuß des Limbara',
 'Cosa vedere a Tempio Pausania':
  'Sehenswertes in Tempio Pausania',
 "Tempio sorge su un altopiano di granito a circa 566 metri, ai piedi del Monte Limbara, e conta circa 14 mila abitanti. Il centro storico si gira tutto a piedi partendo dalla Dimora, in piazza Eleonora d'Arborea: ecco i luoghi da non perdere.":
  "Tempio liegt auf einer Granithochebene in etwa 566 Metern Höhe, am Fuß des Monte Limbara, und hat rund 14.000 Einwohner. Die Altstadt lässt sich von der Dimora an der Piazza Eleonora d'Arborea aus ganz zu Fuß erkunden: Das sollten Sie nicht verpassen.",
 'La Cattedrale di San Pietro':
  'Die Kathedrale San Pietro',
 "Interamente in blocchi di granito, è il cuore religioso della città. Nata all'inizio del Duecento, fu rifatta tra il 1832 e il 1839 e riconsacrata cattedrale: dentro, altari e pulpito in marmo in stile barocco genovese.":
  'Ganz aus Granitblöcken gebaut, ist sie das religiöse Herz der Stadt. Sie entstand Anfang des 13. Jahrhunderts, wurde zwischen 1832 und 1839 erneuert und wieder zur Kathedrale geweiht: im Inneren Altäre und Kanzel aus Marmor im genuesischen Barock.',
 "L'Oratorio del Rosario":
  'Das Oratorio del Rosario',
 "Di fronte alla Cattedrale, eretto probabilmente tra il XIII e il XIV secolo. Secondo la tradizione sorge dove in età romana c'era un tempio dedicato a Castore e Polluce.":
  'Gegenüber der Kathedrale, vermutlich zwischen dem 13. und 14. Jahrhundert errichtet. Der Überlieferung nach steht es dort, wo sich in römischer Zeit ein Tempel für Castor und Pollux befand.',
 'La chiesa di Santa Croce':
  'Die Kirche Santa Croce',
 "Accanto alla Cattedrale, di origine duecentesca: con lei e con l'Oratorio forma il principale complesso religioso di Tempio. A dicembre la sua facciata si accende con il videomapping di Natale.":
  'Neben der Kathedrale, ursprünglich aus dem 13. Jahrhundert: Zusammen mit ihr und dem Oratorium bildet sie das wichtigste religiöse Ensemble von Tempio. Im Dezember leuchtet ihre Fassade im weihnachtlichen Videomapping.',
 'La chiesa del Purgatorio':
  'Die Kirche del Purgatorio',
 'Nella piccola piazza omonima, è legata a una storia di sangue e di penitenza: secondo la tradizione la fece costruire un nobile della famiglia Misorro per espiare le sue colpe.':
  'Sie steht am gleichnamigen kleinen Platz und ist mit einer Geschichte von Blut und Buße verbunden: Der Überlieferung nach ließ sie ein Adliger der Familie Misorro bauen, um seine Schuld zu sühnen.',
 'San Francesco e Nostra Signora del Pilar':
  'San Francesco und Nostra Signora del Pilar',
 "La chiesa e il convento di San Francesco (1543-48) sono considerati la prima testimonianza rinascimentale della Sardegna; il Pilar ha invece un'aria tutta spagnola.":
  'Kirche und Kloster San Francesco (1543–48) gelten als erstes Zeugnis der Renaissance auf Sardinien; die Kirche del Pilar wirkt dagegen ganz spanisch.',
 'Il Teatro del Carmine':
  'Das Teatro del Carmine',
 "Il piccolo, elegante teatro cittadino in stile liberty. Sulla stessa piazza, nell'ex collegio degli Scolopi, il museo dedicato al tenore tempiese Bernardo De Muro (1881-1955), a ingresso libero.":
  'Das kleine, elegante Jugendstiltheater der Stadt. Am selben Platz, im ehemaligen Kolleg der Piaristen, liegt das Museum für den aus Tempio stammenden Tenor Bernardo De Muro (1881–1955), Eintritt frei.',
 "Dedicata a Fabrizio De André, che in Gallura visse a lungo, con un'installazione progettata insieme a Renzo Piano.":
  'Dem Liedermacher Fabrizio De André gewidmet, der lange in der Gallura lebte, mit einer gemeinsam mit Renzo Piano entworfenen Installation.',
 'Le Fonti di Rinaggiu':
  'Die Quellen von Rinaggiu',
 'In fondo al viale alberato di Fonte Nuova, una passeggiata di pochi minuti: le sorgenti di acqua oligominerale hanno reso Tempio famosa per le sue acque.':
  'Am Ende der Allee Fonte Nuova, wenige Gehminuten entfernt: Die Quellen mit mineralarmem Wasser haben Tempio für sein Wasser berühmt gemacht.',
 'I palazzi di granito':
  'Die Granithäuser',
 'Facciate in blocchi di pietra grigia e strade lastricate: per questo Tempio è la «Città di pietra». Al tramonto, con i lampioni accesi, la pietra prende un colore caldo.':
  'Fassaden aus grauen Steinblöcken und gepflasterte Straßen: Deshalb ist Tempio die »Stadt aus Stein«. Bei Sonnenuntergang, wenn die Laternen angehen, nimmt der Stein eine warme Farbe an.',
 'La suppa cuata':
  'Die Suppa cuata',
 'Il piatto simbolo della cucina gallurese, da assaggiare nei locali del centro con un bicchiere di Vermentino di Gallura.':
  'Das typische Gericht der Küche der Gallura, zu probieren in den Lokalen der Altstadt mit einem Glas Vermentino di Gallura.',
 'Nei dintorni: nuraghi, Limbara e mare':
  'In der Umgebung: Nuraghen, Limbara und Meer',
 'Tra montagna e mare: una base tranquilla per scoprire tutta la Gallura.':
  'Zwischen Bergen und Meer: ein ruhiger Ausgangspunkt, um die ganze Gallura zu entdecken.',
 'Il Nuraghe Majori':
  'Der Nuraghe Majori',
 'A circa 2 km dalla città, lungo la statale per Palau, in mezzo a un bosco di sughere e lecci: è il nuraghe meglio conservato di Tempio, abitato tra il 1400 e il 900 a.C. (ingresso a pagamento).':
  'Etwa 2 km von der Stadt an der Staatsstraße nach Palau, mitten in einem Wald aus Kork- und Steineichen: der am besten erhaltene Nuraghe von Tempio, bewohnt zwischen 1400 und 900 v. Chr. (Eintritt kostenpflichtig).',
 "Alle spalle della città. La cima di Punta Balistreri arriva a 1.359 metri; il sentiero «la sommità», lungo 12 km, attraversa i boschi e il giardino del Pavari. D'estate, lungo il Rio Pisciaroni, ci sono le piscine naturali.":
  'Gleich hinter der Stadt. Der Gipfel Punta Balistreri erreicht 1.359 Meter; der 12 km lange Weg »la sommità« führt durch die Wälder und den Garten von Pavari. Im Sommer locken am Rio Pisciaroni natürliche Badebecken.',
 'Un grande inselberg di granito che si alza isolato nella campagna: monumento naturale, uno dei paesaggi più fotografati della Gallura.':
  'Ein großer Inselberg aus Granit, der einsam aus der Landschaft ragt: ein Naturdenkmal und eine der meistfotografierten Landschaften der Gallura.',
 'Il mare della Gallura':
  'Das Meer der Gallura',
 'Le spiagge del nord Sardegna sono in media a una cinquantina di chilometri: si raggiungono in giornata.':
  'Die Strände Nordsardiniens liegen im Schnitt rund fünfzig Kilometer entfernt: gut für einen Tagesausflug.',
 'A febbraio il Carnevale storico tempiese, con i carri allegorici e il processo a Re Giorgio, riempie le piazze del centro.':
  'Im Februar füllt der historische Karneval von Tempio mit seinen Festwagen und dem Prozess gegen Re Giorgio, den König des Karnevals, die Plätze der Altstadt.',
 'Un giorno a piedi nel centro':
  'Ein Tag zu Fuß in der Altstadt',
 "Un itinerario semplice per vedere il meglio della Città di pietra senza mai prendere l'auto.":
  'Ein einfacher Rundgang zu den schönsten Orten der Stadt aus Stein, ganz ohne Auto.',
 'Mattina':
  'Vormittag',
 "Dalla Dimora, in piazza Eleonora d'Arborea, si sale a piazza San Pietro: Cattedrale, Oratorio del Rosario e Santa Croce. Poi la chiesa del Purgatorio e le vie lastricate fino a piazza Gallura.":
  "Von der Dimora an der Piazza Eleonora d'Arborea geht es hinauf zur Piazza San Pietro: Kathedrale, Oratorio del Rosario und Santa Croce. Danach die Kirche del Purgatorio und die gepflasterten Gassen bis zur Piazza Gallura.",
 'Pranzo':
  'Mittagessen',
 'Suppa cuata e Vermentino in uno dei locali del centro.':
  'Suppa cuata und Vermentino in einem der Lokale der Altstadt.',
 'Pomeriggio':
  'Nachmittag',
 'Teatro del Carmine e museo Bernardo De Muro, poi piazza Faber e la passeggiata nel viale di Fonte Nuova fino alle Fonti di Rinaggiu.':
  'Teatro del Carmine und Museum Bernardo De Muro, dann Piazza Faber und der Spaziergang durch die Allee Fonte Nuova bis zu den Quellen von Rinaggiu.',
 'Sera':
  'Abend',
 'Il centro con le luci sul granito e, per chiudere, una tazza di tè nella sala del pianoforte della Dimora.':
  'Die Altstadt mit den Lichtern auf dem Granit und zum Abschluss eine Tasse Tee im Klaviersalon der Dimora.',
 'Come arrivare':
  'Anreise',
 'In aereo':
  'Mit dem Flugzeug',
 "Olbia Costa Smeralda è l'aeroporto più vicino, a circa 50 km (poco meno di un'ora in auto). Alghero è a circa 100 km.":
  'Olbia Costa Smeralda ist der nächstgelegene Flughafen, etwa 50 km entfernt (knapp eine Autostunde). Alghero liegt etwa 100 km entfernt.',
 'In nave':
  'Mit der Fähre',
 "I porti di Olbia e Golfo Aranci sono a meno di un'ora di strada.":
  'Die Häfen Olbia und Golfo Aranci sind weniger als eine Stunde Fahrt entfernt.',
 'In autobus':
  'Mit dem Bus',
 "La linea ARST 602 collega Olbia e Tempio in circa un'ora e venti: verificate gli orari sul sito ARST.":
  'Die ARST-Linie 602 verbindet Olbia und Tempio in etwa einer Stunde und zwanzig Minuten: Bitte prüfen Sie die Fahrzeiten auf der Website von ARST.',
 'Dal Libro delle Storie':
  'Aus dem Buch der Geschichten',
 'Le storie di Tempio, dei suoi personaggi e della Gallura, da sfogliare come un libro antico.':
  'Die Geschichten von Tempio, seinen Persönlichkeiten und der Gallura, zum Blättern wie in einem alten Buch.',
 'Leggi la storia →':
  'Zur Geschichte →',
 'Dove dormire a Tempio Pausania':
  'Übernachten in Tempio Pausania',
 'Carnevale di Tempio Pausania 2027':
  'Karneval in Tempio Pausania 2027 (auf Italienisch)',
 "Badesi e Isola Rossa sono a circa 35 chilometri, Vignola Mare a 43, Palau e Santa Teresa Gallura entro un'ora d'auto: la mattina si sceglie la costa, la sera si torna al fresco della collina.":
  'Badesi und Isola Rossa liegen rund 35 Kilometer entfernt, Vignola Mare 43, Palau und Santa Teresa Gallura innerhalb einer Autostunde: Morgens wählt man die Küste, abends kehrt man in die Frische der Hügel zurück.',
 "Le spiagge più vicine, Badesi e Isola Rossa, sono a circa 35 chilometri, 35-40 minuti in auto. Vignola Mare è a 43 chilometri, circa 45 minuti. Palau, Porto Pollo e Santa Teresa Gallura si raggiungono entro un'ora.":
  'Die nächsten Strände, Badesi und Isola Rossa, sind rund 35 Kilometer entfernt, 35-40 Minuten mit dem Auto. Vignola Mare liegt 43 Kilometer entfernt, etwa 45 Minuten. Palau, Porto Pollo und Santa Teresa Gallura erreicht man innerhalb einer Stunde.',
 'Le spiagge più vicine →':
  'Die nächsten Strände →',
 'Le spiagge più vicine a Tempio Pausania':
  'Die Strände in der Nähe von Tempio Pausania (auf Italienisch)',
 'Natale nella Città di pietra':
  'Weihnachten in der Stadt aus Stein',
 'Domande frequenti':
  'Häufige Fragen',
 'Quanto tempo serve per visitare Tempio Pausania?':
  'Wie viel Zeit braucht man für Tempio Pausania?',
 'Il centro storico si vede bene in una giornata a piedi. Con due o tre notti si aggiungono il Nuraghe Majori, il Monte Limbara e una giornata al mare.':
  'Die Altstadt lässt sich gut an einem Tag zu Fuß besichtigen. Mit zwei oder drei Nächten kommen der Nuraghe Majori, der Monte Limbara und ein Tag am Meer dazu.',
 'Il centro storico si gira a piedi?':
  'Kann man die Altstadt zu Fuß erkunden?',
 "Sì: le chiese, i palazzi di granito, il Teatro del Carmine e piazza Faber sono a pochi minuti l'uno dall'altro. Anche le Fonti di Rinaggiu si raggiungono a piedi lungo il viale di Fonte Nuova.":
  'Ja: Die Kirchen, die Granithäuser, das Teatro del Carmine und die Piazza Faber liegen nur wenige Minuten voneinander entfernt. Auch die Quellen von Rinaggiu erreicht man zu Fuß über die Allee Fonte Nuova.',
 'Quanto dista il mare da Tempio Pausania?':
  'Wie weit ist das Meer von Tempio Pausania entfernt?',
 'Le spiagge del nord Sardegna sono in media a una cinquantina di chilometri: Tempio è una base tranquilla tra montagna e mare.':
  'Die Strände Nordsardiniens liegen im Schnitt rund fünfzig Kilometer entfernt: Tempio ist ein ruhiger Ausgangspunkt zwischen Bergen und Meer.',
 'Dove dormire per visitare Tempio?':
  'Wo übernachtet man am besten in Tempio?',
 "Nel centro storico, per avere tutto a piedi. La Dimora delle Storie è in piazza Eleonora d'Arborea, con tre dimore per due persone ciascuna, o quattro con la Dimora intera.":
  "In der Altstadt, um alles zu Fuß zu erreichen. Die Dimora delle Storie liegt an der Piazza Eleonora d'Arborea, mit drei Unterkünften für je zwei Personen oder für vier mit der ganzen Dimora.",
 'Dalla città alla Dimora':
  'Von der Stadt zur Dimora',
 'Dal cielo della Gallura fino alla vostra stanza · video in arrivo':
  'Vom Himmel der Gallura bis in Ihr Zimmer · Video folgt',
 'Tre dimore in una residenza del 1930, nel cuore del centro storico.':
  'Drei Unterkünfte in einem Haus von 1930, mitten in der Altstadt.',
 'Fonti:':
  'Quellen:',
 'Cattedrale di San Pietro':
  'Kathedrale San Pietro',
 'Museo Bernardo De Muro':
  'Museum Bernardo De Muro',
 'Idese, Ministero della Cultura':
  'Idese, italienisches Kulturministerium',
 'Il centro storico di Tempio Pausania':
  'Die Altstadt von Tempio Pausania',
 'Prenotazione diretta · senza commissioni':
  'Direkt buchen · ohne Vermittlungsgebühren',
 'Prenota il tuo soggiorno':
  'Buchen Sie Ihren Aufenthalt',
 'Prenotazione diretta':
  'Direkt buchen',
 'Quando arrivate?':
  'Wann reisen Sie an?',
 'Indicate le date e il numero di ospiti: vi mostriamo subito quali dimore sono libere. Prenotando qui, direttamente con noi, non pagate commissioni.':
  'Geben Sie Ihre Daten und die Zahl der Gäste an: Wir zeigen Ihnen sofort, welche Unterkünfte frei sind. Wenn Sie hier direkt bei uns buchen, zahlen Sie keine Vermittlungsgebühren.',
 'La Dimora intera (Loft + Suite)':
  'Die ganze Dimora (Loft + Suite)',
 "La Dimora intera — Loft dell'Antiquario e Suite del Viaggiatore":
  "Die ganze Dimora — Loft dell'Antiquario und Suite del Viaggiatore",
 'Pianoforte':
  'Klavier',
 'Libreria con testi sulla Gallura':
  'Bibliothek mit Büchern über die Gallura',
 'Parcheggio gratuito nella piazza adiacente':
  'Kostenlose Parkplätze auf dem angrenzenden Platz',
 'Cultura':
  'Kultur',
 'Natura':
  'Natur',
 'Enogastronomia':
  'Essen und Wein',
 'Prenota — Dimora delle Storie':
  'Buchen — Dimora delle Storie',
})

# Messaggi degli script: stesso ordine di JS in testi_en.py (None = come in inglese)
_JS = [
 "checkIn:'Anreise',checkOut:'Abreise',nights:'Nächte',book:'Buchen',pax:'Gäste',children:'Kinder',childrenAge:'Alter'",
 "selectable:'Frei',notSelectable:'Nicht wählbar',notAvailable:'Belegt',legend:'Legende'",
 "'Wählen Sie An- und Abreise'",
 "('Vom '+it(f)+' bis '+it(t)+(p?' · '+p+(p==1?' Gast':' Gäste'):''))",
 "('Anreise '+it(f)+' · bitte Abreise wählen')",
 'Der Kalender konnte nicht geladen werden. Schreiben Sie uns auf <a href="https://wa.me/393791656864">WhatsApp</a>, um Ihre Daten zu prüfen.',
 "language:'de'",
 "&lang=de'",
 "' insgesamt, Reinigung inklusive</p>'",
 '</b> insgesamt, Reinigung inklusive</p>',
 "toLocaleString('de-DE')",
 "(pr&&pr.richiesta?'Anfragen':'Buchen')",
 '>Unterkunft ansehen →<',
 "'Bitte geben Sie An- und Abreisedatum an.'",
 "'Die Abreise muss nach der Anreise liegen.'",
 "'Das Anreisedatum liegt in der Vergangenheit.'",
 "'Bitte prüfen Sie das Jahr: Buchungen sind möglich bis '",
 "'Verfügbarkeit wird geprüft…'",
 "'Bis zu '+r.max+' Gäste'",
 "'Zum Karneval ausgebucht'",
 "'An diesen Daten nicht verfügbar'",
 "'Karneval · mindestens '+CARN.min+' Nächte'",
 "'Karneval · auf Anfrage'",
 "suRichiesta(a)?'Auf Anfrage'",
 None,
 "'Guten Tag, ich möchte die Verfügbarkeit anfragen: '+r.nome+', vom '+it(a)+' bis '+it(b)+', '+px+(px==1?' Gast.':' Gäste.')",
 "'Mindestaufenthalt '+mn+' Nächte'",
 "'Verfügbar · '+N.length+(N.length==1?' Nacht':' Nächte')",
 "(liberi==1?'Eine Unterkunft frei':liberi+' Unterkünfte frei'):'Keine Unterkunft frei')+' vom '+it(a)+' bis '+it(b)+' für '+px+(px==1?' Gast':' Gäste')",
 "' Der Mindestaufenthalt in diesem Zeitraum beträgt '",
 "+' Nächte.':' Versuchen Sie andere Daten oder schreiben Sie uns: Wir finden eine Lösung.'",
 "'Zum Karneval sind Buchungen nur auf Anfrage möglich: Wählen Sie eine Unterkunft, wir antworten Ihnen persönlich.'",
 "'Zum Karneval beträgt der Mindestaufenthalt '+CARN.min+' Nächte.'",
 "'An diesen Daten ist keine Unterkunft frei.'",
 'Die Verfügbarkeit lässt sich gerade nicht prüfen. Bitte schreiben Sie uns auf <a',
 'Oberstes Stockwerk · 45 m² · 2 Gäste',
 'Erster Stock · 25 m² · 2 Gäste',
 'Zwei Ebenen · 38 m² · 2 Gäste',
 'Loft + Suite · 70 m² · bis zu 4 Gäste',
 '"Die ganze Dimora"',
]
JS = [(a, n or b) for (a, b), n in zip(_EN, _JS)]

# Guida di Tempio: testi aggiunti a gennaio 2027
T.update({
 'Il centro storico: i luoghi da non perdere':
  'Die Altstadt: Orte, die man nicht verpassen sollte',
 "Tempio sorge su un altopiano di granito a circa 566 metri, ai piedi del Monte Limbara, e conta circa 14 mila abitanti. Il centro storico si gira tutto a piedi partendo dalla Dimora, in piazza Eleonora d'Arborea: chiese medievali, palazzi nobiliari, piazze e fontane, quasi tutto a pochi minuti l'uno dall'altro.":
  "Tempio liegt auf einer Granithochebene auf rund 566 Metern, am Fuß des Monte Limbara, und hat etwa 14.000 Einwohner. Die ganze Altstadt lässt sich von der Dimora an der Piazza Eleonora d'Arborea aus zu Fuß erkunden: mittelalterliche Kirchen, Adelspaläste, Plätze und Quellen, fast alles nur wenige Minuten voneinander entfernt.",
 "Interamente in blocchi di granito, è il cuore religioso della città. Nata all'inizio del Duecento, fu ampliata e rifatta tra il 1832 e il 1839, quando venne riconsacrata. Dentro, altari e pulpito in marmo in stile barocco genovese. Si affaccia su piazza San Pietro, a pochi minuti a piedi dalla Dimora.":
  'Ganz aus Granitblöcken erbaut, ist sie das religiöse Herz der Stadt. Im frühen 13. Jahrhundert gegründet, wurde sie zwischen 1832 und 1839 erweitert und umgebaut und danach neu geweiht. Innen Altäre und Kanzel aus Marmor im genuesischen Barockstil. Sie liegt an der Piazza San Pietro, wenige Gehminuten von der Dimora.',
 "Proprio di fronte alla Cattedrale, con la facciata di granito, eretto probabilmente tra il XIII e il XIV secolo. Secondo la tradizione sorge dove in età romana c'era un tempio dedicato a Castore e Polluce: una delle ipotesi sull'origine del nome della città.":
  'Direkt gegenüber der Kathedrale, mit Granitfassade, vermutlich zwischen dem 13. und 14. Jahrhundert errichtet. Der Überlieferung nach steht es dort, wo sich in römischer Zeit ein Tempel für Castor und Pollux befand: eine der Erklärungen für den Namen der Stadt.',
 "Accanto alla Cattedrale, di origine duecentesca: con lei e con l'Oratorio forma il principale complesso religioso di Tempio, tutto raccolto intorno alla stessa piazza. A dicembre la sua facciata si accende con il videomapping di Natale.":
  'Neben der Kathedrale, aus dem 13. Jahrhundert: Zusammen mit ihr und dem Oratorium bildet sie den wichtigsten Kirchenkomplex von Tempio, rund um denselben Platz. Im Dezember leuchtet ihre Fassade mit dem weihnachtlichen Videomapping.',
 'Nella piccola piazza omonima, è legata a una storia di sangue e di penitenza: secondo la tradizione la fece costruire nel Seicento un nobile della famiglia Misorro per espiare le sue colpe. Le sue iniziali, si racconta, sono ancora incise nella pietra.':
  'Auf dem kleinen gleichnamigen Platz, verbunden mit einer Geschichte von Blut und Buße: Der Überlieferung nach ließ sie ein Adliger der Familie Misorro im 17. Jahrhundert erbauen, um seine Schuld zu sühnen. Seine Initialen, so heißt es, sind noch heute in den Stein gemeißelt.',
 "La chiesa e il convento di San Francesco (1543-48) sono considerati la prima testimonianza rinascimentale della Sardegna. Poco lontano, la chiesa del Pilar, del Seicento, ha invece un'aria tutta spagnola.":
  'Kirche und Kloster San Francesco (1543-48) gelten als erstes Zeugnis der Renaissance auf Sardinien. Nicht weit entfernt wirkt die Pilar-Kirche aus dem 17. Jahrhundert ganz spanisch.',
 'Piazza Gallura e il Palazzo Pes di Villamarina':
  'Piazza Gallura und Palazzo Pes di Villamarina',
 'La piazza del Municipio, dove un tempo sorgeva il convento delle Cappuccine, è il salotto della città. Vi si affaccia il palazzo settecentesco dei marchesi Pes di Villamarina, oggi sede della Curia e del Museum Templense, il museo diocesano.':
  'Der Rathausplatz, wo einst das Kapuzinerinnenkloster stand, ist das Wohnzimmer der Stadt. Hier steht der Palast der Marchesi Pes di Villamarina aus dem 18. Jahrhundert, heute Sitz der Kurie und des Museum Templense, des Diözesanmuseums.',
 'La casa di Nino di Gallura':
  'Das Haus des Nino di Gallura',
 "Nella via che porta il suo nome, i resti di una residenza medievale che la tradizione attribuisce a Nino Visconti, giudice di Gallura nel Duecento e amico di Dante, che lo incontra nell'VIII canto del Purgatorio: «giudice Nin gentil».":
  'In der nach ihm benannten Straße stehen die Reste eines mittelalterlichen Wohnhauses, das die Überlieferung Nino Visconti zuschreibt, Richter der Gallura im 13. Jahrhundert und Freund Dantes, der ihm im VIII. Gesang des Purgatorio begegnet: «giudice Nin gentil».',
 "Il piccolo, elegante teatro cittadino in stile liberty, costruito alla fine degli anni Venti. Sulla stessa piazza, nell'ex collegio degli Scolopi, il museo dedicato al tenore tempiese Bernardo De Muro (1881-1955), a ingresso libero.":
  'Das kleine, elegante Stadttheater im Jugendstil, Ende der 1920er-Jahre erbaut. Am selben Platz, im ehemaligen Kolleg der Piaristen, das Museum des in Tempio geborenen Tenors Bernardo De Muro (1881-1955), Eintritt frei.',
 "Dedicata a Fabrizio De André, che visse a lungo nella campagna di Tempio, alla tenuta dell'Agnata. L'installazione colorata della piazza è stata progettata insieme a Renzo Piano, suo amico.":
  'Dem Liedermacher Fabrizio De André gewidmet, der lange auf dem Landgut Agnata bei Tempio lebte. Die farbige Installation auf dem Platz entstand zusammen mit seinem Freund Renzo Piano.',
 'La stazione e le tele di Giuseppe Biasi':
  'Der Bahnhof und die Gemälde von Giuseppe Biasi',
 "La stazione ferroviaria, costruita tra il 1929 e il 1931, è uno degli edifici più curiosi della città: nella sala d'aspetto, rivestita in legno, erano state collocate le tele di Giuseppe Biasi, il maggiore pittore sardo del Novecento, con scene di vita di paese. Da qui parte il Trenino Verde per Palau.":
  'Der Bahnhof, zwischen 1929 und 1931 erbaut, ist eines der ungewöhnlichsten Gebäude der Stadt: Im holzgetäfelten Wartesaal hingen die Gemälde von Giuseppe Biasi, dem bedeutendsten sardischen Maler des 20. Jahrhunderts, mit Szenen aus dem Dorfleben. Von hier fährt der Trenino Verde nach Palau.',
 'Le Fonti di Rinaggiu e il Parco delle Rimembranze':
  'Die Quellen von Rinaggiu und der Parco delle Rimembranze',
 'In fondo al viale alberato di Fonte Nuova, una passeggiata di pochi minuti: le sorgenti di acqua oligominerale, note già in epoca romana, hanno reso Tempio famosa per le sue acque. Lungo la strada, il Parco delle Rimembranze: ogni leccio ricorda un tempiese caduto nella Grande Guerra.':
  'Am Ende der Allee Fonte Nuova, wenige Gehminuten entfernt: Die mineralarmen Quellen, schon in römischer Zeit bekannt, machten Tempio für sein Wasser berühmt. Am Weg liegt der Parco delle Rimembranze: Jede Steineiche erinnert an einen im Ersten Weltkrieg gefallenen Tempiesen.',
 'Facciate in blocchi di pietra grigia e strade lastricate: per questo Tempio è la «Città di pietra». Al tramonto, con i lampioni accesi, la pietra prende un colore caldo. La Dimora stessa è un palazzetto di granito del 1930.':
  'Fassaden aus grauen Steinblöcken und gepflasterte Gassen: Deshalb ist Tempio die „Stadt aus Stein“. Bei Sonnenuntergang, wenn die Laternen angehen, bekommt der Stein einen warmen Ton. Die Dimora selbst ist ein kleines Granithaus von 1930.',
 'Il piatto simbolo della cucina gallurese: pane raffermo, formaggio e brodo di pecora, a strati e cotti al forno. Da assaggiare nei locali del centro con un bicchiere di Vermentino di Gallura.':
  'Das Leibgericht der Gallura: altbackenes Brot, Käse und Schafsbrühe, geschichtet und im Ofen gebacken. Zu probieren in den Lokalen der Altstadt, mit einem Glas Vermentino di Gallura.',
 'La storia e la ricetta →':
  'Geschichte und Rezept (auf Italienisch) →',
 'A circa 2 km dalla città, lungo la statale per Palau, in mezzo a un bosco di sughere e lecci: è il nuraghe meglio conservato di Tempio, abitato tra il 1400 e il 900 a.C. Da metà aprile a ottobre, nella sala più grande, vive una colonia di minuscoli pipistrelli; dalla terrazza del bastione si abbraccia tutta la valle (ingresso a pagamento).':
  'Etwa 2 km von der Stadt, an der Straße nach Palau, in einem Wald aus Kork- und Steineichen: der am besten erhaltene Nuraghe von Tempio, ein bronzezeitlicher Steinturm, bewohnt zwischen 1400 und 900 v. Chr. Von Mitte April bis Oktober lebt im größten Raum eine Kolonie winziger Fledermäuse; von der Terrasse der Bastion überblickt man das ganze Tal (Eintritt kostenpflichtig).',
 "Alle spalle della città. La cima di Punta Balistreri arriva a 1.359 metri; il sentiero «la sommità», lungo 12 km, attraversa i boschi e il giardino del Pavari. D'estate, lungo il Rio Pisciaroni, ci sono le piscine naturali; d'inverno, a volte, la neve sulle creste.":
  'Direkt hinter der Stadt. Der Gipfel Punta Balistreri erreicht 1.359 Meter; der 12 km lange Weg „la sommità“ führt durch die Wälder und den Pavari-Garten. Im Sommer gibt es am Rio Pisciaroni natürliche Becken, im Winter manchmal Schnee auf den Graten.',
 'Le spiagge del nord Sardegna sono in media a una cinquantina di chilometri: si raggiungono in giornata e la sera si torna al fresco della collina.':
  'Die Strände Nordsardiniens sind im Schnitt etwa fünfzig Kilometer entfernt: ein leichter Tagesausflug, und abends kehrt man in die Kühle der Hügel zurück.',
 'A febbraio il Carnevale storico tempiese, con i carri allegorici e il processo a Re Giorgio, riempie le piazze del centro: ogni anno conta circa centomila presenze.':
  'Im Februar füllt der historische Karneval von Tempio die Plätze der Altstadt mit Festwagen und dem Prozess gegen König Giorgio: jedes Jahr rund hunderttausend Besucher.',
 'Dormire al Carnevale →':
  'Zum Karneval übernachten →',
 "Dalla Dimora, in piazza Eleonora d'Arborea, si sale a piazza San Pietro: Cattedrale, Oratorio del Rosario e Santa Croce. Poi la chiesa del Purgatorio, la casa di Nino di Gallura e le vie lastricate fino a piazza Gallura.":
  "Von der Dimora an der Piazza Eleonora d'Arborea hinauf zur Piazza San Pietro: Kathedrale, Oratorium des Rosenkranzes und Santa Croce. Dann die Kirche del Purgatorio, das Haus des Nino di Gallura und die gepflasterten Gassen bis zur Piazza Gallura.",
 'Teatro del Carmine e museo Bernardo De Muro, poi piazza Faber e la passeggiata nel viale di Fonte Nuova, tra i lecci del Parco delle Rimembranze, fino alle Fonti di Rinaggiu.':
  'Teatro del Carmine und Museum Bernardo De Muro, dann die Piazza Faber und der Spaziergang über die Allee Fonte Nuova, zwischen den Steineichen des Parco delle Rimembranze, bis zu den Quellen von Rinaggiu.',
 'Quando andare':
  'Wann reisen',
 'Tempio non ha una sola stagione: ognuna ha la sua ragione per venire.':
  'Tempio hat nicht nur eine Saison: Jede hat ihren eigenen Grund für einen Besuch.',
 'Inverno':
  'Winter',
 'A dicembre le luci e il mercatino di Natale sul granito; a febbraio il Carnevale. Aria fresca di collina e sere da passare al caldo, con una tazza di tè.':
  'Im Dezember Lichter und Weihnachtsmarkt auf dem Granit, im Februar der Karneval. Frische Hügelluft und Abende im Warmen, mit einer Tasse Tee.',
 'Primavera':
  'Frühling',
 'La stagione migliore per camminare: le giornate si allungano, i sentieri del Limbara sono verdi e il centro è tranquillo, prima della folla estiva della costa.':
  'Die beste Zeit zum Wandern: Die Tage werden länger, die Wege am Limbara sind grün und die Altstadt ist ruhig, noch vor dem Sommertrubel an der Küste.',
 'Estate':
  'Sommer',
 'A 566 metri di quota, Tempio è più fresca della costa: di giorno il mare, la sera il centro. A metà luglio, il festival internazionale del folklore.':
  'Auf 566 Metern ist Tempio kühler als die Küste: tagsüber das Meer, abends die Altstadt. Mitte Juli das internationale Folklorefestival.',
 'Autunno':
  'Herbst',
 "Giornate ancora miti, la vendemmia nelle vigne della Gallura e i boschi del Limbara senza caldo: il periodo più quieto dell'anno.":
  'Noch milde Tage, die Weinlese in den Weinbergen der Gallura und die Wälder des Limbara ohne Hitze: die ruhigste Zeit des Jahres.',
 'Tempio in un weekend':
  'Tempio an einem Wochenende (auf Italienisch)',
 'Cosa vedere a Tempio Pausania in un giorno?':
  'Was sieht man in Tempio Pausania an einem Tag?',
 "La Cattedrale di San Pietro con l'Oratorio del Rosario e Santa Croce, la chiesa del Purgatorio, piazza Gallura, il Teatro del Carmine, piazza Faber e, nel pomeriggio, la passeggiata fino alle Fonti di Rinaggiu. Con l'auto, a pochi minuti, c'è anche il Nuraghe Majori.":
  'Die Kathedrale San Pietro mit dem Oratorium des Rosenkranzes und Santa Croce, die Kirche del Purgatorio, die Piazza Gallura, das Teatro del Carmine, die Piazza Faber und am Nachmittag der Spaziergang zu den Quellen von Rinaggiu. Mit dem Auto ist auch der Nuraghe Majori nur wenige Minuten entfernt.',
 'Quando andare a Tempio Pausania?':
  'Wann ist die beste Reisezeit für Tempio Pausania?',
 "In ogni stagione: a febbraio per il Carnevale, a dicembre per le luci di Natale, in primavera e in autunno per camminare sul Limbara. D'estate è una base più fresca della costa.":
  'Jede Jahreszeit: im Februar zum Karneval, im Dezember für die Weihnachtslichter, im Frühling und Herbst zum Wandern am Limbara. Im Sommer ist Tempio ein kühlerer Standort als die Küste.',
 'Sardegna Cultura — La stazione ferroviaria di Tempio':
  'Sardegna Cultura: der Bahnhof von Tempio',
 'FAI — Stazione di Tempio Pausania e Trenino Verde':
  'FAI: Bahnhof Tempio Pausania und Trenino Verde',
})
T.update({
 'Cosa si mangia a Tempio Pausania?':
  'Was isst man in Tempio Pausania?',
 "La suppa cuata, il piatto simbolo della Gallura: pane raffermo, formaggio e brodo di pecora, a strati e cotti al forno. Da accompagnare con un bicchiere di Vermentino di Gallura; a Natale, i papassini con l'uva passa e le mandorle.":
  'Suppa cuata, das Leibgericht der Gallura: altbackenes Brot, Käse und Schafsbrühe, geschichtet und im Ofen gebacken. Dazu ein Glas Vermentino di Gallura; zu Weihnachten Papassini mit Rosinen und Mandeln.',
})
