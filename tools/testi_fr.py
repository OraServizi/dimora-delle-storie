"""Testi francesi del sito: italiano = traduzione, una riga per testo. Usato da lingue.py.
I nomi propri uguali in tutte le lingue sono in testi_en.py (UGUALI)."""
from testi_en import UGUALI, JS as _EN

META = {
 'index': ('Locations de vacances à Tempio Pausania | Dimora delle Storie', 'Trois logements de charme dans le centre de granit de Tempio Pausania, au nord de la Sardaigne. Une demeure de 1930 restaurée. Réservez en direct.'),
 'loft-dell-antiquario': ("Loft dell'Antiquario, loft de vacances à Tempio Pausania", 'Loft de 45 m² au dernier étage, centre historique de Tempio Pausania, Sardaigne : velours bleu, pivoines, grande salle de bains. 2 personnes.'),
 'suite-del-viaggiatore': ('Suite del Viaggiatore, suite à Tempio Pausania', 'Suite de 25 m² dans le centre historique de Tempio Pausania, Sardaigne : sable et or, grande salle de bains, salon de thé. 2 personnes.'),
 'antica-latteria-1930': ('Antica Latteria 1930, maison de vacances à Tempio Pausania', 'Une vraie laiterie de 1930 au centre de Tempio Pausania, Sardaigne : 38 m² sur deux niveaux, granit apparent, baignoire sur pieds. 2 personnes.'),
 'la-dimora-intera': ('La Dimora entière : Loft et Suite pour 4, Tempio Pausania', "Le Loft et la Suite ensemble, jusqu'à 4 personnes, dans le centre historique de Tempio Pausania, Sardaigne. Idéal en famille ou entre amis."),
 'la-dimora': ('La maison : une demeure de 1930 à Tempio Pausania', 'Un petit palais de 1930 dans le centre historique de Tempio Pausania, au nord de la Sardaigne, avec salon de thé, piano et bibliothèque.'),
 'tempio-pausania': ('Que voir à Tempio Pausania, Sardaigne : le guide', "Que voir à Tempio Pausania : centre de granit, cathédrale, sources de Rinaggiu, nuraghe Majori et mont Limbara. Avec un itinéraire d'un jour à pied."),
 'prenota': ('Réserver en direct | Dimora delle Storie, Tempio Pausania', 'Réservez en direct à la Dimora delle Storie, à Tempio Pausania, en Sardaigne : choisissez vos dates et voyez tout de suite les logements libres.'),
}

