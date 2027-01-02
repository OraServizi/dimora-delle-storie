"""Testi inglesi del sito: italiano = inglese, una riga per testo. Usato da lingue.py.
Se in una pagina italiana compare un testo nuovo, lingue.py si ferma e lo elenca: va aggiunto qui."""

# Testi uguali nelle due lingue (nomi propri, contatti, marchi)
UGUALI = """Dimora|delle Storie|Home|Tempio|Tempio Pausania|Pausania|Loft dell'Antiquario|Suite del Viaggiatore|Antica Latteria 1930|Limbara|Monte Limbara|Monte Pulchiana|Piazza Faber|La Dimora|WhatsApp|Wi-Fi|Smart TV|Il Libro|Dimora delle Storie|Piazza Eleonora d'Arborea 6|07029 Tempio Pausania (SS)|info@dimoradellestorie.com|Instagram · @dimoradellestorie|CIN IT090070C2000S8992|Tempio Pausania · Gallura|Carrasciali Timpiesu|01|02|03|1930|Loft dell'Antiquario →|Suite del Viaggiatore →|Sardegna Turismo|Italia.it|Wikivoyage|Sardegna Cultura|website|summary_large_image|Dimora delle Storie, Tempio Pausania|Loft dell'Antiquario, Dimora delle Storie|Loft dell'Antiquario, Dimora delle Storie, Tempio Pausania|Suite del Viaggiatore, Dimora delle Storie, Tempio Pausania|Antica Latteria 1930, Dimora delle Storie, Tempio Pausania|jhGrYVoggbXWwPBEhrQ1hidz6IVTA56Iq5drewmk0Lc|Piazza Eleonora d'Arborea · 1930 · Tempio Pausania|Nuraghe Majori"""

# Titoli e descrizioni per Google: pagina = (title, description)
META = {
 "index": ("Holiday homes in Tempio Pausania | Dimora delle Storie", "Three charming holiday homes in the granite old town of Tempio Pausania, northern Sardinia. Sleep in a restored 1930 residence and book direct."),
 "loft-dell-antiquario": ("Loft dell'Antiquario, holiday loft in Tempio Pausania", "A 45 m² top-floor loft in the old town of Tempio Pausania, Sardinia: blue velvet, painted peonies, large bathroom. Sleeps 2. Book direct."),
 "suite-del-viaggiatore": ("Suite del Viaggiatore, a suite in Tempio Pausania", "A 25 m² suite in the old town of Tempio Pausania, Sardinia: sand and gold, large bathroom, access to the tea room. Sleeps 2. Book direct."),
 "antica-latteria-1930": ("Antica Latteria 1930, holiday home in Tempio Pausania", "A real 1930 dairy shop in the old town of Tempio Pausania, Sardinia: 38 m² on two levels, bare granite, clawfoot bathtub. Sleeps 2."),
 "la-dimora-intera": ("The whole Dimora: Loft and Suite for 4, Tempio Pausania", "The Loft and the Suite together for up to 4 guests, in the old town of Tempio Pausania, Sardinia. Ideal for families and friends."),
 "la-dimora": ("The house: a 1930 residence in Tempio Pausania", "A small 1930 town house in the old town of Tempio Pausania, northern Sardinia, with a tea room, an upright piano and a library."),
 "tempio-pausania": ("Things to do in Tempio Pausania, Sardinia: a local guide", "What to see in Tempio Pausania: the granite old town, cathedral, Rinaggiu springs, Nuraghe Majori and Mount Limbara. With a one-day walk."),
 "prenota": ("Book direct | Dimora delle Storie, Tempio Pausania", "Book direct at Dimora delle Storie in Tempio Pausania, Sardinia: choose your dates and see straight away which homes are available."),
}

T = {}
def _(testo):
    for r in testo.strip().splitlines():
        if r.strip():
            a, b = r.split(" = ", 1); T[a.strip()] = b.strip()

# Menu, piede e testi comuni
_("""
Dimore = Homes
La casa = The house
Storie = Stories
Contatti = Contact
Prenota = Book
Dimora delle Storie — torna alla home = Dimora delle Storie, back to the home page
Privacy = Privacy (Italian)
Cookie = Cookies (Italian)
WhatsApp = WhatsApp
Le altre dimore = The other homes
Disponibilità = Availability
Scegliete le vostre date = Choose your dates
Caricamento del calendario… = Loading the calendar…
Preferite parlarne con noi? = Prefer to talk to us?
Servizi e dotazioni = What you will find
Una leggenda della Dimora = A legend of the Dimora
Anche nel Libro delle Storie → = Read it in the Book of Stories (Italian) →
Galleria fotografica = Photo gallery
Chiudi = Close
Foto precedente = Previous photo
Foto successiva = Next photo
La Dimora intera · 4 ospiti = The whole Dimora · 4 guests
La Dimora intera = The whole Dimora
Climatizzazione inverno/estate = Heating and air conditioning
Bagno di 9 mq, linea cortesia Laura Biagiotti = 9 m² bathroom with Laura Biagiotti toiletries
Biancheria in cotone, piumini invernali e primaverili = Cotton linen, winter and spring duvets
Carnevale tempiese, 4-10 febbraio 2027: si prenota solo su richiesta, minimo 3 notti. = Tempio Carnival, 4-10 February 2027: bookings on request only, minimum 3 nights.
Prezzi e richiesta → = Ask us on WhatsApp →
""")

# Home
_("""
Eleganza e comfort = Elegance and comfort
nel cuore storico di = in the historic heart of
Arrivo = Check-in
Partenza = Check-out
Ospiti = Guests
1 ospite = 1 guest
2 ospiti = 2 guests
3 ospiti = 3 guests
4 ospiti = 4 guests
Verifica disponibilità = Check availability
Seleziona data = Select a date
Benvenuti = Welcome
Un rifugio nel cuore della = A retreat in the heart of the
Città di pietra = City of Stone
, dove eleganza e storia si fondono. Una residenza del 1930 restaurata con amore: il comfort di oggi, il fascino di ieri. = , where elegance and history meet. A 1930 residence restored with love: the comfort of today, the charm of yesterday.
Velluto blu · Peonie · Vetro = Blue velvet · Peonies · Glass
01 — ULTIMO PIANO · 45 MQ = 01 — TOP FLOOR · 45 M²
«Tra le trame del passato, ogni oggetto sussurra una storia unica e irripetibile.» = “Among the threads of the past, every object whispers a story of its own.”
Un unico ambiente con la zona notte separabile da una parete scorrevole, angolo cottura a induzione, bagno di 9 mq e le peonie blu della parete floreale. A pochi passi da Piazza Gallura. = One open space with a sleeping area that closes off behind a sliding wall, an induction kitchenette, a 9 m² bathroom and a wall of blue peonies. A few steps from Piazza Gallura.
Climatizzazione · 2 TV QLED 50" · Tavolo per 4 · 2 ospiti = Air conditioning · Two 50" QLED TVs · Table for 4 · 2 guests
Scopri il loft → = Discover the loft →
02 — PRIMO PIANO · 25 MQ = 02 — FIRST FLOOR · 25 M²
«Ogni viaggio ci regala non solo nuove terre da scoprire, ma nuove dimensioni di noi stessi da esplorare.» = “Every journey gives us not only new lands to discover, but new sides of ourselves to explore.”
Sabbia e oro, arredi scelti con cura e un bagno di 9 mq: il punto d'appoggio ideale per scoprire Tempio e la Gallura, con accesso alla sala da tè e all'angolo lettura. = Sand and gold, carefully chosen furniture and a 9 m² bathroom: the ideal base for exploring Tempio and Gallura, with access to the tea room and the reading corner.
Scrivania · TV QLED 50" · Climatizzazione · 2 ospiti = Desk · 50" QLED TV · Air conditioning · 2 guests
Scopri la suite → = Discover the suite →
Velluto avorio · Ottone · Fiori = Ivory velvet · Brass · Flowers
Granito · Legno · Vasca d'epoca = Granite · Wood · Vintage bathtub
03 — DUE LIVELLI · 38 MQ = 03 — TWO LEVELS · 38 M²
Nella palazzina di fronte, dove un tempo si vendeva davvero il latte: travi chiare, il granito della casa lasciato a vista, una vasca con i piedini e un comò d'epoca sotto il lampadario. = In the small building across the lane, where milk really was sold once: pale beams, bare granite walls, a clawfoot bathtub and an antique chest of drawers beneath the chandelier.
Vasca con i piedini · Giradischi · Climatizzazione · 2 ospiti = Clawfoot bathtub · Record player · Air conditioning · 2 guests
Scopri la latteria → = Discover the Latteria →
Gli esterni = Outside
Due palazzetti, uno di fronte all'altro = Two small town houses, face to face
La Dimora e l'Antica Latteria si guardano attraverso un vicolo di granito del centro storico: facciate bianche, portoni azzurri, balconi in ferro battuto. = The Dimora and the Antica Latteria look at each other across a granite lane in the old town: white façades, light blue doors, wrought-iron balconies.
Scoprite la casa → = Discover the house →
La facciata della Dimora = The façade of the Dimora
Il vicolo = The lane
La palazzina della Latteria, di fronte = The Latteria building, across the lane
Il blog della Dimora = The blog of the Dimora
Il Libro delle = The Book of
Un libro da sfogliare, con le storie di Tempio e della Gallura: piazze di granito, personaggi, poesia, lingua gallurese e gli appuntamenti dell'anno. = A book to leaf through, with the stories of Tempio and Gallura: granite squares, local characters, poetry, the Gallurese language and the events of the year. Written in Italian.
Ultima storia · Dove dormire a Tempio Pausania = Latest story · Where to stay in Tempio Pausania
Sfoglia il libro = Open the book
La «Città di pietra», nel cuore della Gallura. I porti di Olbia e Golfo Aranci e l'aeroporto di Olbia sono a meno di un'ora; Alghero e Porto Torres a circa un'ora e mezza. = The “City of Stone”, in the heart of Gallura, northern Sardinia. The ports of Olbia and Golfo Aranci and Olbia airport are less than an hour away; Alghero and Porto Torres about an hour and a half.
Granito = Granite
Il centro storico è costruito in pietra grigia: case, piazze e chiese dello stesso colore della montagna. = The old town is built of grey stone: houses, squares and churches the same colour as the mountain.
Sughero = Cork
Le sugherete che circondano la città e una tradizione artigiana che si respira ancora nelle botteghe. = Cork oak woods surround the town, and the craft is still alive in its workshops.
La montagna alle spalle di Tempio: sentieri, fonti e panorami fino al mare. = The mountain behind Tempio: trails, springs and views all the way to the sea.
Scopri la città → = Discover the town →
La vostra storia = Your story
comincia qui. = begins here.
Vi aspettiamo alla Dimora delle Storie, dove ogni soggiorno diventa parte della storia di Tempio Pausania. Prenotate direttamente con noi, su WhatsApp o al telefono. = We look forward to welcoming you to Dimora delle Storie, where every stay becomes part of the story of Tempio Pausania. Book directly with us, on WhatsApp or by phone.
Scrivici su WhatsApp = Message us on WhatsApp
Il Loft dell'Antiquario: testiera in velluto blu e peonie dipinte, riflessa in un tavolo di vetro = The Loft dell'Antiquario: blue velvet headboard and painted peonies, reflected in a glass table
Casa vacanze = Holiday homes
Testiera in velluto blu notte e parete con peonie dipinte = Midnight-blue velvet headboard and a wall of painted peonies
Testiera in velluto avorio con cornici in ottone e parete con disegni botanici = Ivory velvet headboard with brass frames and a wall of botanical drawings
Camera con travi chiare, muro in granito a vista, vasca con piedini e comò d'epoca = Bedroom with pale beams, bare granite wall, clawfoot bathtub and antique chest of drawers
Apri il Libro delle Storie = Open the Book of Stories
""")

