"""Testi spagnoli del sito: italiano = traduzione, una riga per testo. Usato da lingue.py.
I nomi propri uguali in tutte le lingue sono in testi_en.py (UGUALI)."""
from testi_en import UGUALI, JS as _EN

META = {
 'index': ('Alojamientos en Tempio Pausania | Dimora delle Storie', 'Tres alojamientos con encanto en el casco antiguo de granito de Tempio Pausania, norte de Cerdeña. Una residencia de 1930 restaurada. Reserva directa.'),
 'loft-dell-antiquario': ("Loft dell'Antiquario, alojamiento en Tempio Pausania", 'Loft de 45 m² en la última planta, casco antiguo de Tempio Pausania, Cerdeña: terciopelo azul, peonías, baño amplio. Para 2 personas.'),
 'suite-del-viaggiatore': ('Suite del Viaggiatore, suite en Tempio Pausania', 'Suite de 25 m² en el casco antiguo de Tempio Pausania, Cerdeña: arena y oro, baño amplio y acceso al salón de té. Para 2 personas.'),
 'antica-latteria-1930': ('Antica Latteria 1930, casa de vacaciones en Tempio Pausania', 'Una auténtica lechería de 1930 en el casco antiguo de Tempio Pausania, Cerdeña: 38 m² en dos niveles, granito y bañera con patas. Para 2 personas.'),
 'la-dimora-intera': ('La Dimora entera: Loft y Suite para 4 en Tempio Pausania', 'El Loft y la Suite juntos para hasta 4 huéspedes, en el casco antiguo de Tempio Pausania, Cerdeña. Ideal para familias y amigos.'),
 'la-dimora': ('La casa: una residencia de 1930 en Tempio Pausania', 'Un pequeño palacio de 1930 en el casco antiguo de Tempio Pausania, norte de Cerdeña, con salón de té, piano y biblioteca.'),
 'tempio-pausania': ('Qué ver en Tempio Pausania, Cerdeña: guía', 'Qué ver en Tempio Pausania: el casco antiguo de granito, la catedral, las fuentes de Rinaggiu, la nuraga Majori y el Monte Limbara. Con ruta de un día.'),
 'prenota': ('Reserva directa | Dimora delle Storie, Tempio Pausania', 'Reserve directamente en la Dimora delle Storie, en Tempio Pausania, Cerdeña: elija las fechas y vea al momento qué alojamientos están libres.'),
}

