"""TORRE Society — contenu français.

Reflète content.py clé pour clé. Les données qui ne dépendent pas de la langue
— adresse, téléphone, coordonnées — sont reprises de la version anglaise pour
qu'elles n'existent qu'à un seul endroit.
"""

import copy

from content import SITE as _SITE_EN

SITE = copy.deepcopy(_SITE_EN)
SITE.update({
    "lang": "fr",
    "locale": "fr_FR",
    "tagline": "Ouvrir les bonnes portes. Toujours à vos côtés.",
    "founder_role": "Fondateur",
    "whatsapp_message": "Bonjour, je souhaite contacter TORRE Society.",
    "region": "Provence-Alpes-Côte d'Azur",
    "areas": ["Nice", "Monaco", "Saint-Jean-Cap-Ferrat", "Villefranche-sur-Mer",
              "Beaulieu-sur-Mer", "Èze", "Cap d'Ail", "Cannes", "Antibes"],
})

BOILERPLATE = (
    "TORRE Society est un service d'introductions privées basé à Nice, sur la Côte "
    "d'Azur, animé par Alexandre Torre. Il met en relation acquéreurs, résidents et "
    "visiteurs avec les bonnes personnes en immobilier, horlogerie, événements et art "
    "de vivre, à Nice et à Monaco. Les introductions ne coûtent rien au client : TORRE "
    "Society est rémunéré par les professionnels qu'il présente, jamais par celui qui "
    "demande."
)

NAV = [
    ("Immobilier", "/realty/"),
    ("Horlogerie", "/watches/"),
    ("Événements", "/events/"),
    ("Art de vivre", "/lifestyle/"),
    ("La Société", "/society/"),
    ("Journal", "/journal/"),
    ("Contact", "/contact/"),
]

WORLDS = [
    {
        "slug": "realty",
        "index": "01",
        "label": "Résidences privées",
        "title": "Immobilier",
        "nav_title": "Immobilier",
        "short": "Architecture, résidences et lieux d'exception.",
        "image": "realty-villa.jpg",
        "alt": "Villa contemporaine à deux niveaux dans une lumière chaude au crépuscule, vue depuis sa pelouse.",
        "card_image": "realty-villa.jpg",
        "card_alt": "Villa contemporaine à deux niveaux dans une lumière chaude au crépuscule, vue depuis sa pelouse.",
        "meta_title": "Immobilier de prestige — Côte d'Azur et Monaco",
        "meta_description": (
            "Introductions privées à des villas et appartements à Nice, Monaco, "
            "Cap-Ferrat, Cannes et Antibes, y compris hors marché. Gratuit pour "
            "l'acquéreur — la commission est payée par le professionnel."
        ),
        "h1": "Immobilier",
        "intro": (
            "Architecture, résidences et lieux d'exception, présentés en privé. Sur "
            "cette côte, les biens qui valent le déplacement circulent souvent entre "
            "particuliers avant d'atteindre une annonce, et ce qui sépare une bonne "
            "adresse d'une mauvaise se voit rarement sur une photo."
        ),
        "body": [
            ("Comment cela fonctionne",
             "Cela commence par une conversation, pas par un portail. Nous écoutons ce "
             "que le cahier des charges ne dit pas — la vue qui compte, la rue qui ne "
             "convient pas, le calendrier qu'on ne peut pas bousculer — puis nous "
             "vous présentons à l'agent, au propriétaire ou au promoteur qui détient "
             "vraiment "
             "ce que vous décrivez."),
            ("Ce que cela vous coûte",
             "Rien. Quand une vente se conclut, la commission est payée par le côté "
             "professionnel. Vous n'êtes jamais facturé par nous, et vous ne signez "
             "aucun mandat avec nous."),
            ("Où",
             "Nice et Monaco d'abord, puis Villefranche, Saint-Jean-Cap-Ferrat, "
             "Beaulieu, Èze, Cap d'Ail, Cannes et Antibes. Vingt minutes de côte "
             "séparent des endroits qui n'ont rien en commun."),
            ("À qui cela s'adresse",
             "Aux acquéreurs qui arrivent de l'étranger et ont besoin qu'on leur lise "
             "le terrain, et aux résidents qui connaissent déjà la côte et veulent "
             "qu'on leur ouvre la porte discrètement."),
        ],
    },
    {
        "slug": "watches",
        "index": "02",
        "label": "Haute horlogerie",
        "title": "Horlogerie",
        "nav_title": "Horlogerie",
        "short": "Des garde-temps façonnés par la précision et l'héritage.",
        "image": "watches-chronograph.jpg",
        "alt": "Chronographe au poignet d'une main effleurant une eau dorée au coucher du soleil.",
        "card_image": "watches-chronograph.jpg",
        "card_alt": "Chronographe au poignet d'une main effleurant une eau dorée au coucher du soleil.",
        "meta_title": "Horlogerie de collection et contemporaine",
        "meta_description": (
            "Introductions discrètes à des marchands, collectionneurs et spécialistes "
            "à Nice et à Monaco. Gratuit pour le collectionneur — la commission est "
            "payée par le métier."
        ),
        "h1": "Horlogerie",
        "intro": (
            "Des garde-temps façonnés par la précision et l'héritage. Une montre porte "
            "davantage que l'exactitude : un point de vue, une histoire, et la confiance "
            "de n'être remarquée que par ceux qui regardent de près."
        ),
        "body": [
            ("Comment cela fonctionne",
             "Que vous cherchiez une pièce ou que vous en placiez une, le geste utile "
             "est le même : être mis face à quelqu'un de droit sur la provenance, "
             "l'état et le prix. Nous faisons l'introduction ; la conversation vous "
             "appartient."),
            ("Ce que cela vous coûte",
             "Rien. Le marchand ou la maison verse la commission quand une pièce change "
             "de mains. Vous n'êtes jamais facturé pour une introduction, ni pour un "
             "avis sur ce qu'on vous propose ailleurs."),
            ("Ce qui mérite d'être cherché",
             "Des pièces qui récompensent la patience, la provenance et un œil exercé, "
             "plutôt que des pièces qui ne récompensent que l'attention."),
            ("À qui cela s'adresse",
             "Aux collectionneurs qui achètent ou placent une pièce, et à quiconque "
             "préfère une conversation de confiance à dix échanges invérifiables."),
        ],
    },
    {
        "slug": "events",
        "index": "03",
        "label": "Réceptions",
        "title": "Événements",
        "nav_title": "Événements",
        "short": "Des moments mémorables, composés avec distinction.",
        "image": "events-fireworks.jpg",
        "alt": "Feu d'artifice au-dessus d'invités réunis sur les marches d'un jardin dominant un lac, de nuit.",
        "card_image": "events-fireworks.jpg",
        "card_alt": "Feu d'artifice au-dessus d'invités réunis sur les marches d'un jardin dominant un lac, de nuit.",
        "meta_title": "Événements privés à Nice et Monaco",
        "meta_description": (
            "Tables, salles et dîners privés à Nice et à Monaco — présentés aux "
            "personnes qui les tiennent. Gratuit pour l'hôte : la commission est "
            "payée par l'établissement."
        ),
        "h1": "Événements",
        "intro": (
            "Les soirées mémorables demandent très peu d'apparat : un menu réfléchi, "
            "une salle avec vue, une table réduite et la bonne conversation. Ce qu'il "
            "leur faut, c'est quelqu'un que la maison connaît déjà."
        ),
        "body": [
            ("Tables",
             "La table qui n'est pas disponible en ligne l'est généralement pour "
             "quelqu'un. Pour une soirée à Nice ou à Monaco, nous parlons aux personnes "
             "qui tiennent la salle plutôt qu'à une page de réservation."),
            ("Un dîner privé",
             "Quand vous voulez la salle entière, une terrasse, ou un bateau pour une "
             "soirée, le travail consiste à choisir le cadre et à traiter avec la "
             "maison. Nous faisons l'introduction et restons dans la conversation aussi "
             "longtemps que c'est utile."),
            ("Ce que cela vous coûte",
             "Rien pour l'introduction — le restaurant, l'hôtel ou l'établissement "
             "verse la commission. Ce que vous leur commandez ensuite, vous le réglez "
             "directement avec eux."),
            ("À qui cela s'adresse",
             "Aux hôtes qui veulent que la soirée soit retenue et non relatée, et à "
             "ceux qui arrivent sur la côte et préfèrent ne pas la négocier à "
             "distance."),
        ],
    },
    {
        "slug": "lifestyle",
        "index": "04",
        "label": "Lieux à connaître",
        "title": "Art de vivre",
        "nav_title": "Art de vivre",
        "short": "Art de vivre, voyage et expériences choisies.",
        "image": "lifestyle-dolce-vita.jpg",
        "alt": "Une main tenant un journal portant la mention La Dolce Vita au-dessus d'une mer calme.",
        "card_image": "lifestyle-dolce-vita.jpg",
        "card_alt": "Une main tenant un journal portant la mention La Dolce Vita au-dessus d'une mer calme.",
        "meta_title": "Art de vivre et voyage sur la Côte d'Azur",
        "meta_description": (
            "Adresses, itinéraires et bon moment sur la Côte d'Azur, recommandés en "
            "privé par Alexandre Torre — de Nice à Monaco et les villages entre les "
            "deux."
        ),
        "h1": "Art de vivre",
        "intro": (
            "Art de vivre, voyage et expériences choisies. Les lieux qui méritent "
            "d'être connus sont rarement les plus bruyants : ils se trouvent dans le "
            "détail, et le plus souvent dans le moment choisi."
        ),
        "body": [
            ("Adresses",
             "Une vue qui change au crépuscule, un hôte qui se souvient, une route "
             "prise pour le plaisir du détour. Ce sont les endroits où nous envoyons "
             "les gens, et ceux où nous retournons nous-mêmes."),
            ("Le bon moment",
             "Sur cette côte, l'essentiel du bon conseil tient au quand, pas au où. Le "
             "même restaurant en février et en août, ce sont deux endroits différents. "
             "La même route à huit heures et à onze heures, ce sont deux trajets "
             "différents."),
            ("Bien arriver",
             "Une voiture, un chauffeur, une place au port, une table gardée pour la "
             "semaine — l'introduction se fait auprès de la personne qui s'en occupe, "
             "pas auprès d'un standard."),
            ("Ce que cela vous coûte",
             "Rien. Quand une recommandation devient une réservation, c'est la maison "
             "qui nous rémunère. Quand elle reste une recommandation, c'est simplement "
             "ce que nous dirions à un ami."),
        ],
    },
]