# Loft
_("""
Ultimo piano · 45 mq · 2 ospiti · Tempio Pausania = Top floor · 45 m² · 2 guests · Tempio Pausania
«Tra le trame del passato, ogni oggetto sussurra una storia unica e irripetibile, guardiano del tempo e delle storie che furono.» = “Among the threads of the past, every object whispers a story of its own, a keeper of time and of the tales that were.”
Un unico ambiente elegante e accogliente, con la zona notte che si separa da una parete scorrevole, un angolo cottura con piastra a induzione e un bagno di 9 mq. = One elegant, welcoming open space, with a sleeping area that closes off behind a sliding wall, a kitchenette with induction hob and a 9 m² bathroom.
La parete floreale di peonie blu, il velluto della testiera e le luci soffuse creano un'atmosfera calda per le sere a Tempio. Il loft è a pochi passi da Piazza Gallura e dal centro storico della «Città di pietra». = The wall of blue peonies, the velvet headboard and the soft lighting make for warm evenings in Tempio. The loft is a few steps from Piazza Gallura and the old town of the “City of Stone”.
Letto matrimoniale e zona notte separabile = Double bed in a sleeping area that can be closed off
Angolo cottura a induzione, stoviglie e attrezzatura = Induction kitchenette with crockery and cookware
Tavolo da pranzo per 4 persone = Dining table for 4
Divano, scrivania e 2 TV QLED da 50" = Sofa, desk and two 50" QLED TVs
Il calendario mostra in tempo reale le notti libere del Loft dell'Antiquario. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni. = The calendar shows the free nights of the Loft dell'Antiquario in real time. Select check-in and check-out, then “Book”: you complete the booking on our secure portal, with no commission.
Galleria · 13 foto = Gallery · 13 photos
Dentro il loft = Inside the loft
Il letto e la parete di peonie = The bed and the wall of peonies
La zona giorno = The living area
La madia e la seconda TV = The sideboard and the second TV
Il tavolo alla finestra = The table by the window
Il loft da un capo all'altro = The loft from end to end
L'angolo cottura = The kitchenette
Il caffè del mattino = Morning coffee
Scrivania e TV = Desk and TV
Il bagno = The bathroom
Il lavabo e la doccia = The washbasin and the shower
La linea cortesia = The toiletries
Velluto e cotone = Velvet and cotton
Il riflesso nel tavolo = The reflection in the table
La leggenda dell'Antiquario = The legend of the Antiquarian
Nel cuore del centro storico di Tempio Pausania viveva un tempo un antiquario di nome Vittorio Sanna. Nato nel 1875 in una famiglia di commercianti legata da sempre alla città, era un uomo colto e affascinante, con un occhio acuto per il bello e una curiosità che non si spegneva mai. = In the heart of the old town of Tempio Pausania there once lived an antiquarian named Vittorio Sanna. Born in 1875 into a family of merchants who had always belonged to the town, he was a cultured, charming man with a keen eye for beauty and a curiosity that never faded.
Il suo negozio, in una delle vie più antiche della città, era uno scrigno del tempo: oggetti che raccontavano epoche passate e culture lontane, e clienti che arrivavano da tutta la Sardegna. Ma la sua vera passione erano le case antiche, e quando scoprì questo palazzetto di granito, se ne innamorò. = His shop, in one of the oldest streets in town, was a treasure chest of time: objects that spoke of past ages and distant cultures, and customers who came from all over Sardinia. But his true passion was old houses, and when he came across this small granite town house, he fell in love with it.
Passò lunghi pomeriggi a restaurarne ogni angolo. Dipinse le pareti con colori ricchi e profondi, scelse il vetro, l'argento e il velluto blu, e fece dipingere una grande parete di peonie blu, il fiore all'occhiello della casa. Il loft all'ultimo piano divenne il suo rifugio: lì, tra i libri e i tesori, trovava ispirazione per le sue ricerche. = He spent long afternoons restoring every corner of it. He painted the walls in rich, deep colours, chose glass, silver and blue velvet, and had a great wall of blue peonies painted, the pride of the house. The top-floor loft became his retreat: there, among his books and treasures, he found inspiration for his searches.
La dimora divenne presto un luogo d'incontro per artisti, scrittori e collezionisti. Si diceva che, tra un bicchiere di vino e una conversazione, Vittorio raccontasse la storia di ogni oggetto, portando i suoi ospiti in un viaggio attraverso il tempo. = The house soon became a meeting place for artists, writers and collectors. They say that, over a glass of wine and good conversation, Vittorio would tell the story of each object, taking his guests on a journey through time.
Soggiornare oggi alla Dimora delle Storie significa sentire l'eco di quei racconti: ogni stanza custodisce una storia, e la vostra è la prossima. = To stay at Dimora delle Storie today is to hear the echo of those tales: every room keeps a story, and yours is the next.
""")

