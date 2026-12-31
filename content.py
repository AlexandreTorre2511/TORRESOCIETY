"""TORRE Society — all site content in one place.

Edit this file, then run `python3 build.py` to regenerate `public/`.
Nothing else needs to change: titles, meta descriptions, navigation,
sitemap and JSON-LD are all derived from the data below.
"""

SITE = {
    "name": "TORRE Society",
    "legal_name": "TORRE Society",
    "url": "https://torresociety.com",
    "lang": "en",
    "locale": "en_GB",
    "tagline": "Opening the right doors. Always by your side.",
    "founder": "Alexandre Torre",
    "founder_role": "Principal",
    "email": "alexandretorrepro@gmail.com",
    "phone_display": "+33 6 32 44 41 16",
    "phone_e164": "+33632444116",
    "whatsapp": "33632444116",
    "whatsapp_message": "Hello, I would like to get in touch with TORRE Society.",
    "city": "Nice",
    "region": "Provence-Alpes-Côte d'Azur",
    "country": "FR",
    "postal_code": "06000",
    "latitude": 43.7102,
    "longitude": 7.2620,
    "areas": ["Nice", "Monaco", "Saint-Jean-Cap-Ferrat", "Villefranche-sur-Mer",
              "Beaulieu-sur-Mer", "Èze", "Cap d'Ail", "Cannes", "Antibes"],
    "instagram": "",          # e.g. "https://www.instagram.com/torresociety"
    "linkedin": "",
    "founding_year": 2024,
    "updated": "2026-10-08",

    # Audience measurement. Leave provider empty to ship no tracking at all.
    #   "cloudflare" -> free, cookieless. Paste the token from
    #                   Cloudflare dashboard > Web Analytics > your site.
    #   "plausible"  -> paid, cookieless. No token needed, the domain is used.
    # Both are cookie-free, so no consent banner is required in the EU.
    "analytics": {"provider": "cloudflare",
                  "token": "1d578d4fb19d4737a9382c27c2595347"},
}

# --- One-line summary reused by AI answer engines and social cards ---------
BOILERPLATE = (
    "TORRE Society is a private introduction service in Nice, on the French "
    "Riviera, run by Alexandre Torre. It connects buyers, residents and visitors "
    "with the right people across realty, watches, events and lifestyle, in Nice "
    "and Monaco. Introductions cost the client nothing: TORRE Society is paid a "
    "commission by the professionals it introduces, never by the person asking."
)

NAV = [
    ("Realty", "/realty/"),
    ("Watches", "/watches/"),
    ("Events", "/events/"),
    ("Lifestyle", "/lifestyle/"),
    ("Society", "/society/"),
    ("Journal", "/journal/"),
    ("Contact", "/contact/"),
]