SEASONS = [
    {"index": "01", "label": "Printemps", "title": "La côte se réveille",
     "image": "season-spring-terrace.jpg",
     "alt": "Terrasse de pierre à mosaïque de galets, pins parasols et mer calme en contrebas.",
     "copy": "Mars appartient aux jardins et à personne d'autre. Le calendrier ne se "
             "remplit qu'à la fin : Cannes dans la seconde quinzaine de mai, le Grand "
             "Prix de Monaco le week-end suivant. Les tarifs et la circulation suivent."},
    {"index": "02", "label": "Été", "title": "La longue saison",
     "image": "season-summer-monaco.jpg",
     "alt": "Monaco vu d'en haut : le port Hercule, ses yachts et le rocher en plein jour.",
     "copy": "Le Nice Jazz Festival fin juillet, les feux d'artifice au-dessus des "
             "baies, et le bord de mer à l'arrêt dès midi. Ceux qui vivent ici bougent "
             "tôt et tard, et laissent le milieu de la journée au mois d'août."},
    {"index": "03", "label": "Automne", "title": "Les mois les mieux gardés",
     "image": "season-autumn-yachts.jpg",
     "alt": "Étraves de yachts amarrés côte à côte dans le port Hercule, à Monaco.",
     "copy": "Le Monaco Yacht Show ouvre fin septembre, les vignes de Bellet au-dessus "
             "de Nice se vendangent les mêmes semaines, et la mer reste chaude jusqu'en "
             "octobre. Pour visiter un bien correctement, il n'y a pas meilleure saison."},
    {"index": "04", "label": "Hiver", "title": "La côte sans la foule",
     "image": "season-winter-menton.jpg",
     "alt": "Char entièrement construit en citrons et en oranges à la Fête du Citron de Menton.",
     "copy": "Le Rallye Monte-Carlo ouvre janvier. Le Carnaval de Nice et la Fête du "
             "Citron à Menton occupent février. Et Isola 2000 et Auron sont à une heure "
             "et demie du bord de mer — ski le matin, dîner sur la côte."},
]