# Suite
_("""
Primo piano · 25 mq · 2 ospiti · Tempio Pausania = First floor · 25 m² · 2 guests · Tempio Pausania
Una suite accogliente e moderna, pensata per chi ama esplorare il mondo senza rinunciare ai comfort: arredi scelti con cura nei toni della sabbia e dell'oro, e un bagno spazioso di 9 mq. = A welcoming, modern suite for those who love exploring the world without giving up comfort: carefully chosen furniture in shades of sand and gold, and a spacious 9 m² bathroom.
È il punto d'appoggio perfetto per scoprire Tempio Pausania e la Gallura, con accesso all'area comune con angolo lettura e sala da tè. = It is the perfect base for exploring Tempio Pausania and Gallura, with access to the shared area with its reading corner and tea room.
Scrivania per lavorare = Desk to work at
Frigorifero con mini ghiacciaia = Fridge with small freezer compartment
TV QLED da 50" = 50" QLED TV
Accesso alla sala da tè e all'angolo lettura = Access to the tea room and the reading corner
Il calendario mostra in tempo reale le notti libere della Suite del Viaggiatore. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni. = The calendar shows the free nights of the Suite del Viaggiatore in real time. Select check-in and check-out, then “Book”: you complete the booking on our secure portal, with no commission.
Galleria · 8 foto = Gallery · 8 photos
Dentro la suite = Inside the suite
La testiera sabbia e oro = The sand and gold headboard
La camera e la scrivania = The room and the desk
Il letto = The bed
La scrivania dorata = The golden desk
Il bagno oro e pietra = The gold and stone bathroom
La doccia = The shower
Il bagno e la porta blu = The bathroom and the blue door
Il pouf senape = The mustard pouffe
La leggenda del Viaggiatore = The legend of the Traveller
Nella primavera del 1929 la diligenza da Terranova si fermò in piazza e ne scese un uomo con gli stivali impolverati, un binocolo al collo e un baule pieno di taccuini. Si chiamava Elia ed era un esploratore: aveva attraversato deserti e foreste, ma diceva di essere arrivato fin lì per una montagna sola, il Limbara. = In the spring of 1929 the coach from Terranova stopped in the square and a man stepped down, his boots covered in dust, binoculars around his neck and a trunk full of notebooks. His name was Elia and he was an explorer: he had crossed deserts and forests, yet he said he had come all that way for one mountain alone, Limbara.
A quei tempi il Limbara era popolato di mufloni, e nel cielo sopra le creste giravano falchi e grifoni. Elia partiva prima dell'alba, saliva tra i boschi e le rocce di granito e tornava al tramonto con il taccuino pieno di disegni: le corna a spirale dei mufloni, il volo radente dei falchi, le grandi ali dei grifoni che planavano sulla valle. = In those days Limbara was home to mouflon, and falcons and griffon vultures circled in the sky above its ridges. Elia would leave before dawn, climb through woods and granite boulders and return at sunset with his notebook full of drawings: the spiral horns of the mouflon, the low flight of the falcons, the great wings of the griffons gliding over the valley.
Vittorio Sanna gli aveva offerto la stanza al primo piano, quella che si affaccia sulla sala da tè. Elia la riempì di mappe, di piume raccolte lungo i sentieri e di schizzi appesi alle pareti, nei colori della montagna al tramonto: la sabbia del granito e l'oro della luce sulle creste. La sera scendeva nella sala da tè a raccontare, e ripeteva sempre la stessa frase: «Ogni viaggio ci regala non solo nuove terre da scoprire, ma nuove dimensioni di noi stessi da esplorare». = Vittorio Sanna had offered him the room on the first floor, the one that opens onto the tea room. Elia filled it with maps, with feathers gathered along the trails and with sketches hung on the walls, in the colours of the mountain at sunset: the sand of the granite and the gold of the light on the ridges. In the evening he would come down to the tea room to tell his tales, and he always repeated the same words: “Every journey gives us not only new lands to discover, but new sides of ourselves to explore”.
Al mattino, prima di salire, passava dalla latteria di Caterina per riempire la borraccia di latte fresco. Restò più a lungo di quanto avesse mai fatto altrove; poi un giorno ripartì, lasciando sul comodino la sua bussola e una riga sul taccuino: «Per chi passa di qui e ha ancora strada da fare». La stanza ha conservato i colori della montagna, ed è ancora il punto di partenza per chi vuole scoprire il Limbara e la Gallura. = In the morning, before setting off, he would stop at Caterina's dairy to fill his flask with fresh milk. He stayed longer than he had ever stayed anywhere; then one day he left, leaving his compass on the bedside table and a line in the notebook: “For those who pass this way and still have road ahead of them”. The room has kept the colours of the mountain, and it is still the starting point for anyone who wants to discover Limbara and Gallura.
""")

# Latteria
_("""
Due livelli · 38 mq · 2 ospiti · Tempio Pausania = Two levels · 38 m² · 2 guests · Tempio Pausania
«Il granito custodisce il fresco del mattino e il calore delle sere: qui il tempo scorre lento, come il latte versato a mano.» = “Granite holds the cool of the morning and the warmth of the evening: here time flows slowly, like milk poured by hand.”
Nella palazzina di fronte alla Dimora, dove nel 1930 si vendeva davvero il latte, con la stessa facciata bianca e lo stesso portone azzurro delle altre dimore. = In the small building opposite the Dimora, where milk really was sold in 1930, with the same white façade and the same light blue door as the other homes.
Al piano terra il granito della casa è rimasto a vista: un divano, il tavolo, un giradischi con i vinili e un angolo cottura con piastra a induzione e macchina del caffè. Nel bagno, uno specchio barocco incorniciato dalla pietra e una doccia con luci colorate. = On the ground floor the granite walls have been left bare: a sofa, a table, a record player with vinyl records and a kitchenette with induction hob and coffee machine. In the bathroom, a baroque mirror framed by stone and a shower with coloured lights.
Una scala bianca sale alla camera, sotto le travi di legno e il lampadario: il letto matrimoniale, un comò d'epoca, i fiori dipinti sulle pareti e, dietro una balaustra, la vasca con i piedini. Lo stile rustico ed elegante della Tempio di una volta. = A white staircase leads up to the bedroom, beneath wooden beams and a chandelier: the double bed, an antique chest of drawers, flowers painted on the walls and, behind a balustrade, the clawfoot bathtub. The rustic, elegant style of old Tempio.
Camera matrimoniale al piano superiore = Double bedroom on the upper floor
Vasca freestanding con i piedini = Freestanding clawfoot bathtub
Doccia con luci colorate = Shower with coloured lights
Angolo cottura a induzione e macchina del caffè = Induction kitchenette and coffee machine
Giradischi e selezione di vinili = Record player and a selection of vinyl
Biancheria da letto e da bagno, linea cortesia = Bed linen, towels and toiletries
Il calendario mostra in tempo reale le notti libere dell'Antica Latteria 1930. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni. = The calendar shows the free nights of the Antica Latteria 1930 in real time. Select check-in and check-out, then “Book”: you complete the booking on our secure portal, with no commission.
Fuori = Outside
La palazzina di fronte = The building across the lane
La Latteria è nella palazzina proprio di fronte alla Dimora: facciata bianca, balcone in ferro battuto e portone azzurro, tra le case di granito del centro storico. Un ingresso tutto suo, a pochi passi dalla sala da tè. = The Latteria is in the building right opposite the Dimora: white façade, wrought-iron balcony and light blue door, among the granite houses of the old town. It has its own entrance, a few steps from the tea room.
La facciata della Latteria = The façade of the Latteria
La Latteria nel vicolo = The Latteria in the lane
L'angolo della palazzina = The corner of the building
La chiave della Latteria = The key to the Latteria
Galleria · 18 foto = Gallery · 18 photos
Dentro la Latteria = Inside the Latteria
La camera con la vasca = The bedroom with the bathtub
Il soggiorno di granito = The granite living room
La scala e il lampadario = The staircase and the chandelier
Il mobile antico = The antique cabinet
Il giradischi = The record player
I vinili = The vinyl records
Caffè e tè = Coffee and tea
La camera sotto le travi = The bedroom beneath the beams
La vasca dietro la balaustra = The bathtub behind the balustrade
La vasca e il camino = The bathtub and the fireplace
La vasca con i piedini = The clawfoot bathtub
Un libro e un bicchiere di rosso = A book and a glass of red
La nicchia di luce = The niche of light
Lo specchio barocco = The baroque mirror
Il lavabo = The washbasin
La doccia a colori = The coloured shower
L'angolo con la porta = The corner by the door
La leggenda della Latteria = The legend of the Latteria
Nel 1930, nella palazzina di fronte al palazzetto dell'Antiquario, aprì la latteria di Caterina Pes. Ogni mattina, prima che le campane di San Pietro suonassero le sei, i carri scendevano dal Limbara con i bidoni ancora freddi della notte. Caterina li faceva entrare uno alla volta e li allineava contro la parete di granito, che d'estate teneva il latte fresco meglio di qualunque ghiacciaia. = In 1930, in the small building opposite the Antiquarian's house, Caterina Pes opened her dairy shop. Every morning, before the bells of San Pietro struck six, the carts came down from Limbara with the milk churns still cold from the night. Caterina had them brought in one at a time and lined them up against the granite wall, which in summer kept the milk fresh better than any icebox.
Sul bancone c'erano un mestolo d'ottone, una bilancia e un grammofono. Caterina diceva che il latte si conserva meglio con la musica, e così la via si svegliava ogni giorno con un disco di canti galluresi. Le donne del vicinato arrivavano con le brocche, i bambini con le monete strette nel pugno, e Vittorio Sanna, l'antiquario, attraversava la piazza per la sua tazza di latte caldo, raccontando l'ultimo tesoro trovato. = On the counter stood a brass ladle, a pair of scales and a gramophone. Caterina used to say that milk keeps better with music, and so the street woke every day to a record of Gallurese songs. The women of the neighbourhood came with their jugs, the children with coins clutched in their fists, and Vittorio Sanna, the antiquarian, crossed the square for his cup of warm milk, telling of the latest treasure he had found.
Al piano di sopra, sotto le travi di legno, Caterina aveva la sua stanza: un comò ereditato dalla nonna, un lampadario comprato a Sassari con i risparmi di un anno, e un sogno che raccontava a tutti: una vasca da bagno con i piedini, come quelle dei grandi alberghi del continente. = Upstairs, beneath the wooden beams, Caterina had her room: a chest of drawers inherited from her grandmother, a chandelier bought in Sassari with a year's savings, and a dream she told everyone about: a bathtub with clawed feet, like those in the grand hotels on the mainland.
La latteria chiuse molti anni dopo, ma la pietra ha custodito tutto: il fresco del mattino, l'odore del legno, l'eco dei dischi. Oggi il giradischi suona di nuovo accanto al granito, un vecchio bidone del latte veglia sui libri del Limbara e, al piano di sopra, la vasca che Caterina aveva tanto sognato aspetta gli ospiti sotto il lampadario. = The dairy closed many years later, but the stone has kept everything: the cool of the morning, the scent of wood, the echo of the records. Today the record player plays again beside the granite, an old milk churn watches over the books about Limbara and, upstairs, the bathtub Caterina had dreamed of awaits guests beneath the chandelier.
La palazzina della Latteria = The Latteria building
Di fronte alla Dimora, con la stessa facciata bianca e lo stesso portone azzurro: qui nel 1930 si vendeva davvero il latte. = Opposite the Dimora, with the same white façade and the same light blue door: milk really was sold here in 1930.
La Dimora, di fronte = The Dimora, across the lane
""")