WORLDS = [
    {
        "slug": "realty",
        "card_image": "realty-villa.jpg",
        "card_alt": "Contemporary two-storey villa in warm light at dusk, seen across its lawn.",
        "index": "01",
        "label": "Private residences",
        "title": "Realty",
        "nav_title": "Realty",
        "short": "Architecture, residences and exceptional places.",
        "image": "realty-villa.jpg",
        "alt": "Contemporary two-storey villa in warm light at dusk, seen across its lawn.",
        "meta_title": "Luxury Real Estate — Riviera & Monaco",
        "meta_description": (
            "Private introductions to villas and apartments in Nice, Monaco, "
            "Cap-Ferrat, Cannes and Antibes, off-market included. Free for the "
            "buyer — the professional side pays the commission."
        ),
        "h1": "Realty",
        "intro": (
            "Architecture, residences and exceptional places, introduced privately. "
            "On this coast the properties worth seeing often move between people "
            "before they reach a listing, and the difference between a good address "
            "and a bad one is rarely visible in a photograph."
        ),
        "body": [
            ("How it works",
             "It begins with a conversation, not a portal. We listen for what the brief "
             "does not say — the view that matters, the street that does not, the "
             "timing that cannot be rushed — then introduce you to the agent, the "
             "owner or the developer who actually holds what you are describing."),
            ("What it costs you",
             "Nothing. When a sale completes, the commission is paid by the "
             "professional side. You are never invoiced by us, and you sign no "
             "mandate with us."),
            ("Where",
             "Nice and Monaco first, then Villefranche, Saint-Jean-Cap-Ferrat, "
             "Beaulieu, Èze, Cap d'Ail, Cannes and Antibes. Twenty minutes of coast "
             "separates places that have nothing in common."),
            ("Who it is for",
             "Buyers arriving from abroad who need the ground read for them, and "
             "residents who know the coast already and want the door opened quietly."),
        ],
    },
    {
        "slug": "watches",
        "card_image": "watches-chronograph.jpg",
        "card_alt": "A chronograph on the wrist of a hand skimming golden water at sunset.",
        "index": "02",
        "label": "Fine timepieces",
        "title": "Watches",
        "nav_title": "Watches",
        "short": "Timepieces shaped by precision and heritage.",
        "image": "watches-chronograph.jpg",
        "alt": "A chronograph on the wrist of a hand skimming golden water at sunset.",
        "meta_title": "Fine & Collectible Timepieces",
        "meta_description": (
            "TORRE Society Watches: discreet introductions to dealers, collectors "
            "and specialists in Nice and Monaco. Free for the collector — the trade "
            "pays the commission."
        ),
        "h1": "Watches",
        "intro": (
            "Timepieces shaped by precision and heritage. A watch carries more than "
            "accuracy — it carries a point of view, a history, and the confidence to be "
            "noticed only by those who look closely."
        ),
        "body": [
            ("How it works",
             "Looking for a piece or placing one, the useful move is the same: being "
             "put in front of someone who is straight about provenance, condition and "
             "price. We make the introduction; the conversation is yours."),
            ("What it costs you",
             "Nothing. The dealer or the house pays the commission when a piece "
             "changes hands. You are never charged for an introduction, or for an "
             "opinion on something you are being offered elsewhere."),
            ("What is worth looking for",
             "Pieces that reward patience, provenance and a well-trained eye, rather "
             "than pieces that simply reward attention."),
            ("Who it is for",
             "Collectors buying or placing a piece, and anyone who would rather have "
             "one trustworthy conversation than ten unverified ones."),
        ],
    },
    {
        "slug": "events",
        "card_image": "events-fireworks.jpg",
        "card_alt": "Fireworks above guests gathered on garden steps overlooking a lake at night.",
        "index": "03",
        "label": "Gatherings",
        "title": "Events",
        "nav_title": "Events",
        "short": "Memorable moments, curated with distinction.",
        "image": "events-fireworks.jpg",
        "alt": "Fireworks above guests gathered on garden steps overlooking a lake at night.",
        "meta_title": "Private Events in Nice & Monaco",
        "meta_description": (
            "Tables, rooms and private dinners in Nice and Monaco — introduced to the "
            "people who run them. Free for the host: the venue pays the commission."
        ),
        "h1": "Events",
        "intro": (
            "Memorable evenings need very little decoration: a considered menu, a room "
            "with a view, a small table and the right conversation. What they do need "
            "is someone the house already knows."
        ),
        "body": [
            ("Tables",
             "The table that is not available online is usually available to someone. "
             "For an evening in Nice or Monaco, we speak to the people who run the room "
             "rather than to a booking page."),
            ("A private dinner",
             "When you want the whole room, a terrace, or a boat for an evening, the "
             "work is choosing the setting and dealing with the house. We make the "
             "introduction and stay in the conversation for as long as it is useful."),
            ("What it costs you",
             "Nothing for the introduction — the restaurant, hotel or venue pays the "
             "commission. What you then commission from them, you settle with them "
             "directly."),
            ("Who it is for",
             "Hosts who want the evening remembered and not reported, and anyone "
             "arriving on the coast who would rather not negotiate it from a distance."),
        ],
    },
    {
        "slug": "lifestyle",
        "card_image": "lifestyle-dolce-vita.jpg",
        "card_alt": "A hand holding a newspaper reading La Dolce Vita above a calm sea.",
        "index": "04",
        "label": "Places worth knowing",
        "title": "Lifestyle",
        "nav_title": "Lifestyle",
        "short": "Art de vivre, travel and refined experiences.",
        "image": "lifestyle-dolce-vita.jpg",
        "alt": "A hand holding a newspaper reading La Dolce Vita above a calm sea.",
        "meta_title": "Riviera Lifestyle & Art de Vivre",
        "meta_description": (
            "Addresses, routes and timing on the Riviera, recommended privately by "
            "Alexandre Torre — from Nice to Monaco and the villages between them."
        ),
        "h1": "Lifestyle",
        "intro": (
            "Art de vivre, travel and refined experiences. The places worth knowing are "
            "rarely the loudest — they are found in the detail, and usually in the "
            "timing."
        ),
        "body": [
            ("Addresses",
             "A view that changes at dusk, a host who remembers, a route taken for the "
             "pleasure of the detour. These are the places we send people to, and the "
             "ones we go back to ourselves."),
            ("Timing",
             "Most good advice about this coast is a matter of when, not where. The "
             "same restaurant in February and in August is two different places. The "
             "same road at eight and at eleven is two different drives."),
            ("Arriving well",
             "A car, a driver, a berth, a table held for the week — the introduction is "
             "to the person who runs it, not to a booking line."),
            ("What it costs you",
             "Nothing. Where a recommendation becomes a booking, the house pays us. "
             "Where it stays a recommendation, it is simply what we would tell a friend."),
        ],
    },
]

SEASONS = [
    {"index": "01", "label": "Spring", "title": "The Coast Wakes Up",
     "image": "season-spring-terrace.jpg",
     "alt": "A stone terrace with a pebble mosaic and umbrella pines, above a calm sea.",
     "copy": "March belongs to the gardens and to nobody else. The calendar only fills "
             "at the end: Cannes in the second half of May, the Monaco Grand Prix the "
             "weekend after. Rates and traffic follow the same curve."},
    {"index": "02", "label": "Summer", "title": "The Long Season",
     "image": "season-summer-monaco.jpg",
     "alt": "Monaco from above: Port Hercule, its yachts and the headland in full daylight.",
     "copy": "The Nice Jazz Festival in late July, fireworks over the bays, and the "
             "coast road at a standstill by midday. People who live here move early and "
             "late, and leave the middle of the day to August."},
    {"index": "03", "label": "Autumn", "title": "The Best-Kept Months",
     "image": "season-autumn-yachts.jpg",
     "alt": "Superyacht bows moored side by side in Port Hercule, Monaco.",
     "copy": "The Monaco Yacht Show opens in late September, the Bellet vines above "
             "Nice are picked the same weeks, and the sea stays warm into October. "
             "For seeing a property properly, there is no better season."},
    {"index": "04", "label": "Winter", "title": "The Coast Without the Crowd",
     "image": "season-winter-menton.jpg",
     "alt": "A float built entirely from lemons and oranges at the Menton citrus festival.",
     "copy": "The Monte-Carlo Rally opens January. The Nice Carnival and Menton's "
             "citrus festival fill February. And Isola 2000 and Auron sit ninety "
             "minutes from the seafront — ski in the morning, dinner on the coast."},
]