T = {t: t for t in UGUALI.split("|")}
T.update({
 'Dimore':
  'Alojamientos',
 'La casa':
  'La casa',
 'Storie':
  'Historias',
 'Contatti':
  'Contacto',
 'Prenota':
  'Reservar',
 'Dimora delle Storie — torna alla home':
  'Dimora delle Storie — volver al inicio',
 'Privacy':
  'Privacidad',
 'Cookie':
  'Cookies',
 'Le altre dimore':
  'Los otros alojamientos',
 'Disponibilità':
  'Disponibilidad',
 'Scegliete le vostre date':
  'Elija sus fechas',
 'Caricamento del calendario…':
  'Cargando el calendario…',
 'Preferite parlarne con noi?':
  '¿Prefiere hablar con nosotros?',
 'Servizi e dotazioni':
  'Servicios y equipamiento',
 'Una leggenda della Dimora':
  'Una leyenda de la Dimora',
 'Anche nel Libro delle Storie →':
  'También en el Libro de las Historias →',
 'Galleria fotografica':
  'Galería de fotos',
 'Chiudi':
  'Cerrar',
 'Foto precedente':
  'Foto anterior',
 'Foto successiva':
  'Foto siguiente',
 'La Dimora intera · 4 ospiti':
  'La Dimora entera · 4 huéspedes',
 'La Dimora intera':
  'La Dimora entera',
 'Climatizzazione inverno/estate':
  'Aire acondicionado y calefacción',
 'Bagno di 9 mq, linea cortesia Laura Biagiotti':
  'Baño de 9 m², productos de cortesía Laura Biagiotti',
 'Biancheria in cotone, piumini invernali e primaverili':
  'Ropa de cama de algodón, edredones de invierno y de entretiempo',
 'Carnevale tempiese, 4-10 febbraio 2027: si prenota solo su richiesta, minimo 3 notti.':
  'Carnaval de Tempio, 4-10 de febrero de 2027: solo con solicitud previa, mínimo 3 noches.',
 'Prezzi e richiesta →':
  'Precios y solicitud →',
 'Eleganza e comfort':
  'Elegancia y confort',
 'nel cuore storico di':
  'en el corazón histórico de',
 'Arrivo':
  'Llegada',
 'Partenza':
  'Salida',
 'Ospiti':
  'Huéspedes',
 '1 ospite':
  '1 huésped',
 '2 ospiti':
  '2 huéspedes',
 '3 ospiti':
  '3 huéspedes',
 '4 ospiti':
  '4 huéspedes',
 'Verifica disponibilità':
  'Ver disponibilidad',
 'Seleziona data':
  'Elegir fecha',
 'Benvenuti':
  'Bienvenidos',
 'Un rifugio nel cuore della':
  'Un refugio en el corazón de la',
 'Città di pietra':
  'Ciudad de piedra',
 ', dove eleganza e storia si fondono. Una residenza del 1930 restaurata con amore: il comfort di oggi, il fascino di ieri.':
  ', donde la elegancia y la historia se funden. Una residencia de 1930 restaurada con cariño: el confort de hoy, el encanto de ayer.',
 'Velluto blu · Peonie · Vetro':
  'Terciopelo azul · Peonías · Cristal',
 '01 — ULTIMO PIANO · 45 MQ':
  '01 — ÚLTIMA PLANTA · 45 M²',
 '«Tra le trame del passato, ogni oggetto sussurra una storia unica e irripetibile.»':
  '«Entre las tramas del pasado, cada objeto susurra una historia única e irrepetible.»',
 'Un unico ambiente con la zona notte separabile da una parete scorrevole, angolo cottura a induzione, bagno di 9 mq e le peonie blu della parete floreale. A pochi passi da Piazza Gallura.':
  'Un espacio diáfano cuya zona de noche se separa con una pared corredera, con cocina de inducción, baño de 9 m² y las peonías azules de la pared floral. A pocos pasos de Piazza Gallura.',
 'Climatizzazione · 2 TV QLED 50" · Tavolo per 4 · 2 ospiti':
  'Climatización · 2 TV QLED 50" · Mesa para 4 · 2 huéspedes',
 'Scopri il loft →':
  'Descubrir el loft →',
 '02 — PRIMO PIANO · 25 MQ':
  '02 — PRIMERA PLANTA · 25 M²',
 '«Ogni viaggio ci regala non solo nuove terre da scoprire, ma nuove dimensioni di noi stessi da esplorare.»':
  '«Cada viaje nos regala no solo nuevas tierras por descubrir, sino también nuevas dimensiones de nosotros mismos.»',
 "Sabbia e oro, arredi scelti con cura e un bagno di 9 mq: il punto d'appoggio ideale per scoprire Tempio e la Gallura, con accesso alla sala da tè e all'angolo lettura.":
  'Arena y oro, muebles elegidos con esmero y un baño de 9 m²: el punto de partida ideal para descubrir Tempio y la Gallura, con acceso al salón de té y al rincón de lectura.',
 'Scrivania · TV QLED 50" · Climatizzazione · 2 ospiti':
  'Escritorio · TV QLED 50" · Climatización · 2 huéspedes',
 'Scopri la suite →':
  'Descubrir la suite →',
 'Velluto avorio · Ottone · Fiori':
  'Terciopelo marfil · Latón · Flores',
 "Granito · Legno · Vasca d'epoca":
  'Granito · Madera · Bañera de época',
 '03 — DUE LIVELLI · 38 MQ':
  '03 — DOS NIVELES · 38 M²',
 "Nella palazzina di fronte, dove un tempo si vendeva davvero il latte: travi chiare, il granito della casa lasciato a vista, una vasca con i piedini e un comò d'epoca sotto il lampadario.":
  'En la casita de enfrente, donde antiguamente se vendía leche de verdad: vigas claras, el granito original a la vista, una bañera con patas y una cómoda de época bajo la lámpara de araña.',
 'Vasca con i piedini · Giradischi · Climatizzazione · 2 ospiti':
  'Bañera con patas · Tocadiscos · Climatización · 2 huéspedes',
 'Scopri la latteria →':
  'Descubrir la Latteria →',
 'Gli esterni':
  'Los exteriores',
 "Due palazzetti, uno di fronte all'altro":
  'Dos casitas, una frente a la otra',
 "La Dimora e l'Antica Latteria si guardano attraverso un vicolo di granito del centro storico: facciate bianche, portoni azzurri, balconi in ferro battuto.":
  'La Dimora y la Antica Latteria se miran a través de un callejón de granito del casco antiguo: fachadas blancas, portones celestes, balcones de hierro forjado.',
 'Scoprite la casa →':
  'Descubrir la casa →',
 'La facciata della Dimora':
  'La fachada de la Dimora',
 'Il vicolo':
  'El callejón',
 'La palazzina della Latteria, di fronte':
  'La casita de la Latteria, enfrente',
 'Il blog della Dimora':
  'El blog de la Dimora',
 'Il Libro delle':
  'El Libro de las',
 "Un libro da sfogliare, con le storie di Tempio e della Gallura: piazze di granito, personaggi, poesia, lingua gallurese e gli appuntamenti dell'anno.":
  'Un libro para hojear, con las historias de Tempio y de la Gallura: plazas de granito, personajes, poesía, la lengua de la Gallura y las citas del año.',
 'Ultima storia · Dove dormire a Tempio Pausania':
  'Última historia · Dónde dormir en Tempio Pausania',
 'Sfoglia il libro':
  'Hojear el libro',
 "La «Città di pietra», nel cuore della Gallura. I porti di Olbia e Golfo Aranci e l'aeroporto di Olbia sono a meno di un'ora; Alghero e Porto Torres a circa un'ora e mezza.":
  'La «Ciudad de piedra», en el corazón de la Gallura. Los puertos de Olbia y Golfo Aranci y el aeropuerto de Olbia están a menos de una hora; Alghero y Porto Torres, a una hora y media aproximadamente.',
 'Granito':
  'Granito',
 'Il centro storico è costruito in pietra grigia: case, piazze e chiese dello stesso colore della montagna.':
  'El casco antiguo está construido en piedra gris: casas, plazas e iglesias del mismo color que la montaña.',
 'Sughero':
  'Corcho',
 'Le sugherete che circondano la città e una tradizione artigiana che si respira ancora nelle botteghe.':
  'Los alcornocales que rodean la ciudad y una tradición artesana que aún se respira en los talleres.',
 'La montagna alle spalle di Tempio: sentieri, fonti e panorami fino al mare.':
  'La montaña a espaldas de Tempio: senderos, fuentes y vistas hasta el mar.',
 'Scopri la città →':
  'Descubrir la ciudad →',
 'La vostra storia':
  'Su historia',
 'comincia qui.':
  'empieza aquí.',
 'Vi aspettiamo alla Dimora delle Storie, dove ogni soggiorno diventa parte della storia di Tempio Pausania. Prenotate direttamente con noi, su WhatsApp o al telefono.':
  'Les esperamos en la Dimora delle Storie, donde cada estancia pasa a formar parte de la historia de Tempio Pausania. Reserve directamente con nosotros, por WhatsApp o por teléfono.',
 'Scrivici su WhatsApp':
  'Escríbanos por WhatsApp',
 "Il Loft dell'Antiquario: testiera in velluto blu e peonie dipinte, riflessa in un tavolo di vetro":
  "El Loft dell'Antiquario: cabecero de terciopelo azul y peonías pintadas, reflejadas en una mesa de cristal",
 'Casa vacanze':
  'Alojamiento vacacional',
 'Testiera in velluto blu notte e parete con peonie dipinte':
  'Cabecero de terciopelo azul noche y pared con peonías pintadas',
 'Testiera in velluto avorio con cornici in ottone e parete con disegni botanici':
  'Cabecero de terciopelo marfil con marcos de latón y pared con dibujos botánicos',
 "Camera con travi chiare, muro in granito a vista, vasca con piedini e comò d'epoca":
  'Dormitorio con vigas claras, muro de granito a la vista, bañera con patas y cómoda de época',
 'Apri il Libro delle Storie':
  'Abrir el Libro de las Historias',
 'Ultimo piano · 45 mq · 2 ospiti · Tempio Pausania':
  'Última planta · 45 m² · 2 huéspedes · Tempio Pausania',
 '«Tra le trame del passato, ogni oggetto sussurra una storia unica e irripetibile, guardiano del tempo e delle storie che furono.»':
  '«Entre las tramas del pasado, cada objeto susurra una historia única e irrepetible, guardián del tiempo y de las historias que fueron.»',
 'Un unico ambiente elegante e accogliente, con la zona notte che si separa da una parete scorrevole, un angolo cottura con piastra a induzione e un bagno di 9 mq.':
  'Un espacio diáfano, elegante y acogedor, con la zona de noche separable mediante una pared corredera, una cocina con placa de inducción y un baño de 9 m².',
 "La parete floreale di peonie blu, il velluto della testiera e le luci soffuse creano un'atmosfera calda per le sere a Tempio. Il loft è a pochi passi da Piazza Gallura e dal centro storico della «Città di pietra».":
  'La pared floral de peonías azules, el terciopelo del cabecero y las luces tenues crean un ambiente cálido para las noches en Tempio. El loft está a pocos pasos de Piazza Gallura y del casco antiguo de la «Ciudad de piedra».',
 'Letto matrimoniale e zona notte separabile':
  'Cama de matrimonio y zona de noche separable',
 'Angolo cottura a induzione, stoviglie e attrezzatura':
  'Cocina de inducción, vajilla y utensilios',
 'Tavolo da pranzo per 4 persone':
  'Mesa de comedor para 4 personas',
 'Divano, scrivania e 2 TV QLED da 50"':
  'Sofá, escritorio y 2 TV QLED de 50"',
 "Il calendario mostra in tempo reale le notti libere del Loft dell'Antiquario. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni.":
  "El calendario muestra en tiempo real las noches libres del Loft dell'Antiquario. Seleccione llegada y salida, y después «Reservar»: la reserva se completa en el portal seguro de la Dimora, sin comisiones.",
 'Galleria · 13 foto':
  'Galería · 13 fotos',
 'Dentro il loft':
  'Dentro del loft',
 'Il letto e la parete di peonie':
  'La cama y la pared de peonías',
 'La zona giorno':
  'La zona de estar',
 'La madia e la seconda TV':
  'El aparador y el segundo televisor',
 'Il tavolo alla finestra':
  'La mesa junto a la ventana',
 "Il loft da un capo all'altro":
  'El loft de un extremo a otro',
 "L'angolo cottura":
  'La cocina',
 'Il caffè del mattino':
  'El café de la mañana',
 'Scrivania e TV':
  'Escritorio y TV',
 'Il bagno':
  'El baño',
 'Il lavabo e la doccia':
  'El lavabo y la ducha',
 'La linea cortesia':
  'Los productos de cortesía',
 'Velluto e cotone':
  'Terciopelo y algodón',
 'Il riflesso nel tavolo':
  'El reflejo en la mesa',
 "La leggenda dell'Antiquario":
  'La leyenda del Anticuario',
 'Nel cuore del centro storico di Tempio Pausania viveva un tempo un antiquario di nome Vittorio Sanna. Nato nel 1875 in una famiglia di commercianti legata da sempre alla città, era un uomo colto e affascinante, con un occhio acuto per il bello e una curiosità che non si spegneva mai.':
  'En el corazón del casco antiguo de Tempio Pausania vivía antaño un anticuario llamado Vittorio Sanna. Nacido en 1875 en una familia de comerciantes ligada desde siempre a la ciudad, era un hombre culto y fascinante, con buen ojo para lo bello y una curiosidad que nunca se apagaba.',
 'Il suo negozio, in una delle vie più antiche della città, era uno scrigno del tempo: oggetti che raccontavano epoche passate e culture lontane, e clienti che arrivavano da tutta la Sardegna. Ma la sua vera passione erano le case antiche, e quando scoprì questo palazzetto di granito, se ne innamorò.':
  'Su tienda, en una de las calles más antiguas de la ciudad, era un cofre del tiempo: objetos que hablaban de épocas pasadas y culturas lejanas, y clientes que llegaban de toda Cerdeña. Pero su verdadera pasión eran las casas antiguas, y cuando descubrió este pequeño palacio de granito, se enamoró de él.',
 "Passò lunghi pomeriggi a restaurarne ogni angolo. Dipinse le pareti con colori ricchi e profondi, scelse il vetro, l'argento e il velluto blu, e fece dipingere una grande parete di peonie blu, il fiore all'occhiello della casa. Il loft all'ultimo piano divenne il suo rifugio: lì, tra i libri e i tesori, trovava ispirazione per le sue ricerche.":
  'Pasó largas tardes restaurando cada rincón. Pintó las paredes con colores ricos y profundos, eligió el cristal, la plata y el terciopelo azul, e hizo pintar una gran pared de peonías azules, la joya de la casa. El loft de la última planta se convirtió en su refugio: allí, entre libros y tesoros, encontraba inspiración para sus investigaciones.',
 "La dimora divenne presto un luogo d'incontro per artisti, scrittori e collezionisti. Si diceva che, tra un bicchiere di vino e una conversazione, Vittorio raccontasse la storia di ogni oggetto, portando i suoi ospiti in un viaggio attraverso il tempo.":
  'La casa se convirtió pronto en lugar de encuentro de artistas, escritores y coleccionistas. Se decía que, entre una copa de vino y una conversación, Vittorio contaba la historia de cada objeto y llevaba a sus invitados de viaje a través del tiempo.',
 "Soggiornare oggi alla Dimora delle Storie significa sentire l'eco di quei racconti: ogni stanza custodisce una storia, e la vostra è la prossima.":
  'Alojarse hoy en la Dimora delle Storie es sentir el eco de aquellos relatos: cada estancia guarda una historia, y la suya es la próxima.',
 'Primo piano · 25 mq · 2 ospiti · Tempio Pausania':
  'Primera planta · 25 m² · 2 huéspedes · Tempio Pausania',
 "Una suite accogliente e moderna, pensata per chi ama esplorare il mondo senza rinunciare ai comfort: arredi scelti con cura nei toni della sabbia e dell'oro, e un bagno spazioso di 9 mq.":
  'Una suite acogedora y moderna, pensada para quien ama explorar el mundo sin renunciar al confort: muebles elegidos con esmero en tonos arena y oro, y un amplio baño de 9 m².',
 "È il punto d'appoggio perfetto per scoprire Tempio Pausania e la Gallura, con accesso all'area comune con angolo lettura e sala da tè.":
  'Es el punto de partida perfecto para descubrir Tempio Pausania y la Gallura, con acceso a la zona común con rincón de lectura y salón de té.',
 'Scrivania per lavorare':
  'Escritorio para trabajar',
 'Frigorifero con mini ghiacciaia':
  'Frigorífico con pequeño congelador',
 'TV QLED da 50"':
  'TV QLED de 50"',
 "Accesso alla sala da tè e all'angolo lettura":
  'Acceso al salón de té y al rincón de lectura',
 'Il calendario mostra in tempo reale le notti libere della Suite del Viaggiatore. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni.':
  'El calendario muestra en tiempo real las noches libres de la Suite del Viaggiatore. Seleccione llegada y salida, y después «Reservar»: la reserva se completa en el portal seguro de la Dimora, sin comisiones.',
 'Galleria · 8 foto':
  'Galería · 8 fotos',
 'Dentro la suite':
  'Dentro de la suite',
 'La testiera sabbia e oro':
  'El cabecero arena y oro',
 'La camera e la scrivania':
  'El dormitorio y el escritorio',
 'Il letto':
  'La cama',
 'La scrivania dorata':
  'El escritorio dorado',
 'Il bagno oro e pietra':
  'El baño de oro y piedra',
 'La doccia':
  'La ducha',
 'Il bagno e la porta blu':
  'El baño y la puerta azul',
 'Il pouf senape':
  'El puf mostaza',
 'La leggenda del Viaggiatore':
  'La leyenda del Viajero',
 'Nella primavera del 1929 la diligenza da Terranova si fermò in piazza e ne scese un uomo con gli stivali impolverati, un binocolo al collo e un baule pieno di taccuini. Si chiamava Elia ed era un esploratore: aveva attraversato deserti e foreste, ma diceva di essere arrivato fin lì per una montagna sola, il Limbara.':
  'En la primavera de 1929 la diligencia de Terranova se detuvo en la plaza y de ella bajó un hombre con las botas polvorientas, unos prismáticos al cuello y un baúl lleno de cuadernos. Se llamaba Elia y era explorador: había cruzado desiertos y bosques, pero decía haber llegado hasta allí por una sola montaña, el Limbara.',
 "A quei tempi il Limbara era popolato di mufloni, e nel cielo sopra le creste giravano falchi e grifoni. Elia partiva prima dell'alba, saliva tra i boschi e le rocce di granito e tornava al tramonto con il taccuino pieno di disegni: le corna a spirale dei mufloni, il volo radente dei falchi, le grandi ali dei grifoni che planavano sulla valle.":
  'En aquellos tiempos el Limbara estaba poblado de muflones, y en el cielo, sobre las crestas, volaban en círculo halcones y buitres leonados. Elia salía antes del alba, subía entre bosques y rocas de granito y volvía al atardecer con el cuaderno lleno de dibujos: los cuernos en espiral de los muflones, el vuelo rasante de los halcones, las grandes alas de los buitres planeando sobre el valle.',
 "Vittorio Sanna gli aveva offerto la stanza al primo piano, quella che si affaccia sulla sala da tè. Elia la riempì di mappe, di piume raccolte lungo i sentieri e di schizzi appesi alle pareti, nei colori della montagna al tramonto: la sabbia del granito e l'oro della luce sulle creste. La sera scendeva nella sala da tè a raccontare, e ripeteva sempre la stessa frase: «Ogni viaggio ci regala non solo nuove terre da scoprire, ma nuove dimensioni di noi stessi da esplorare».":
  'Vittorio Sanna le había ofrecido la habitación de la primera planta, la que da al salón de té. Elia la llenó de mapas, de plumas recogidas en los senderos y de bocetos colgados en las paredes, con los colores de la montaña al atardecer: la arena del granito y el oro de la luz sobre las crestas. Por la noche bajaba al salón de té a contar historias, y repetía siempre la misma frase: «Cada viaje nos regala no solo nuevas tierras por descubrir, sino también nuevas dimensiones de nosotros mismos».',
 'Al mattino, prima di salire, passava dalla latteria di Caterina per riempire la borraccia di latte fresco. Restò più a lungo di quanto avesse mai fatto altrove; poi un giorno ripartì, lasciando sul comodino la sua bussola e una riga sul taccuino: «Per chi passa di qui e ha ancora strada da fare». La stanza ha conservato i colori della montagna, ed è ancora il punto di partenza per chi vuole scoprire il Limbara e la Gallura.':
  'Por la mañana, antes de subir, pasaba por la lechería de Caterina para llenar la cantimplora de leche fresca. Se quedó más tiempo del que se había quedado nunca en ningún otro lugar; después, un día, partió de nuevo, dejando en la mesilla su brújula y una línea en el cuaderno: «Para quien pasa por aquí y aún tiene camino por delante». La habitación ha conservado los colores de la montaña y sigue siendo el punto de partida para quien quiere descubrir el Limbara y la Gallura.',
 'Due livelli · 38 mq · 2 ospiti · Tempio Pausania':
  'Dos niveles · 38 m² · 2 huéspedes · Tempio Pausania',
 '«Il granito custodisce il fresco del mattino e il calore delle sere: qui il tempo scorre lento, come il latte versato a mano.»':
  '«El granito guarda el frescor de la mañana y el calor de las noches: aquí el tiempo fluye despacio, como la leche servida a mano.»',
 'Nella palazzina di fronte alla Dimora, dove nel 1930 si vendeva davvero il latte, con la stessa facciata bianca e lo stesso portone azzurro delle altre dimore.':
  'En la casita frente a la Dimora, donde en 1930 se vendía leche de verdad, con la misma fachada blanca y el mismo portón celeste que los demás alojamientos.',
 'Al piano terra il granito della casa è rimasto a vista: un divano, il tavolo, un giradischi con i vinili e un angolo cottura con piastra a induzione e macchina del caffè. Nel bagno, uno specchio barocco incorniciato dalla pietra e una doccia con luci colorate.':
  'En la planta baja el granito de la casa ha quedado a la vista: un sofá, la mesa, un tocadiscos con vinilos y una cocina con placa de inducción y cafetera. En el baño, un espejo barroco enmarcado por la piedra y una ducha con luces de colores.',
 "Una scala bianca sale alla camera, sotto le travi di legno e il lampadario: il letto matrimoniale, un comò d'epoca, i fiori dipinti sulle pareti e, dietro una balaustra, la vasca con i piedini. Lo stile rustico ed elegante della Tempio di una volta.":
  'Una escalera blanca sube al dormitorio, bajo las vigas de madera y la lámpara de araña: la cama de matrimonio, una cómoda de época, las flores pintadas en las paredes y, tras una balaustrada, la bañera con patas. El estilo rústico y elegante del Tempio de antaño.',
 'Camera matrimoniale al piano superiore':
  'Dormitorio de matrimonio en la planta superior',
 'Vasca freestanding con i piedini':
  'Bañera exenta con patas',
 'Doccia con luci colorate':
  'Ducha con luces de colores',
 'Angolo cottura a induzione e macchina del caffè':
  'Cocina de inducción y cafetera',
 'Giradischi e selezione di vinili':
  'Tocadiscos y selección de vinilos',
 'Biancheria da letto e da bagno, linea cortesia':
  'Ropa de cama y toallas, productos de cortesía',
 "Il calendario mostra in tempo reale le notti libere dell'Antica Latteria 1930. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni.":
  'El calendario muestra en tiempo real las noches libres de la Antica Latteria 1930. Seleccione llegada y salida, y después «Reservar»: la reserva se completa en el portal seguro de la Dimora, sin comisiones.',
 'Fuori':
  'Fuera',
 'La palazzina di fronte':
  'La casita de enfrente',
 'La Latteria è nella palazzina proprio di fronte alla Dimora: facciata bianca, balcone in ferro battuto e portone azzurro, tra le case di granito del centro storico. Un ingresso tutto suo, a pochi passi dalla sala da tè.':
  'La Latteria está en la casita justo enfrente de la Dimora: fachada blanca, balcón de hierro forjado y portón celeste, entre las casas de granito del casco antiguo. Con entrada propia, a pocos pasos del salón de té.',
 'La facciata della Latteria':
  'La fachada de la Latteria',
 'La Latteria nel vicolo':
  'La Latteria en el callejón',
 "L'angolo della palazzina":
  'La esquina de la casita',
 'La chiave della Latteria':
  'La llave de la Latteria',
 'Galleria · 18 foto':
  'Galería · 18 fotos',
 'Dentro la Latteria':
  'Dentro de la Latteria',
 'La camera con la vasca':
  'El dormitorio con la bañera',
 'Il soggiorno di granito':
  'El salón de granito',
 'La scala e il lampadario':
  'La escalera y la lámpara',
 'Il mobile antico':
  'El mueble antiguo',
 'Il giradischi':
  'El tocadiscos',
 'I vinili':
  'Los vinilos',
 'Caffè e tè':
  'Café y té',
 'La camera sotto le travi':
  'El dormitorio bajo las vigas',
 'La vasca dietro la balaustra':
  'La bañera tras la balaustrada',
 'La vasca e il camino':
  'La bañera y la chimenea',
 'La vasca con i piedini':
  'La bañera con patas',
 'Un libro e un bicchiere di rosso':
  'Un libro y una copa de tinto',
 'La nicchia di luce':
  'La hornacina de luz',
 'Lo specchio barocco':
  'El espejo barroco',
 'Il lavabo':
  'El lavabo',
 'La doccia a colori':
  'La ducha de colores',
 "L'angolo con la porta":
  'El rincón de la puerta',
 'La leggenda della Latteria':
  'La leyenda de la Latteria',
 "Nel 1930, nella palazzina di fronte al palazzetto dell'Antiquario, aprì la latteria di Caterina Pes. Ogni mattina, prima che le campane di San Pietro suonassero le sei, i carri scendevano dal Limbara con i bidoni ancora freddi della notte. Caterina li faceva entrare uno alla volta e li allineava contro la parete di granito, che d'estate teneva il latte fresco meglio di qualunque ghiacciaia.":
  'En 1930, en la casita frente a la del Anticuario, abrió la lechería de Caterina Pes. Cada mañana, antes de que las campanas de San Pietro dieran las seis, los carros bajaban del Limbara con las lecheras aún frías de la noche. Caterina las hacía entrar una a una y las alineaba contra la pared de granito, que en verano mantenía la leche fresca mejor que cualquier nevera de hielo.',
 "Sul bancone c'erano un mestolo d'ottone, una bilancia e un grammofono. Caterina diceva che il latte si conserva meglio con la musica, e così la via si svegliava ogni giorno con un disco di canti galluresi. Le donne del vicinato arrivavano con le brocche, i bambini con le monete strette nel pugno, e Vittorio Sanna, l'antiquario, attraversava la piazza per la sua tazza di latte caldo, raccontando l'ultimo tesoro trovato.":
  'Sobre el mostrador había un cucharón de latón, una balanza y un gramófono. Caterina decía que la leche se conserva mejor con música, y así la calle despertaba cada día con un disco de cantos de la Gallura. Las mujeres del vecindario llegaban con sus jarras, los niños con las monedas apretadas en el puño, y Vittorio Sanna, el anticuario, cruzaba la plaza para tomar su taza de leche caliente y contar el último tesoro encontrado.',
 'Al piano di sopra, sotto le travi di legno, Caterina aveva la sua stanza: un comò ereditato dalla nonna, un lampadario comprato a Sassari con i risparmi di un anno, e un sogno che raccontava a tutti: una vasca da bagno con i piedini, come quelle dei grandi alberghi del continente.':
  'En la planta de arriba, bajo las vigas de madera, Caterina tenía su habitación: una cómoda heredada de su abuela, una lámpara de araña comprada en Sassari con los ahorros de un año, y un sueño que contaba a todos: una bañera con patas, como las de los grandes hoteles del continente.',
 "La latteria chiuse molti anni dopo, ma la pietra ha custodito tutto: il fresco del mattino, l'odore del legno, l'eco dei dischi. Oggi il giradischi suona di nuovo accanto al granito, un vecchio bidone del latte veglia sui libri del Limbara e, al piano di sopra, la vasca che Caterina aveva tanto sognato aspetta gli ospiti sotto il lampadario.":
  'La lechería cerró muchos años después, pero la piedra lo ha guardado todo: el frescor de la mañana, el olor de la madera, el eco de los discos. Hoy el tocadiscos vuelve a sonar junto al granito, una vieja lechera vela por los libros del Limbara y, arriba, la bañera con la que tanto soñó Caterina espera a los huéspedes bajo la lámpara.',
 'La palazzina della Latteria':
  'La casita de la Latteria',
 'Di fronte alla Dimora, con la stessa facciata bianca e lo stesso portone azzurro: qui nel 1930 si vendeva davvero il latte.':
  'Frente a la Dimora, con la misma fachada blanca y el mismo portón celeste: aquí, en 1930, se vendía leche de verdad.',
 'La Dimora, di fronte':
  'La Dimora, enfrente',
 'Loft + Suite · 70 mq · fino a 4 ospiti':
  'Loft + Suite · 70 m² · hasta 4 huéspedes',
 "«Due storie sotto lo stesso tetto: il velluto blu dell'Antiquario e la sabbia e oro del Viaggiatore.»":
  '«Dos historias bajo el mismo techo: el terciopelo azul del Anticuario y la arena y el oro del Viajero.»',
 "Per chi viaggia in quattro, la Dimora si prenota tutta insieme: il Loft dell'Antiquario all'ultimo piano e la Suite del Viaggiatore al primo, due case complete con il proprio bagno, nello stesso palazzo del 1930 nel cuore del centro storico.":
  "Para quienes viajan cuatro, la Dimora se reserva entera: el Loft dell'Antiquario en la última planta y la Suite del Viaggiatore en la primera, dos alojamientos completos con baño propio, en el mismo edificio de 1930 en pleno casco antiguo.",
 'È la soluzione per una famiglia, per due coppie di amici o per chi desidera la Dimora tutta per sé, con la tranquillità di non dividere la casa con altri ospiti.':
  'Es la solución para una familia, para dos parejas de amigos o para quien desea la Dimora solo para sí, con la tranquilidad de no compartir la casa con otros huéspedes.',
 'Scoprite la casa':
  'Descubrir la casa',
 'Ultimo piano · 45 mq · 2 ospiti':
  'Última planta · 45 m² · 2 huéspedes',
 'Primo piano · 25 mq · 2 ospiti':
  'Primera planta · 25 m² · 2 huéspedes',
 'Le date per la Dimora intera':
  'Las fechas para la Dimora entera',
 'Il calendario mostra le notti in cui Loft e Suite sono liberi insieme. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni.':
  'El calendario muestra las noches en que el Loft y la Suite están libres a la vez. Seleccione llegada y salida, y después «Reservar»: la reserva se completa en el portal seguro de la Dimora, sin comisiones.',
 'La facciata della Dimora delle Storie, Tempio Pausania':
  'La fachada de la Dimora delle Storie, Tempio Pausania',
 "Loft dell'Antiquario, la parete delle peonie blu":
  "Loft dell'Antiquario, la pared de peonías azules",
 'Suite del Viaggiatore, la testiera sabbia e oro':
  'Suite del Viaggiatore, el cabecero arena y oro',
 '«Ogni pietra di questo palazzetto racconta una storia, un legame con la città che lo circonda.»':
  '«Cada piedra de este pequeño palacio cuenta una historia, un vínculo con la ciudad que lo rodea.»',
 'Un palazzetto del 1930':
  'Un pequeño palacio de 1930',
 'Nel centro storico di Tempio Pausania, a pochi passi da Piazza Gallura, una residenza del 1930 restaurata con cura per unire il comfort di oggi al fascino della casa di una volta.':
  'En el casco antiguo de Tempio Pausania, a pocos pasos de Piazza Gallura, una residencia de 1930 restaurada con esmero para unir el confort de hoy con el encanto de una casa de antaño.',
 "Tre dimore indipendenti, il Loft dell'Antiquario, la Suite del Viaggiatore e, nella palazzina di fronte, l'Antica Latteria 1930, e al centro della casa uno spazio comune: la sala da tè.":
  "Tres alojamientos independientes, el Loft dell'Antiquario, la Suite del Viaggiatore y, en la casita de enfrente, la Antica Latteria 1930, y en el centro de la casa un espacio común: el salón de té.",
 'La facciata':
  'La fachada',
 'La facciata chiara tra le case di granito, i balconi in ferro battuto e il portone azzurro: è la Tempio di pietra, la «Città di pietra», che si vede dalla finestra.':
  'La fachada clara entre las casas de granito, los balcones de hierro forjado y el portón celeste: desde la ventana se ve el Tempio de piedra, la «Ciudad de piedra».',
 'Nella piazza adiacente ci sono parcheggi gratuiti.':
  'En la plaza contigua hay aparcamiento gratuito.',
 'La facciata dalla via laterale':
  'La fachada desde la calle lateral',
 'Il balcone fiorito':
  'El balcón florido',
 'Il portone azzurro':
  'El portón celeste',
 'La targa della Dimora':
  'La placa de la Dimora',
 "La scala d'ingresso":
  'La escalera de entrada',
 'Tè · Poesia · Pianoforte':
  'Té · Poesía · Piano',
 'La sala da tè':
  'El salón de té',
 'Sala da tè':
  'Salón de té',
 "Al centro della Dimora c'è la stanza più amata della casa: il pianoforte verticale, il divano d'epoca a righe, la vetrina con i libri su Tempio e sulla Gallura e un tavolino per il tè e il caffè.":
  'En el centro de la Dimora está la estancia más querida de la casa: el piano vertical, el sofá de época a rayas, la vitrina con libros sobre Tempio y la Gallura y una mesita para el té y el café.',
 'È lo spazio comune degli ospiti, pensato per le ore lente: una tazza di tè, una poesia, una musica.':
  'Es el espacio común de los huéspedes, pensado para las horas lentas: una taza de té, un poema, algo de música.',
 'Il tè':
  'El té',
 'Il rito del pomeriggio':
  'El ritual de la tarde',
 "Un tavolino d'epoca con il servizio da tè e da caffè, le tazze di porcellana e il tempo che rallenta. Il momento giusto per scegliere un libro dalla vetrina o pianificare la giornata.":
  'Una mesita de época con el servicio de té y café, las tazas de porcelana y el tiempo que se ralentiza. El momento justo para elegir un libro de la vitrina o planear el día.',
 'Il pianoforte':
  'El piano',
 'Il cuore della sala':
  'El corazón del salón',
 "Il pianoforte verticale con i candelieri d'ottone è il centro della stanza. La musica è di casa a Tempio: qui è nato Gavino Gabriel, compositore e studioso dei canti della Gallura.":
  'El piano vertical con candelabros de latón es el centro de la estancia. La música es de casa en Tempio: aquí nació Gavino Gabriel, compositor y estudioso de los cantos de la Gallura.',
 'La poesia':
  'La poesía',
 'Versi da leggere la sera':
  'Versos para leer por la noche',
 'La Gallura ha una tradizione poetica antica: a Tempio è nato Don Baignu, Gavino Pes, tra i grandi poeti sardi del Settecento. Nel Libro delle Storie un capitolo intero è dedicato alla poesia.':
  'La Gallura tiene una antigua tradición poética: en Tempio nació Don Baignu, Gavino Pes, uno de los grandes poetas sardos del siglo XVIII. En el Libro de las Historias hay un capítulo entero dedicado a la poesía.',
 'Il pianoforte verticale':
  'El piano vertical',
 'Note':
  'Notas musicales',
 "L'angolo del tè e del caffè":
  'El rincón del té y del café',
 'La leggenda della sala da tè':
  'La leyenda del salón de té',
 "Il pianoforte verticale arrivò al palazzetto in un pomeriggio d'autunno, su un carro tirato dai buoi, avvolto nelle coperte di lana. Vittorio Sanna l'aveva scambiato a Sassari con una pendola del Settecento, e lo fece sistemare nella stanza al centro della casa, con due candelieri d'ottone accesi sul leggio.":
  'El piano vertical llegó al pequeño palacio una tarde de otoño, en un carro tirado por bueyes, envuelto en mantas de lana. Vittorio Sanna lo había cambiado en Sassari por un reloj de péndulo del siglo XVIII, y lo hizo colocar en la estancia central de la casa, con dos candelabros de latón encendidos en el atril.',
 "Da quel giorno la stanza ebbe un nome: la sala da tè. Ogni giovedì, quando il sole scendeva dietro le case di granito, Vittorio apriva la porta agli amici. Il tè si serviva nelle tazze di porcellana, qualcuno si sedeva al pianoforte e, tra una musica e l'altra, si leggevano poesie, in italiano e in gallurese, da un libro rilegato in pelle che stava sempre sul tavolino.":
  'Desde aquel día la estancia tuvo un nombre: el salón de té. Cada jueves, cuando el sol bajaba tras las casas de granito, Vittorio abría la puerta a sus amigos. El té se servía en tazas de porcelana, alguien se sentaba al piano y, entre una pieza y otra, se leían poemas, en italiano y en la lengua de la Gallura, de un libro encuadernado en piel que estaba siempre sobre la mesita.',
 "Caterina portava la panna della latteria per i dolci, Elia arrivava dal Limbara con gli stivali ancora impolverati e una storia nuova da raccontare. Si diceva che alla Dimora nessuna sera finisse senza una poesia letta ad alta voce e senza un'ultima nota di pianoforte lasciata sospesa nell'aria.":
  'Caterina traía la nata de la lechería para los dulces, Elia llegaba del Limbara con las botas aún polvorientas y una nueva historia que contar. Se decía que en la Dimora ninguna noche terminaba sin un poema leído en voz alta y sin una última nota de piano suspendida en el aire.',
 'Oggi il pianoforte è ancora lì, accanto al divano a righe, e la vetrina custodisce i libri su Tempio e sulla Gallura. Basta sedersi con una tazza di tè, aprire una pagina a caso e lasciare che la casa racconti la sua storia.':
  'Hoy el piano sigue allí, junto al sofá a rayas, y la vitrina guarda los libros sobre Tempio y la Gallura. Basta con sentarse con una taza de té, abrir una página al azar y dejar que la casa cuente su historia.',
 'Il Libro delle Storie':
  'El Libro de las Historias',
 'Sfogliate le storie di Tempio e le poesie della Gallura con il pianoforte in sottofondo. E se avete una storia da raccontare, scrivetela per il Libro.':
  'Hojee las historias de Tempio y los poemas de la Gallura con el piano de fondo. Y si tiene una historia que contar, escríbala para el Libro.',
 'Apri il libro →':
  'Abrir el libro →',
 'Scrivi la tua storia':
  'Escriba su historia',
 'Dove dormire':
  'Dónde dormir',
 'Le dimore':
  'Los alojamientos',
 'Ultimo piano · 45 mq':
  'Última planta · 45 m²',
 'Primo piano · 25 mq':
  'Primera planta · 25 m²',
 'Due livelli · 38 mq':
  'Dos niveles · 38 m²',
 'La Dimora delle Storie tra le case di granito del centro storico di Tempio Pausania':
  'La Dimora delle Storie entre las casas de granito del casco antiguo de Tempio Pausania',
 'Gallura · Sardegna':
  'Gallura · Cerdeña',
 'La Città di pietra ai piedi del Limbara':
  'La Ciudad de piedra a los pies del Limbara',
 'Cosa vedere a Tempio Pausania':
  'Qué ver en Tempio Pausania',
 "Tempio sorge su un altopiano di granito a circa 566 metri, ai piedi del Monte Limbara, e conta circa 14 mila abitanti. Il centro storico si gira tutto a piedi partendo dalla Dimora, in piazza Eleonora d'Arborea: ecco i luoghi da non perdere.":
  "Tempio se alza sobre una meseta de granito a unos 566 metros de altitud, a los pies del Monte Limbara, y tiene unos 14 000 habitantes. El casco antiguo se recorre todo a pie desde la Dimora, en Piazza Eleonora d'Arborea: estos son los lugares que no hay que perderse.",
 'La Cattedrale di San Pietro':
  'La catedral de San Pietro',
 "Interamente in blocchi di granito, è il cuore religioso della città. Nata all'inizio del Duecento, fu rifatta tra il 1832 e il 1839 e riconsacrata cattedrale: dentro, altari e pulpito in marmo in stile barocco genovese.":
  'Construida por completo con bloques de granito, es el corazón religioso de la ciudad. Nacida a principios del siglo XIII, fue rehecha entre 1832 y 1839 y consagrada de nuevo como catedral: en su interior, altares y púlpito de mármol de estilo barroco genovés.',
 "L'Oratorio del Rosario":
  'El Oratorio del Rosario',
 "Di fronte alla Cattedrale, eretto probabilmente tra il XIII e il XIV secolo. Secondo la tradizione sorge dove in età romana c'era un tempio dedicato a Castore e Polluce.":
  'Frente a la catedral, levantado probablemente entre los siglos XIII y XIV. Según la tradición, se alza donde en época romana había un templo dedicado a Cástor y Pólux.',
 'La chiesa di Santa Croce':
  'La iglesia de Santa Croce',
 "Accanto alla Cattedrale, di origine duecentesca: con lei e con l'Oratorio forma il principale complesso religioso di Tempio. A dicembre la sua facciata si accende con il videomapping di Natale.":
  'Junto a la catedral, de origen en el siglo XIII: con ella y con el Oratorio forma el principal conjunto religioso de Tempio. En diciembre su fachada se ilumina con el videomapping de Navidad.',
 'La chiesa del Purgatorio':
  'La iglesia del Purgatorio',
 'Nella piccola piazza omonima, è legata a una storia di sangue e di penitenza: secondo la tradizione la fece costruire un nobile della famiglia Misorro per espiare le sue colpe.':
  'En la pequeña plaza del mismo nombre, está ligada a una historia de sangre y penitencia: según la tradición, la mandó construir un noble de la familia Misorro para expiar sus culpas.',
 'San Francesco e Nostra Signora del Pilar':
  'San Francesco y Nostra Signora del Pilar',
 "La chiesa e il convento di San Francesco (1543-48) sono considerati la prima testimonianza rinascimentale della Sardegna; il Pilar ha invece un'aria tutta spagnola.":
  'La iglesia y el convento de San Francesco (1543-48) se consideran el primer testimonio renacentista de Cerdeña; el Pilar, en cambio, tiene un aire muy español.',
 'Il Teatro del Carmine':
  'El Teatro del Carmine',
 "Il piccolo, elegante teatro cittadino in stile liberty. Sulla stessa piazza, nell'ex collegio degli Scolopi, il museo dedicato al tenore tempiese Bernardo De Muro (1881-1955), a ingresso libero.":
  'El pequeño y elegante teatro de la ciudad, de estilo modernista. En la misma plaza, en el antiguo colegio de los Escolapios, el museo dedicado al tenor de Tempio Bernardo De Muro (1881-1955), con entrada gratuita.',
 "Dedicata a Fabrizio De André, che in Gallura visse a lungo, con un'installazione progettata insieme a Renzo Piano.":
  'Dedicada al cantautor Fabrizio De André, que vivió mucho tiempo en la Gallura, con una instalación proyectada junto a Renzo Piano.',
 'Le Fonti di Rinaggiu':
  'Las fuentes de Rinaggiu',
 'In fondo al viale alberato di Fonte Nuova, una passeggiata di pochi minuti: le sorgenti di acqua oligominerale hanno reso Tempio famosa per le sue acque.':
  'Al final del paseo arbolado de Fonte Nuova, a pocos minutos a pie: los manantiales de agua de mineralización débil han hecho famosa a Tempio por sus aguas.',
 'I palazzi di granito':
  'Las casas de granito',
 'Facciate in blocchi di pietra grigia e strade lastricate: per questo Tempio è la «Città di pietra». Al tramonto, con i lampioni accesi, la pietra prende un colore caldo.':
  'Fachadas de bloques de piedra gris y calles empedradas: por eso Tempio es la «Ciudad de piedra». Al atardecer, con las farolas encendidas, la piedra adquiere un color cálido.',
 'La suppa cuata':
  'La suppa cuata',
 'Il piatto simbolo della cucina gallurese, da assaggiare nei locali del centro con un bicchiere di Vermentino di Gallura.':
  'El plato emblemático de la cocina de la Gallura, para probar en los locales del centro con una copa de Vermentino di Gallura.',
 'Nei dintorni: nuraghi, Limbara e mare':
  'En los alrededores: nuragas, Limbara y mar',
 'Tra montagna e mare: una base tranquilla per scoprire tutta la Gallura.':
  'Entre la montaña y el mar: una base tranquila para descubrir toda la Gallura.',
 'Il Nuraghe Majori':
  'La nuraga Majori',
 'A circa 2 km dalla città, lungo la statale per Palau, in mezzo a un bosco di sughere e lecci: è il nuraghe meglio conservato di Tempio, abitato tra il 1400 e il 900 a.C. (ingresso a pagamento).':
  'A unos 2 km de la ciudad, junto a la carretera de Palau, en medio de un bosque de alcornoques y encinas: es la nuraga mejor conservada de Tempio, habitada entre 1400 y 900 a. C. (entrada de pago).',
 "Alle spalle della città. La cima di Punta Balistreri arriva a 1.359 metri; il sentiero «la sommità», lungo 12 km, attraversa i boschi e il giardino del Pavari. D'estate, lungo il Rio Pisciaroni, ci sono le piscine naturali.":
  'Justo detrás de la ciudad. La cima de Punta Balistreri alcanza los 1359 metros; el sendero «la sommità», de 12 km, atraviesa los bosques y el jardín del Pavari. En verano, a lo largo del Rio Pisciaroni, hay piscinas naturales.',
 'Un grande inselberg di granito che si alza isolato nella campagna: monumento naturale, uno dei paesaggi più fotografati della Gallura.':
  'Un gran inselberg de granito que se alza solitario en el campo: monumento natural y uno de los paisajes más fotografiados de la Gallura.',
 'Il mare della Gallura':
  'El mar de la Gallura',
 'Le spiagge del nord Sardegna sono in media a una cinquantina di chilometri: si raggiungono in giornata.':
  'Las playas del norte de Cerdeña están, de media, a unos cincuenta kilómetros: perfectas para una excursión de un día.',
 'A febbraio il Carnevale storico tempiese, con i carri allegorici e il processo a Re Giorgio, riempie le piazze del centro.':
  'En febrero, el histórico Carnaval de Tempio, con sus carrozas y el juicio a Re Giorgio, el rey del Carnaval, llena las plazas del centro.',
 'Un giorno a piedi nel centro':
  'Un día a pie por el centro',
 "Un itinerario semplice per vedere il meglio della Città di pietra senza mai prendere l'auto.":
  'Un itinerario sencillo para ver lo mejor de la Ciudad de piedra sin coger el coche.',
 'Mattina':
  'Mañana',
 "Dalla Dimora, in piazza Eleonora d'Arborea, si sale a piazza San Pietro: Cattedrale, Oratorio del Rosario e Santa Croce. Poi la chiesa del Purgatorio e le vie lastricate fino a piazza Gallura.":
  "Desde la Dimora, en Piazza Eleonora d'Arborea, se sube a Piazza San Pietro: catedral, Oratorio del Rosario y Santa Croce. Después, la iglesia del Purgatorio y las calles empedradas hasta Piazza Gallura.",
 'Pranzo':
  'Almuerzo',
 'Suppa cuata e Vermentino in uno dei locali del centro.':
  'Suppa cuata y Vermentino en uno de los locales del centro.',
 'Pomeriggio':
  'Tarde',
 'Teatro del Carmine e museo Bernardo De Muro, poi piazza Faber e la passeggiata nel viale di Fonte Nuova fino alle Fonti di Rinaggiu.':
  'Teatro del Carmine y museo Bernardo De Muro, después Piazza Faber y el paseo por la avenida de Fonte Nuova hasta las fuentes de Rinaggiu.',
 'Sera':
  'Noche',
 'Il centro con le luci sul granito e, per chiudere, una tazza di tè nella sala del pianoforte della Dimora.':
  'El centro con las luces sobre el granito y, para terminar, una taza de té en el salón del piano de la Dimora.',
 'Come arrivare':
  'Cómo llegar',
 'In aereo':
  'En avión',
 "Olbia Costa Smeralda è l'aeroporto più vicino, a circa 50 km (poco meno di un'ora in auto). Alghero è a circa 100 km.":
  'Olbia Costa Smeralda es el aeropuerto más cercano, a unos 50 km (algo menos de una hora en coche). Alghero está a unos 100 km.',
 'In nave':
  'En barco',
 "I porti di Olbia e Golfo Aranci sono a meno di un'ora di strada.":
  'Los puertos de Olbia y Golfo Aranci están a menos de una hora por carretera.',
 'In autobus':
  'En autobús',
 "La linea ARST 602 collega Olbia e Tempio in circa un'ora e venti: verificate gli orari sul sito ARST.":
  'La línea ARST 602 une Olbia y Tempio en aproximadamente una hora y veinte: consulte los horarios en la web de ARST.',
 'Dal Libro delle Storie':
  'Del Libro de las Historias',
 'Le storie di Tempio, dei suoi personaggi e della Gallura, da sfogliare come un libro antico.':
  'Las historias de Tempio, de sus personajes y de la Gallura, para hojear como un libro antiguo.',
 'Leggi la storia →':
  'Leer la historia →',
 'Dove dormire a Tempio Pausania':
  'Dónde dormir en Tempio Pausania',
 'Carnevale di Tempio Pausania 2027':
  'Carnaval de Tempio Pausania 2027 (en italiano)',
 "Badesi e Isola Rossa sono a circa 35 chilometri, Vignola Mare a 43, Palau e Santa Teresa Gallura entro un'ora d'auto: la mattina si sceglie la costa, la sera si torna al fresco della collina.":
  'Badesi e Isola Rossa están a unos 35 kilómetros; Vignola Mare, a 43; Palau y Santa Teresa Gallura, a menos de una hora en coche: por la mañana se elige la costa y por la noche se vuelve al fresco de la colina.',
 "Le spiagge più vicine, Badesi e Isola Rossa, sono a circa 35 chilometri, 35-40 minuti in auto. Vignola Mare è a 43 chilometri, circa 45 minuti. Palau, Porto Pollo e Santa Teresa Gallura si raggiungono entro un'ora.":
  'Las playas más cercanas, Badesi e Isola Rossa, están a unos 35 kilómetros, 35-40 minutos en coche. Vignola Mare está a 43 kilómetros, unos 45 minutos. Palau, Porto Pollo y Santa Teresa Gallura están a menos de una hora.',
 'Le spiagge più vicine →':
  'Las playas más cercanas →',
 'Le spiagge più vicine a Tempio Pausania':
  'Las playas más cercanas a Tempio Pausania (en italiano)',
 'Natale nella Città di pietra':
  'Navidad en la Ciudad de piedra',
 'Domande frequenti':
  'Preguntas frecuentes',
 'Quanto tempo serve per visitare Tempio Pausania?':
  '¿Cuánto tiempo hace falta para visitar Tempio Pausania?',
 'Il centro storico si vede bene in una giornata a piedi. Con due o tre notti si aggiungono il Nuraghe Majori, il Monte Limbara e una giornata al mare.':
  'El casco antiguo se ve bien en un día a pie. Con dos o tres noches se añaden la nuraga Majori, el Monte Limbara y un día de playa.',
 'Il centro storico si gira a piedi?':
  '¿Se puede recorrer a pie el casco antiguo?',
 "Sì: le chiese, i palazzi di granito, il Teatro del Carmine e piazza Faber sono a pochi minuti l'uno dall'altro. Anche le Fonti di Rinaggiu si raggiungono a piedi lungo il viale di Fonte Nuova.":
  'Sí: las iglesias, las casas de granito, el Teatro del Carmine y Piazza Faber están a pocos minutos unos de otros. También se llega a pie a las fuentes de Rinaggiu por la avenida de Fonte Nuova.',
 'Quanto dista il mare da Tempio Pausania?':
  '¿A qué distancia está el mar de Tempio Pausania?',
 'Le spiagge del nord Sardegna sono in media a una cinquantina di chilometri: Tempio è una base tranquilla tra montagna e mare.':
  'Las playas del norte de Cerdeña están, de media, a unos cincuenta kilómetros: Tempio es una base tranquila entre la montaña y el mar.',
 'Dove dormire per visitare Tempio?':
  '¿Dónde dormir para visitar Tempio?',
 "Nel centro storico, per avere tutto a piedi. La Dimora delle Storie è in piazza Eleonora d'Arborea, con tre dimore per due persone ciascuna, o quattro con la Dimora intera.":
  "En el casco antiguo, para tenerlo todo a pie. La Dimora delle Storie está en Piazza Eleonora d'Arborea, con tres alojamientos para dos personas cada uno, o para cuatro con la Dimora entera.",
 'Dalla città alla Dimora':
  'De la ciudad a la Dimora',
 'Dal cielo della Gallura fino alla vostra stanza · video in arrivo':
  'Del cielo de la Gallura a su habitación · vídeo próximamente',
 'Tre dimore in una residenza del 1930, nel cuore del centro storico.':
  'Tres alojamientos en una residencia de 1930, en pleno casco antiguo.',
 'Fonti:':
  'Fuentes:',
 'Cattedrale di San Pietro':
  'Catedral de San Pietro',
 'Museo Bernardo De Muro':
  'Museo Bernardo De Muro',
 'Idese, Ministero della Cultura':
  'Idese, Ministerio de Cultura de Italia',
 'Il centro storico di Tempio Pausania':
  'El casco antiguo de Tempio Pausania',
 'Prenotazione diretta · senza commissioni':
  'Reserva directa · sin comisiones',
 'Prenota il tuo soggiorno':
  'Reserve su estancia',
 'Prenotazione diretta':
  'Reserva directa',
 'Quando arrivate?':
  '¿Cuándo llega?',
 'Indicate le date e il numero di ospiti: vi mostriamo subito quali dimore sono libere. Prenotando qui, direttamente con noi, non pagate commissioni.':
  'Indique las fechas y el número de huéspedes: le mostramos al momento qué alojamientos están libres. Reservando aquí, directamente con nosotros, no paga comisiones.',
 'La Dimora intera (Loft + Suite)':
  'La Dimora entera (Loft + Suite)',
 "La Dimora intera — Loft dell'Antiquario e Suite del Viaggiatore":
  "La Dimora entera — Loft dell'Antiquario y Suite del Viaggiatore",
 'Pianoforte':
  'Piano',
 'Libreria con testi sulla Gallura':
  'Biblioteca con libros sobre la Gallura',
 'Parcheggio gratuito nella piazza adiacente':
  'Aparcamiento gratuito en la plaza contigua',
 'Cultura':
  'Cultura',
 'Natura':
  'Naturaleza',
 'Enogastronomia':
  'Gastronomía y vinos',
 'Prenota — Dimora delle Storie':
  'Reservar — Dimora delle Storie',
})