# La Dimora intera e La casa
_("""
Loft + Suite · 70 mq · fino a 4 ospiti = Loft + Suite · 70 m² · up to 4 guests
«Due storie sotto lo stesso tetto: il velluto blu dell'Antiquario e la sabbia e oro del Viaggiatore.» = “Two stories under one roof: the blue velvet of the Antiquarian and the sand and gold of the Traveller.”
Per chi viaggia in quattro, la Dimora si prenota tutta insieme: il Loft dell'Antiquario all'ultimo piano e la Suite del Viaggiatore al primo, due case complete con il proprio bagno, nello stesso palazzo del 1930 nel cuore del centro storico. = If there are four of you, you can book the whole Dimora: the Loft dell'Antiquario on the top floor and the Suite del Viaggiatore on the first, two complete homes, each with its own bathroom, in the same 1930 building in the heart of the old town.
È la soluzione per una famiglia, per due coppie di amici o per chi desidera la Dimora tutta per sé, con la tranquillità di non dividere la casa con altri ospiti. = It is the answer for a family, for two couples of friends or for anyone who wants the Dimora all to themselves, with the peace of not sharing the house with other guests.
Scoprite la casa = Discover the house
Ultimo piano · 45 mq · 2 ospiti = Top floor · 45 m² · 2 guests
Primo piano · 25 mq · 2 ospiti = First floor · 25 m² · 2 guests
Le date per la Dimora intera = Dates for the whole Dimora
Il calendario mostra le notti in cui Loft e Suite sono liberi insieme. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni. = The calendar shows the nights when the Loft and the Suite are both free. Select check-in and check-out, then “Book”: you complete the booking on our secure portal, with no commission.
La facciata della Dimora delle Storie, Tempio Pausania = The façade of Dimora delle Storie, Tempio Pausania
Loft dell'Antiquario, la parete delle peonie blu = Loft dell'Antiquario, the wall of blue peonies
Suite del Viaggiatore, la testiera sabbia e oro = Suite del Viaggiatore, the sand and gold headboard
Piazza Eleonora d'Arborea · 1930 · Tempio Pausania = Piazza Eleonora d'Arborea · 1930 · Tempio Pausania
«Ogni pietra di questo palazzetto racconta una storia, un legame con la città che lo circonda.» = “Every stone of this house tells a story, a bond with the town around it.”
Un palazzetto del 1930 = A small town house from 1930
Nel centro storico di Tempio Pausania, a pochi passi da Piazza Gallura, una residenza del 1930 restaurata con cura per unire il comfort di oggi al fascino della casa di una volta. = In the old town of Tempio Pausania, a few steps from Piazza Gallura, a 1930 residence carefully restored to bring today's comfort to the charm of a house from another time.
Tre dimore indipendenti, il Loft dell'Antiquario, la Suite del Viaggiatore e, nella palazzina di fronte, l'Antica Latteria 1930, e al centro della casa uno spazio comune: la sala da tè. = Three independent homes, the Loft dell'Antiquario, the Suite del Viaggiatore and, in the building across the lane, the Antica Latteria 1930, and at the centre of the house a shared space: the tea room.
La facciata = The façade
La facciata chiara tra le case di granito, i balconi in ferro battuto e il portone azzurro: è la Tempio di pietra, la «Città di pietra», che si vede dalla finestra. = The pale façade among granite houses, the wrought-iron balconies and the light blue door: this is Tempio, the “City of Stone”, seen from the window.
Nella piazza adiacente ci sono parcheggi gratuiti. = There is free parking in the adjacent square.
La facciata dalla via laterale = The façade from the side street
Il balcone fiorito = The balcony in bloom
Il portone azzurro = The light blue door
La targa della Dimora = The nameplate of the Dimora
La scala d'ingresso = The entrance staircase
Tè · Poesia · Pianoforte = Tea · Poetry · Piano
La sala da tè = The tea room
Sala da tè = Tea room
Al centro della Dimora c'è la stanza più amata della casa: il pianoforte verticale, il divano d'epoca a righe, la vetrina con i libri su Tempio e sulla Gallura e un tavolino per il tè e il caffè. = At the centre of the Dimora is the best-loved room in the house: the upright piano, the vintage striped sofa, the glass cabinet of books about Tempio and Gallura and a small table for tea and coffee.
È lo spazio comune degli ospiti, pensato per le ore lente: una tazza di tè, una poesia, una musica. = It is the guests' shared space, made for slow hours: a cup of tea, a poem, some music.
Il tè = Tea
Il rito del pomeriggio = The afternoon ritual
Un tavolino d'epoca con il servizio da tè e da caffè, le tazze di porcellana e il tempo che rallenta. Il momento giusto per scegliere un libro dalla vetrina o pianificare la giornata. = A vintage table set for tea and coffee, porcelain cups and time slowing down. The right moment to choose a book from the cabinet or plan your day.
Il pianoforte = The piano
Il cuore della sala = The heart of the room
Il pianoforte verticale con i candelieri d'ottone è il centro della stanza. La musica è di casa a Tempio: qui è nato Gavino Gabriel, compositore e studioso dei canti della Gallura. = The upright piano with its brass candlesticks is the centre of the room. Music is at home in Tempio: Gavino Gabriel, composer and scholar of the songs of Gallura, was born here.
La poesia = Poetry
Versi da leggere la sera = Verses for the evening
La Gallura ha una tradizione poetica antica: a Tempio è nato Don Baignu, Gavino Pes, tra i grandi poeti sardi del Settecento. Nel Libro delle Storie un capitolo intero è dedicato alla poesia. = Gallura has a long tradition of poetry: Tempio was the birthplace of Don Baignu, Gavino Pes, one of the great Sardinian poets of the eighteenth century. A whole chapter of the Book of Stories is devoted to poetry.
Il pianoforte verticale = The upright piano
Note = Notes
L'angolo del tè e del caffè = The tea and coffee corner
La leggenda della sala da tè = The legend of the tea room
Il pianoforte verticale arrivò al palazzetto in un pomeriggio d'autunno, su un carro tirato dai buoi, avvolto nelle coperte di lana. Vittorio Sanna l'aveva scambiato a Sassari con una pendola del Settecento, e lo fece sistemare nella stanza al centro della casa, con due candelieri d'ottone accesi sul leggio. = The upright piano reached the house one autumn afternoon on an ox-drawn cart, wrapped in woollen blankets. Vittorio Sanna had traded an eighteenth-century pendulum clock for it in Sassari, and he had it placed in the room at the centre of the house, with two brass candlesticks lit on the music stand.
Da quel giorno la stanza ebbe un nome: la sala da tè. Ogni giovedì, quando il sole scendeva dietro le case di granito, Vittorio apriva la porta agli amici. Il tè si serviva nelle tazze di porcellana, qualcuno si sedeva al pianoforte e, tra una musica e l'altra, si leggevano poesie, in italiano e in gallurese, da un libro rilegato in pelle che stava sempre sul tavolino. = From that day the room had a name: the tea room. Every Thursday, as the sun went down behind the granite houses, Vittorio opened the door to his friends. Tea was served in porcelain cups, someone sat down at the piano and, between one piece and the next, poems were read, in Italian and in Gallurese, from a leather-bound book that always lay on the table.
Caterina portava la panna della latteria per i dolci, Elia arrivava dal Limbara con gli stivali ancora impolverati e una storia nuova da raccontare. Si diceva che alla Dimora nessuna sera finisse senza una poesia letta ad alta voce e senza un'ultima nota di pianoforte lasciata sospesa nell'aria. = Caterina brought cream from the dairy for the cakes; Elia came down from Limbara with his boots still dusty and a new story to tell. They said that no evening at the Dimora ever ended without a poem read aloud and a last note of the piano left hanging in the air.
Oggi il pianoforte è ancora lì, accanto al divano a righe, e la vetrina custodisce i libri su Tempio e sulla Gallura. Basta sedersi con una tazza di tè, aprire una pagina a caso e lasciare che la casa racconti la sua storia. = Today the piano is still there, beside the striped sofa, and the cabinet holds the books about Tempio and Gallura. Just sit down with a cup of tea, open a page at random and let the house tell its story.
Il Libro delle Storie = The Book of Stories
Sfogliate le storie di Tempio e le poesie della Gallura con il pianoforte in sottofondo. E se avete una storia da raccontare, scrivetela per il Libro. = Leaf through the stories of Tempio and the poems of Gallura, in Italian, with the piano in the background. And if you have a story to tell, write it for the Book.
Apri il libro → = Open the book →
Scrivi la tua storia = Write your story (Italian page)
Dove dormire = Where to stay
Le dimore = The homes
Ultimo piano · 45 mq = Top floor · 45 m²
Primo piano · 25 mq = First floor · 25 m²
Due livelli · 38 mq = Two levels · 38 m²
La Dimora delle Storie tra le case di granito del centro storico di Tempio Pausania = Dimora delle Storie among the granite houses of the old town of Tempio Pausania
""")