JOURNAL = [
    {
        "slug": "a-morning-on-the-riviera",
        "category": "Riviera",
        "title": "A Morning on the Riviera",
        "excerpt": "The coast before the crowds: coffee, salt air and the quiet "
                   "intelligence of an early start.",
        "image": "journal-nice-dawn-beach.jpg",
        "alt": "Gulls on the pebble beach at Nice, the Baie des Anges still grey in the early light.",
        "date": "2026-03-18",
        "meta_description": "The French Riviera before the crowds — why the early hours "
                            "reveal a more intimate coastline, from TORRE Society in Nice.",
        "body": [
            'There is a particular clarity to the Riviera before the day gathers speed. From the first light on the water to a table kept for those who know to arrive early, the morning reveals a more intimate coastline — one made of gestures, rituals and time well spent.',
            '## The hours that belong to residents',
            'Between six and nine, the coast is at its most honest. The Promenade des Anglais belongs to swimmers and runners rather than to visitors. The market on the Cours Saleya is still being set out, crates opening onto the stone. The cafés are serving people who live here, who order without looking at a menu and read a paper rather than a phone.',
            'By eleven the register has changed. Nothing is worse for it, but the coast has put on its public face, and the particular quality of the early hours — unhurried, slightly private — has gone until tomorrow.',
            '## What the light does',
            'The Mediterranean reads differently before the sun is high. The water holds more grey and less postcard blue, the hills behind Nice keep their shadow, and the buildings along the front show their age in a way that midday flattens out. Photographers know this. So do people choosing where to live.',
            'It is the reason we suggest seeing a property early whenever the choice exists. A terrace that is magnificent at six in the evening may face a wall of shade at nine in the morning, and a street that is quiet on a Sunday viewing can carry traffic from seven on a Tuesday. The light and the noise at the hour you will actually live there tell you more than any description.',
            '## A morning well spent',
            'The pattern that works, and it is not complicated: swim before breakfast, eat somewhere you can watch the street, then walk rather than drive for the first hour. The coast is small. Much of what makes it worth knowing happens within a few hundred metres of the water, and almost none of it is visible from a car.',
            'If you are considering a neighbourhood, go twice — once early, once after dark. The difference between the two is the thing nobody writes in a listing.',
            '## Where the coast wakes differently',
            'Nice wakes as a working city: deliveries on the rue Masséna, the flower market assembling, trams already full. Villefranche-sur-Mer barely wakes at all — the bay holds the light and the village stays quiet until the first boats move. Menton, further east, keeps the slowest rhythm of the whole coast and the gardens are at their best before the heat.',
            'Monaco is the exception. It is busiest early, because it is a place where people work, and the harbour at eight has more purpose in it than at any other hour.',
            '## A practical note on the season',
            'From November to March the mornings are the best part of the day and often the only part worth planning around — the light is low, the air is clear and the coast belongs to the people who live on it. In July and August the opposite is true: the morning is the only part of the day that is comfortable, and by eleven the decision has been made for you.',
            'Spring is the exception that justifies the whole coast. Between late March and early June the mornings are warm enough to swim and quiet enough to think, and that combination lasts perhaps ten weeks.',
            '## Why it matters to us',
            'A good introduction follows the same principle. It happens before the day gets loud, between people who have time to speak properly, and it tends to be worth more than one arranged in a hurry. The coast teaches that, if you are up early enough to notice.',
        ],
    },
    {
        "slug": "places-worth-knowing",
        "category": "Places",
        "title": "Places Worth Knowing",
        "excerpt": "A considered guide to rooms, roads and addresses that reward "
                   "returning.",
        "image": "journal-eze-rooftops.jpg",
        "alt": "The tiled rooftops of the perched village of Èze above the Mediterranean.",
        "date": "2026-04-02",
        "meta_description": "Rooms, roads and addresses on the French Riviera that reward "
                            "returning — a considered guide from TORRE Society in "
                            "Nice and Monaco.",
        "body": [
            'The places worth knowing are rarely the loudest. They are found in the details: a view that changes at dusk, a host who remembers, a route taken for the pleasure of the detour. These are the addresses TORRE Society returns to.',
            '## What makes an address hold',
            'A good address is not a secret for the sake of being one. It is simply a place that has decided what it is and has no interest in being everything to everyone. The menu is short. The room has a point of view. Somebody has made a decision about the lighting and stuck to it for years.',
            'These places are easy to recognise once you know the signs. They are rarely the most photographed. They tend to be full on a Tuesday rather than only on a Saturday. And they are almost never recommended by anyone with something to gain from the recommendation.',
            '## The test of the second visit',
            'Anywhere can impress once. The question is what happens the second time, when the novelty has gone and you notice how the staff speak to each other, whether the table you liked is still the good table, and whether the place has changed anything to chase a trend.',
            'The addresses that survive that test are the ones worth passing on. They are also, almost without exception, the ones where somebody has been doing the same job for a long time.',
            '## Why we keep the list short',
            'It would be easy to publish fifty recommendations. It would also be useless. A list long enough to cover every occasion is a list nobody trusts, because it has clearly not been filtered by anyone with a reputation to lose.',
            'We would rather send three people to the right table than thirty to a fashionable one. That restraint is the whole value of the exercise: a recommendation is only worth something if the person giving it has said no to most of the alternatives.',
            '## Four kinds of address',
            'It helps to separate them. There is the place for a working lunch, where you need a table you can hear across and a kitchen that understands timing. There is the place for an evening that matters, where the room does half the work. There is the place you go alone, which is usually small and usually near home. And there is the place you take people from elsewhere, which has to be good without needing to be explained.',
            'Very few addresses do more than one of these well, and the ones that claim to do all four rarely do any of them.',
            '## What changes an address, and what does not',
            'A change of chef is survivable. A change of owner usually is not. The character of a room comes from whoever decided what it should be, and when that person leaves, the place generally drifts within a year — the menu grows, the lighting gets brighter, the music gets louder.',
            'Renovation is the other warning sign. A room that has been refreshed every few years tends to have no particular point of view. The best ones look slightly out of date, because they settled on something and kept it.',
            '## Asking the right way',
            'The most reliable way to find these places is still the oldest. Ask somebody who lives there, be specific about the occasion, and accept that the answer may be a place you have never heard of rather than one you have been meaning to try.',
            'Specificity matters more than people expect. A lunch that must impress a client, a dinner where you need to be able to hear each other, a Sunday with children in tow — these are three completely different requests, and anyone who answers all three with the same name is not really answering.',
        ],
    },
    {
        "slug": "from-nice-to-monaco",
        "category": "Riviera",
        "title": "From Nice to Monaco",
        "excerpt": "A short distance, several worlds, and the best way to move between "
                   "them.",
        "image": "journal-coast-road-nice.jpg",
        "alt": "The coast road leaving Nice eastward, running along the sea below the Colline du Château.",
        "date": "2026-05-14",
        "meta_description": "The coast road from Nice to Monaco: the transitions, pauses "
                            "and private viewpoints that make the journey part of the "
                            "destination.",
        "body": [
            'From the old streets of Nice to the harbour lights of Monaco, the coast shifts in tone every few kilometres. The pleasure lies in the transitions — the roads, pauses and private viewpoints that turn a journey into part of the destination.',
            '## Three roads, three different days',
            'Thirty minutes separate the two cities on a clear morning, and the route you choose changes the journey entirely.',
            'The Basse Corniche hugs the water through Villefranche-sur-Mer and Beaulieu. It is the slowest and the most beautiful, and in summer it is also the most congested. The Moyenne Corniche climbs and gives you the view most people picture when they imagine this coast, passing below Èze. The Grande Corniche runs highest of all, along the old Roman road, and is for people who are not in a hurry and want to see the whole bay at once.',
            'The motorway exists and takes twenty minutes. It is the right choice exactly once: when you are late.',
            '## What sits in between',
            "The stretch between the two cities is not empty space to be crossed. Saint-Jean-Cap-Ferrat, on its peninsula, is quiet in a way that the towns on either side are not. Èze is perched and theatrical. Cap d'Ail is the least known of the three and the most residential.",
            'Each is a different answer to the question of what living on this coast should feel like, and the distances between them are small enough that the choice is genuinely about character rather than convenience.',
            '## Timing the drive',
            'Leave Nice before eight and the Basse Corniche is yours. Leave at six in the evening in July and you will spend forty minutes looking at the car in front of you.',
            'In Monaco itself, the practical detail nobody mentions is parking. The public car parks are excellent, well signposted and far easier than hoping for something on the street. Choosing the right one for where you are actually going saves more time than any route decision.',
            '## Villefranche, Beaulieu, Saint-Jean',
            'These three sit within a few kilometres of each other and could not be more different. Villefranche-sur-Mer has one of the deepest natural harbours in the Mediterranean and an old town that has barely changed. Beaulieu-sur-Mer is flatter, quieter and more residential, with a belle-époque formality the others lack. Saint-Jean-Cap-Ferrat occupies its own peninsula and is the most private of the three by some distance.',
            'Anyone deciding where to live on this stretch should spend a full day in each. On paper they are neighbours; in practice they attract completely different people.',
            '## Arriving from elsewhere',
            'Nice airport sits at the western end of the bay, which makes it unusually convenient: fifteen minutes into Nice, thirty to Monaco outside peak hours. The helicopter transfer to Monaco takes seven minutes and is the only part of the journey that is genuinely faster than driving.',
            "The train is the underrated option. It runs along the water, stops at Villefranche, Beaulieu, Èze and Cap d'Ail, costs a few euros and is immune to the traffic that defines summer afternoons. For a day in Monaco without a car, it is simply the right answer.",
            '## The point of the journey',
            'Nice and Monaco are often described as close, which is true in kilometres and misleading in every other sense. One is a city with a long working life of its own; the other is a principality of two square kilometres where almost everything is deliberate.',
            'Moving between them regularly is what teaches you which one suits which occasion — and the roads in between, taken slowly, are where that understanding actually forms.',
        ],
    },
    {
        "slug": "the-watch",
        "category": "Watches",
        "title": "The Watch",
        "excerpt": "Why the right watch is less a statement than a quiet record of time.",
        "image": "journal-vintage-watch.jpg",
        "alt": "A vintage gold watch on a leather strap, worn on the wrist in low sunlight.",
        "date": "2026-06-09",
        "meta_description": "Provenance, patience and a well-trained eye — how TORRE "
                            "Society thinks about collectible timepieces between Nice, "
                            "Monaco, Geneva and Dubai.",
        "body": [
            'A watch carries more than precision. It carries a point of view, a history and the confidence to be noticed only by those who look closely. We consider the pieces that reward patience, provenance and a well-trained eye.',
            '## Provenance is most of the value',
            'Two identical references can differ substantially in worth, and the difference is almost never mechanical. It is paperwork, service history, originality of the dial and hands, and whether the piece can be traced.',
            'A watch with its original papers, a documented service record and an unpolished case is a different proposition from the same model with none of that, however similar they look across a table. Collectors who have made expensive mistakes tend to become very interested in documentation afterwards.',
            '## Condition, and the damage of over-restoration',
            'The instinct to make an old watch look new is the most common and costly error in collecting. A heavily polished case loses its original lines, and those lines do not come back. A redialled piece loses most of its interest to a serious buyer.',
            'Honest wear is not a defect. A case that still has its edges, a dial that has aged evenly, a movement that has been serviced by someone competent and documented — that is what holds value. The market has consistently rewarded restraint over refurbishment.',
            '## The circle matters more than the listing',
            'Between Nice, Monaco, Geneva and Dubai, the collecting world is small enough that reputation travels faster than any advertisement. The pieces that change hands best rarely reach a public listing at all; they move between people who already know each other.',
            'That is an advantage when you are introduced and a real disadvantage when you are not. It is also why the first question worth asking about any piece is not what it costs but who is selling it and why.',
            '## What a first serious piece should be',
            'The advice that holds up is unglamorous: buy something you will wear weekly rather than something you will photograph once. That usually means a size that suits your wrist rather than the current fashion, a case material you will not worry about, and a complication you will actually use.',
            'Date windows get used. Chronographs mostly do not. Perpetual calendars are magnificent objects and a maintenance commitment that should be entered into knowingly.',
            '## Servicing, and who should do it',
            'A mechanical watch worn regularly wants attention every five to seven years, and the choice of watchmaker matters as much as the choice of piece. A manufacturer service is thorough and will often replace parts as a matter of policy — which is correct for a modern watch and can be damaging for a vintage one, where originality is most of the value.',
            'For anything with age, an independent specialist who will service rather than renew is usually the better route. Ask what they intend to replace before they open the case, not after.',
            '## Where the market actually sits',
            'Geneva remains the centre of gravity for auctions, Dubai has become the fastest-moving secondary market, and the Riviera sits between them — not a trading hub, but a place where a great many interesting pieces are owned and occasionally move quietly between neighbours.',
            'That last category rarely appears in any public record, which is precisely why it is worth being known to the people who hold it.',
            '## Buying slowly',
            'The right piece is usually the one you stop thinking about after you buy it. The wrong one announces itself within a month, generally because it was bought to be seen rather than to be worn.',
            'Patience is the whole discipline. Pieces that reward a well-trained eye are not scarce in absolute terms — they are scarce at any given moment, which is a different problem and one that waiting solves.',
        ],
    },
    {
        "slug": "private-dinner-monaco",
        "category": "Events",
        "title": "Private Dinner — Monaco",
        "excerpt": "An evening shaped around the table, the view and the people invited "
                   "to share it.",
        "image": "journal-dinner-table.jpg",
        "alt": "A long table laid for twelve in a stone-walled private dining room, lit by candles.",
        "date": "2026-07-21",
        "meta_description": "How a private dinner in Monaco is shaped — the table, the "
                            "view and the people invited to share it. Notes from "
                            "TORRE Society on the Riviera.",
        "body": [
            'Some evenings need very little decoration. A considered menu, a room with a view, a small table and the right conversation are enough. In Monaco, the most memorable dinners are often the ones that feel discovered rather than announced.',
            '## Twelve is usually the number',
            'Beyond twelve, a dinner becomes an event. The table splits into separate conversations, the host spends the evening moving between them, and nobody leaves having spoken properly to more than three people.',
            'Between eight and twelve, one conversation can still hold the table when it needs to and break into pairs when it does not. That flexibility is the whole point. It is also the reason a smaller room usually beats a grander one.',
            '## The work happens before anyone arrives',
            'A good evening looks effortless because the decisions were made days earlier: who is seated beside whom, how long between courses, when the room gets quieter, what time the first guest can leave without it feeling early.',
            "Seating is the part most often left to chance and the part that most determines how the evening goes. Two people who should meet, placed at opposite ends of a long table, will not meet. The host's job is to make that impossible to get wrong.",
            '## Monaco in particular',
            'The principality is small, which cuts both ways. Everything is ten minutes away, so the logistics are simple and nobody arrives flustered. But the circles overlap heavily, and an evening assembled carelessly will have the wrong two people at the same table.',
            'The season also matters more here than almost anywhere. Late May is a different city entirely, and a dinner planned for that week needs to be planned months earlier or not at all.',
            '## Choosing the room',
            'A private dining room in a restaurant gives you a kitchen already working at the right standard, and takes the logistics off your hands. A private residence gives you control over everything and demands that you organise all of it. A terrace gives you the view and makes you dependent on the weather in a way that needs a plan B decided in advance, not on the day.',
            'The principality has all three within ten minutes of each other, which makes the choice genuinely about the evening you want rather than about what is available.',
            '## The season decides more than you do',
            'Late May, during the Grand Prix, Monaco is effectively a different city: rooms are committed a year ahead, movement is restricted and anything not booked long in advance is not happening. The yacht show in September is the same at a smaller scale.',
            'January and February are the opposite — quiet, comparatively easy, and the time when the best rooms are actually available to people who are not planning twelve months out. For a dinner that matters and is not tied to an event, winter is the underrated answer.',
            '## The things guests notice without naming',
            'Temperature. Whether the table is the right size for the number of people, or whether two guests are marooned at a corner. How long they waited for the first drink. Whether anyone had to ask twice for water.',
            "None of these appear in anyone's memory of the evening, and all of them determine whether the memory is a good one.",
            '## Restraint reads as confidence',
            'The temptation with a private dinner is to add — more courses, more flowers, more speeches. The evenings people remember tend to have had things taken away instead.',
            'A short menu executed precisely. One wine worth discussing rather than six that go unnoticed. Light low enough that the room feels contained. And no programme, because the best part of the evening is always the part that was not scheduled.',
        ],
    },
    {
        "slug": "a-place-to-return-to",
        "category": "Lifestyle",
        "title": "A Place to Return To",
        "excerpt": "The rarest luxury is an address that feels familiar from the first "
                   "visit.",
        "image": "journal-menton-dusk.jpg",
        "alt": "The old town of Menton above its bay in the last light of the day.",
        "date": "2026-09-03",
        "meta_description": "The rarest luxury is an address that feels familiar from the "
                            "first visit — on returning, and why it matters more than "
                            "novelty on the French Riviera.",
        "body": [
            'To return is to recognise what matters. The light at a certain hour, the welcome that never becomes routine, the sense that the place has kept a small space for you. TORRE Society is built around those rare relationships.',
            '## The difference between new and known',
            'A first visit is mostly observation. You are reading the room, working out how it functions, deciding whether you like it. A tenth visit is something else entirely: you already know where to sit, and the attention you were spending on the place is available for the people you are with.',
            'That shift is the real luxury. Novelty is easy to buy and gets cheaper every year. Familiarity cannot be bought at all — it can only be accumulated.',
            '## Why returning is undervalued',
            'There is pressure, on this coast especially, to always be somewhere new. The newest opening, the address nobody has written about yet. It makes for good conversation and a thin life.',
            'The people who seem most at home here are almost never the ones with the longest list. They are the ones with a short list they have kept for years, where they are recognised on arrival and where the staff have watched their children grow up.',
            '## What it asks of you',
            'Being a regular somewhere is not a status conferred by spending. It is earned by turning up, behaving consistently, and treating the people who work there as people. It takes years and no amount of money shortens it.',
            'The same is true of a property. A house becomes a home at roughly the pace you let it, which is usually slower than anyone expects and has very little to do with how much was spent on it.',
            '## Recognition cannot be purchased',
            'There is a version of hospitality that money reliably buys: the upgrade, the better table, the bottle sent over. It is pleasant and it is transactional, and both sides know it.',
            'There is another version that no amount of spending produces on a first visit — being remembered, being asked about something you mentioned last time, being given the table you prefer without having to request it. That only comes from having returned, and from having been worth remembering.',
            '## Building the short list',
            "Most people's list is longer than it should be and shallower than they think. The exercise worth doing is to name the five places where you are actually known, and be honest about how many of them qualify.",
            'If the answer is one or two, that is normal. Adding to it is slow work: pick a place you genuinely like, go often enough that your face registers, and resist the urge to keep sampling alternatives. Depth beats breadth, and it takes about two years.',
            '## The same logic applies to property',
            'The clients who are happiest with a house here are, almost without exception, the ones who had spent time in the area before they bought — who knew the street in February as well as in August, and who had already found the baker and the garage before they had the keys.',
            'The ones who regret it bought a view. A view is wonderful and it is not a reason to live somewhere.',
            '## How we work',
            'Most of what we do is repeat business in the truest sense: the same people, over years, in different contexts. Someone introduced for a property comes back about a watch, then about an evening, then about a friend who is moving.',
            'A network is not a list of contacts. It is a short list of people who would take your call — and that list is built exactly the way a good address is, by returning.',
        ],
    },
]