# Messaggi degli script: stesso ordine di JS in testi_en.py (None = come in inglese)
_JS = [
 "checkIn:'Llegada',checkOut:'Salida',nights:'Noches',book:'Reservar',pax:'Huéspedes',children:'Niños',childrenAge:'Edad'",
 "selectable:'Libre',notSelectable:'No seleccionable',notAvailable:'Ocupado',legend:'Leyenda'",
 "'Seleccione llegada y salida'",
 "('Del '+it(f)+' al '+it(t)+(p?' · '+p+(p==1?' huésped':' huéspedes'):''))",
 "('Llegada '+it(f)+' · elija la salida')",
 'El calendario no se ha cargado. Escríbanos por <a href="https://wa.me/393791656864">WhatsApp</a> para comprobar las fechas.',
 "language:'es'",
 "&lang=es'",
 "' en total, limpieza incluida</p>'",
 '</b> en total, limpieza incluida</p>',
 "toLocaleString('es-ES')",
 "(pr&&pr.richiesta?'Solicitar':'Reservar')",
 '>Descubrir el alojamiento →<',
 "'Indique las fechas de llegada y de salida.'",
 "'La salida debe ser posterior a la llegada.'",
 "'La fecha de llegada ya ha pasado.'",
 "'Compruebe el año: se puede reservar hasta el '",
 "'Comprobando disponibilidad…'",
 "'Hasta '+r.max+' huéspedes'",
 "'Completo en Carnaval'",
 "'No disponible en estas fechas'",
 "'Carnaval · mínimo '+CARN.min+' noches'",
 "'Carnaval · previa solicitud'",
 "suRichiesta(a)?'Previa solicitud'",
 None,
 "'Hola, quisiera consultar la disponibilidad: '+r.nome+', del '+it(a)+' al '+it(b)+', '+px+(px==1?' huésped.':' huéspedes.')",
 "'Estancia mínima '+mn+' noches'",
 "'Disponible · '+N.length+(N.length==1?' noche':' noches')",
 "(liberi==1?'Un alojamiento libre':liberi+' alojamientos libres'):'Ningún alojamiento libre')+' del '+it(a)+' al '+it(b)+' para '+px+(px==1?' huésped':' huéspedes')",
 "' En estas fechas la estancia mínima es de '",
 "+' noches.':' Pruebe otras fechas o escríbanos: encontraremos una solución.'",
 "'En Carnaval se reserva solo previa solicitud: elija un alojamiento y le responderemos personalmente.'",
 "'En Carnaval la estancia mínima es de '+CARN.min+' noches.'",
 "'Ningún alojamiento libre en estas fechas.'",
 'No podemos comprobar la disponibilidad en este momento. Escríbanos por <a',
 'Última planta · 45 m² · 2 huéspedes',
 'Primera planta · 25 m² · 2 huéspedes',
 'Dos niveles · 38 m² · 2 huéspedes',
 'Loft + Suite · 70 m² · hasta 4 huéspedes',
 '"La Dimora entera"',
]
JS = [(a, n or b) for (a, b), n in zip(_EN, _JS)]