JOURNAL = [
    {
        "slug": "a-morning-on-the-riviera",
        "category": "Côte d'Azur",
        "title": "Un matin sur la Côte d'Azur",
        "excerpt": "La côte avant la foule : le café, l'air salé et l'intelligence "
                   "tranquille d'un départ matinal.",
        "image": "journal-nice-dawn-beach.jpg",
        "alt": "Des mouettes sur les galets à Nice, la baie des Anges encore grise au petit matin.",
        "date": "2026-03-18",
        "meta_description": "La Côte d'Azur avant la foule — pourquoi les premières "
                            "heures révèlent un littoral plus intime, par TORRE Society "
                            "à Nice.",
        "body": [
            "Il y a une clarté particulière sur la Côte d'Azur avant que la journée ne "
            "prenne de la vitesse. De la première lumière sur l'eau à une table gardée "
            "pour ceux qui savent arriver tôt, le matin révèle un littoral plus intime "
            "— fait de gestes, de rituels et de temps bien employé.",
            "## Les heures qui appartiennent aux habitants",
            "Entre six et neuf heures, la côte est au plus juste. La promenade des "
            "Anglais appartient aux nageurs et aux coureurs plutôt qu'aux visiteurs. Le "
            "marché du cours Saleya s'installe encore, les cageots s'ouvrent sur la "
            "pierre. Les cafés servent ceux qui vivent ici, qui commandent sans regarder "
            "la carte et lisent un journal plutôt qu'un téléphone.",
            "À onze heures le registre a changé. Rien n'en souffre, mais la côte a pris "
            "son visage public, et la qualité particulière des premières heures — sans "
            "hâte, un peu privée — a disparu jusqu'au lendemain.",
            "## Ce que fait la lumière",
            "La Méditerranée se lit différemment avant que le soleil ne soit haut. L'eau "
            "retient plus de gris et moins de bleu de carte postale, les collines "
            "derrière Nice gardent leur ombre, et les immeubles du front de mer montrent "
            "leur âge d'une façon que midi efface.",
            "C'est la raison pour laquelle nous suggérons de visiter un bien tôt chaque "
            "fois que le choix existe. Une terrasse magnifique à dix-huit heures peut "
            "faire face à un mur d'ombre à neuf heures, et une rue calme un dimanche de "
            "visite peut porter la circulation dès sept heures un mardi. La lumière et "
            "le bruit à l'heure où vous y vivrez réellement en disent plus que n'importe "
            "quelle description.",
            "## Où la côte se réveille différemment",
            "Nice se réveille en ville qui travaille : livraisons rue Masséna, marché aux "
            "fleurs qui s'assemble, tramways déjà pleins. Villefranche-sur-Mer ne se "
            "réveille presque pas — la rade retient la lumière et le village reste "
            "silencieux jusqu'aux premiers bateaux. Menton, plus à l'est, garde le rythme "
            "le plus lent de toute la côte, et ses jardins sont à leur meilleur avant la "
            "chaleur.",
            "Monaco fait exception. La principauté est affairée tôt, parce qu'on y "
            "travaille, et le port à huit heures a plus de détermination qu'à toute autre "
            "heure.",
            "## Une note pratique sur la saison",
            "De novembre à mars, le matin est le meilleur moment de la journée et souvent "
            "le seul autour duquel il vaille la peine de s'organiser : lumière basse, air "
            "clair, et une côte qui appartient à ceux qui y vivent. En juillet et août "
            "c'est l'inverse : le matin est le seul moment confortable, et à onze heures "
            "la décision est prise pour vous.",
            "Le printemps est l'exception qui justifie toute la côte. Entre fin mars et "
            "début juin, les matins sont assez doux pour nager et assez calmes pour "
            "penser, et cette combinaison dure peut-être dix semaines.",
            "## Pourquoi cela compte pour nous",
            "Une bonne introduction suit le même principe. Elle a lieu avant que la "
            "journée ne devienne bruyante, entre des personnes qui ont le temps de se "
            "parler, et elle vaut généralement davantage que celle arrangée dans "
            "l'urgence. La côte l'enseigne, à qui se lève assez tôt pour le remarquer.",
        ],
    },
    {
        "slug": "places-worth-knowing",
        "category": "Lieux",
        "title": "Des lieux à connaître",
        "excerpt": "Un guide réfléchi des salles, des routes et des adresses où l'on "
                   "revient.",
        "image": "journal-eze-rooftops.jpg",
        "alt": "Les toits de tuiles du village perché d'Èze au-dessus de la Méditerranée.",
        "date": "2026-04-02",
        "meta_description": "Salles, routes et adresses de la Côte d'Azur où l'on revient "
                            "— un guide réfléchi de TORRE Society, à Nice et Monaco.",
        "body": [
            "Les lieux qui méritent d'être connus sont rarement les plus bruyants. Ils se "
            "trouvent dans le détail : une vue qui change au crépuscule, un hôte qui se "
            "souvient, une route prise pour le plaisir du détour. Ce sont les adresses où "
            "TORRE Society revient.",
            "## Ce qui fait tenir une adresse",
            "Une bonne adresse n'est pas un secret pour le plaisir d'en être un. C'est "
            "simplement un lieu qui a décidé de ce qu'il était et qui n'a aucune envie "
            "d'être tout pour tout le monde. La carte est courte. La salle a un point de "
            "vue. Quelqu'un a pris une décision sur l'éclairage et s'y tient depuis des "
            "années.",
            "Ces lieux se reconnaissent une fois qu'on en connaît les signes. Ils sont "
            "rarement les plus photographiés. Ils sont pleins un mardi plutôt que "
            "seulement un samedi. Et ils ne sont presque jamais recommandés par quelqu'un "
            "qui a un intérêt à la recommandation.",
            "## L'épreuve de la deuxième visite",
            "N'importe quel lieu peut impressionner une fois. La question est ce qui se "
            "passe la deuxième, quand la nouveauté est retombée et qu'on remarque la "
            "façon dont le personnel se parle, si la table qu'on aimait est toujours la "
            "bonne table, et si l'endroit a changé quoi que ce soit pour courir après une "
            "mode.",
            "Les adresses qui passent cette épreuve sont celles qu'il vaut la peine de "
            "transmettre. Ce sont aussi, presque sans exception, celles où quelqu'un fait "
            "le même métier depuis longtemps.",
            "## Quatre sortes d'adresses",
            "Il est utile de les distinguer. Il y a le lieu pour un déjeuner de travail, "
            "où il faut une table où l'on s'entend et une cuisine qui comprend le timing. "
            "Il y a le lieu pour une soirée qui compte, où la salle fait la moitié du "
            "travail. Il y a le lieu où l'on va seul, généralement petit et près de chez "
            "soi. Et il y a le lieu où l'on emmène des gens de passage, qui doit être bon "
            "sans avoir besoin d'être expliqué.",
            "Très peu d'adresses en réussissent plus d'une, et celles qui prétendent les "
            "réussir toutes les quatre n'en réussissent généralement aucune.",
            "## Ce qui change une adresse, et ce qui ne la change pas",
            "Un changement de chef est surmontable. Un changement de propriétaire ne l'est "
            "généralement pas. Le caractère d'une salle vient de celui qui a décidé ce "
            "qu'elle devait être, et quand cette personne part, le lieu dérive en moins "
            "d'un an — la carte s'allonge, l'éclairage monte, la musique aussi.",
            "La rénovation est l'autre signal. Une salle rafraîchie tous les trois ans "
            "n'a en général aucun point de vue particulier. Les meilleures paraissent "
            "légèrement datées, parce qu'elles ont arrêté quelque chose et s'y sont tenues.",
            "## Pourquoi nous gardons une liste courte",
            "Il serait facile de publier cinquante recommandations. Ce serait aussi "
            "inutile. Une liste assez longue pour couvrir toutes les occasions est une "
            "liste à laquelle personne ne se fie, parce qu'elle n'a manifestement été "
            "filtrée par personne ayant une réputation à perdre.",
            "Nous préférons envoyer trois personnes à la bonne table plutôt que trente à "
            "une table à la mode. Cette retenue est toute la valeur de l'exercice : une "
            "recommandation ne vaut quelque chose que si celui qui la donne a dit non à "
            "la plupart des autres.",
        ],
    },
    {
        "slug": "from-nice-to-monaco",
        "category": "Côte d'Azur",
        "title": "De Nice à Monaco",
        "excerpt": "Une courte distance, plusieurs mondes, et la meilleure façon de "
                   "passer de l'un à l'autre.",
        "image": "journal-coast-road-nice.jpg",
        "alt": "La route du littoral qui quitte Nice vers l'est, au ras de la mer sous la colline du Château.",
        "date": "2026-05-14",
        "meta_description": "La route de Nice à Monaco : les transitions, les haltes et "
                            "les points de vue qui font du trajet une part de la "
                            "destination.",
        "body": [
            "Des vieilles rues de Nice aux lumières du port de Monaco, la côte change de "
            "ton tous les quelques kilomètres. Le plaisir tient aux transitions — les "
            "routes, les haltes et les points de vue discrets qui font du trajet une part "
            "de la destination.",
            "## Trois routes, trois journées différentes",
            "Trente minutes séparent les deux villes par un matin dégagé, et la route "
            "choisie change entièrement le trajet.",
            "La Basse Corniche épouse l'eau par Villefranche-sur-Mer et Beaulieu. C'est "
            "la plus lente et la plus belle, et l'été la plus encombrée. La Moyenne "
            "Corniche grimpe et offre la vue que l'on imagine quand on pense à cette "
            "côte, en passant sous Èze. La Grande Corniche court plus haut encore, le "
            "long de l'ancienne voie romaine, et s'adresse à qui n'est pas pressé et veut "
            "voir toute la baie d'un coup.",
            "L'autoroute existe et prend vingt minutes. C'est le bon choix exactement une "
            "fois : quand on est en retard.",
            "## Ce qui se trouve entre les deux",
            "Le trajet entre les deux villes n'est pas un vide à traverser. "
            "Saint-Jean-Cap-Ferrat, sur sa presqu'île, est calme d'une façon que les "
            "communes voisines ne sont pas. Èze est perché et théâtral. Cap-d'Ail est le "
            "moins connu des trois et le plus résidentiel.",
            "Chacun répond différemment à la question de ce que devrait être la vie sur "
            "cette côte, et les distances sont assez courtes pour que le choix porte "
            "vraiment sur le caractère plutôt que sur la commodité.",
            "## Villefranche, Beaulieu, Saint-Jean",
            "Ces trois communes tiennent dans quelques kilomètres et ne pourraient pas "
            "être plus différentes. Villefranche-sur-Mer possède l'une des rades "
            "naturelles les plus profondes de Méditerranée et une vieille ville qui n'a "
            "presque pas changé. Beaulieu-sur-Mer est plus plate, plus calme et plus "
            "résidentielle, avec une tenue Belle Époque que les autres n'ont pas. "
            "Saint-Jean-Cap-Ferrat occupe sa propre presqu'île et reste, de loin, la plus "
            "privée des trois.",
            "Qui hésite sur l'endroit où s'installer sur cette portion devrait passer une "
            "journée entière dans chacune. Sur le papier ce sont des voisines ; dans les "
            "faits elles attirent des gens complètement différents.",
            "## Choisir son heure",
            "Partez de Nice avant huit heures et la Basse Corniche est à vous. Partez à "
            "dix-huit heures en juillet et vous passerez quarante minutes à regarder la "
            "voiture devant vous.",
            "À Monaco même, le détail pratique dont personne ne parle est le "
            "stationnement. Les parkings publics sont excellents, bien signalés et "
            "beaucoup plus simples que d'espérer une place en surface. Choisir le bon "
            "selon sa destination réelle fait gagner plus de temps que n'importe quelle "
            "décision d'itinéraire.",
            "## Arriver de plus loin",
            "L'aéroport de Nice se trouve à l'extrémité ouest de la baie, ce qui le rend "
            "singulièrement pratique : quinze minutes pour Nice, trente pour Monaco hors "
            "heures de pointe. Le transfert en hélicoptère vers Monaco dure sept minutes "
            "et constitue la seule partie du trajet réellement plus rapide que la voiture.",
            "Le train est l'option sous-estimée. Il longe l'eau, dessert Villefranche, "
            "Beaulieu, Èze et Cap-d'Ail, coûte quelques euros et échappe aux "
            "embouteillages qui définissent les après-midis d'été. Pour une journée à "
            "Monaco sans voiture, c'est simplement la bonne réponse.",
            "## Le sens du trajet",
            "On décrit souvent Nice et Monaco comme proches, ce qui est vrai en "
            "kilomètres et trompeur à tout autre égard. L'une est une ville qui a sa "
            "propre vie de travail ; l'autre une principauté de deux kilomètres carrés où "
            "presque tout est délibéré.",
            "Circuler régulièrement entre les deux est ce qui apprend laquelle convient à "
            "quelle occasion — et les routes intermédiaires, prises lentement, sont "
            "l'endroit où cette compréhension se forme.",
        ],
    },
    {
        "slug": "the-watch",
        "category": "Horlogerie",
        "title": "La montre",
        "excerpt": "Pourquoi la bonne montre est moins une déclaration qu'un relevé "
                   "discret du temps.",
        "image": "journal-vintage-watch.jpg",
        "alt": "Une montre ancienne en or sur bracelet cuir, portée au poignet dans une lumière rasante.",
        "date": "2026-06-09",
        "meta_description": "Provenance, patience et œil exercé — la façon dont TORRE "
                            "Society aborde les garde-temps de collection entre Nice, "
                            "Monaco, Genève et Dubaï.",
        "body": [
            "Une montre porte davantage que la précision. Elle porte un point de vue, une "
            "histoire et la confiance de n'être remarquée que par ceux qui regardent de "
            "près. Nous considérons les pièces qui récompensent la patience, la "
            "provenance et un œil exercé.",
            "## La provenance fait l'essentiel de la valeur",
            "Deux références identiques peuvent valoir très différemment, et l'écart "
            "n'est presque jamais mécanique. Il tient aux papiers, à l'historique "
            "d'entretien, à l'originalité du cadran et des aiguilles, et à la traçabilité "
            "de la pièce.",
            "Une montre avec ses papiers d'origine, un carnet d'entretien documenté et un "
            "boîtier non repoli est une proposition différente du même modèle sans rien "
            "de tout cela, aussi semblables paraissent-ils sur une table. Les "
            "collectionneurs qui ont commis des erreurs coûteuses deviennent ensuite très "
            "attentifs aux documents.",
            "## L'état, et les dégâts de la sur-restauration",
            "L'envie de rendre une montre ancienne comme neuve est l'erreur la plus "
            "répandue et la plus coûteuse de la collection. Un boîtier fortement repoli "
            "perd ses lignes d'origine, et ces lignes ne reviennent pas. Une pièce "
            "recadranée perd l'essentiel de son intérêt pour un acheteur sérieux.",
            "Une usure honnête n'est pas un défaut. Un boîtier qui a gardé ses arêtes, un "
            "cadran qui a vieilli uniformément, un mouvement entretenu par quelqu'un de "
            "compétent et documenté : voilà ce qui tient. Le marché a constamment "
            "récompensé la retenue plutôt que la remise à neuf.",
            "## Le cercle compte plus que l'annonce",
            "Entre Nice, Monaco, Genève et Dubaï, le monde de la collection est assez "
            "restreint pour que la réputation circule plus vite que n'importe quelle "
            "annonce. Les pièces qui changent le mieux de mains ne parviennent presque "
            "jamais à une annonce publique ; elles circulent entre gens qui se "
            "connaissent déjà.",
            "C'est un avantage quand on est présenté et un vrai désavantage quand on ne "
            "l'est pas. C'est aussi pourquoi la première question à poser sur une pièce "
            "n'est pas son prix mais qui la vend, et pourquoi.",
            "## Ce que devrait être une première pièce sérieuse",
            "Le conseil qui tient est peu glorieux : acheter ce que l'on portera chaque "
            "semaine plutôt que ce que l'on photographiera une fois. Cela signifie "
            "généralement un diamètre adapté à son poignet plutôt qu'à la mode du moment, "
            "une matière de boîtier dont on ne s'inquiétera pas, et une complication dont "
            "on se servira réellement.",
            "Les guichets de date servent. Les chronographes, pour l'essentiel, non. Les "
            "quantièmes perpétuels sont des objets magnifiques et un engagement "
            "d'entretien qu'il faut prendre en connaissance de cause.",
            "## L'entretien, et à qui le confier",
            "Une montre mécanique portée régulièrement demande une attention tous les "
            "cinq à sept ans, et le choix de l'horloger compte autant que celui de la "
            "pièce. Un service en manufacture est complet et remplacera souvent des "
            "composants par principe — ce qui est juste pour une montre moderne et peut "
            "être dommageable pour une pièce ancienne, où l'originalité fait l'essentiel "
            "de la valeur.",
            "Pour tout ce qui a de l'âge, un spécialiste indépendant qui entretient "
            "plutôt qu'il ne renouvelle est généralement la meilleure voie. Demandez ce "
            "qu'il compte remplacer avant qu'il n'ouvre le boîtier, pas après.",
            "## Où se situe réellement le marché",
            "Genève reste le centre de gravité des ventes aux enchères, Dubaï est devenu "
            "le marché secondaire le plus rapide, et la Côte d'Azur se tient entre les "
            "deux — non pas une place de négoce, mais un endroit où un très grand nombre "
            "de pièces intéressantes sont détenues et circulent parfois discrètement "
            "entre voisins.",
            "Cette dernière catégorie n'apparaît dans aucun registre public, et c'est "
            "précisément pourquoi il vaut la peine d'être connu de ceux qui la détiennent.",
            "## Acheter lentement",
            "La bonne pièce est généralement celle à laquelle on cesse de penser une fois "
            "achetée. La mauvaise se signale dans le mois, le plus souvent parce qu'elle "
            "a été achetée pour être vue plutôt que pour être portée.",
            "La patience est toute la discipline. Les pièces qui récompensent un œil "
            "exercé ne sont pas rares dans l'absolu — elles le sont à un instant donné, "
            "ce qui est un autre problème, et que l'attente résout.",
        ],
    },
    {
        "slug": "private-dinner-monaco",
        "category": "Événements",
        "title": "Dîner privé — Monaco",
        "excerpt": "Une soirée construite autour de la table, de la vue et de ceux qui "
                   "sont invités à la partager.",
        "image": "journal-dinner-table.jpg",
        "alt": "Une grande table dressée pour douze dans une salle privée aux murs de pierre, éclairée à la bougie.",
        "date": "2026-07-21",
        "meta_description": "Comment se construit un dîner privé à Monaco — la table, la "
                            "vue et les personnes invitées à la partager.",
        "body": [
            "Certaines soirées demandent très peu d'apparat. Un menu réfléchi, une salle "
            "avec vue, une table réduite et la bonne conversation suffisent. À Monaco, "
            "les dîners dont on se souvient sont souvent ceux qui semblent découverts "
            "plutôt qu'annoncés.",
            "## Douze est généralement le bon nombre",
            "Au-delà de douze, un dîner devient un événement. La table se scinde en "
            "conversations séparées, l'hôte passe la soirée à circuler entre elles, et "
            "personne ne repart en ayant vraiment parlé à plus de trois personnes.",
            "Entre huit et douze, une conversation peut encore tenir toute la table quand "
            "il le faut et se diviser quand il ne le faut plus. Cette souplesse est tout "
            "l'enjeu. C'est aussi pourquoi une salle plus petite vaut généralement mieux "
            "qu'une salle plus imposante.",
            "## Le travail a lieu avant que quiconque n'arrive",
            "Une bonne soirée paraît sans effort parce que les décisions ont été prises "
            "plusieurs jours plus tôt : qui est placé à côté de qui, combien de temps "
            "entre les plats, à quel moment la salle se calme, à quelle heure le premier "
            "invité peut partir sans que cela paraisse tôt.",
            "Le placement est la part la plus souvent laissée au hasard et celle qui "
            "détermine le plus le déroulement. Deux personnes qui devraient se rencontrer, "
            "placées aux extrémités d'une longue table, ne se rencontreront pas. Le rôle "
            "de l'hôte est de rendre cette erreur impossible.",
            "## Monaco en particulier",
            "La principauté est petite, ce qui joue dans les deux sens. Tout est à dix "
            "minutes, la logistique est donc simple et personne n'arrive contrarié. Mais "
            "les cercles se recoupent largement, et une soirée composée sans soin mettra "
            "les deux mauvaises personnes à la même table.",
            "La saison compte ici plus que presque partout ailleurs. Fin mai, c'est une "
            "tout autre ville, et un dîner prévu cette semaine-là se prépare des mois à "
            "l'avance ou ne se fait pas.",
            "## Choisir la salle",
            "Un salon privé dans un restaurant vous donne une cuisine déjà au bon niveau "
            "et vous décharge de la logistique. Une résidence privée vous donne la "
            "maîtrise de tout et exige que vous organisiez tout. Une terrasse vous donne "
            "la vue et vous rend dépendant de la météo, ce qui impose une solution de "
            "repli décidée à l'avance, pas le jour même.",
            "La principauté offre les trois à dix minutes les unes des autres, ce qui "
            "fait que le choix porte réellement sur la soirée souhaitée plutôt que sur ce "
            "qui est disponible.",
            "## La saison décide plus que vous",
            "Fin mai, pendant le Grand Prix, Monaco est effectivement une autre ville : "
            "les salles sont engagées un an à l'avance, les déplacements sont contraints, "
            "et ce qui n'a pas été réservé très tôt n'aura pas lieu. Le salon nautique de "
            "septembre fonctionne de même, à une échelle moindre.",
            "Janvier et février sont l'inverse — calmes, relativement simples, et le "
            "moment où les meilleures salles sont réellement accessibles à qui ne "
            "planifie pas douze mois à l'avance. Pour un dîner qui compte et qui n'est "
            "lié à aucun événement, l'hiver est la réponse sous-estimée.",
            "## Ce que les invités remarquent sans le nommer",
            "La température. Si la table est à la bonne dimension pour le nombre de "
            "convives, ou si deux d'entre eux sont isolés dans un coin. Le temps d'attente "
            "avant le premier verre. S'il a fallu demander deux fois de l'eau.",
            "Rien de tout cela n'apparaît dans le souvenir que l'on garde de la soirée, et "
            "tout cela détermine si ce souvenir est bon.",
            "## La retenue se lit comme de l'assurance",
            "La tentation, avec un dîner privé, est d'ajouter — plus de plats, plus de "
            "fleurs, plus de discours. Les soirées dont on se souvient sont plutôt celles "
            "auxquelles on a retiré des choses.",
            "Un menu court exécuté avec précision. Un vin dont on parle plutôt que six qui "
            "passent inaperçus. Une lumière assez basse pour que la salle se referme. Et "
            "aucun programme, parce que le meilleur moment de la soirée est toujours celui "
            "qui n'était pas prévu.",
        ],
    },
    {
        "slug": "a-place-to-return-to",
        "category": "Art de vivre",
        "title": "Un lieu où revenir",
        "excerpt": "Le luxe le plus rare est une adresse qui semble familière dès la "
                   "première visite.",
        "image": "journal-menton-dusk.jpg",
        "alt": "La vieille ville de Menton au-dessus de sa baie, dans la dernière lumière du jour.",
        "date": "2026-09-03",
        "meta_description": "Le luxe le plus rare est une adresse qui semble familière dès "
                            "la première visite — sur le fait de revenir, et pourquoi cela "
                            "compte plus que la nouveauté.",
        "body": [
            "Revenir, c'est reconnaître ce qui compte. La lumière à une certaine heure, "
            "l'accueil qui ne devient jamais routine, le sentiment que le lieu vous a "
            "gardé une petite place. TORRE Society est bâti autour de ces relations rares.",
            "## La différence entre le nouveau et le connu",
            "Une première visite est surtout de l'observation. On lit la salle, on "
            "comprend comment elle fonctionne, on décide si elle nous plaît. Une dixième "
            "visite est tout autre chose : on sait déjà où s'asseoir, et l'attention que "
            "l'on consacrait au lieu est disponible pour les gens qui nous accompagnent.",
            "Ce basculement est le vrai luxe. La nouveauté s'achète facilement et coûte "
            "moins cher chaque année. La familiarité ne s'achète pas du tout — elle ne "
            "peut que s'accumuler.",
            "## Pourquoi revenir est sous-estimé",
            "Il existe une pression, sur cette côte en particulier, à toujours être "
            "ailleurs. La dernière ouverture, l'adresse dont personne n'a encore parlé. "
            "Cela fait de bonnes conversations et une vie mince.",
            "Ceux qui semblent le plus chez eux ici ne sont presque jamais ceux qui ont la "
            "plus longue liste. Ce sont ceux qui ont une liste courte, tenue depuis des "
            "années, où on les reconnaît en arrivant et où le personnel a vu grandir leurs "
            "enfants.",
            "## La reconnaissance ne s'achète pas",
            "Il existe une version de l'hospitalité que l'argent obtient de façon fiable : "
            "le surclassement, la meilleure table, la bouteille offerte. C'est agréable et "
            "c'est transactionnel, et les deux parties le savent.",
            "Il en existe une autre qu'aucune dépense ne produit lors d'une première "
            "visite — être reconnu, qu'on vous demande des nouvelles de quelque chose que "
            "vous aviez mentionné la fois précédente, qu'on vous donne la table que vous "
            "préférez sans avoir à la demander. Cela ne vient que d'être revenu, et "
            "d'avoir valu la peine d'être retenu.",
            "## Ce que cela demande",
            "Être un habitué quelque part n'est pas un statut que confère la dépense. "
            "Cela se gagne en venant, en se comportant de façon constante, et en traitant "
            "ceux qui y travaillent comme des personnes. Cela prend des années et aucune "
            "somme ne raccourcit le délai.",
            "Il en va de même d'un bien. Une maison devient un foyer à peu près au rythme "
            "qu'on lui laisse, c'est-à-dire plus lentement qu'on ne l'imagine, et cela a "
            "très peu à voir avec ce qu'on y a dépensé.",
            "## Constituer la liste courte",
            "La liste de la plupart des gens est plus longue qu'elle ne devrait et moins "
            "profonde qu'ils ne le croient. L'exercice utile consiste à nommer les cinq "
            "lieux où l'on est réellement connu, et à être honnête sur le nombre qui "
            "qualifie.",
            "Si la réponse est un ou deux, c'est normal. L'allonger est un travail lent : "
            "choisir un lieu que l'on aime vraiment, y aller assez souvent pour que son "
            "visage s'enregistre, et résister à l'envie d'essayer autre chose. La "
            "profondeur l'emporte sur l'étendue, et il faut compter deux ans.",
            "## La même logique vaut pour un bien",
            "Les clients les plus satisfaits de leur maison ici sont, presque sans "
            "exception, ceux qui avaient passé du temps dans le secteur avant d'acheter — "
            "qui connaissaient la rue en février autant qu'en août, et qui avaient déjà "
            "trouvé le boulanger et le garage avant d'avoir les clés.",
            "Ceux qui le regrettent ont acheté une vue. Une vue est merveilleuse et ce "
            "n'est pas une raison d'habiter quelque part.",
            "## Notre façon de travailler",
            "L'essentiel de ce que nous faisons relève de la fidélité au sens strict : les "
            "mêmes personnes, sur des années, dans des contextes différents. Quelqu'un "
            "présenté pour un bien revient pour une montre, puis pour une soirée, puis "
            "pour un ami qui s'installe.",
            "Un réseau n'est pas une liste de contacts. C'est une liste courte de "
            "personnes qui décrocheraient si vous appeliez — et cette liste se construit "
            "exactement comme une bonne adresse, en revenant.",
        ],
    },
]