FAQ = [
    ("What is TORRE Society?",
     "TORRE Society is a private introduction service based in Nice, on the French "
     "Riviera, run by Alexandre Torre. It connects buyers, residents and visitors "
     "with the right people across four areas: realty, watches, events and "
     "lifestyle."),
    ("What does it cost me?",
     "Nothing. You are never invoiced, you sign no mandate and there is no "
     "membership. Asking a question costs nothing and commits you to nothing."),
    ("How is TORRE Society paid?",
     "By the professionals, not by the client. When an introduction leads to a sale, "
     "a booking or a piece changing hands, the agency, the dealer, the hotel or the "
     "house pays a commission. That is the whole model."),
    ("Where does TORRE Society operate?",
     "Nice and Monaco first, then the villages between them — Villefranche-sur-Mer, "
     "Saint-Jean-Cap-Ferrat, Beaulieu-sur-Mer, Èze and Cap d'Ail — and west along "
     "the coast to Cannes and Antibes."),
    ("Who runs TORRE Society?",
     "Alexandre Torre is the Principal of TORRE Society, and he is from this coast. "
     "He can be reached directly by email at " + SITE["email"] + " or by telephone "
     "on " + SITE["phone_display"] + "."),
    ("What are the four worlds of TORRE Society?",
     "Realty covers architecture, residences and exceptional places. Watches covers "
     "timepieces and the people who trade them. Events covers tables, rooms and "
     "private dinners. Lifestyle covers addresses, routes and the timing that makes "
     "the difference."),
    ("How do I get an introduction?",
     "Write through the contact form, send an email to " + SITE["email"] + ", or "
     "send a message on WhatsApp. Say what you are looking for and roughly when. "
     "Every enquiry is answered personally, usually within one working day."),
    ("Is TORRE Society an estate agency?",
     "No. TORRE Society makes introductions rather than holding mandates or listings. "
     "It puts people in front of the agencies, owners and dealers who hold what they "
     "are looking for, including properties that are never publicly listed."),
]