# Tempio Pausania
_("""
Gallura · Sardegna = Gallura · Sardinia
La Città di pietra ai piedi del Limbara = The City of Stone at the foot of Mount Limbara
Cosa vedere a Tempio Pausania = Things to do in Tempio Pausania
Tempio sorge su un altopiano di granito a circa 566 metri, ai piedi del Monte Limbara, e conta circa 14 mila abitanti. Il centro storico si gira tutto a piedi partendo dalla Dimora, in piazza Eleonora d'Arborea: ecco i luoghi da non perdere. = Tempio stands on a granite plateau at about 566 metres, at the foot of Mount Limbara, and has around 14,000 inhabitants. You can explore the whole old town on foot from the Dimora, in Piazza Eleonora d'Arborea: here are the places not to miss.
La Cattedrale di San Pietro = The Cathedral of San Pietro
Interamente in blocchi di granito, è il cuore religioso della città. Nata all'inizio del Duecento, fu rifatta tra il 1832 e il 1839 e riconsacrata cattedrale: dentro, altari e pulpito in marmo in stile barocco genovese. = Built entirely of granite blocks, it is the religious heart of the town. Founded in the early thirteenth century, it was rebuilt between 1832 and 1839 and reconsecrated as a cathedral: inside are marble altars and a pulpit in the Genoese baroque style.
L'Oratorio del Rosario = The Oratory of the Rosary
Di fronte alla Cattedrale, eretto probabilmente tra il XIII e il XIV secolo. Secondo la tradizione sorge dove in età romana c'era un tempio dedicato a Castore e Polluce. = Opposite the Cathedral, probably built between the thirteenth and fourteenth centuries. According to tradition it stands where there was a Roman temple to Castor and Pollux.
La chiesa di Santa Croce = The church of Santa Croce
Accanto alla Cattedrale, di origine duecentesca: con lei e con l'Oratorio forma il principale complesso religioso di Tempio. A dicembre la sua facciata si accende con il videomapping di Natale. = Next to the Cathedral and dating back to the thirteenth century: together with it and the Oratory it forms Tempio's main religious complex. In December its façade lights up with the Christmas projections.
La chiesa del Purgatorio = The church of the Purgatorio
Nella piccola piazza omonima, è legata a una storia di sangue e di penitenza: secondo la tradizione la fece costruire un nobile della famiglia Misorro per espiare le sue colpe. = In the little square of the same name, it is tied to a tale of blood and penance: tradition has it that a nobleman of the Misorro family had it built to atone for his crimes.
San Francesco e Nostra Signora del Pilar = San Francesco and Our Lady of the Pillar
La chiesa e il convento di San Francesco (1543-48) sono considerati la prima testimonianza rinascimentale della Sardegna; il Pilar ha invece un'aria tutta spagnola. = The church and convent of San Francesco (1543-48) are considered the first example of Renaissance architecture in Sardinia; the Pilar church, by contrast, has a thoroughly Spanish air.
Il Teatro del Carmine = The Teatro del Carmine
Il piccolo, elegante teatro cittadino in stile liberty. Sulla stessa piazza, nell'ex collegio degli Scolopi, il museo dedicato al tenore tempiese Bernardo De Muro (1881-1955), a ingresso libero. = The town's small, elegant Art Nouveau theatre. On the same square, in the former Piarist college, is the museum dedicated to the Tempio-born tenor Bernardo De Muro (1881-1955), with free entry.
Dedicata a Fabrizio De André, che in Gallura visse a lungo, con un'installazione progettata insieme a Renzo Piano. = Dedicated to the singer-songwriter Fabrizio De André, who lived in Gallura for many years, with an installation designed together with Renzo Piano.
Le Fonti di Rinaggiu = The Rinaggiu springs
In fondo al viale alberato di Fonte Nuova, una passeggiata di pochi minuti: le sorgenti di acqua oligominerale hanno reso Tempio famosa per le sue acque. = At the end of the tree-lined Fonte Nuova avenue, a few minutes' walk away: these low-mineral springs made Tempio famous for its water.
I palazzi di granito = The granite town houses
Facciate in blocchi di pietra grigia e strade lastricate: per questo Tempio è la «Città di pietra». Al tramonto, con i lampioni accesi, la pietra prende un colore caldo. = Façades of grey stone blocks and paved streets: this is why Tempio is the “City of Stone”. At sunset, when the street lamps come on, the stone takes on a warm glow.
La suppa cuata = Suppa cuata
Il piatto simbolo della cucina gallurese, da assaggiare nei locali del centro con un bicchiere di Vermentino di Gallura. = The signature dish of Gallura, layers of bread, cheese and broth baked in the oven. Try it in the old town with a glass of Vermentino di Gallura.
Nei dintorni: nuraghi, Limbara e mare = Around Tempio: nuraghi, Limbara and the sea
Tra montagna e mare: una base tranquilla per scoprire tutta la Gallura. = Between mountain and sea: a quiet base for exploring all of Gallura.
Il Nuraghe Majori = Nuraghe Majori
A circa 2 km dalla città, lungo la statale per Palau, in mezzo a un bosco di sughere e lecci: è il nuraghe meglio conservato di Tempio, abitato tra il 1400 e il 900 a.C. (ingresso a pagamento). = About 2 km from town along the main road to Palau, in a wood of cork and holm oaks: Tempio's best-preserved nuraghe, a Bronze Age stone tower inhabited between 1400 and 900 BC (admission charged).
Alle spalle della città. La cima di Punta Balistreri arriva a 1.359 metri; il sentiero «la sommità», lungo 12 km, attraversa i boschi e il giardino del Pavari. D'estate, lungo il Rio Pisciaroni, ci sono le piscine naturali. = Right behind the town. The summit, Punta Balistreri, reaches 1,359 metres; the 12 km “la sommità” trail crosses the woods and the Pavari garden. In summer there are natural pools along the Rio Pisciaroni.
Un grande inselberg di granito che si alza isolato nella campagna: monumento naturale, uno dei paesaggi più fotografati della Gallura. = A great granite dome rising alone out of the countryside: a natural monument and one of the most photographed landscapes in Gallura.
Il mare della Gallura = The Gallura coast
Le spiagge del nord Sardegna sono in media a una cinquantina di chilometri: si raggiungono in giornata. = The beaches of northern Sardinia are on average about fifty kilometres away: an easy day trip.
A febbraio il Carnevale storico tempiese, con i carri allegorici e il processo a Re Giorgio, riempie le piazze del centro. = In February the historic Tempio Carnival fills the squares of the old town with its floats and the trial of King Giorgio.
Un giorno a piedi nel centro = One day on foot in the old town
Un itinerario semplice per vedere il meglio della Città di pietra senza mai prendere l'auto. = A simple route to see the best of the City of Stone without ever taking the car.
Mattina = Morning
Dalla Dimora, in piazza Eleonora d'Arborea, si sale a piazza San Pietro: Cattedrale, Oratorio del Rosario e Santa Croce. Poi la chiesa del Purgatorio e le vie lastricate fino a piazza Gallura. = From the Dimora, in Piazza Eleonora d'Arborea, walk up to Piazza San Pietro: the Cathedral, the Oratory of the Rosary and Santa Croce. Then the church of the Purgatorio and the paved streets down to Piazza Gallura.
Pranzo = Lunch
Suppa cuata e Vermentino in uno dei locali del centro. = Suppa cuata and Vermentino at one of the restaurants in the old town.
Pomeriggio = Afternoon
Teatro del Carmine e museo Bernardo De Muro, poi piazza Faber e la passeggiata nel viale di Fonte Nuova fino alle Fonti di Rinaggiu. = The Teatro del Carmine and the Bernardo De Muro museum, then Piazza Faber and the stroll along the Fonte Nuova avenue to the Rinaggiu springs.
Sera = Evening
Il centro con le luci sul granito e, per chiudere, una tazza di tè nella sala del pianoforte della Dimora. = The old town with its lights on the granite and, to end the day, a cup of tea in the Dimora's piano room.
Come arrivare = Getting here
In aereo = By air
Olbia Costa Smeralda è l'aeroporto più vicino, a circa 50 km (poco meno di un'ora in auto). Alghero è a circa 100 km. = Olbia Costa Smeralda is the nearest airport, about 50 km away (just under an hour by car). Alghero is about 100 km away.
In nave = By ferry
I porti di Olbia e Golfo Aranci sono a meno di un'ora di strada. = The ports of Olbia and Golfo Aranci are less than an hour's drive away.
In autobus = By bus
La linea ARST 602 collega Olbia e Tempio in circa un'ora e venti: verificate gli orari sul sito ARST. = ARST bus line 602 connects Olbia and Tempio in about an hour and twenty minutes: check the timetable on the ARST website.
Dal Libro delle Storie = From the Book of Stories
Le storie di Tempio, dei suoi personaggi e della Gallura, da sfogliare come un libro antico. = Stories of Tempio, its people and Gallura, to leaf through like an old book. In Italian.
Leggi la storia → = Read the story (Italian) →
Dove dormire a Tempio Pausania = Where to stay in Tempio Pausania
Carnevale di Tempio Pausania 2027 = Tempio Pausania Carnival 2027 (in Italian)
Badesi e Isola Rossa sono a circa 35 chilometri, Vignola Mare a 43, Palau e Santa Teresa Gallura entro un'ora d'auto: la mattina si sceglie la costa, la sera si torna al fresco della collina. = Badesi and Isola Rossa are about 35 kilometres away, Vignola Mare 43, Palau and Santa Teresa Gallura within an hour's drive: choose your coast in the morning and come back to the cool of the hills in the evening.
Le spiagge più vicine, Badesi e Isola Rossa, sono a circa 35 chilometri, 35-40 minuti in auto. Vignola Mare è a 43 chilometri, circa 45 minuti. Palau, Porto Pollo e Santa Teresa Gallura si raggiungono entro un'ora. = The nearest beaches, Badesi and Isola Rossa, are about 35 kilometres away, a 35-40 minute drive. Vignola Mare is 43 kilometres away, about 45 minutes. Palau, Porto Pollo and Santa Teresa Gallura can be reached within an hour.
Le spiagge più vicine → = The nearest beaches →
Le spiagge più vicine a Tempio Pausania = The beaches nearest to Tempio Pausania (in Italian)
Natale nella Città di pietra = Christmas in the City of Stone
Domande frequenti = Frequently asked questions
Quanto tempo serve per visitare Tempio Pausania? = How long do you need to visit Tempio Pausania?
Il centro storico si vede bene in una giornata a piedi. Con due o tre notti si aggiungono il Nuraghe Majori, il Monte Limbara e una giornata al mare. = You can see the old town comfortably in a day on foot. With two or three nights you can add Nuraghe Majori, Mount Limbara and a day at the seaside.
Il centro storico si gira a piedi? = Is the old town walkable?
Sì: le chiese, i palazzi di granito, il Teatro del Carmine e piazza Faber sono a pochi minuti l'uno dall'altro. Anche le Fonti di Rinaggiu si raggiungono a piedi lungo il viale di Fonte Nuova. = Yes: the churches, the granite town houses, the Teatro del Carmine and Piazza Faber are a few minutes from one another. You can also walk to the Rinaggiu springs along the Fonte Nuova avenue.
Quanto dista il mare da Tempio Pausania? = How far is Tempio Pausania from the sea?
Le spiagge del nord Sardegna sono in media a una cinquantina di chilometri: Tempio è una base tranquilla tra montagna e mare. = The beaches of northern Sardinia are on average about fifty kilometres away: Tempio is a quiet base between mountain and sea.
Dove dormire per visitare Tempio? = Where should you stay in Tempio?
Nel centro storico, per avere tutto a piedi. La Dimora delle Storie è in piazza Eleonora d'Arborea, con tre dimore per due persone ciascuna, o quattro con la Dimora intera. = In the old town, to have everything within walking distance. Dimora delle Storie is in Piazza Eleonora d'Arborea, with three homes for two people each, or four if you book the whole Dimora.
Dalla città alla Dimora = From the town to the Dimora
Dal cielo della Gallura fino alla vostra stanza · video in arrivo = From the skies of Gallura to your room · video coming soon
Tre dimore in una residenza del 1930, nel cuore del centro storico. = Three homes in a 1930 residence, in the heart of the old town.
Fonti: = Sources:
Cattedrale di San Pietro = Cathedral of San Pietro
Nuraghe Majori = Nuraghe Majori
Museo Bernardo De Muro = Bernardo De Muro Museum
Idese, Ministero della Cultura = Idese, Italian Ministry of Culture
Il centro storico di Tempio Pausania = The old town of Tempio Pausania
""")