FAQ = [
    ("Qu'est-ce que TORRE Society ?",
     "TORRE Society est un service d'introductions privées basé à Nice, sur la Côte "
     "d'Azur, animé par Alexandre Torre. Il met en relation acquéreurs, résidents et "
     "visiteurs avec les bonnes personnes dans quatre domaines : immobilier, "
     "horlogerie, événements et art de vivre."),
    ("Qu'est-ce que cela me coûte ?",
     "Rien. Vous n'êtes jamais facturé, vous ne signez aucun mandat et il n'y a pas "
     "d'adhésion. Poser une question ne coûte rien et n'engage à rien."),
    ("Comment TORRE Society est-il rémunéré ?",
     "Par les professionnels, pas par le client. Quand une introduction aboutit à une "
     "vente, à une réservation ou à une pièce qui change de mains, l'agence, le "
     "marchand, l'hôtel ou la maison verse une commission. C'est tout le modèle."),
    ("Où TORRE Society intervient-il ?",
     "Nice et Monaco d'abord, puis les villages entre les deux — Villefranche-sur-Mer, "
     "Saint-Jean-Cap-Ferrat, Beaulieu-sur-Mer, Èze et Cap d'Ail — et vers l'ouest "
     "jusqu'à Cannes et Antibes."),
    ("Qui dirige TORRE Society ?",
     "Alexandre Torre est le fondateur de TORRE Society, et il est de cette côte. On "
     "peut le joindre directement par courriel à " + SITE["email"] + " ou par "
     "téléphone au " + SITE["phone_display"] + "."),
    ("Quels sont les quatre univers de TORRE Society ?",
     "L'immobilier couvre l'architecture, les résidences et les lieux d'exception. "
     "L'horlogerie couvre les garde-temps et ceux qui en font commerce. Les événements "
     "couvrent les tables, les salles et les dîners privés. L'art de vivre couvre les "
     "adresses, les itinéraires et le moment qui fait la différence."),
    ("Comment obtenir une introduction ?",
     "Écrivez par le formulaire de contact, envoyez un courriel à " + SITE["email"] +
     ", ou un message sur WhatsApp. Dites ce que vous cherchez et à peu près quand. "
     "Chaque demande reçoit une réponse personnelle, généralement sous un jour ouvré."),
    ("TORRE Society est-il une agence immobilière ?",
     "Non. TORRE Society présente des personnes plutôt qu'il ne détient des mandats ou "
     "des annonces. Il met les gens en face des agences, des propriétaires et des "
     "marchands qui détiennent ce qu'ils cherchent, y compris des biens qui ne sont "
     "jamais rendus publics."),
]