LEGAL_PAGES = [
    {
        "slug": "privacy",
        "title": "Privacy Policy",
        "meta_description": "How TORRE Society collects, uses and protects personal data "
                            "submitted through this website.",
        "sections": [
            ("Who we are",
             "This website is operated by TORRE Society, Nice, France. The data "
             "controller is Alexandre Torre, reachable at " + SITE["email"] + "."),
            ("What we collect",
             "We collect only what you send us through the contact form: your name, "
             "email address, subject and message. We do not use advertising cookies and "
             "we do not sell or share your data with third parties for marketing."),
            ("Why we collect it",
             "To answer your enquiry and, where relevant, to continue a professional "
             "conversation with you. The legal basis is your consent and our legitimate "
             "interest in responding to enquiries."),
            ("How long we keep it",
             "Enquiries are kept for as long as the conversation remains relevant, and "
             "for a maximum of three years from the last contact."),
            ("Your rights",
             "Under the GDPR you may request access to, correction of, or deletion of "
             "your personal data, and you may object to its processing. Write to " +
             SITE["email"] + " and we will respond within one month. You may also lodge "
             "a complaint with the CNIL (www.cnil.fr)."),
            ("Hosting",
             "This site is hosted by Cloudflare, Inc. Server logs may record IP addresses "
             "for security and performance purposes."),
        ],
    },
    {
        "slug": "legal",
        "title": "Legal Notice",
        "meta_description": "Legal notice and publisher information for the TORRE "
                            "Society website.",
        "sections": [
            ("Publisher",
             "TORRE Society — Alexandre Torre, Principal. Nice, France. Email: " +
             SITE["email"] + ". Telephone: " + SITE["phone_display"] + "."),
            ("Publication director",
             "Alexandre Torre."),
            ("Hosting",
             "Cloudflare, Inc., 101 Townsend Street, San Francisco, CA 94107, "
             "United States — cloudflare.com."),
            ("Intellectual property",
             "All content on this site — texts, images, logo and layout — is the "
             "property of TORRE Society unless otherwise stated, and may not be "
             "reproduced without prior written permission."),
            ("Liability",
             "Information on this site is provided for general information purposes. "
             "TORRE Society makes no warranty as to its completeness or accuracy and "
             "accepts no liability for decisions taken on its basis."),
            ("Applicable law",
             "This site is governed by French law."),
        ],
    },
]