# Prenota
_("""
Prenotazione diretta · senza commissioni = Book direct · no commission
Prenota il tuo soggiorno = Book your stay
Prenotazione diretta = Direct booking
Quando arrivate? = When are you arriving?
Indicate le date e il numero di ospiti: vi mostriamo subito quali dimore sono libere. Prenotando qui, direttamente con noi, non pagate commissioni. = Enter your dates and the number of guests: we will show you straight away which homes are free. Booking here, directly with us, you pay no commission.
""")

# Dati strutturati per Google
_("""
La Dimora intera (Loft + Suite) = The whole Dimora (Loft + Suite)
La Dimora intera — Loft dell'Antiquario e Suite del Viaggiatore = The whole Dimora: Loft dell'Antiquario and Suite del Viaggiatore
Pianoforte = Piano
Libreria con testi sulla Gallura = Library of books on Gallura
Parcheggio gratuito nella piazza adiacente = Free parking in the adjacent square
Cultura = Culture
Natura = Nature
Enogastronomia = Food and wine
Prenota — Dimora delle Storie = Book direct at Dimora delle Storie
""")

# Testi dentro gli script (calendario e ricerca): sostituzioni esatte
JS = [
 ("checkIn:'Arrivo',checkOut:'Partenza',nights:'Notti',book:'Prenota',pax:'Ospiti',children:'Bambini',childrenAge:'Età'", "checkIn:'Check-in',checkOut:'Check-out',nights:'Nights',book:'Book',pax:'Guests',children:'Children',childrenAge:'Age'"),
 ("selectable:'Libero',notSelectable:'Non selezionabile',notAvailable:'Occupato',legend:'Legenda'", "selectable:'Free',notSelectable:'Not selectable',notAvailable:'Booked',legend:'Key'"),
 ("'Selezionate arrivo e partenza'", "'Select check-in and check-out'"),
 ("('Dal '+it(f)+' al '+it(t)+(p?' · '+p+' ospiti':''))", "('From '+it(f)+' to '+it(t)+(p?' · '+p+(p==1?' guest':' guests'):''))"),
 ("('Arrivo '+it(f)+' · scegliete la partenza')", "('Check-in '+it(f)+' · now choose check-out')"),
 ("Il calendario non si è caricato. Scriveteci su <a href=\"https://wa.me/393791656864\">WhatsApp</a> per verificare le date.", "The calendar did not load. Message us on <a href=\"https://wa.me/393791656864\">WhatsApp</a> to check your dates."),
 ("language:'it'", "language:'en'"),
 ("&lang=it'", "&lang=en'"),
 ("' totale, pulizia inclusa</p>'", "' in total, cleaning included</p>'"),
 ("</b> totale, pulizia inclusa</p>", "</b> in total, cleaning included</p>"),
 ("toLocaleString('it-IT')", "toLocaleString('en-GB')"),
 ("(pr&&pr.richiesta?'Richiedi':'Prenota')", "(pr&&pr.richiesta?'Enquire':'Book')"),
 (">Scopri la dimora →<", ">Discover this home →<"),
 ("'Indicate le date di arrivo e di partenza.'", "'Please enter your check-in and check-out dates.'"),
 ("'La partenza deve essere successiva all\\'arrivo.'", "'Check-out must be after check-in.'"),
 ("'La data di arrivo è già passata.'", "'The check-in date is in the past.'"),
 ("'Controllate l\\'anno delle date: si può prenotare fino al '", "'Please check the year: you can book up to '"),
 ("'Verifico le disponibilità…'", "'Checking availability…'"),
 ("'Fino a '+r.max+' ospiti'", "'Up to '+r.max+' guests'"),
 ("'Esaurita per Carnevale'", "'Fully booked for Carnival'"),
 ("'Non disponibile in queste date'", "'Not available on these dates'"),
 ("'Carnevale · minimo '+CARN.min+' notti'", "'Carnival · minimum '+CARN.min+' nights'"),
 ("'Carnevale · su richiesta'", "'Carnival · on request'"),
 ("suRichiesta(a)?'Su richiesta'", "suRichiesta(a)?'On request'"),
 ("link:tutte?'/carnevale?dimora='+k+'&arrivo='+a+'&partenza='+b+'&ospiti='+px+'#richiesta':'https://wa.me/", "link:'https://wa.me/"),
 ("'Buongiorno, vorrei chiedere la disponibilità: '+r.nome+', dal '+it(a)+' al '+it(b)+', '+px+(px==1?' ospite.':' ospiti.')", "'Hello, I would like to ask about availability: '+r.nome+', from '+it(a)+' to '+it(b)+', '+px+(px==1?' guest.':' guests.')"),
 ("'Soggiorno minimo '+mn+' notti'", "'Minimum stay '+mn+' nights'"),
 ("'Disponibile · '+N.length+(N.length==1?' notte':' notti')", "'Available · '+N.length+(N.length==1?' night':' nights')"),
 ("(liberi==1?'Una dimora libera':liberi+' dimore libere'):'Nessuna dimora libera')+' dal '+it(a)+' al '+it(b)+' per '+px+(px==1?' ospite':' ospiti')", "(liberi==1?'One home available':liberi+' homes available'):'No homes available')+' from '+it(a)+' to '+it(b)+' for '+px+(px==1?' guest':' guests')"),
 ("' In questo periodo il soggiorno minimo è di '", "' The minimum stay for these dates is '"),
 ("+' notti.':' Provate altre date o scriveteci: troveremo una soluzione.'", "+' nights.':' Try other dates or message us: we will find a solution.'"),
 ("'A Carnevale la Dimora si prenota solo su richiesta: scegliete una dimora e vi rispondiamo di persona.'", "'During Carnival bookings are on request only: choose a home and we will reply personally.'"),
 ("'A Carnevale il soggiorno minimo è di '+CARN.min+' notti.'", "'During Carnival the minimum stay is '+CARN.min+' nights.'"),
 ("'Nessuna dimora libera in queste date.'", "'No homes available on these dates.'"),
 ("Non riusciamo a verificare le disponibilità in questo momento. Scriveteci su <a", "We cannot check availability right now. Please message us on <a"),
 ("Ultimo piano · 45 mq · 2 ospiti", "Top floor · 45 m² · 2 guests"),
 ("Primo piano · 25 mq · 2 ospiti", "First floor · 25 m² · 2 guests"),
 ("Due livelli · 38 mq · 2 ospiti", "Two levels · 38 m² · 2 guests"),
 ("Loft + Suite · 70 mq · fino a 4 ospiti", "Loft + Suite · 70 m² · up to 4 guests"),
 ("\"La Dimora intera\"", "\"The whole Dimora\""),
]
for x in UGUALI.split("|"): T.setdefault(x, x)