T = {t: t for t in UGUALI.split("|")}
T.update({
 'Dimore':
  'Logements',
 'La casa':
  'La maison',
 'Storie':
  'Histoires',
 'Contatti':
  'Contact',
 'Prenota':
  'Réserver',
 'Dimora delle Storie — torna alla home':
  "Dimora delle Storie — retour à l'accueil",
 'Privacy':
  'Confidentialité',
 'Cookie':
  'Cookies',
 'Le altre dimore':
  'Les autres logements',
 'Disponibilità':
  'Disponibilités',
 'Scegliete le vostre date':
  'Choisissez vos dates',
 'Caricamento del calendario…':
  'Chargement du calendrier…',
 'Preferite parlarne con noi?':
  'Vous préférez nous en parler ?',
 'Servizi e dotazioni':
  'Services et équipements',
 'Una leggenda della Dimora':
  'Une légende de la Dimora',
 'Anche nel Libro delle Storie →':
  'Aussi dans le Livre des Histoires →',
 'Galleria fotografica':
  'Galerie photo',
 'Chiudi':
  'Fermer',
 'Foto precedente':
  'Photo précédente',
 'Foto successiva':
  'Photo suivante',
 'La Dimora intera · 4 ospiti':
  'La Dimora entière · 4 personnes',
 'La Dimora intera':
  'La Dimora entière',
 'Climatizzazione inverno/estate':
  'Climatisation et chauffage',
 'Bagno di 9 mq, linea cortesia Laura Biagiotti':
  "Salle de bains de 9 m², produits d'accueil Laura Biagiotti",
 'Biancheria in cotone, piumini invernali e primaverili':
  "Linge en coton, couettes d'hiver et de mi-saison",
 'Carnevale tempiese, 4-10 febbraio 2027: si prenota solo su richiesta, minimo 3 notti.':
  'Carnaval de Tempio, 4-10 février 2027 : réservation uniquement sur demande, 3 nuits minimum.',
 'Prezzi e richiesta →':
  'Tarifs et demande →',
 'Eleganza e comfort':
  'Élégance et confort',
 'nel cuore storico di':
  'au cœur historique de',
 'Arrivo':
  'Arrivée',
 'Partenza':
  'Départ',
 'Ospiti':
  'Voyageurs',
 '1 ospite':
  '1 personne',
 '2 ospiti':
  '2 personnes',
 '3 ospiti':
  '3 personnes',
 '4 ospiti':
  '4 personnes',
 'Verifica disponibilità':
  'Voir les disponibilités',
 'Seleziona data':
  'Choisir une date',
 'Benvenuti':
  'Bienvenue',
 'Un rifugio nel cuore della':
  'Un refuge au cœur de la',
 'Città di pietra':
  'Ville de pierre',
 ', dove eleganza e storia si fondono. Una residenza del 1930 restaurata con amore: il comfort di oggi, il fascino di ieri.':
  ", où l'élégance se mêle à l'histoire. Une demeure de 1930 restaurée avec amour : le confort d'aujourd'hui, le charme d'autrefois.",
 'Velluto blu · Peonie · Vetro':
  'Velours bleu · Pivoines · Verre',
 '01 — ULTIMO PIANO · 45 MQ':
  '01 — DERNIER ÉTAGE · 45 M²',
 '«Tra le trame del passato, ogni oggetto sussurra una storia unica e irripetibile.»':
  '« Dans la trame du passé, chaque objet murmure une histoire unique, qui ne se répétera pas. »',
 'Un unico ambiente con la zona notte separabile da una parete scorrevole, angolo cottura a induzione, bagno di 9 mq e le peonie blu della parete floreale. A pochi passi da Piazza Gallura.':
  'Un espace ouvert dont le coin nuit se ferme par une cloison coulissante, avec kitchenette à induction, salle de bains de 9 m² et les pivoines bleues du mur fleuri. À quelques pas de la Piazza Gallura.',
 'Climatizzazione · 2 TV QLED 50" · Tavolo per 4 · 2 ospiti':
  'Climatisation · 2 TV QLED 50" · Table pour 4 · 2 personnes',
 'Scopri il loft →':
  'Découvrir le loft →',
 '02 — PRIMO PIANO · 25 MQ':
  '02 — PREMIER ÉTAGE · 25 M²',
 '«Ogni viaggio ci regala non solo nuove terre da scoprire, ma nuove dimensioni di noi stessi da esplorare.»':
  '« Chaque voyage nous offre non seulement de nouvelles terres à découvrir, mais aussi de nouvelles facettes de nous-mêmes. »',
 "Sabbia e oro, arredi scelti con cura e un bagno di 9 mq: il punto d'appoggio ideale per scoprire Tempio e la Gallura, con accesso alla sala da tè e all'angolo lettura.":
  'Sable et or, mobilier choisi avec soin et salle de bains de 9 m² : le point de départ idéal pour découvrir Tempio et la Gallura, avec accès au salon de thé et au coin lecture.',
 'Scrivania · TV QLED 50" · Climatizzazione · 2 ospiti':
  'Bureau · TV QLED 50" · Climatisation · 2 personnes',
 'Scopri la suite →':
  'Découvrir la suite →',
 'Velluto avorio · Ottone · Fiori':
  'Velours ivoire · Laiton · Fleurs',
 "Granito · Legno · Vasca d'epoca":
  "Granit · Bois · Baignoire à l'ancienne",
 '03 — DUE LIVELLI · 38 MQ':
  '03 — DEUX NIVEAUX · 38 M²',
 "Nella palazzina di fronte, dove un tempo si vendeva davvero il latte: travi chiare, il granito della casa lasciato a vista, una vasca con i piedini e un comò d'epoca sotto il lampadario.":
  "Dans la petite maison d'en face, où l'on vendait vraiment du lait autrefois : poutres claires, granit d'origine apparent, baignoire sur pieds et commode ancienne sous le lustre.",
 'Vasca con i piedini · Giradischi · Climatizzazione · 2 ospiti':
  'Baignoire sur pieds · Tourne-disque · Climatisation · 2 personnes',
 'Scopri la latteria →':
  'Découvrir la Latteria →',
 'Gli esterni':
  'Les extérieurs',
 "Due palazzetti, uno di fronte all'altro":
  "Deux petites maisons, l'une en face de l'autre",
 "La Dimora e l'Antica Latteria si guardano attraverso un vicolo di granito del centro storico: facciate bianche, portoni azzurri, balconi in ferro battuto.":
  "La Dimora et l'Antica Latteria se font face de part et d'autre d'une ruelle de granit du centre historique : façades blanches, portes bleu clair, balcons en fer forgé.",
 'Scoprite la casa →':
  'Découvrir la maison →',
 'La facciata della Dimora':
  'La façade de la Dimora',
 'Il vicolo':
  'La ruelle',
 'La palazzina della Latteria, di fronte':
  'La petite maison de la Latteria, en face',
 'Il blog della Dimora':
  'Le blog de la Dimora',
 'Il Libro delle':
  'Le Livre des',
 "Un libro da sfogliare, con le storie di Tempio e della Gallura: piazze di granito, personaggi, poesia, lingua gallurese e gli appuntamenti dell'anno.":
  "Un livre à feuilleter, avec les histoires de Tempio et de la Gallura : places de granit, personnages, poésie, langue de la Gallura et rendez-vous de l'année.",
 'Ultima storia · Dove dormire a Tempio Pausania':
  'Dernière histoire · Où dormir à Tempio Pausania',
 'Sfoglia il libro':
  'Feuilleter le livre',
 "La «Città di pietra», nel cuore della Gallura. I porti di Olbia e Golfo Aranci e l'aeroporto di Olbia sono a meno di un'ora; Alghero e Porto Torres a circa un'ora e mezza.":
  "La « Ville de pierre », au cœur de la Gallura. Les ports d'Olbia et de Golfo Aranci et l'aéroport d'Olbia sont à moins d'une heure ; Alghero et Porto Torres à environ une heure et demie.",
 'Granito':
  'Granit',
 'Il centro storico è costruito in pietra grigia: case, piazze e chiese dello stesso colore della montagna.':
  'Le centre historique est bâti en pierre grise : maisons, places et églises de la même couleur que la montagne.',
 'Sughero':
  'Liège',
 'Le sugherete che circondano la città e una tradizione artigiana che si respira ancora nelle botteghe.':
  'Les forêts de chênes-lièges qui entourent la ville et une tradition artisanale encore vivante dans les ateliers.',
 'La montagna alle spalle di Tempio: sentieri, fonti e panorami fino al mare.':
  "La montagne derrière Tempio : sentiers, sources et panoramas jusqu'à la mer.",
 'Scopri la città →':
  'Découvrir la ville →',
 'La vostra storia':
  'Votre histoire',
 'comincia qui.':
  'commence ici.',
 'Vi aspettiamo alla Dimora delle Storie, dove ogni soggiorno diventa parte della storia di Tempio Pausania. Prenotate direttamente con noi, su WhatsApp o al telefono.':
  "Nous vous attendons à la Dimora delle Storie, où chaque séjour entre dans l'histoire de Tempio Pausania. Réservez directement avec nous, sur WhatsApp ou par téléphone.",
 'Scrivici su WhatsApp':
  'Écrivez-nous sur WhatsApp',
 "Il Loft dell'Antiquario: testiera in velluto blu e peonie dipinte, riflessa in un tavolo di vetro":
  "Le Loft dell'Antiquario : tête de lit en velours bleu et pivoines peintes, reflétées dans une table en verre",
 'Casa vacanze':
  'Location de vacances',
 'Testiera in velluto blu notte e parete con peonie dipinte':
  'Tête de lit en velours bleu nuit et mur aux pivoines peintes',
 'Testiera in velluto avorio con cornici in ottone e parete con disegni botanici':
  'Tête de lit en velours ivoire à cadres de laiton et mur aux dessins botaniques',
 "Camera con travi chiare, muro in granito a vista, vasca con piedini e comò d'epoca":
  'Chambre aux poutres claires, mur en granit apparent, baignoire sur pieds et commode ancienne',
 'Apri il Libro delle Storie':
  'Ouvrir le Livre des Histoires',
 'Ultimo piano · 45 mq · 2 ospiti · Tempio Pausania':
  'Dernier étage · 45 m² · 2 personnes · Tempio Pausania',
 '«Tra le trame del passato, ogni oggetto sussurra una storia unica e irripetibile, guardiano del tempo e delle storie che furono.»':
  "« Dans la trame du passé, chaque objet murmure une histoire unique, qui ne se répétera pas, gardien du temps et des histoires d'autrefois. »",
 'Un unico ambiente elegante e accogliente, con la zona notte che si separa da una parete scorrevole, un angolo cottura con piastra a induzione e un bagno di 9 mq.':
  'Un espace ouvert, élégant et accueillant, avec un coin nuit que ferme une cloison coulissante, une kitchenette avec plaque à induction et une salle de bains de 9 m².',
 "La parete floreale di peonie blu, il velluto della testiera e le luci soffuse creano un'atmosfera calda per le sere a Tempio. Il loft è a pochi passi da Piazza Gallura e dal centro storico della «Città di pietra».":
  'Le mur fleuri de pivoines bleues, le velours de la tête de lit et les lumières tamisées créent une atmosphère chaleureuse pour les soirées à Tempio. Le loft est à quelques pas de la Piazza Gallura et du centre historique de la « Ville de pierre ».',
 'Letto matrimoniale e zona notte separabile':
  'Lit double et coin nuit séparable',
 'Angolo cottura a induzione, stoviglie e attrezzatura':
  'Kitchenette à induction, vaisselle et ustensiles',
 'Tavolo da pranzo per 4 persone':
  'Table à manger pour 4 personnes',
 'Divano, scrivania e 2 TV QLED da 50"':
  'Canapé, bureau et 2 TV QLED 50"',
 "Il calendario mostra in tempo reale le notti libere del Loft dell'Antiquario. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni.":
  "Le calendrier affiche en temps réel les nuits libres du Loft dell'Antiquario. Sélectionnez l'arrivée et le départ, puis « Réserver » : la réservation se termine sur le portail sécurisé de la Dimora, sans commission.",
 'Galleria · 13 foto':
  'Galerie · 13 photos',
 'Dentro il loft':
  'Dans le loft',
 'Il letto e la parete di peonie':
  'Le lit et le mur de pivoines',
 'La zona giorno':
  'Le coin salon',
 'La madia e la seconda TV':
  'Le buffet et la deuxième TV',
 'Il tavolo alla finestra':
  'La table près de la fenêtre',
 "Il loft da un capo all'altro":
  "Le loft d'un bout à l'autre",
 "L'angolo cottura":
  'La kitchenette',
 'Il caffè del mattino':
  'Le café du matin',
 'Scrivania e TV':
  'Bureau et TV',
 'Il bagno':
  'La salle de bains',
 'Il lavabo e la doccia':
  'Le lavabo et la douche',
 'La linea cortesia':
  "Les produits d'accueil",
 'Velluto e cotone':
  'Velours et coton',
 'Il riflesso nel tavolo':
  'Le reflet dans la table',
 "La leggenda dell'Antiquario":
  "La légende de l'Antiquaire",
 'Nel cuore del centro storico di Tempio Pausania viveva un tempo un antiquario di nome Vittorio Sanna. Nato nel 1875 in una famiglia di commercianti legata da sempre alla città, era un uomo colto e affascinante, con un occhio acuto per il bello e una curiosità che non si spegneva mai.':
  "Au cœur du centre historique de Tempio Pausania vivait autrefois un antiquaire du nom de Vittorio Sanna. Né en 1875 dans une famille de commerçants attachée depuis toujours à la ville, c'était un homme cultivé et charmant, avec un œil aiguisé pour le beau et une curiosité qui ne s'éteignait jamais.",
 'Il suo negozio, in una delle vie più antiche della città, era uno scrigno del tempo: oggetti che raccontavano epoche passate e culture lontane, e clienti che arrivavano da tutta la Sardegna. Ma la sua vera passione erano le case antiche, e quando scoprì questo palazzetto di granito, se ne innamorò.':
  "Sa boutique, dans l'une des plus anciennes rues de la ville, était un écrin du temps : des objets qui racontaient des époques révolues et des cultures lointaines, et des clients venus de toute la Sardaigne. Mais sa vraie passion, c'étaient les maisons anciennes, et lorsqu'il découvrit ce petit palais de granit, il en tomba amoureux.",
 "Passò lunghi pomeriggi a restaurarne ogni angolo. Dipinse le pareti con colori ricchi e profondi, scelse il vetro, l'argento e il velluto blu, e fece dipingere una grande parete di peonie blu, il fiore all'occhiello della casa. Il loft all'ultimo piano divenne il suo rifugio: lì, tra i libri e i tesori, trovava ispirazione per le sue ricerche.":
  "Il passa de longs après-midi à en restaurer chaque recoin. Il peignit les murs de couleurs riches et profondes, choisit le verre, l'argent et le velours bleu, et fit peindre un grand mur de pivoines bleues, le joyau de la maison. Le loft du dernier étage devint son refuge : là, parmi les livres et les trésors, il trouvait l'inspiration pour ses recherches.",
 "La dimora divenne presto un luogo d'incontro per artisti, scrittori e collezionisti. Si diceva che, tra un bicchiere di vino e una conversazione, Vittorio raccontasse la storia di ogni oggetto, portando i suoi ospiti in un viaggio attraverso il tempo.":
  "La maison devint vite un lieu de rencontre pour les artistes, les écrivains et les collectionneurs. On disait qu'entre un verre de vin et une conversation, Vittorio racontait l'histoire de chaque objet, emmenant ses invités dans un voyage à travers le temps.",
 "Soggiornare oggi alla Dimora delle Storie significa sentire l'eco di quei racconti: ogni stanza custodisce una storia, e la vostra è la prossima.":
  "Séjourner aujourd'hui à la Dimora delle Storie, c'est entendre l'écho de ces récits : chaque pièce garde une histoire, et la vôtre est la prochaine.",
 'Primo piano · 25 mq · 2 ospiti · Tempio Pausania':
  'Premier étage · 25 m² · 2 personnes · Tempio Pausania',
 "Una suite accogliente e moderna, pensata per chi ama esplorare il mondo senza rinunciare ai comfort: arredi scelti con cura nei toni della sabbia e dell'oro, e un bagno spazioso di 9 mq.":
  'Une suite accueillante et moderne, pensée pour ceux qui aiment explorer le monde sans renoncer au confort : un mobilier choisi avec soin dans les tons sable et or, et une salle de bains spacieuse de 9 m².',
 "È il punto d'appoggio perfetto per scoprire Tempio Pausania e la Gallura, con accesso all'area comune con angolo lettura e sala da tè.":
  "C'est le point de départ parfait pour découvrir Tempio Pausania et la Gallura, avec accès à l'espace commun, son coin lecture et son salon de thé.",
 'Scrivania per lavorare':
  'Bureau pour travailler',
 'Frigorifero con mini ghiacciaia':
  'Réfrigérateur avec petit compartiment à glace',
 'TV QLED da 50"':
  'TV QLED 50"',
 "Accesso alla sala da tè e all'angolo lettura":
  'Accès au salon de thé et au coin lecture',
 'Il calendario mostra in tempo reale le notti libere della Suite del Viaggiatore. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni.':
  "Le calendrier affiche en temps réel les nuits libres de la Suite del Viaggiatore. Sélectionnez l'arrivée et le départ, puis « Réserver » : la réservation se termine sur le portail sécurisé de la Dimora, sans commission.",
 'Galleria · 8 foto':
  'Galerie · 8 photos',
 'Dentro la suite':
  'Dans la suite',
 'La testiera sabbia e oro':
  'La tête de lit sable et or',
 'La camera e la scrivania':
  'La chambre et le bureau',
 'Il letto':
  'Le lit',
 'La scrivania dorata':
  'Le bureau doré',
 'Il bagno oro e pietra':
  'La salle de bains or et pierre',
 'La doccia':
  'La douche',
 'Il bagno e la porta blu':
  'La salle de bains et la porte bleue',
 'Il pouf senape':
  'Le pouf moutarde',
 'La leggenda del Viaggiatore':
  'La légende du Voyageur',
 'Nella primavera del 1929 la diligenza da Terranova si fermò in piazza e ne scese un uomo con gli stivali impolverati, un binocolo al collo e un baule pieno di taccuini. Si chiamava Elia ed era un esploratore: aveva attraversato deserti e foreste, ma diceva di essere arrivato fin lì per una montagna sola, il Limbara.':
  "Au printemps 1929, la diligence de Terranova s'arrêta sur la place et il en descendit un homme aux bottes poussiéreuses, des jumelles autour du cou et une malle pleine de carnets. Il s'appelait Elia et il était explorateur : il avait traversé des déserts et des forêts, mais il disait être venu jusqu'ici pour une seule montagne, le Limbara.",
 "A quei tempi il Limbara era popolato di mufloni, e nel cielo sopra le creste giravano falchi e grifoni. Elia partiva prima dell'alba, saliva tra i boschi e le rocce di granito e tornava al tramonto con il taccuino pieno di disegni: le corna a spirale dei mufloni, il volo radente dei falchi, le grandi ali dei grifoni che planavano sulla valle.":
  "À cette époque, le Limbara était peuplé de mouflons, et dans le ciel, au-dessus des crêtes, tournaient des faucons et des vautours fauves. Elia partait avant l'aube, montait entre les bois et les rochers de granit et rentrait au coucher du soleil avec un carnet plein de dessins : les cornes en spirale des mouflons, le vol rasant des faucons, les grandes ailes des vautours planant sur la vallée.",
 "Vittorio Sanna gli aveva offerto la stanza al primo piano, quella che si affaccia sulla sala da tè. Elia la riempì di mappe, di piume raccolte lungo i sentieri e di schizzi appesi alle pareti, nei colori della montagna al tramonto: la sabbia del granito e l'oro della luce sulle creste. La sera scendeva nella sala da tè a raccontare, e ripeteva sempre la stessa frase: «Ogni viaggio ci regala non solo nuove terre da scoprire, ma nuove dimensioni di noi stessi da esplorare».":
  "Vittorio Sanna lui avait offert la chambre du premier étage, celle qui donne sur le salon de thé. Elia la remplit de cartes, de plumes ramassées le long des sentiers et de croquis accrochés aux murs, aux couleurs de la montagne au couchant : le sable du granit et l'or de la lumière sur les crêtes. Le soir, il descendait au salon de thé pour raconter, et il répétait toujours la même phrase : « Chaque voyage nous offre non seulement de nouvelles terres à découvrir, mais aussi de nouvelles facettes de nous-mêmes ».",
 'Al mattino, prima di salire, passava dalla latteria di Caterina per riempire la borraccia di latte fresco. Restò più a lungo di quanto avesse mai fatto altrove; poi un giorno ripartì, lasciando sul comodino la sua bussola e una riga sul taccuino: «Per chi passa di qui e ha ancora strada da fare». La stanza ha conservato i colori della montagna, ed è ancora il punto di partenza per chi vuole scoprire il Limbara e la Gallura.':
  "Le matin, avant de monter, il passait à la laiterie de Caterina pour remplir sa gourde de lait frais. Il resta plus longtemps qu'il ne l'avait jamais fait ailleurs ; puis un jour il repartit, laissant sur la table de nuit sa boussole et une ligne dans son carnet : « Pour ceux qui passent par ici et ont encore du chemin à faire ». La chambre a gardé les couleurs de la montagne, et reste le point de départ de ceux qui veulent découvrir le Limbara et la Gallura.",
 'Due livelli · 38 mq · 2 ospiti · Tempio Pausania':
  'Deux niveaux · 38 m² · 2 personnes · Tempio Pausania',
 '«Il granito custodisce il fresco del mattino e il calore delle sere: qui il tempo scorre lento, come il latte versato a mano.»':
  "« Le granit garde la fraîcheur du matin et la chaleur des soirées : ici le temps s'écoule lentement, comme le lait versé à la main. »",
 'Nella palazzina di fronte alla Dimora, dove nel 1930 si vendeva davvero il latte, con la stessa facciata bianca e lo stesso portone azzurro delle altre dimore.':
  "Dans la petite maison en face de la Dimora, où l'on vendait vraiment du lait en 1930, avec la même façade blanche et la même porte bleu clair que les autres logements.",
 'Al piano terra il granito della casa è rimasto a vista: un divano, il tavolo, un giradischi con i vinili e un angolo cottura con piastra a induzione e macchina del caffè. Nel bagno, uno specchio barocco incorniciato dalla pietra e una doccia con luci colorate.':
  'Au rez-de-chaussée, le granit de la maison est resté apparent : un canapé, la table, un tourne-disque et ses vinyles, et une kitchenette avec plaque à induction et machine à café. Dans la salle de bains, un miroir baroque encadré de pierre et une douche aux lumières colorées.',
 "Una scala bianca sale alla camera, sotto le travi di legno e il lampadario: il letto matrimoniale, un comò d'epoca, i fiori dipinti sulle pareti e, dietro una balaustra, la vasca con i piedini. Lo stile rustico ed elegante della Tempio di una volta.":
  "Un escalier blanc monte à la chambre, sous les poutres de bois et le lustre : le lit double, une commode ancienne, les fleurs peintes sur les murs et, derrière une balustrade, la baignoire sur pieds. Le style rustique et élégant du Tempio d'autrefois.",
 'Camera matrimoniale al piano superiore':
  "Chambre double à l'étage",
 'Vasca freestanding con i piedini':
  'Baignoire îlot sur pieds',
 'Doccia con luci colorate':
  'Douche aux lumières colorées',
 'Angolo cottura a induzione e macchina del caffè':
  'Kitchenette à induction et machine à café',
 'Giradischi e selezione di vinili':
  'Tourne-disque et sélection de vinyles',
 'Biancheria da letto e da bagno, linea cortesia':
  "Linge de lit et de toilette, produits d'accueil",
 "Il calendario mostra in tempo reale le notti libere dell'Antica Latteria 1930. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni.":
  "Le calendrier affiche en temps réel les nuits libres de l'Antica Latteria 1930. Sélectionnez l'arrivée et le départ, puis « Réserver » : la réservation se termine sur le portail sécurisé de la Dimora, sans commission.",
 'Fuori':
  'Dehors',
 'La palazzina di fronte':
  "La petite maison d'en face",
 'La Latteria è nella palazzina proprio di fronte alla Dimora: facciata bianca, balcone in ferro battuto e portone azzurro, tra le case di granito del centro storico. Un ingresso tutto suo, a pochi passi dalla sala da tè.':
  'La Latteria se trouve dans la petite maison juste en face de la Dimora : façade blanche, balcon en fer forgé et porte bleu clair, parmi les maisons de granit du centre historique. Une entrée indépendante, à quelques pas du salon de thé.',
 'La facciata della Latteria':
  'La façade de la Latteria',
 'La Latteria nel vicolo':
  'La Latteria dans la ruelle',
 "L'angolo della palazzina":
  "L'angle de la petite maison",
 'La chiave della Latteria':
  'La clé de la Latteria',
 'Galleria · 18 foto':
  'Galerie · 18 photos',
 'Dentro la Latteria':
  'Dans la Latteria',
 'La camera con la vasca':
  'La chambre et sa baignoire',
 'Il soggiorno di granito':
  'Le séjour en granit',
 'La scala e il lampadario':
  "L'escalier et le lustre",
 'Il mobile antico':
  'Le meuble ancien',
 'Il giradischi':
  'Le tourne-disque',
 'I vinili':
  'Les vinyles',
 'Caffè e tè':
  'Café et thé',
 'La camera sotto le travi':
  'La chambre sous les poutres',
 'La vasca dietro la balaustra':
  'La baignoire derrière la balustrade',
 'La vasca e il camino':
  'La baignoire et la cheminée',
 'La vasca con i piedini':
  'La baignoire sur pieds',
 'Un libro e un bicchiere di rosso':
  'Un livre et un verre de rouge',
 'La nicchia di luce':
  'La niche de lumière',
 'Lo specchio barocco':
  'Le miroir baroque',
 'Il lavabo':
  'Le lavabo',
 'La doccia a colori':
  'La douche colorée',
 "L'angolo con la porta":
  'Le coin près de la porte',
 'La leggenda della Latteria':
  'La légende de la Latteria',
 "Nel 1930, nella palazzina di fronte al palazzetto dell'Antiquario, aprì la latteria di Caterina Pes. Ogni mattina, prima che le campane di San Pietro suonassero le sei, i carri scendevano dal Limbara con i bidoni ancora freddi della notte. Caterina li faceva entrare uno alla volta e li allineava contro la parete di granito, che d'estate teneva il latte fresco meglio di qualunque ghiacciaia.":
  "En 1930, dans la petite maison en face de celle de l'Antiquaire, ouvrit la laiterie de Caterina Pes. Chaque matin, avant que les cloches de San Pietro ne sonnent six heures, les charrettes descendaient du Limbara avec les bidons encore froids de la nuit. Caterina les faisait entrer un par un et les alignait contre le mur de granit, qui, l'été, gardait le lait au frais mieux que n'importe quelle glacière.",
 "Sul bancone c'erano un mestolo d'ottone, una bilancia e un grammofono. Caterina diceva che il latte si conserva meglio con la musica, e così la via si svegliava ogni giorno con un disco di canti galluresi. Le donne del vicinato arrivavano con le brocche, i bambini con le monete strette nel pugno, e Vittorio Sanna, l'antiquario, attraversava la piazza per la sua tazza di latte caldo, raccontando l'ultimo tesoro trovato.":
  "Sur le comptoir, il y avait une louche en laiton, une balance et un gramophone. Caterina disait que le lait se conserve mieux en musique, et la rue s'éveillait ainsi chaque jour au son d'un disque de chants de la Gallura. Les femmes du quartier arrivaient avec leurs cruches, les enfants avec leurs pièces serrées dans le poing, et Vittorio Sanna, l'antiquaire, traversait la place pour sa tasse de lait chaud, en racontant le dernier trésor trouvé.",
 'Al piano di sopra, sotto le travi di legno, Caterina aveva la sua stanza: un comò ereditato dalla nonna, un lampadario comprato a Sassari con i risparmi di un anno, e un sogno che raccontava a tutti: una vasca da bagno con i piedini, come quelle dei grandi alberghi del continente.':
  "À l'étage, sous les poutres de bois, Caterina avait sa chambre : une commode héritée de sa grand-mère, un lustre acheté à Sassari avec les économies d'une année, et un rêve qu'elle racontait à tous : une baignoire sur pieds, comme celles des grands hôtels du continent.",
 "La latteria chiuse molti anni dopo, ma la pietra ha custodito tutto: il fresco del mattino, l'odore del legno, l'eco dei dischi. Oggi il giradischi suona di nuovo accanto al granito, un vecchio bidone del latte veglia sui libri del Limbara e, al piano di sopra, la vasca che Caterina aveva tanto sognato aspetta gli ospiti sotto il lampadario.":
  "La laiterie ferma bien des années plus tard, mais la pierre a tout gardé : la fraîcheur du matin, l'odeur du bois, l'écho des disques. Aujourd'hui le tourne-disque joue de nouveau près du granit, un vieux bidon de lait veille sur les livres du Limbara et, à l'étage, la baignoire dont Caterina avait tant rêvé attend les voyageurs sous le lustre.",
 'La palazzina della Latteria':
  'La petite maison de la Latteria',
 'Di fronte alla Dimora, con la stessa facciata bianca e lo stesso portone azzurro: qui nel 1930 si vendeva davvero il latte.':
  'En face de la Dimora, avec la même façade blanche et la même porte bleu clair : ici, en 1930, on vendait vraiment du lait.',
 'La Dimora, di fronte':
  'La Dimora, en face',
 'Loft + Suite · 70 mq · fino a 4 ospiti':
  "Loft + Suite · 70 m² · jusqu'à 4 personnes",
 "«Due storie sotto lo stesso tetto: il velluto blu dell'Antiquario e la sabbia e oro del Viaggiatore.»":
  "« Deux histoires sous le même toit : le velours bleu de l'Antiquaire, le sable et l'or du Voyageur. »",
 "Per chi viaggia in quattro, la Dimora si prenota tutta insieme: il Loft dell'Antiquario all'ultimo piano e la Suite del Viaggiatore al primo, due case complete con il proprio bagno, nello stesso palazzo del 1930 nel cuore del centro storico.":
  "Pour ceux qui voyagent à quatre, la Dimora se réserve en entier : le Loft dell'Antiquario au dernier étage et la Suite del Viaggiatore au premier, deux logements complets avec leur propre salle de bains, dans le même immeuble de 1930 au cœur du centre historique.",
 'È la soluzione per una famiglia, per due coppie di amici o per chi desidera la Dimora tutta per sé, con la tranquillità di non dividere la casa con altri ospiti.':
  "C'est la solution pour une famille, pour deux couples d'amis ou pour qui souhaite la Dimora rien que pour soi, sans partager la maison avec d'autres voyageurs.",
 'Scoprite la casa':
  'Découvrir la maison',
 'Ultimo piano · 45 mq · 2 ospiti':
  'Dernier étage · 45 m² · 2 personnes',
 'Primo piano · 25 mq · 2 ospiti':
  'Premier étage · 25 m² · 2 personnes',
 'Le date per la Dimora intera':
  'Les dates pour la Dimora entière',
 'Il calendario mostra le notti in cui Loft e Suite sono liberi insieme. Selezionate arrivo e partenza, poi «Prenota»: la prenotazione si conclude sul portale sicuro della Dimora, senza commissioni.':
  "Le calendrier affiche les nuits où le Loft et la Suite sont libres en même temps. Sélectionnez l'arrivée et le départ, puis « Réserver » : la réservation se termine sur le portail sécurisé de la Dimora, sans commission.",
 'La facciata della Dimora delle Storie, Tempio Pausania':
  'La façade de la Dimora delle Storie, Tempio Pausania',
 "Loft dell'Antiquario, la parete delle peonie blu":
  "Loft dell'Antiquario, le mur de pivoines bleues",
 'Suite del Viaggiatore, la testiera sabbia e oro':
  'Suite del Viaggiatore, la tête de lit sable et or',
 '«Ogni pietra di questo palazzetto racconta una storia, un legame con la città che lo circonda.»':
  "« Chaque pierre de ce petit palais raconte une histoire, un lien avec la ville qui l'entoure. »",
 'Un palazzetto del 1930':
  'Un petit palais de 1930',
 'Nel centro storico di Tempio Pausania, a pochi passi da Piazza Gallura, una residenza del 1930 restaurata con cura per unire il comfort di oggi al fascino della casa di una volta.':
  "Dans le centre historique de Tempio Pausania, à quelques pas de la Piazza Gallura, une demeure de 1930 restaurée avec soin pour unir le confort d'aujourd'hui au charme d'une maison d'autrefois.",
 "Tre dimore indipendenti, il Loft dell'Antiquario, la Suite del Viaggiatore e, nella palazzina di fronte, l'Antica Latteria 1930, e al centro della casa uno spazio comune: la sala da tè.":
  "Trois logements indépendants, le Loft dell'Antiquario, la Suite del Viaggiatore et, dans la petite maison d'en face, l'Antica Latteria 1930, et au centre de la maison un espace commun : le salon de thé.",
 'La facciata':
  'La façade',
 'La facciata chiara tra le case di granito, i balconi in ferro battuto e il portone azzurro: è la Tempio di pietra, la «Città di pietra», che si vede dalla finestra.':
  'La façade claire parmi les maisons de granit, les balcons en fer forgé et la porte bleu clair : de la fenêtre, on voit le Tempio de pierre, la « Ville de pierre ».',
 'Nella piazza adiacente ci sono parcheggi gratuiti.':
  'Sur la place voisine, le stationnement est gratuit.',
 'La facciata dalla via laterale':
  'La façade depuis la rue latérale',
 'Il balcone fiorito':
  'Le balcon fleuri',
 'Il portone azzurro':
  'La porte bleu clair',
 'La targa della Dimora':
  'La plaque de la Dimora',
 "La scala d'ingresso":
  "L'escalier d'entrée",
 'Tè · Poesia · Pianoforte':
  'Thé · Poésie · Piano',
 'La sala da tè':
  'Le salon de thé',
 'Sala da tè':
  'Salon de thé',
 "Al centro della Dimora c'è la stanza più amata della casa: il pianoforte verticale, il divano d'epoca a righe, la vetrina con i libri su Tempio e sulla Gallura e un tavolino per il tè e il caffè.":
  'Au centre de la Dimora se trouve la pièce la plus aimée de la maison : le piano droit, le canapé ancien à rayures, la vitrine avec les livres sur Tempio et la Gallura et une petite table pour le thé et le café.',
 'È lo spazio comune degli ospiti, pensato per le ore lente: una tazza di tè, una poesia, una musica.':
  "C'est l'espace commun des voyageurs, pensé pour les heures lentes : une tasse de thé, un poème, un air de musique.",
 'Il tè':
  'Le thé',
 'Il rito del pomeriggio':
  "Le rituel de l'après-midi",
 "Un tavolino d'epoca con il servizio da tè e da caffè, le tazze di porcellana e il tempo che rallenta. Il momento giusto per scegliere un libro dalla vetrina o pianificare la giornata.":
  'Une petite table ancienne avec le service à thé et à café, les tasses de porcelaine et le temps qui ralentit. Le bon moment pour choisir un livre dans la vitrine ou préparer la journée.',
 'Il pianoforte':
  'Le piano',
 'Il cuore della sala':
  'Le cœur du salon',
 "Il pianoforte verticale con i candelieri d'ottone è il centro della stanza. La musica è di casa a Tempio: qui è nato Gavino Gabriel, compositore e studioso dei canti della Gallura.":
  "Le piano droit et ses chandeliers de laiton sont au centre de la pièce. La musique est chez elle à Tempio : c'est ici qu'est né Gavino Gabriel, compositeur et spécialiste des chants de la Gallura.",
 'La poesia':
  'La poésie',
 'Versi da leggere la sera':
  'Des vers à lire le soir',
 'La Gallura ha una tradizione poetica antica: a Tempio è nato Don Baignu, Gavino Pes, tra i grandi poeti sardi del Settecento. Nel Libro delle Storie un capitolo intero è dedicato alla poesia.':
  "La Gallura a une tradition poétique ancienne : à Tempio est né Don Baignu, Gavino Pes, l'un des grands poètes sardes du XVIIIe siècle. Dans le Livre des Histoires, un chapitre entier est consacré à la poésie.",
 'Il pianoforte verticale':
  'Le piano droit',
 'Note':
  'Notes de musique',
 "L'angolo del tè e del caffè":
  'Le coin thé et café',
 'La leggenda della sala da tè':
  'La légende du salon de thé',
 "Il pianoforte verticale arrivò al palazzetto in un pomeriggio d'autunno, su un carro tirato dai buoi, avvolto nelle coperte di lana. Vittorio Sanna l'aveva scambiato a Sassari con una pendola del Settecento, e lo fece sistemare nella stanza al centro della casa, con due candelieri d'ottone accesi sul leggio.":
  "Le piano droit arriva au petit palais un après-midi d'automne, sur un char tiré par des bœufs, enveloppé dans des couvertures de laine. Vittorio Sanna l'avait échangé à Sassari contre une pendule du XVIIIe siècle, et il le fit installer dans la pièce au centre de la maison, avec deux chandeliers de laiton allumés sur le pupitre.",
 "Da quel giorno la stanza ebbe un nome: la sala da tè. Ogni giovedì, quando il sole scendeva dietro le case di granito, Vittorio apriva la porta agli amici. Il tè si serviva nelle tazze di porcellana, qualcuno si sedeva al pianoforte e, tra una musica e l'altra, si leggevano poesie, in italiano e in gallurese, da un libro rilegato in pelle che stava sempre sul tavolino.":
  "Dès ce jour, la pièce eut un nom : le salon de thé. Chaque jeudi, quand le soleil descendait derrière les maisons de granit, Vittorio ouvrait la porte à ses amis. Le thé se servait dans les tasses de porcelaine, quelqu'un s'asseyait au piano et, entre deux morceaux, on lisait des poèmes, en italien et dans la langue de la Gallura, dans un livre relié en cuir toujours posé sur la petite table.",
 "Caterina portava la panna della latteria per i dolci, Elia arrivava dal Limbara con gli stivali ancora impolverati e una storia nuova da raccontare. Si diceva che alla Dimora nessuna sera finisse senza una poesia letta ad alta voce e senza un'ultima nota di pianoforte lasciata sospesa nell'aria.":
  "Caterina apportait la crème de la laiterie pour les gâteaux, Elia arrivait du Limbara les bottes encore poussiéreuses et une nouvelle histoire à raconter. On disait qu'à la Dimora aucune soirée ne se terminait sans un poème lu à voix haute et sans une dernière note de piano suspendue dans l'air.",
 'Oggi il pianoforte è ancora lì, accanto al divano a righe, e la vetrina custodisce i libri su Tempio e sulla Gallura. Basta sedersi con una tazza di tè, aprire una pagina a caso e lasciare che la casa racconti la sua storia.':
  "Aujourd'hui le piano est toujours là, à côté du canapé à rayures, et la vitrine garde les livres sur Tempio et la Gallura. Il suffit de s'asseoir avec une tasse de thé, d'ouvrir une page au hasard et de laisser la maison raconter son histoire.",
 'Il Libro delle Storie':
  'Le Livre des Histoires',
 'Sfogliate le storie di Tempio e le poesie della Gallura con il pianoforte in sottofondo. E se avete una storia da raccontare, scrivetela per il Libro.':
  'Feuilletez les histoires de Tempio et les poèmes de la Gallura, un piano en fond sonore. Et si vous avez une histoire à raconter, écrivez-la pour le Livre.',
 'Apri il libro →':
  'Ouvrir le livre →',
 'Scrivi la tua storia':
  'Écrivez votre histoire',
 'Dove dormire':
  'Où dormir',
 'Le dimore':
  'Les logements',
 'Ultimo piano · 45 mq':
  'Dernier étage · 45 m²',
 'Primo piano · 25 mq':
  'Premier étage · 25 m²',
 'Due livelli · 38 mq':
  'Deux niveaux · 38 m²',
 'La Dimora delle Storie tra le case di granito del centro storico di Tempio Pausania':
  'La Dimora delle Storie parmi les maisons de granit du centre historique de Tempio Pausania',
 'Gallura · Sardegna':
  'Gallura · Sardaigne',
 'La Città di pietra ai piedi del Limbara':
  'La Ville de pierre au pied du Limbara',
 'Cosa vedere a Tempio Pausania':
  'Que voir à Tempio Pausania',
 "Tempio sorge su un altopiano di granito a circa 566 metri, ai piedi del Monte Limbara, e conta circa 14 mila abitanti. Il centro storico si gira tutto a piedi partendo dalla Dimora, in piazza Eleonora d'Arborea: ecco i luoghi da non perdere.":
  "Tempio s'élève sur un plateau de granit à environ 566 mètres d'altitude, au pied du mont Limbara, et compte environ 14 000 habitants. Le centre historique se visite entièrement à pied depuis la Dimora, sur la Piazza Eleonora d'Arborea : voici les lieux à ne pas manquer.",
 'La Cattedrale di San Pietro':
  'La cathédrale San Pietro',
 "Interamente in blocchi di granito, è il cuore religioso della città. Nata all'inizio del Duecento, fu rifatta tra il 1832 e il 1839 e riconsacrata cattedrale: dentro, altari e pulpito in marmo in stile barocco genovese.":
  "Tout en blocs de granit, elle est le cœur religieux de la ville. Née au début du XIIIe siècle, elle fut refaite entre 1832 et 1839 et de nouveau consacrée cathédrale : à l'intérieur, autels et chaire en marbre de style baroque génois.",
 "L'Oratorio del Rosario":
  "L'Oratorio del Rosario",
 "Di fronte alla Cattedrale, eretto probabilmente tra il XIII e il XIV secolo. Secondo la tradizione sorge dove in età romana c'era un tempio dedicato a Castore e Polluce.":
  "En face de la cathédrale, probablement élevé entre le XIIIe et le XIVe siècle. Selon la tradition, il se dresse là où, à l'époque romaine, se trouvait un temple dédié à Castor et Pollux.",
 'La chiesa di Santa Croce':
  "L'église Santa Croce",
 "Accanto alla Cattedrale, di origine duecentesca: con lei e con l'Oratorio forma il principale complesso religioso di Tempio. A dicembre la sua facciata si accende con il videomapping di Natale.":
  "À côté de la cathédrale, d'origine du XIIIe siècle : avec elle et avec l'Oratoire, elle forme le principal ensemble religieux de Tempio. En décembre, sa façade s'illumine avec le vidéo-mapping de Noël.",
 'La chiesa del Purgatorio':
  "L'église del Purgatorio",
 'Nella piccola piazza omonima, è legata a una storia di sangue e di penitenza: secondo la tradizione la fece costruire un nobile della famiglia Misorro per espiare le sue colpe.':
  'Sur la petite place du même nom, elle est liée à une histoire de sang et de pénitence : selon la tradition, un noble de la famille Misorro la fit construire pour expier ses fautes.',
 'San Francesco e Nostra Signora del Pilar':
  'San Francesco et Nostra Signora del Pilar',
 "La chiesa e il convento di San Francesco (1543-48) sono considerati la prima testimonianza rinascimentale della Sardegna; il Pilar ha invece un'aria tutta spagnola.":
  "L'église et le couvent de San Francesco (1543-48) sont considérés comme le premier témoignage de la Renaissance en Sardaigne ; le Pilar, lui, a un air tout espagnol.",
 'Il Teatro del Carmine':
  'Le Teatro del Carmine',
 "Il piccolo, elegante teatro cittadino in stile liberty. Sulla stessa piazza, nell'ex collegio degli Scolopi, il museo dedicato al tenore tempiese Bernardo De Muro (1881-1955), a ingresso libero.":
  "Le petit théâtre élégant de la ville, de style Art nouveau. Sur la même place, dans l'ancien collège des Piaristes, le musée dédié à Bernardo De Muro (1881-1955), ténor né à Tempio, en entrée libre.",
 "Dedicata a Fabrizio De André, che in Gallura visse a lungo, con un'installazione progettata insieme a Renzo Piano.":
  "Dédiée à l'auteur-compositeur Fabrizio De André, qui vécut longtemps en Gallura, avec une installation conçue avec Renzo Piano.",
 'Le Fonti di Rinaggiu':
  'Les sources de Rinaggiu',
 'In fondo al viale alberato di Fonte Nuova, una passeggiata di pochi minuti: le sorgenti di acqua oligominerale hanno reso Tempio famosa per le sue acque.':
  "Au bout de l'allée arborée de Fonte Nuova, à quelques minutes de marche : ces sources d'eau faiblement minéralisée ont rendu Tempio célèbre pour ses eaux.",
 'I palazzi di granito':
  'Les maisons de granit',
 'Facciate in blocchi di pietra grigia e strade lastricate: per questo Tempio è la «Città di pietra». Al tramonto, con i lampioni accesi, la pietra prende un colore caldo.':
  "Des façades en blocs de pierre grise et des rues pavées : voilà pourquoi Tempio est la « Ville de pierre ». Au coucher du soleil, quand les réverbères s'allument, la pierre prend une teinte chaude.",
 'La suppa cuata':
  'La suppa cuata',
 'Il piatto simbolo della cucina gallurese, da assaggiare nei locali del centro con un bicchiere di Vermentino di Gallura.':
  'Le plat emblématique de la cuisine de la Gallura, à goûter dans les restaurants du centre avec un verre de Vermentino di Gallura.',
 'Nei dintorni: nuraghi, Limbara e mare':
  'Aux alentours : nuraghes, Limbara et mer',
 'Tra montagna e mare: una base tranquilla per scoprire tutta la Gallura.':
  'Entre montagne et mer : une base tranquille pour découvrir toute la Gallura.',
 'Il Nuraghe Majori':
  'Le nuraghe Majori',
 'A circa 2 km dalla città, lungo la statale per Palau, in mezzo a un bosco di sughere e lecci: è il nuraghe meglio conservato di Tempio, abitato tra il 1400 e il 900 a.C. (ingresso a pagamento).':
  "À environ 2 km de la ville, le long de la route nationale vers Palau, au milieu d'un bois de chênes-lièges et de chênes verts : c'est le nuraghe le mieux conservé de Tempio, habité entre 1400 et 900 av. J.-C. (entrée payante).",
 "Alle spalle della città. La cima di Punta Balistreri arriva a 1.359 metri; il sentiero «la sommità», lungo 12 km, attraversa i boschi e il giardino del Pavari. D'estate, lungo il Rio Pisciaroni, ci sono le piscine naturali.":
  "Juste derrière la ville. Le sommet de Punta Balistreri atteint 1 359 mètres ; le sentier « la sommità », long de 12 km, traverse les bois et le jardin du Pavari. L'été, le long du Rio Pisciaroni, on trouve des piscines naturelles.",
 'Un grande inselberg di granito che si alza isolato nella campagna: monumento naturale, uno dei paesaggi più fotografati della Gallura.':
  "Un grand inselberg de granit qui se dresse, isolé, dans la campagne : un monument naturel, l'un des paysages les plus photographiés de la Gallura.",
 'Il mare della Gallura':
  'La mer de la Gallura',
 'Le spiagge del nord Sardegna sono in media a una cinquantina di chilometri: si raggiungono in giornata.':
  "Les plages du nord de la Sardaigne sont en moyenne à une cinquantaine de kilomètres : parfaites pour une excursion d'une journée.",
 'A febbraio il Carnevale storico tempiese, con i carri allegorici e il processo a Re Giorgio, riempie le piazze del centro.':
  'En février, le carnaval historique de Tempio, avec ses chars et le procès de Re Giorgio, le roi du carnaval, remplit les places du centre.',
 'Un giorno a piedi nel centro':
  'Une journée à pied dans le centre',
 "Un itinerario semplice per vedere il meglio della Città di pietra senza mai prendere l'auto.":
  'Un itinéraire simple pour voir le meilleur de la Ville de pierre sans jamais prendre la voiture.',
 'Mattina':
  'Matin',
 "Dalla Dimora, in piazza Eleonora d'Arborea, si sale a piazza San Pietro: Cattedrale, Oratorio del Rosario e Santa Croce. Poi la chiesa del Purgatorio e le vie lastricate fino a piazza Gallura.":
  "Depuis la Dimora, sur la Piazza Eleonora d'Arborea, on monte à la Piazza San Pietro : cathédrale, Oratorio del Rosario et Santa Croce. Puis l'église del Purgatorio et les rues pavées jusqu'à la Piazza Gallura.",
 'Pranzo':
  'Déjeuner',
 'Suppa cuata e Vermentino in uno dei locali del centro.':
  "Suppa cuata et Vermentino dans l'un des restaurants du centre.",
 'Pomeriggio':
  'Après-midi',
 'Teatro del Carmine e museo Bernardo De Muro, poi piazza Faber e la passeggiata nel viale di Fonte Nuova fino alle Fonti di Rinaggiu.':
  "Teatro del Carmine et musée Bernardo De Muro, puis Piazza Faber et la promenade dans l'allée de Fonte Nuova jusqu'aux sources de Rinaggiu.",
 'Sera':
  'Soir',
 'Il centro con le luci sul granito e, per chiudere, una tazza di tè nella sala del pianoforte della Dimora.':
  'Le centre et ses lumières sur le granit et, pour finir, une tasse de thé dans le salon au piano de la Dimora.',
 'Come arrivare':
  'Comment venir',
 'In aereo':
  'En avion',
 "Olbia Costa Smeralda è l'aeroporto più vicino, a circa 50 km (poco meno di un'ora in auto). Alghero è a circa 100 km.":
  "Olbia Costa Smeralda est l'aéroport le plus proche, à environ 50 km (un peu moins d'une heure en voiture). Alghero est à environ 100 km.",
 'In nave':
  'En bateau',
 "I porti di Olbia e Golfo Aranci sono a meno di un'ora di strada.":
  "Les ports d'Olbia et de Golfo Aranci sont à moins d'une heure de route.",
 'In autobus':
  'En bus',
 "La linea ARST 602 collega Olbia e Tempio in circa un'ora e venti: verificate gli orari sul sito ARST.":
  "La ligne ARST 602 relie Olbia et Tempio en environ une heure vingt : vérifiez les horaires sur le site d'ARST.",
 'Dal Libro delle Storie':
  'Extraits du Livre des Histoires',
 'Le storie di Tempio, dei suoi personaggi e della Gallura, da sfogliare come un libro antico.':
  'Les histoires de Tempio, de ses personnages et de la Gallura, à feuilleter comme un livre ancien.',
 'Leggi la storia →':
  "Lire l'histoire →",
 'Dove dormire a Tempio Pausania':
  'Où dormir à Tempio Pausania',
 'Carnevale di Tempio Pausania 2027':
  'Carnaval de Tempio Pausania 2027 (en italien)',
 "Badesi e Isola Rossa sono a circa 35 chilometri, Vignola Mare a 43, Palau e Santa Teresa Gallura entro un'ora d'auto: la mattina si sceglie la costa, la sera si torna al fresco della collina.":
  "Badesi et Isola Rossa sont à environ 35 kilomètres, Vignola Mare à 43, Palau et Santa Teresa Gallura à moins d'une heure de route : le matin on choisit sa côte, le soir on retrouve la fraîcheur des collines.",
 "Le spiagge più vicine, Badesi e Isola Rossa, sono a circa 35 chilometri, 35-40 minuti in auto. Vignola Mare è a 43 chilometri, circa 45 minuti. Palau, Porto Pollo e Santa Teresa Gallura si raggiungono entro un'ora.":
  "Les plages les plus proches, Badesi et Isola Rossa, sont à environ 35 kilomètres, soit 35-40 minutes en voiture. Vignola Mare est à 43 kilomètres, environ 45 minutes. Palau, Porto Pollo et Santa Teresa Gallura sont à moins d'une heure.",
 'Le spiagge più vicine →':
  'Les plages les plus proches →',
 'Le spiagge più vicine a Tempio Pausania':
  'Les plages les plus proches de Tempio Pausania (en italien)',
 'Natale nella Città di pietra':
  'Noël dans la Ville de pierre',
 'Domande frequenti':
  'Questions fréquentes',
 'Quanto tempo serve per visitare Tempio Pausania?':
  'Combien de temps faut-il pour visiter Tempio Pausania ?',
 'Il centro storico si vede bene in una giornata a piedi. Con due o tre notti si aggiungono il Nuraghe Majori, il Monte Limbara e una giornata al mare.':
  'Le centre historique se visite bien en une journée à pied. Avec deux ou trois nuits, on ajoute le nuraghe Majori, le mont Limbara et une journée à la mer.',
 'Il centro storico si gira a piedi?':
  'Le centre historique se visite-t-il à pied ?',
 "Sì: le chiese, i palazzi di granito, il Teatro del Carmine e piazza Faber sono a pochi minuti l'uno dall'altro. Anche le Fonti di Rinaggiu si raggiungono a piedi lungo il viale di Fonte Nuova.":
  "Oui : les églises, les maisons de granit, le Teatro del Carmine et la Piazza Faber sont à quelques minutes les uns des autres. On rejoint aussi à pied les sources de Rinaggiu par l'allée de Fonte Nuova.",
 'Quanto dista il mare da Tempio Pausania?':
  'À quelle distance de la mer se trouve Tempio Pausania ?',
 'Le spiagge del nord Sardegna sono in media a una cinquantina di chilometri: Tempio è una base tranquilla tra montagna e mare.':
  'Les plages du nord de la Sardaigne sont en moyenne à une cinquantaine de kilomètres : Tempio est une base tranquille entre montagne et mer.',
 'Dove dormire per visitare Tempio?':
  'Où dormir pour visiter Tempio ?',
 "Nel centro storico, per avere tutto a piedi. La Dimora delle Storie è in piazza Eleonora d'Arborea, con tre dimore per due persone ciascuna, o quattro con la Dimora intera.":
  "Dans le centre historique, pour tout faire à pied. La Dimora delle Storie se trouve sur la Piazza Eleonora d'Arborea, avec trois logements pour deux personnes chacun, ou quatre avec la Dimora entière.",
 'Dalla città alla Dimora':
  'De la ville à la Dimora',
 'Dal cielo della Gallura fino alla vostra stanza · video in arrivo':
  "Du ciel de la Gallura jusqu'à votre chambre · vidéo à venir",
 'Tre dimore in una residenza del 1930, nel cuore del centro storico.':
  'Trois logements dans une demeure de 1930, au cœur du centre historique.',
 'Fonti:':
  'Sources :',
 'Cattedrale di San Pietro':
  'Cathédrale San Pietro',
 'Museo Bernardo De Muro':
  'Musée Bernardo De Muro',
 'Idese, Ministero della Cultura':
  'Idese, ministère italien de la Culture',
 'Il centro storico di Tempio Pausania':
  'Le centre historique de Tempio Pausania',
 'Prenotazione diretta · senza commissioni':
  'Réservation directe · sans commission',
 'Prenota il tuo soggiorno':
  'Réservez votre séjour',
 'Prenotazione diretta':
  'Réservation directe',
 'Quando arrivate?':
  'Quand arrivez-vous ?',
 'Indicate le date e il numero di ospiti: vi mostriamo subito quali dimore sono libere. Prenotando qui, direttamente con noi, non pagate commissioni.':
  'Indiquez vos dates et le nombre de voyageurs : nous vous montrons tout de suite quels logements sont libres. En réservant ici, directement avec nous, vous ne payez aucune commission.',
 'La Dimora intera (Loft + Suite)':
  'La Dimora entière (Loft + Suite)',
 "La Dimora intera — Loft dell'Antiquario e Suite del Viaggiatore":
  "La Dimora entière — Loft dell'Antiquario et Suite del Viaggiatore",
 'Pianoforte':
  'Piano',
 'Libreria con testi sulla Gallura':
  'Bibliothèque avec des livres sur la Gallura',
 'Parcheggio gratuito nella piazza adiacente':
  'Stationnement gratuit sur la place voisine',
 'Cultura':
  'Culture',
 'Natura':
  'Nature',
 'Enogastronomia':
  'Gastronomie et vins',
 'Prenota — Dimora delle Storie':
  'Réserver — Dimora delle Storie',
})