# --- Interface strings -----------------------------------------------------
# Every piece of visible text that is not editorial content. Mirrored key for
# key in content_fr.py, so build.py never holds a language of its own.
UI = {
    # Chrome
    "skip": "Skip to content",
    "nav_main": "Main",
    "nav_footer": "Footer",
    "menu_open": "Open menu",
    "menu_close": "Close menu",
    "lang_label": "Language",
    "footer_navigate": "Navigate",
    "footer_contact": "Contact",
    "privacy": "Privacy Policy",
    "legal": "Legal Notice",
    "breadcrumb": "Breadcrumb",
    "home": "Home",

    # Shared calls to action
    "cta_primary": "Request an introduction",
    "cta_whatsapp": "WhatsApp",
    "whatsapp_aria": "Contact {name} on WhatsApp",

    # Hero
    "categories": "Realty · Watches · Events · Lifestyle",
    "hero_cta": "Discover TORRE",

    # Opening statement
    "label_society": "How it works",
    "intro_title": "Introductions that cost you nothing",
    "intro_p1": "Buying on this coast, placing a watch, finding a table that was "
                "never listed — each of these runs through people, not platforms.",
    "intro_p2": "Realty. Watches. Events. Lifestyle.",
    "intro_p3": "We are from Nice, we know who to call, and it is the professional "
                "on the other side who pays us — never you.",

    # Four worlds
    "label_worlds": "The four worlds",
    "worlds_title": "Our world",
    "explore": "Explore",
    "explore_one": "Explore {title}",
    "label_continue": "Continue",
    "other_worlds": "The other worlds",

    # Society panel
    "society_title": "We are from here. That is most of it.",
    "society_p1": "A useful introduction is not a contact passed along. It is knowing "
                  "which street holds its value and which view disappears in August, "
                  "which agent calls back and which dealer actually has the piece.",
    "society_p2": "That knowledge is the whole of what we bring. Nothing is "
                  "advertised that should be introduced, and every message is "
                  "answered personally.",
    "society_image_alt": "The old port of Nice, its moored boats and the hills behind the city.",
    "values": "From Nice · Discreet · Free for you",
    "about_link": "About the Society",

    # Riviera banner
    "label_riviera": "The Riviera",
    "riviera_title": "The French Riviera",
    "riviera_places": "Nice · Monaco · Saint-Jean-Cap-Ferrat · Cannes · Antibes",
    "riviera_copy": "Nice, Monaco and the villages between them sit twenty minutes "
                    "apart and are nothing alike. Knowing which one suits you is most "
                    "of the work.",

    # Worldwide
    "label_worldwide": "What it costs you",
    "worldwide_title": "Nothing. Here is why.",
    "worldwide_places": "You ask · We introduce · The professional pays the commission",
    "worldwide_alt": "A narrow street in old Nice, ochre façades, green shutters and potted plants either side of the doorways.",
    "worldwide_copy": "When an introduction leads somewhere, the agency, the dealer or "
                      "the house pays us. You are never invoiced and you sign nothing "
                      "with us — so you can ask well before you are ready to act.",

    # Seasons
    "label_seasons": "The Riviera year",
    "seasons_title": "Four seasons, four different coasts",
    "seasons_copy": "Nothing here works the same way in February as in August. What "
                    "happens when, and what that means for anyone buying, visiting, or "
                    "simply choosing the right moment to come.",

    # Journal
    "label_journal": "The Journal",
    "journal_title": "Notes on places, objects and the art of arriving well.",
    "read_entry": "Read entry",
    "read_journal": "Read the Journal",
    "continue_reading": "Continue reading",
    "all_entries": "All entries",
    "journal_meta_title": "The Journal — Riviera Notes",
    "journal_meta_description": "Notes from TORRE Society on places, objects and the art "
                                "of arriving well — the Riviera, Monaco, watches, events "
                                "and lifestyle.",

    # FAQ
    "label_faq": "Frequently asked",
    "faq_title": "Questions about TORRE Society",

    # Contact
    "label_connect": "Private introductions",
    "connect_title": "Tell us what you are looking for.",
    "connect_copy": "A property, a timepiece, a table, an address — write to {name}. "
                    "Asking costs nothing and commits you to nothing.",
    "contact_copy": "A property, a timepiece, a table, an address — write to {name}. "
                    "Asking costs nothing and commits you to nothing. Every message is "
                    "read and answered personally.",
    "contact_meta_title": "Contact — Private Introductions",
    "contact_meta_description": "Contact {name}, Principal of TORRE Society, in Nice on "
                                "the French Riviera. Email {email} or call {phone}.",
    "form_label": "Private access",
    "field_name": "Name",
    "field_email": "Email",
    "subject_placeholder": "Choose one",
    "subject_options": ["Realty", "Watches", "Events", "Lifestyle", "Something else"],
    "field_subject": "Subject",
    "field_message": "Message",
    "form_submit": "Send request",
    "form_note": "Answered personally, usually within one working day. There is no "
                 "charge for asking.",
    "honeypot": "Leave this field empty:",
    "locations": "Nice · Monaco · French Riviera",

    # Confirmation
    "sent_title": "Message sent",
    "sent_description": "Your request has been received.",
    "sent_label": "Thank you",
    "sent_heading": "Your request has been sent.",
    "sent_copy": "{name} will come back to you personally, usually within one working "
                 "day. For anything urgent, WhatsApp is fastest.",
    "back_home": "Back to home",

    # Home page
    "home_meta_description": "Private introductions in Nice and Monaco by Alexandre "
                             "Torre — realty, watches, events and lifestyle. Free for "
                             "you: the professionals pay the commission, never you.",

    # About page
    "about_meta_title": "About the Society — Private Introductions in Nice",
    "about_meta_description": "TORRE Society, from Nice: private introductions in "
                              "realty, watches, events and lifestyle across the "
                              "Riviera and Monaco. Free for you — the professionals "
                              "pay the commission.",
    "about_h2_what": "What we do",
    "about_p_what": "We introduce people to the right people on this coast. In "
                    "practice that is four things: finding or placing a property, "
                    "finding or placing a timepiece, opening a table or a room for an "
                    "evening, and pointing you toward the addresses and the timing "
                    "that are worth your while.",
    "about_h2_how": "How we are paid",
    "about_p_how": "By the professionals, never by you. When an introduction leads to "
                   "a sale, a booking or a piece changing hands, the agency, the "
                   "dealer or the house pays us a commission. You are not invoiced "
                   "and you sign nothing with us. Every enquiry is answered "
                   "personally by {name}.",
    "about_h2_where": "Where we are",
    "about_p_where": "Nice, on the French Riviera, with Monaco twenty minutes along "
                     "the coast. We work between the two and through the villages "
                     "that sit between them — Villefranche, Saint-Jean-Cap-Ferrat, "
                     "Beaulieu, Èze, Cap d'Ail — and west to Cannes and Antibes.",
    "about_p_lead": "We are from this coast. What we bring is not a database of "
                    "contacts but a reading of the place — who is reliable, what a "
                    "street is really worth, and when to call.",
    "label_values": "Values",

    # Facts table
    "fact_organisation": "Organisation",
    "fact_principal": "Principal",
    "fact_headquarters": "Headquarters",
    "fact_worlds": "Worlds",
    "fact_values": "Values",
    "fact_access": "Access",
    "fact_contact": "Contact",
    "fact_hq_value": "Nice, French Riviera, France",
    "fact_worlds_value": "Realty · Watches · Events · Lifestyle",
    "fact_access_value": "By message, call or introduction",

    # 404
    "notfound_title": "Page not found",
    "notfound_description": "This page does not exist.",
    "notfound_heading": "This page does not exist.",
    "notfound_copy": "The door you tried is not one of ours. Start again from the "
                     "beginning, or write to us directly.",

    # Legal pages
    "last_updated": "Last updated {date}",
}