# Guida di Tempio: testi aggiunti a gennaio 2027
T.update({
 'Il centro storico: i luoghi da non perdere':
  'El casco antiguo: los lugares imprescindibles',
 "Tempio sorge su un altopiano di granito a circa 566 metri, ai piedi del Monte Limbara, e conta circa 14 mila abitanti. Il centro storico si gira tutto a piedi partendo dalla Dimora, in piazza Eleonora d'Arborea: chiese medievali, palazzi nobiliari, piazze e fontane, quasi tutto a pochi minuti l'uno dall'altro.":
  "Tempio se alza sobre una meseta de granito a unos 566 metros, al pie del monte Limbara, y tiene unos 14.000 habitantes. Todo el casco antiguo se recorre a pie desde la Dimora, en la piazza Eleonora d'Arborea: iglesias medievales, palacios nobiliarios, plazas y fuentes, casi todo a pocos minutos entre sí.",
 "Interamente in blocchi di granito, è il cuore religioso della città. Nata all'inizio del Duecento, fu ampliata e rifatta tra il 1832 e il 1839, quando venne riconsacrata. Dentro, altari e pulpito in marmo in stile barocco genovese. Si affaccia su piazza San Pietro, a pochi minuti a piedi dalla Dimora.":
  'Construida enteramente con bloques de granito, es el corazón religioso de la ciudad. Fundada a principios del siglo XIII, fue ampliada y reconstruida entre 1832 y 1839, cuando volvió a consagrarse. En su interior, altares y púlpito de mármol de estilo barroco genovés. Da a la piazza San Pietro, a pocos minutos a pie de la Dimora.',
 "Proprio di fronte alla Cattedrale, con la facciata di granito, eretto probabilmente tra il XIII e il XIV secolo. Secondo la tradizione sorge dove in età romana c'era un tempio dedicato a Castore e Polluce: una delle ipotesi sull'origine del nome della città.":
  'Justo enfrente de la catedral, con su fachada de granito, levantado probablemente entre los siglos XIII y XIV. Según la tradición, se alza donde en época romana había un templo dedicado a Cástor y Pólux: una de las hipótesis sobre el origen del nombre de la ciudad.',
 "Accanto alla Cattedrale, di origine duecentesca: con lei e con l'Oratorio forma il principale complesso religioso di Tempio, tutto raccolto intorno alla stessa piazza. A dicembre la sua facciata si accende con il videomapping di Natale.":
  'Junto a la catedral, de origen medieval (siglo XIII): con ella y con el oratorio forma el principal conjunto religioso de Tempio, reunido en torno a la misma plaza. En diciembre su fachada se ilumina con el videomapping de Navidad.',
 'Nella piccola piazza omonima, è legata a una storia di sangue e di penitenza: secondo la tradizione la fece costruire nel Seicento un nobile della famiglia Misorro per espiare le sue colpe. Le sue iniziali, si racconta, sono ancora incise nella pietra.':
  'En la pequeña plaza del mismo nombre, está ligada a una historia de sangre y penitencia: según la tradición, un noble de la familia Misorro la mandó construir en el siglo XVII para expiar sus culpas. Sus iniciales, se dice, siguen grabadas en la piedra.',
 "La chiesa e il convento di San Francesco (1543-48) sono considerati la prima testimonianza rinascimentale della Sardegna. Poco lontano, la chiesa del Pilar, del Seicento, ha invece un'aria tutta spagnola.":
  'La iglesia y el convento de San Francesco (1543-48) se consideran el primer testimonio renacentista de Cerdeña. No muy lejos, la iglesia del Pilar, del siglo XVII, tiene un aire totalmente español.',
 'Piazza Gallura e il Palazzo Pes di Villamarina':
  'La piazza Gallura y el palacio Pes di Villamarina',
 'La piazza del Municipio, dove un tempo sorgeva il convento delle Cappuccine, è il salotto della città. Vi si affaccia il palazzo settecentesco dei marchesi Pes di Villamarina, oggi sede della Curia e del Museum Templense, il museo diocesano.':
  'La plaza del ayuntamiento, donde antes se levantaba el convento de las Capuchinas, es el salón de la ciudad. A ella se asoma el palacio del siglo XVIII de los marqueses Pes di Villamarina, hoy sede de la Curia y del Museum Templense, el museo diocesano.',
 'La casa di Nino di Gallura':
  'La casa de Nino di Gallura',
 "Nella via che porta il suo nome, i resti di una residenza medievale che la tradizione attribuisce a Nino Visconti, giudice di Gallura nel Duecento e amico di Dante, che lo incontra nell'VIII canto del Purgatorio: «giudice Nin gentil».":
  'En la calle que lleva su nombre, los restos de una residencia medieval que la tradición atribuye a Nino Visconti, juez de Gallura en el siglo XIII y amigo de Dante, que lo encuentra en el canto VIII del Purgatorio: «giudice Nin gentil».',
 "Il piccolo, elegante teatro cittadino in stile liberty, costruito alla fine degli anni Venti. Sulla stessa piazza, nell'ex collegio degli Scolopi, il museo dedicato al tenore tempiese Bernardo De Muro (1881-1955), a ingresso libero.":
  'El pequeño y elegante teatro de la ciudad, de estilo modernista, construido a finales de los años veinte. En la misma plaza, en el antiguo colegio de los Escolapios, el museo dedicado al tenor nacido en Tempio Bernardo De Muro (1881-1955), con entrada libre.',
 "Dedicata a Fabrizio De André, che visse a lungo nella campagna di Tempio, alla tenuta dell'Agnata. L'installazione colorata della piazza è stata progettata insieme a Renzo Piano, suo amico.":
  "Dedicada al cantautor Fabrizio De André, que vivió muchos años en el campo de Tempio, en la finca de l'Agnata. La colorida instalación de la plaza se diseñó junto con su amigo Renzo Piano.",
 'La stazione e le tele di Giuseppe Biasi':
  'La estación y los lienzos de Giuseppe Biasi',
 "La stazione ferroviaria, costruita tra il 1929 e il 1931, è uno degli edifici più curiosi della città: nella sala d'aspetto, rivestita in legno, erano state collocate le tele di Giuseppe Biasi, il maggiore pittore sardo del Novecento, con scene di vita di paese. Da qui parte il Trenino Verde per Palau.":
  'La estación de tren, construida entre 1929 y 1931, es uno de los edificios más curiosos de la ciudad: en su sala de espera revestida de madera se colocaron los lienzos de Giuseppe Biasi, el mayor pintor sardo del siglo XX, con escenas de la vida de los pueblos. De aquí sale el Trenino Verde hacia Palau.',
 'Le Fonti di Rinaggiu e il Parco delle Rimembranze':
  'Las fuentes de Rinaggiu y el Parco delle Rimembranze',
 'In fondo al viale alberato di Fonte Nuova, una passeggiata di pochi minuti: le sorgenti di acqua oligominerale, note già in epoca romana, hanno reso Tempio famosa per le sue acque. Lungo la strada, il Parco delle Rimembranze: ogni leccio ricorda un tempiese caduto nella Grande Guerra.':
  'Al final de la avenida arbolada de Fonte Nuova, a pocos minutos a pie: estos manantiales de agua de baja mineralización, conocidos ya en época romana, hicieron famosa a Tempio por sus aguas. Por el camino, el Parco delle Rimembranze: cada encina recuerda a un vecino de Tempio caído en la Gran Guerra.',
 'Facciate in blocchi di pietra grigia e strade lastricate: per questo Tempio è la «Città di pietra». Al tramonto, con i lampioni accesi, la pietra prende un colore caldo. La Dimora stessa è un palazzetto di granito del 1930.':
  'Fachadas de bloques de piedra gris y calles empedradas: por eso Tempio es la «Ciudad de piedra». Al atardecer, con las farolas encendidas, la piedra toma un color cálido. La propia Dimora es una pequeña casa de granito de 1930.',
 'Il piatto simbolo della cucina gallurese: pane raffermo, formaggio e brodo di pecora, a strati e cotti al forno. Da assaggiare nei locali del centro con un bicchiere di Vermentino di Gallura.':
  'El plato emblemático de Gallura: pan duro, queso y caldo de oveja, en capas y horneados. Para probar en los locales del centro con una copa de Vermentino di Gallura.',
 'La storia e la ricetta →':
  'La historia y la receta (en italiano) →',
 'A circa 2 km dalla città, lungo la statale per Palau, in mezzo a un bosco di sughere e lecci: è il nuraghe meglio conservato di Tempio, abitato tra il 1400 e il 900 a.C. Da metà aprile a ottobre, nella sala più grande, vive una colonia di minuscoli pipistrelli; dalla terrazza del bastione si abbraccia tutta la valle (ingresso a pagamento).':
  'A unos 2 km de la ciudad, por la carretera de Palau, en medio de un bosque de alcornoques y encinas: el nuraghe mejor conservado de Tempio, una torre de piedra de la Edad del Bronce habitada entre el 1400 y el 900 a. C. De mediados de abril a octubre vive en la sala mayor una colonia de diminutos murciélagos; desde la terraza del bastión se abarca todo el valle (entrada de pago).',
 "Alle spalle della città. La cima di Punta Balistreri arriva a 1.359 metri; il sentiero «la sommità», lungo 12 km, attraversa i boschi e il giardino del Pavari. D'estate, lungo il Rio Pisciaroni, ci sono le piscine naturali; d'inverno, a volte, la neve sulle creste.":
  'Justo detrás de la ciudad. La cima, Punta Balistreri, alcanza los 1.359 metros; el sendero «la sommità», de 12 km, atraviesa los bosques y el jardín del Pavari. En verano, a lo largo del Rio Pisciaroni, hay piscinas naturales; en invierno, a veces, nieve en las crestas.',
 'Le spiagge del nord Sardegna sono in media a una cinquantina di chilometri: si raggiungono in giornata e la sera si torna al fresco della collina.':
  'Las playas del norte de Cerdeña están de media a unos cincuenta kilómetros: una excursión fácil de un día, y por la noche se vuelve al fresco de las colinas.',
 'A febbraio il Carnevale storico tempiese, con i carri allegorici e il processo a Re Giorgio, riempie le piazze del centro: ogni anno conta circa centomila presenze.':
  'En febrero el carnaval histórico de Tempio llena las plazas del casco antiguo con sus carrozas y el juicio al rey Giorgio: cada año reúne a unas cien mil personas.',
 'Dormire al Carnevale →':
  'Alojarse en Carnaval →',
 "Dalla Dimora, in piazza Eleonora d'Arborea, si sale a piazza San Pietro: Cattedrale, Oratorio del Rosario e Santa Croce. Poi la chiesa del Purgatorio, la casa di Nino di Gallura e le vie lastricate fino a piazza Gallura.":
  "Desde la Dimora, en la piazza Eleonora d'Arborea, se sube a la piazza San Pietro: la catedral, el oratorio del Rosario y Santa Croce. Después la iglesia del Purgatorio, la casa de Nino di Gallura y las calles empedradas hasta la piazza Gallura.",
 'Teatro del Carmine e museo Bernardo De Muro, poi piazza Faber e la passeggiata nel viale di Fonte Nuova, tra i lecci del Parco delle Rimembranze, fino alle Fonti di Rinaggiu.':
  'El Teatro del Carmine y el museo Bernardo De Muro, después la piazza Faber y el paseo por la avenida de Fonte Nuova, entre las encinas del Parco delle Rimembranze, hasta las fuentes de Rinaggiu.',
 'Quando andare':
  'Cuándo ir',
 'Tempio non ha una sola stagione: ognuna ha la sua ragione per venire.':
  'Tempio no tiene una sola temporada: cada una tiene su motivo para venir.',
 'Inverno':
  'Invierno',
 'A dicembre le luci e il mercatino di Natale sul granito; a febbraio il Carnevale. Aria fresca di collina e sere da passare al caldo, con una tazza di tè.':
  'En diciembre, las luces y el mercadillo de Navidad sobre el granito; en febrero, el carnaval. Aire fresco de colina y noches al calor, con una taza de té.',
 'Primavera':
  'Primavera',
 'La stagione migliore per camminare: le giornate si allungano, i sentieri del Limbara sono verdi e il centro è tranquillo, prima della folla estiva della costa.':
  'La mejor estación para caminar: los días se alargan, los senderos del Limbara están verdes y el casco antiguo está tranquilo, antes de la multitud veraniega de la costa.',
 'Estate':
  'Verano',
 'A 566 metri di quota, Tempio è più fresca della costa: di giorno il mare, la sera il centro. A metà luglio, il festival internazionale del folklore.':
  'A 566 metros de altitud, Tempio es más fresca que la costa: de día el mar, por la noche el casco antiguo. A mediados de julio, el festival internacional de folclore.',
 'Autunno':
  'Otoño',
 "Giornate ancora miti, la vendemmia nelle vigne della Gallura e i boschi del Limbara senza caldo: il periodo più quieto dell'anno.":
  'Días todavía templados, la vendimia en los viñedos de Gallura y los bosques del Limbara sin calor: la época más tranquila del año.',
 'Tempio in un weekend':
  'Tempio en un fin de semana (en italiano)',
 'Cosa vedere a Tempio Pausania in un giorno?':
  '¿Qué ver en Tempio Pausania en un día?',
 "La Cattedrale di San Pietro con l'Oratorio del Rosario e Santa Croce, la chiesa del Purgatorio, piazza Gallura, il Teatro del Carmine, piazza Faber e, nel pomeriggio, la passeggiata fino alle Fonti di Rinaggiu. Con l'auto, a pochi minuti, c'è anche il Nuraghe Majori.":
  'La catedral de San Pietro con el oratorio del Rosario y Santa Croce, la iglesia del Purgatorio, la piazza Gallura, el Teatro del Carmine, la piazza Faber y, por la tarde, el paseo hasta las fuentes de Rinaggiu. En coche, el Nuraghe Majori está a pocos minutos.',
 'Quando andare a Tempio Pausania?':
  '¿Cuándo visitar Tempio Pausania?',
 "In ogni stagione: a febbraio per il Carnevale, a dicembre per le luci di Natale, in primavera e in autunno per camminare sul Limbara. D'estate è una base più fresca della costa.":
  'En cualquier estación: en febrero por el carnaval, en diciembre por las luces de Navidad, en primavera y otoño para caminar por el Limbara. En verano es una base más fresca que la costa.',
 'Sardegna Cultura — La stazione ferroviaria di Tempio':
  'Sardegna Cultura: la estación de tren de Tempio',
 'FAI — Stazione di Tempio Pausania e Trenino Verde':
  'FAI: la estación de Tempio Pausania y el Trenino Verde',
})
T.update({
 'Cosa si mangia a Tempio Pausania?':
  '¿Qué se come en Tempio Pausania?',
 "La suppa cuata, il piatto simbolo della Gallura: pane raffermo, formaggio e brodo di pecora, a strati e cotti al forno. Da accompagnare con un bicchiere di Vermentino di Gallura; a Natale, i papassini con l'uva passa e le mandorle.":
  'La suppa cuata, el plato emblemático de Gallura: pan duro, queso y caldo de oveja, en capas y horneados. Para acompañar con una copa de Vermentino di Gallura; en Navidad, los papassini con pasas y almendras.',
})