# Messaggi degli script: stesso ordine di JS in testi_en.py (None = come in inglese)
_JS = [
 "checkIn:'Arrivée',checkOut:'Départ',nights:'Nuits',book:'Réserver',pax:'Voyageurs',children:'Enfants',childrenAge:'Âge'",
 "selectable:'Libre',notSelectable:'Non sélectionnable',notAvailable:'Occupé',legend:'Légende'",
 "'Sélectionnez l’arrivée et le départ'",
 "('Du '+it(f)+' au '+it(t)+(p?' · '+p+(p==1?' personne':' personnes'):''))",
 "('Arrivée '+it(f)+' · choisissez le départ')",
 'Le calendrier ne s’est pas chargé. Écrivez-nous sur <a href="https://wa.me/393791656864">WhatsApp</a> pour vérifier vos dates.',
 "language:'fr'",
 "&lang=fr'",
 "' au total, ménage inclus</p>'",
 '</b> au total, ménage inclus</p>',
 "toLocaleString('fr-FR')",
 "(pr&&pr.richiesta?'Demander':'Réserver')",
 '>Découvrir ce logement →<',
 "'Indiquez vos dates d’arrivée et de départ.'",
 "'Le départ doit être postérieur à l’arrivée.'",
 "'La date d’arrivée est déjà passée.'",
 "'Vérifiez l’année : on peut réserver jusqu’au '",
 "'Vérification des disponibilités…'",
 "'Jusqu’à '+r.max+' personnes'",
 "'Complet pour le carnaval'",
 "'Indisponible à ces dates'",
 "'Carnaval · minimum '+CARN.min+' nuits'",
 "'Carnaval · sur demande'",
 "suRichiesta(a)?'Sur demande'",
 None,
 "'Bonjour, je souhaite connaître la disponibilité : '+r.nome+', du '+it(a)+' au '+it(b)+', '+px+(px==1?' personne.':' personnes.')",
 "'Séjour minimum '+mn+' nuits'",
 "'Disponible · '+N.length+(N.length==1?' nuit':' nuits')",
 "(liberi==1?'Un logement libre':liberi+' logements libres'):'Aucun logement libre')+' du '+it(a)+' au '+it(b)+' pour '+px+(px==1?' personne':' personnes')",
 "' Pour cette période, le séjour minimum est de '",
 "+' nuits.':' Essayez d’autres dates ou écrivez-nous : nous trouverons une solution.'",
 "'Pendant le carnaval, la réservation se fait uniquement sur demande : choisissez un logement et nous vous répondrons personnellement.'",
 "'Pendant le carnaval, le séjour minimum est de '+CARN.min+' nuits.'",
 "'Aucun logement libre à ces dates.'",
 'Nous ne parvenons pas à vérifier les disponibilités pour le moment. Écrivez-nous sur <a',
 'Dernier étage · 45 m² · 2 personnes',
 'Premier étage · 25 m² · 2 personnes',
 'Deux niveaux · 38 m² · 2 personnes',
 'Loft + Suite · 70 m² · jusqu’à 4 personnes',
 '"La Dimora entière"',
]
JS = [(a, n or b) for (a, b), n in zip(_EN, _JS)]