# Guida di Tempio: testi aggiunti a gennaio 2027
_("""
Il centro storico: i luoghi da non perdere = The old town: places not to miss
Tempio sorge su un altopiano di granito a circa 566 metri, ai piedi del Monte Limbara, e conta circa 14 mila abitanti. Il centro storico si gira tutto a piedi partendo dalla Dimora, in piazza Eleonora d'Arborea: chiese medievali, palazzi nobiliari, piazze e fontane, quasi tutto a pochi minuti l'uno dall'altro. = Tempio stands on a granite plateau about 566 metres up, at the foot of Mount Limbara, and has around 14,000 inhabitants. The whole old town can be explored on foot from the Dimora, in piazza Eleonora d'Arborea: medieval churches, noble town houses, squares and springs, almost all a few minutes from one another.
Interamente in blocchi di granito, è il cuore religioso della città. Nata all'inizio del Duecento, fu ampliata e rifatta tra il 1832 e il 1839, quando venne riconsacrata. Dentro, altari e pulpito in marmo in stile barocco genovese. Si affaccia su piazza San Pietro, a pochi minuti a piedi dalla Dimora. = Built entirely of granite blocks, it is the religious heart of the town. Founded in the early thirteenth century, it was enlarged and rebuilt between 1832 and 1839, when it was reconsecrated. Inside are marble altars and a pulpit in the Genoese baroque style. It faces piazza San Pietro, a few minutes' walk from the Dimora.
Proprio di fronte alla Cattedrale, con la facciata di granito, eretto probabilmente tra il XIII e il XIV secolo. Secondo la tradizione sorge dove in età romana c'era un tempio dedicato a Castore e Polluce: una delle ipotesi sull'origine del nome della città. = Right opposite the Cathedral, with its granite façade, probably built between the thirteenth and fourteenth centuries. According to tradition it stands where there was a Roman temple to Castor and Pollux: one of the theories about the origin of the town's name.
Accanto alla Cattedrale, di origine duecentesca: con lei e con l'Oratorio forma il principale complesso religioso di Tempio, tutto raccolto intorno alla stessa piazza. A dicembre la sua facciata si accende con il videomapping di Natale. = Next to the Cathedral and dating back to the thirteenth century: together with it and the Oratory it forms Tempio's main religious complex, all gathered around the same square. In December its façade lights up with the Christmas projections.
Nella piccola piazza omonima, è legata a una storia di sangue e di penitenza: secondo la tradizione la fece costruire nel Seicento un nobile della famiglia Misorro per espiare le sue colpe. Le sue iniziali, si racconta, sono ancora incise nella pietra. = In the little square of the same name, it is tied to a tale of blood and penance: tradition has it that a nobleman of the Misorro family had it built in the seventeenth century to atone for his crimes. His initials, they say, are still carved in the stone.
La chiesa e il convento di San Francesco (1543-48) sono considerati la prima testimonianza rinascimentale della Sardegna. Poco lontano, la chiesa del Pilar, del Seicento, ha invece un'aria tutta spagnola. = The church and convent of San Francesco (1543-48) are considered the first example of Renaissance architecture in Sardinia. Not far away, the seventeenth-century Pilar church has a thoroughly Spanish air.
Piazza Gallura e il Palazzo Pes di Villamarina = Piazza Gallura and Palazzo Pes di Villamarina
La piazza del Municipio, dove un tempo sorgeva il convento delle Cappuccine, è il salotto della città. Vi si affaccia il palazzo settecentesco dei marchesi Pes di Villamarina, oggi sede della Curia e del Museum Templense, il museo diocesano. = The town hall square, where the Capuchin nuns' convent once stood, is the town's living room. Overlooking it is the eighteenth-century palace of the Pes di Villamarina marquises, now home to the Curia and the Museum Templense, the diocesan museum.
La casa di Nino di Gallura = The house of Nino di Gallura
Nella via che porta il suo nome, i resti di una residenza medievale che la tradizione attribuisce a Nino Visconti, giudice di Gallura nel Duecento e amico di Dante, che lo incontra nell'VIII canto del Purgatorio: «giudice Nin gentil». = In the street that bears his name, the remains of a medieval residence that tradition attributes to Nino Visconti, thirteenth-century judge of Gallura and a friend of Dante, who meets him in canto VIII of Purgatory: «giudice Nin gentil».
Il piccolo, elegante teatro cittadino in stile liberty, costruito alla fine degli anni Venti. Sulla stessa piazza, nell'ex collegio degli Scolopi, il museo dedicato al tenore tempiese Bernardo De Muro (1881-1955), a ingresso libero. = The town's small, elegant Art Nouveau theatre, built at the end of the 1920s. On the same square, in the former Piarist college, is the museum dedicated to the Tempio-born tenor Bernardo De Muro (1881-1955), with free entry.
Dedicata a Fabrizio De André, che visse a lungo nella campagna di Tempio, alla tenuta dell'Agnata. L'installazione colorata della piazza è stata progettata insieme a Renzo Piano, suo amico. = Dedicated to the singer-songwriter Fabrizio De André, who lived for many years in the countryside outside Tempio, on the Agnata estate. The square's colourful installation was designed together with his friend Renzo Piano.
La stazione e le tele di Giuseppe Biasi = The station and Giuseppe Biasi's paintings
La stazione ferroviaria, costruita tra il 1929 e il 1931, è uno degli edifici più curiosi della città: nella sala d'aspetto, rivestita in legno, erano state collocate le tele di Giuseppe Biasi, il maggiore pittore sardo del Novecento, con scene di vita di paese. Da qui parte il Trenino Verde per Palau. = The railway station, built between 1929 and 1931, is one of the town's most unusual buildings: its wood-panelled waiting room was hung with canvases by Giuseppe Biasi, the greatest Sardinian painter of the twentieth century, showing scenes of village life. The Trenino Verde tourist train to Palau leaves from here.
Le Fonti di Rinaggiu e il Parco delle Rimembranze = The Rinaggiu springs and the Parco delle Rimembranze
In fondo al viale alberato di Fonte Nuova, una passeggiata di pochi minuti: le sorgenti di acqua oligominerale, note già in epoca romana, hanno reso Tempio famosa per le sue acque. Lungo la strada, il Parco delle Rimembranze: ogni leccio ricorda un tempiese caduto nella Grande Guerra. = At the end of the tree-lined Fonte Nuova avenue, a few minutes' walk away: these low-mineral springs, already known in Roman times, made Tempio famous for its water. Along the way is the Parco delle Rimembranze, where each holm oak remembers a man from Tempio who fell in the Great War.
Facciate in blocchi di pietra grigia e strade lastricate: per questo Tempio è la «Città di pietra». Al tramonto, con i lampioni accesi, la pietra prende un colore caldo. La Dimora stessa è un palazzetto di granito del 1930. = Façades of grey stone blocks and paved streets: this is why Tempio is the “City of Stone”. At sunset, when the street lamps come on, the stone takes on a warm glow. The Dimora itself is a small granite town house from 1930.
Il piatto simbolo della cucina gallurese: pane raffermo, formaggio e brodo di pecora, a strati e cotti al forno. Da assaggiare nei locali del centro con un bicchiere di Vermentino di Gallura. = The signature dish of Gallura: stale bread, cheese and mutton broth, layered and baked in the oven. Try it in the old town with a glass of Vermentino di Gallura.
La storia e la ricetta → = The story and the recipe (in Italian) →
A circa 2 km dalla città, lungo la statale per Palau, in mezzo a un bosco di sughere e lecci: è il nuraghe meglio conservato di Tempio, abitato tra il 1400 e il 900 a.C. Da metà aprile a ottobre, nella sala più grande, vive una colonia di minuscoli pipistrelli; dalla terrazza del bastione si abbraccia tutta la valle (ingresso a pagamento). = About 2 km from town along the main road to Palau, in a wood of cork and holm oaks: Tempio's best-preserved nuraghe, a Bronze Age stone tower inhabited between 1400 and 900 BC. From mid-April to October a colony of tiny bats lives in the largest chamber; from the terrace of the bastion you can take in the whole valley (admission charged).
Alle spalle della città. La cima di Punta Balistreri arriva a 1.359 metri; il sentiero «la sommità», lungo 12 km, attraversa i boschi e il giardino del Pavari. D'estate, lungo il Rio Pisciaroni, ci sono le piscine naturali; d'inverno, a volte, la neve sulle creste. = Right behind the town. The summit, Punta Balistreri, reaches 1,359 metres; the 12 km “la sommità” trail crosses the woods and the Pavari garden. In summer there are natural pools along the Rio Pisciaroni; in winter, sometimes, snow on the ridges.
Le spiagge del nord Sardegna sono in media a una cinquantina di chilometri: si raggiungono in giornata e la sera si torna al fresco della collina. = The beaches of northern Sardinia are on average about fifty kilometres away: an easy day trip, and in the evening you come back to the cool of the hills.
A febbraio il Carnevale storico tempiese, con i carri allegorici e il processo a Re Giorgio, riempie le piazze del centro: ogni anno conta circa centomila presenze. = In February the historic Tempio Carnival fills the squares of the old town with its floats and the trial of King Giorgio: every year it draws around a hundred thousand visitors.
Dormire al Carnevale → = Stay for the Carnival →
Dalla Dimora, in piazza Eleonora d'Arborea, si sale a piazza San Pietro: Cattedrale, Oratorio del Rosario e Santa Croce. Poi la chiesa del Purgatorio, la casa di Nino di Gallura e le vie lastricate fino a piazza Gallura. = From the Dimora, in piazza Eleonora d'Arborea, walk up to piazza San Pietro: the Cathedral, the Oratory of the Rosary and Santa Croce. Then the church of the Purgatorio, the house of Nino di Gallura and the paved streets down to piazza Gallura.
Teatro del Carmine e museo Bernardo De Muro, poi piazza Faber e la passeggiata nel viale di Fonte Nuova, tra i lecci del Parco delle Rimembranze, fino alle Fonti di Rinaggiu. = The Teatro del Carmine and the Bernardo De Muro museum, then piazza Faber and the walk along the Fonte Nuova avenue, among the holm oaks of the Parco delle Rimembranze, to the Rinaggiu springs.
Quando andare = When to go
Tempio non ha una sola stagione: ognuna ha la sua ragione per venire. = Tempio has no single season: each one has its own reason to come.
Inverno = Winter
A dicembre le luci e il mercatino di Natale sul granito; a febbraio il Carnevale. Aria fresca di collina e sere da passare al caldo, con una tazza di tè. = In December, lights and the Christmas market on the granite; in February, the Carnival. Cool hill air and evenings spent in the warm with a cup of tea.
Primavera = Spring
La stagione migliore per camminare: le giornate si allungano, i sentieri del Limbara sono verdi e il centro è tranquillo, prima della folla estiva della costa. = The best season for walking: the days grow longer, the Limbara trails are green and the old town is quiet, before the summer crowds on the coast.
Estate = Summer
A 566 metri di quota, Tempio è più fresca della costa: di giorno il mare, la sera il centro. A metà luglio, il festival internazionale del folklore. = At 566 metres, Tempio is cooler than the coast: the sea by day, the old town in the evening. In mid-July, the international folklore festival.
Autunno = Autumn
Giornate ancora miti, la vendemmia nelle vigne della Gallura e i boschi del Limbara senza caldo: il periodo più quieto dell'anno. = Still mild days, the grape harvest in the Gallura vineyards and the Limbara woods without the heat: the quietest time of the year.
Tempio in un weekend = Tempio in a weekend (in Italian)
Cosa vedere a Tempio Pausania in un giorno? = What to see in Tempio Pausania in one day?
La Cattedrale di San Pietro con l'Oratorio del Rosario e Santa Croce, la chiesa del Purgatorio, piazza Gallura, il Teatro del Carmine, piazza Faber e, nel pomeriggio, la passeggiata fino alle Fonti di Rinaggiu. Con l'auto, a pochi minuti, c'è anche il Nuraghe Majori. = The Cathedral of San Pietro with the Oratory of the Rosary and Santa Croce, the church of the Purgatorio, piazza Gallura, the Teatro del Carmine, piazza Faber and, in the afternoon, the walk to the Rinaggiu springs. By car, Nuraghe Majori is only a few minutes away.
Quando andare a Tempio Pausania? = When is the best time to visit Tempio Pausania?
In ogni stagione: a febbraio per il Carnevale, a dicembre per le luci di Natale, in primavera e in autunno per camminare sul Limbara. D'estate è una base più fresca della costa. = Any season: February for the Carnival, December for the Christmas lights, spring and autumn for walking on Limbara. In summer it is a cooler base than the coast.
Sardegna Cultura — La stazione ferroviaria di Tempio = Sardegna Cultura: Tempio railway station
FAI — Stazione di Tempio Pausania e Trenino Verde = FAI: Tempio Pausania station and the Trenino Verde
""")
_("""
Cosa si mangia a Tempio Pausania? = What to eat in Tempio Pausania?
La suppa cuata, il piatto simbolo della Gallura: pane raffermo, formaggio e brodo di pecora, a strati e cotti al forno. Da accompagnare con un bicchiere di Vermentino di Gallura; a Natale, i papassini con l'uva passa e le mandorle. = Suppa cuata, the signature dish of Gallura: stale bread, cheese and mutton broth, layered and baked in the oven. Enjoy it with a glass of Vermentino di Gallura; at Christmas, papassini biscuits with raisins and almonds.
""")