LEGAL_PAGES = [
    {
        "slug": "privacy",
        "title": "Politique de confidentialité",
        "meta_description": "Comment TORRE Society collecte, utilise et protège les "
                            "données personnelles transmises par ce site.",
        "sections": [
            ("Qui nous sommes",
             "Ce site est édité par TORRE Society, Nice, France. Le responsable du "
             "traitement est Alexandre Torre, joignable à " + SITE["email"] + "."),
            ("Ce que nous collectons",
             "Nous ne collectons que ce que vous nous transmettez via le formulaire de "
             "contact : nom, adresse électronique, objet et message. Nous n'utilisons "
             "aucun cookie publicitaire et ne vendons ni ne partageons vos données à des "
             "fins de prospection."),
            ("Pourquoi nous les collectons",
             "Pour répondre à votre demande et, le cas échéant, poursuivre un échange "
             "professionnel avec vous. La base légale est votre consentement et notre "
             "intérêt légitime à répondre aux sollicitations."),
            ("Durée de conservation",
             "Les demandes sont conservées aussi longtemps que l'échange reste pertinent, "
             "et au maximum trois ans à compter du dernier contact."),
            ("Vos droits",
             "Conformément au RGPD, vous pouvez demander l'accès, la rectification ou "
             "l'effacement de vos données personnelles, et vous opposer à leur "
             "traitement. Écrivez à " + SITE["email"] + " ; nous répondons sous un mois. "
             "Vous pouvez également saisir la CNIL (www.cnil.fr)."),
            ("Hébergement",
             "Ce site est hébergé par Cloudflare, Inc. Les journaux serveur peuvent "
             "enregistrer des adresses IP à des fins de sécurité et de performance."),
        ],
    },
    {
        "slug": "legal",
        "title": "Mentions légales",
        "meta_description": "Mentions légales et informations sur l'éditeur du site "
                            "TORRE Society.",
        "sections": [
            ("Éditeur",
             "TORRE Society — Alexandre Torre, fondateur. Nice, France. Courriel : "
             + SITE["email"] + ". Téléphone : " + SITE["phone_display"] + "."),
            ("Directeur de la publication", "Alexandre Torre."),
            ("Hébergeur",
             "Cloudflare, Inc., 101 Townsend Street, San Francisco, CA 94107, "
             "États-Unis — cloudflare.com."),
            ("Propriété intellectuelle",
             "L'ensemble des contenus de ce site — textes, images, logo et mise en page — "
             "est la propriété de TORRE Society sauf mention contraire, et ne peut être "
             "reproduit sans autorisation écrite préalable."),
            ("Responsabilité",
             "Les informations de ce site sont fournies à titre indicatif. TORRE Society "
             "ne garantit ni leur exhaustivité ni leur exactitude et décline toute "
             "responsabilité quant aux décisions prises sur leur fondement."),
            ("Droit applicable", "Ce site est régi par le droit français."),
        ],
    },
]