# Guida di Tempio: testi aggiunti a gennaio 2027
T.update({
 'Il centro storico: i luoghi da non perdere':
  'La vieille ville : les lieux à ne pas manquer',
 "Tempio sorge su un altopiano di granito a circa 566 metri, ai piedi del Monte Limbara, e conta circa 14 mila abitanti. Il centro storico si gira tutto a piedi partendo dalla Dimora, in piazza Eleonora d'Arborea: chiese medievali, palazzi nobiliari, piazze e fontane, quasi tutto a pochi minuti l'uno dall'altro.":
  "Tempio se dresse sur un plateau de granit à environ 566 mètres, au pied du mont Limbara, et compte quelque 14 000 habitants. Toute la vieille ville se visite à pied depuis la Dimora, piazza Eleonora d'Arborea : églises médiévales, demeures nobles, places et sources, presque tout à quelques minutes les uns des autres.",
 "Interamente in blocchi di granito, è il cuore religioso della città. Nata all'inizio del Duecento, fu ampliata e rifatta tra il 1832 e il 1839, quando venne riconsacrata. Dentro, altari e pulpito in marmo in stile barocco genovese. Si affaccia su piazza San Pietro, a pochi minuti a piedi dalla Dimora.":
  "Entièrement bâtie en blocs de granit, c'est le cœur religieux de la ville. Fondée au début du XIIIe siècle, elle fut agrandie et reconstruite entre 1832 et 1839, puis consacrée de nouveau. À l'intérieur, autels et chaire en marbre de style baroque génois. Elle donne sur la piazza San Pietro, à quelques minutes à pied de la Dimora.",
 "Proprio di fronte alla Cattedrale, con la facciata di granito, eretto probabilmente tra il XIII e il XIV secolo. Secondo la tradizione sorge dove in età romana c'era un tempio dedicato a Castore e Polluce: una delle ipotesi sull'origine del nome della città.":
  "Juste en face de la cathédrale, avec sa façade de granit, édifié probablement entre le XIIIe et le XIVe siècle. Selon la tradition, il s'élève à l'emplacement d'un temple romain dédié à Castor et Pollux : l'une des hypothèses sur l'origine du nom de la ville.",
 "Accanto alla Cattedrale, di origine duecentesca: con lei e con l'Oratorio forma il principale complesso religioso di Tempio, tutto raccolto intorno alla stessa piazza. A dicembre la sua facciata si accende con il videomapping di Natale.":
  "À côté de la cathédrale, d'origine médiévale (XIIIe siècle) : avec elle et l'oratoire, elle forme le principal ensemble religieux de Tempio, réuni autour de la même place. En décembre, sa façade s'illumine avec le vidéomapping de Noël.",
 'Nella piccola piazza omonima, è legata a una storia di sangue e di penitenza: secondo la tradizione la fece costruire nel Seicento un nobile della famiglia Misorro per espiare le sue colpe. Le sue iniziali, si racconta, sono ancora incise nella pietra.':
  'Sur la petite place du même nom, elle est liée à une histoire de sang et de pénitence : selon la tradition, un noble de la famille Misorro la fit construire au XVIIe siècle pour expier ses fautes. Ses initiales, dit-on, sont encore gravées dans la pierre.',
 "La chiesa e il convento di San Francesco (1543-48) sono considerati la prima testimonianza rinascimentale della Sardegna. Poco lontano, la chiesa del Pilar, del Seicento, ha invece un'aria tutta spagnola.":
  "L'église et le couvent de San Francesco (1543-48) sont considérés comme le premier témoignage de la Renaissance en Sardaigne. Non loin, l'église du Pilar, du XVIIe siècle, a un air tout espagnol.",
 'Piazza Gallura e il Palazzo Pes di Villamarina':
  'La piazza Gallura et le palais Pes di Villamarina',
 'La piazza del Municipio, dove un tempo sorgeva il convento delle Cappuccine, è il salotto della città. Vi si affaccia il palazzo settecentesco dei marchesi Pes di Villamarina, oggi sede della Curia e del Museum Templense, il museo diocesano.':
  "La place de la mairie, où se trouvait autrefois le couvent des Capucines, est le salon de la ville. S'y dresse le palais du XVIIIe siècle des marquis Pes di Villamarina, aujourd'hui siège de la Curie et du Museum Templense, le musée diocésain.",
 'La casa di Nino di Gallura':
  'La maison de Nino di Gallura',
 "Nella via che porta il suo nome, i resti di una residenza medievale che la tradizione attribuisce a Nino Visconti, giudice di Gallura nel Duecento e amico di Dante, che lo incontra nell'VIII canto del Purgatorio: «giudice Nin gentil».":
  "Dans la rue qui porte son nom, les vestiges d'une demeure médiévale que la tradition attribue à Nino Visconti, juge de Gallura au XIIIe siècle et ami de Dante, qui le rencontre au chant VIII du Purgatoire : « giudice Nin gentil ».",
 "Il piccolo, elegante teatro cittadino in stile liberty, costruito alla fine degli anni Venti. Sulla stessa piazza, nell'ex collegio degli Scolopi, il museo dedicato al tenore tempiese Bernardo De Muro (1881-1955), a ingresso libero.":
  "Le petit et élégant théâtre de la ville, de style Art nouveau, construit à la fin des années 1920. Sur la même place, dans l'ancien collège des Piaristes, le musée consacré au ténor né à Tempio Bernardo De Muro (1881-1955), en entrée libre.",
 "Dedicata a Fabrizio De André, che visse a lungo nella campagna di Tempio, alla tenuta dell'Agnata. L'installazione colorata della piazza è stata progettata insieme a Renzo Piano, suo amico.":
  "Dédiée au chanteur Fabrizio De André, qui vécut longtemps dans la campagne de Tempio, au domaine de l'Agnata. L'installation colorée de la place a été conçue avec son ami Renzo Piano.",
 'La stazione e le tele di Giuseppe Biasi':
  'La gare et les toiles de Giuseppe Biasi',
 "La stazione ferroviaria, costruita tra il 1929 e il 1931, è uno degli edifici più curiosi della città: nella sala d'aspetto, rivestita in legno, erano state collocate le tele di Giuseppe Biasi, il maggiore pittore sardo del Novecento, con scene di vita di paese. Da qui parte il Trenino Verde per Palau.":
  "La gare, construite entre 1929 et 1931, est l'un des bâtiments les plus curieux de la ville : sa salle d'attente lambrissée accueillait les toiles de Giuseppe Biasi, le plus grand peintre sarde du XXe siècle, avec des scènes de la vie de village. C'est d'ici que part le Trenino Verde pour Palau.",
 'Le Fonti di Rinaggiu e il Parco delle Rimembranze':
  'Les sources de Rinaggiu et le Parco delle Rimembranze',
 'In fondo al viale alberato di Fonte Nuova, una passeggiata di pochi minuti: le sorgenti di acqua oligominerale, note già in epoca romana, hanno reso Tempio famosa per le sue acque. Lungo la strada, il Parco delle Rimembranze: ogni leccio ricorda un tempiese caduto nella Grande Guerra.':
  "Au bout de l'allée arborée de Fonte Nuova, à quelques minutes à pied : ces sources d'eau faiblement minéralisée, connues dès l'époque romaine, ont rendu Tempio célèbre pour ses eaux. En chemin, le Parco delle Rimembranze, où chaque chêne vert rappelle un habitant de Tempio tombé pendant la Grande Guerre.",
 'Facciate in blocchi di pietra grigia e strade lastricate: per questo Tempio è la «Città di pietra». Al tramonto, con i lampioni accesi, la pietra prende un colore caldo. La Dimora stessa è un palazzetto di granito del 1930.':
  "Façades en blocs de pierre grise et rues pavées : voilà pourquoi Tempio est la « Ville de pierre ». Au coucher du soleil, quand les réverbères s'allument, la pierre prend une teinte chaude. La Dimora elle-même est une petite maison de granit de 1930.",
 'Il piatto simbolo della cucina gallurese: pane raffermo, formaggio e brodo di pecora, a strati e cotti al forno. Da assaggiare nei locali del centro con un bicchiere di Vermentino di Gallura.':
  'Le plat emblématique de la Gallura : pain rassis, fromage et bouillon de mouton, disposés en couches et cuits au four. À goûter dans les restaurants du centre avec un verre de Vermentino di Gallura.',
 'La storia e la ricetta →':
  "L'histoire et la recette (en italien) →",
 'A circa 2 km dalla città, lungo la statale per Palau, in mezzo a un bosco di sughere e lecci: è il nuraghe meglio conservato di Tempio, abitato tra il 1400 e il 900 a.C. Da metà aprile a ottobre, nella sala più grande, vive una colonia di minuscoli pipistrelli; dalla terrazza del bastione si abbraccia tutta la valle (ingresso a pagamento).':
  "À environ 2 km de la ville, sur la route de Palau, au milieu d'un bois de chênes-lièges et de chênes verts : le nuraghe le mieux conservé de Tempio, une tour de pierre de l'âge du bronze habitée entre 1400 et 900 av. J.-C. De mi-avril à octobre, une colonie de minuscules chauves-souris vit dans la plus grande salle ; depuis la terrasse du bastion, on embrasse toute la vallée (entrée payante).",
 "Alle spalle della città. La cima di Punta Balistreri arriva a 1.359 metri; il sentiero «la sommità», lungo 12 km, attraversa i boschi e il giardino del Pavari. D'estate, lungo il Rio Pisciaroni, ci sono le piscine naturali; d'inverno, a volte, la neve sulle creste.":
  'Juste derrière la ville. Le sommet, Punta Balistreri, atteint 1 359 mètres ; le sentier « la sommità », long de 12 km, traverse les bois et le jardin du Pavari. En été, le long du Rio Pisciaroni, il y a des piscines naturelles ; en hiver, parfois, de la neige sur les crêtes.',
 'Le spiagge del nord Sardegna sono in media a una cinquantina di chilometri: si raggiungono in giornata e la sera si torna al fresco della collina.':
  'Les plages du nord de la Sardaigne sont en moyenne à une cinquantaine de kilomètres : une excursion facile à la journée, et le soir on retrouve la fraîcheur des collines.',
 'A febbraio il Carnevale storico tempiese, con i carri allegorici e il processo a Re Giorgio, riempie le piazze del centro: ogni anno conta circa centomila presenze.':
  'En février, le carnaval historique de Tempio remplit les places de la vieille ville avec ses chars et le procès du roi Giorgio : chaque année, environ cent mille visiteurs.',
 'Dormire al Carnevale →':
  'Dormir pendant le carnaval →',
 "Dalla Dimora, in piazza Eleonora d'Arborea, si sale a piazza San Pietro: Cattedrale, Oratorio del Rosario e Santa Croce. Poi la chiesa del Purgatorio, la casa di Nino di Gallura e le vie lastricate fino a piazza Gallura.":
  "Depuis la Dimora, piazza Eleonora d'Arborea, on monte à la piazza San Pietro : la cathédrale, l'oratoire du Rosaire et Santa Croce. Puis l'église du Purgatorio, la maison de Nino di Gallura et les rues pavées jusqu'à la piazza Gallura.",
 'Teatro del Carmine e museo Bernardo De Muro, poi piazza Faber e la passeggiata nel viale di Fonte Nuova, tra i lecci del Parco delle Rimembranze, fino alle Fonti di Rinaggiu.':
  "Le Teatro del Carmine et le musée Bernardo De Muro, puis la piazza Faber et la promenade le long de l'allée de Fonte Nuova, parmi les chênes verts du Parco delle Rimembranze, jusqu'aux sources de Rinaggiu.",
 'Quando andare':
  'Quand partir',
 'Tempio non ha una sola stagione: ognuna ha la sua ragione per venire.':
  "Tempio n'a pas une seule saison : chacune a sa raison de venir.",
 'Inverno':
  'Hiver',
 'A dicembre le luci e il mercatino di Natale sul granito; a febbraio il Carnevale. Aria fresca di collina e sere da passare al caldo, con una tazza di tè.':
  "En décembre, les lumières et le marché de Noël sur le granit ; en février, le carnaval. L'air frais des collines et des soirées au chaud, avec une tasse de thé.",
 'Primavera':
  'Printemps',
 'La stagione migliore per camminare: le giornate si allungano, i sentieri del Limbara sono verdi e il centro è tranquillo, prima della folla estiva della costa.':
  "La meilleure saison pour marcher : les journées s'allongent, les sentiers du Limbara sont verts et la vieille ville est calme, avant l'affluence estivale sur la côte.",
 'Estate':
  'Été',
 'A 566 metri di quota, Tempio è più fresca della costa: di giorno il mare, la sera il centro. A metà luglio, il festival internazionale del folklore.':
  "À 566 mètres d'altitude, Tempio est plus fraîche que la côte : la mer le jour, la vieille ville le soir. À la mi-juillet, le festival international du folklore.",
 'Autunno':
  'Automne',
 "Giornate ancora miti, la vendemmia nelle vigne della Gallura e i boschi del Limbara senza caldo: il periodo più quieto dell'anno.":
  "Des journées encore douces, les vendanges dans les vignes de la Gallura et les bois du Limbara sans la chaleur : la période la plus paisible de l'année.",
 'Tempio in un weekend':
  'Tempio en un week-end (en italien)',
 'Cosa vedere a Tempio Pausania in un giorno?':
  'Que voir à Tempio Pausania en une journée ?',
 "La Cattedrale di San Pietro con l'Oratorio del Rosario e Santa Croce, la chiesa del Purgatorio, piazza Gallura, il Teatro del Carmine, piazza Faber e, nel pomeriggio, la passeggiata fino alle Fonti di Rinaggiu. Con l'auto, a pochi minuti, c'è anche il Nuraghe Majori.":
  "La cathédrale San Pietro avec l'oratoire du Rosaire et Santa Croce, l'église du Purgatorio, la piazza Gallura, le Teatro del Carmine, la piazza Faber et, l'après-midi, la promenade jusqu'aux sources de Rinaggiu. En voiture, le Nuraghe Majori est à quelques minutes.",
 'Quando andare a Tempio Pausania?':
  'Quand visiter Tempio Pausania ?',
 "In ogni stagione: a febbraio per il Carnevale, a dicembre per le luci di Natale, in primavera e in autunno per camminare sul Limbara. D'estate è una base più fresca della costa.":
  "En toute saison : en février pour le carnaval, en décembre pour les lumières de Noël, au printemps et en automne pour marcher sur le Limbara. En été, c'est une base plus fraîche que la côte.",
 'Sardegna Cultura — La stazione ferroviaria di Tempio':
  'Sardegna Cultura : la gare de Tempio',
 'FAI — Stazione di Tempio Pausania e Trenino Verde':
  'FAI : la gare de Tempio Pausania et le Trenino Verde',
})
T.update({
 'Cosa si mangia a Tempio Pausania?':
  'Que manger à Tempio Pausania ?',
 "La suppa cuata, il piatto simbolo della Gallura: pane raffermo, formaggio e brodo di pecora, a strati e cotti al forno. Da accompagnare con un bicchiere di Vermentino di Gallura; a Natale, i papassini con l'uva passa e le mandorle.":
  "La suppa cuata, le plat emblématique de la Gallura : pain rassis, fromage et bouillon de mouton, en couches et cuits au four. À accompagner d'un verre de Vermentino di Gallura ; à Noël, les papassini aux raisins secs et aux amandes.",
})