# --- Textes d'interface ----------------------------------------------------
UI = {
    "skip": "Aller au contenu",
    "nav_main": "Navigation principale",
    "nav_footer": "Pied de page",
    "menu_open": "Ouvrir le menu",
    "menu_close": "Fermer le menu",
    "lang_label": "Langue",
    "footer_navigate": "Navigation",
    "footer_contact": "Contact",
    "privacy": "Confidentialité",
    "legal": "Mentions légales",
    "breadcrumb": "Fil d'Ariane",
    "home": "Accueil",

    "cta_primary": "Demander une introduction",
    "cta_whatsapp": "WhatsApp",
    "whatsapp_aria": "Contacter {name} sur WhatsApp",

    "categories": "Immobilier · Horlogerie · Événements · Art de vivre",
    "hero_cta": "Découvrir TORRE",

    "label_society": "Comment cela fonctionne",
    "intro_title": "Des introductions qui ne vous coûtent rien",
    "intro_p1": "Acheter sur cette côte, placer une montre, trouver une table qui "
                "n'a jamais été mise en ligne : tout cela passe par des personnes, "
                "pas par des plateformes.",
    "intro_p2": "Immobilier. Horlogerie. Événements. Art de vivre.",
    "intro_p3": "Nous sommes de Nice, nous savons qui appeler, et c'est le "
                "professionnel en face qui nous rémunère — jamais vous.",

    "label_worlds": "Les quatre univers",
    "worlds_title": "Notre monde",
    "explore": "Découvrir",
    "explore_one": "Découvrir {title}",
    "label_continue": "Poursuivre",
    "other_worlds": "Les autres univers",

    "society_title": "Nous sommes d'ici. C'est l'essentiel.",
    "society_p1": "Une introduction utile, ce n'est pas un contact transmis. C'est "
                  "savoir quelle rue tient sa valeur et quelle vue disparaît en août, "
                  "quel agent rappelle et quel marchand a réellement la pièce.",
    "society_p2": "Cette connaissance est tout ce que nous apportons. Rien n'est "
                  "annoncé qui devrait être présenté, et chaque message reçoit une "
                  "réponse personnelle.",
    "society_image_alt": "Le port de Nice, ses bateaux à quai et les collines derrière la ville.",
    "values": "De Nice · Discret · Gratuit pour vous",
    "about_link": "À propos de la Société",

    "label_riviera": "La Côte d'Azur",
    "riviera_title": "La Côte d'Azur",
    "riviera_places": "Nice · Monaco · Saint-Jean-Cap-Ferrat · Cannes · Antibes",
    "riviera_copy": "Nice, Monaco et les villages entre les deux sont à vingt minutes "
                    "les uns des autres et n'ont rien à voir. Savoir lequel vous "
                    "convient, c'est l'essentiel du travail.",

    "label_worldwide": "Ce que cela vous coûte",
    "worldwide_title": "Rien. Voici pourquoi.",
    "worldwide_places": "Vous demandez · Nous présentons · Le professionnel verse la commission",
    "worldwide_alt": "Une rue étroite du vieux Nice, façades ocre, volets verts et plantes en pot de part et d'autre des portes.",
    "worldwide_copy": "Quand une introduction aboutit, c'est l'agence, le marchand ou "
                      "la maison qui nous rémunère. Vous n'êtes jamais facturé et vous ne "
                      "signez rien avec nous — vous pouvez donc demander bien avant "
                      "d'être prêt à agir.",

    "label_seasons": "L'année sur la Côte",
    "seasons_title": "Quatre saisons, quatre côtes différentes",
    "seasons_copy": "Rien ne fonctionne ici en février comme en août. Ce qui se passe "
                    "et quand, et ce que cela change pour qui veut acheter, venir, ou "
                    "simplement choisir le bon moment.",

    "label_journal": "Le Journal",
    "journal_title": "Notes sur les lieux, les objets et l'art de bien arriver.",
    "read_entry": "Lire l'article",
    "read_journal": "Lire le Journal",
    "continue_reading": "Poursuivre la lecture",
    "all_entries": "Tous les articles",
    "journal_meta_title": "Le Journal — Notes de la Côte d'Azur",
    "journal_meta_description": "Les notes de TORRE Society sur les lieux, les objets et "
                                "l'art de bien arriver — la Côte d'Azur, Monaco, "
                                "l'horlogerie, les événements et l'art de vivre.",

    "label_faq": "Questions fréquentes",
    "faq_title": "Questions sur TORRE Society",

    "label_connect": "Introductions privées",
    "connect_title": "Dites-nous ce que vous cherchez.",
    "connect_copy": "Un bien, un garde-temps, une table, une adresse — écrivez à "
                    "{name}. Demander ne coûte rien et n'engage à rien.",
    "contact_copy": "Un bien, un garde-temps, une table, une adresse — écrivez à "
                    "{name}. Demander ne coûte rien et n'engage à rien. Chaque message "
                    "est lu et reçoit une réponse personnelle.",
    "contact_meta_title": "Contact — Introductions privées",
    "contact_meta_description": "Contactez {name}, fondateur de TORRE Society, à Nice sur "
                                "la Côte d'Azur. Courriel {email} ou téléphone {phone}.",
    "form_label": "Accès privé",
    "field_name": "Nom",
    "field_email": "Courriel",
    "subject_placeholder": "Choisissez",
    "subject_options": ["Immobilier", "Horlogerie", "Événements", "Art de vivre", "Autre chose"],
    "field_subject": "Objet",
    "field_message": "Message",
    "form_submit": "Envoyer la demande",
    "form_note": "Réponse personnelle, généralement sous un jour ouvré. Demander ne "
                 "coûte rien.",
    "honeypot": "Laissez ce champ vide :",
    "locations": "Nice · Monaco · Côte d'Azur",

    "sent_title": "Message envoyé",
    "sent_description": "Votre demande a bien été reçue.",
    "sent_label": "Merci",
    "sent_heading": "Votre demande a bien été envoyée.",
    "sent_copy": "{name} vous répondra personnellement, généralement sous un jour ouvré. "
                 "Pour toute urgence, WhatsApp est le plus rapide.",
    "back_home": "Retour à l'accueil",

    "home_meta_description": "Introductions privées à Nice et Monaco par Alexandre "
                             "Torre — immobilier, horlogerie, événements et art de "
                             "vivre. Gratuit pour vous : ce sont les professionnels "
                             "qui versent la commission.",

    "about_meta_title": "À propos — Introductions privées à Nice",
    "about_meta_description": "TORRE Society, de Nice : introductions privées en "
                              "immobilier, horlogerie, événements et art de vivre sur "
                              "la Côte d'Azur et à Monaco. Gratuit pour vous — ce sont "
                              "les professionnels qui versent la commission.",
    "about_h2_what": "Ce que nous faisons",
    "about_p_what": "Nous mettons les gens en relation avec les bonnes personnes sur "
                    "cette "
                    "côte. Dans les faits, cela recouvre quatre choses : trouver ou "
                    "placer un bien, trouver ou placer un garde-temps, ouvrir une "
                    "table ou une salle pour une soirée, et orienter vers les adresses "
                    "et le moment qui en valent la peine.",
    "about_h2_how": "Comment nous sommes rémunérés",
    "about_p_how": "Par les professionnels, jamais par vous. Quand une introduction "
                   "aboutit à une vente, à une réservation ou à une pièce qui change "
                   "de mains, l'agence, le marchand ou la maison nous verse une "
                   "commission. Vous n'êtes pas facturé et vous ne signez rien avec "
                   "nous. Chaque demande reçoit une réponse personnelle de {name}.",
    "about_h2_where": "Où nous sommes",
    "about_p_where": "À Nice, sur la Côte d'Azur, avec Monaco à vingt minutes le long "
                     "du littoral. Nous travaillons entre les deux et par les villages qui "
                     "les séparent — Villefranche, Saint-Jean-Cap-Ferrat, Beaulieu, "
                     "Èze, Cap d'Ail — et vers l'ouest jusqu'à Cannes et Antibes.",
    "about_p_lead": "Nous sommes de cette côte. Ce que nous apportons n'est pas un "
                    "fichier de "
                    "contacts mais une lecture du lieu — qui est fiable, ce que vaut "
                    "vraiment une rue, et quand appeler.",
    "label_values": "Valeurs",

    "fact_organisation": "Organisation",
    "fact_principal": "Fondateur",
    "fact_headquarters": "Siège",
    "fact_worlds": "Univers",
    "fact_values": "Valeurs",
    "fact_access": "Accès",
    "fact_contact": "Contact",
    "fact_hq_value": "Nice, Côte d'Azur, France",
    "fact_worlds_value": "Immobilier · Horlogerie · Événements · Art de vivre",
    "fact_access_value": "Par message, par téléphone ou par introduction",

    "notfound_title": "Page introuvable",
    "notfound_description": "Cette page n'existe pas.",
    "notfound_heading": "Cette page n'existe pas.",
    "notfound_copy": "La porte que vous avez essayée n'est pas l'une des nôtres. "
                     "Reprenez depuis le début, ou écrivez-nous directement.",

    "last_updated": "Dernière mise à jour : {date}",
}
