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
    "areas": ["Nice", "Monaco", "Saint-Jean-Cap-Ferrat", "Cannes", "Antibes",
              "Geneva", "Dubai", "Paris", "Milan"],
    "instagram": "",          # e.g. "https://www.instagram.com/torresociety"
    "linkedin": "",
    "founding_year": 2024,
    "updated": "2026-10-08",

    # Audience measurement. Leave provider empty to ship no tracking at all.
    #   "cloudflare" -> free, cookieless. Paste the token from
    #                   Cloudflare dashboard > Web Analytics > your site.
    #   "plausible"  -> paid, cookieless. No token needed, the domain is used.
    # Both are cookie-free, so no consent banner is required in the EU.
    "analytics": {"provider": "", "token": ""},
}

# --- One-line summary reused by AI answer engines and social cards ---------
BOILERPLATE = (
    "TORRE Society is a private network based in Nice on the French Riviera, "
    "founded by Alexandre Torre. It connects people, places and opportunities "
    "across four worlds — realty, watches, events and lifestyle — in Nice, "
    "Monaco and internationally, by private introduction."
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
            "Private introductions to villas, apartments and exceptional properties "
            "in Nice, Monaco, Cap-Ferrat, Cannes and Antibes — off-market included."
        ),
        "h1": "Realty",
        "intro": (
            "Architecture, residences and exceptional places, introduced privately. "
            "TORRE Society works on the French Riviera and in Monaco, where the most "
            "interesting properties rarely reach a public listing."
        ),
        "body": [
            ("How it works",
             "A property search begins with a conversation, not a portal. We listen for "
             "what the brief does not say — the view that matters, the street that does "
             "not, the timing that cannot be rushed — then open the right doors quietly."),
            ("Where we operate",
             "Nice, Monaco, Saint-Jean-Cap-Ferrat, Cannes and Antibes form the core. "
             "Introductions extend to Geneva, Dubai, Paris, Milan and further, through "
             "people we already know and trust."),
            ("Who it is for",
             "Buyers, sellers and owners who value discretion over exposure, and who "
             "would rather be introduced than advertised to."),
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
            "TORRE Society Watches: discreet introductions to collectible and "
            "contemporary timepieces, dealers and collectors between Nice, Monaco, "
            "Geneva and Dubai."
        ),
        "h1": "Watches",
        "intro": (
            "Timepieces shaped by precision and heritage. A watch carries more than "
            "accuracy — it carries a point of view, a history, and the confidence to be "
            "noticed only by those who look closely."
        ),
        "body": [
            ("What we look for",
             "Pieces that reward patience, provenance and a well-trained eye, rather "
             "than pieces that simply reward attention."),
            ("How introductions work",
             "Between Nice, Monaco, Geneva and Dubai, the collecting world moves through "
             "relationships. We introduce collectors, dealers and specialists to one "
             "another when the fit is genuine — and stay out of the way when it is not."),
            ("Who it is for",
             "Collectors buying or placing a piece, and anyone who would rather have one "
             "trusted conversation than ten unverified ones."),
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
            "TORRE Society Events: private dinners, gatherings and seasonal moments on "
            "the French Riviera and in Monaco — curated with discretion, by invitation."
        ),
        "h1": "Events",
        "intro": (
            "Memorable moments, curated with distinction. Some evenings need very little "
            "decoration: a considered menu, a room with a view, a small table and the "
            "right conversation are enough."
        ),
        "body": [
            ("Private dinners",
             "In Monaco and along the coast, the most memorable dinners are the ones "
             "that feel discovered rather than announced. We shape the evening around "
             "the table, the view and the people invited to share it."),
            ("Seasonal gatherings",
             "Four moments in the year, each with its own rhythm, setting and circle — "
             "from a garden lunch in spring to an alpine salon in winter."),
            ("Who it is for",
             "Hosts who want the evening to be remembered and not reported, and guests "
             "who arrive by introduction."),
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
            "TORRE Society Lifestyle: addresses, routes and experiences worth knowing "
            "between Nice, Monaco and the wider Mediterranean — recommended privately."
        ),
        "h1": "Lifestyle",
        "intro": (
            "Art de vivre, travel and refined experiences. The places worth knowing are "
            "rarely the loudest — they are found in the details."
        ),
        "body": [
            ("Addresses",
             "A view that changes at dusk, a host who remembers, a route taken for the "
             "pleasure of the detour. These are the addresses TORRE Society returns to."),
            ("Travel",
             "From the Riviera outward: Monaco, Geneva, Dubai, Paris, Milan and beyond, "
             "with the local introduction that makes the difference on arrival."),
            ("Who it is for",
             "Anyone who would rather arrive somewhere already expected than discover it "
             "from a queue."),
        ],
    },
]

SEASONS = [
    {"index": "01", "label": "Spring", "title": "The Garden Table",
     "image": "season-spring-garden.jpg",
     "alt": "Citrus trees shading a private lunch table in spring.",
     "copy": "A private lunch among citrus trees, where the season begins slowly and "
             "introductions feel entirely natural."},
    {"index": "02", "label": "Summer", "title": "The Midnight Regatta",
     "image": "season-summer-monaco.jpg",
     "alt": "View of the Monaco harbour and circuit at dusk.",
     "copy": "An evening on the water, from the last light on the Riviera to a table "
             "reserved after dark."},
    {"index": "03", "label": "Autumn", "title": "The Collector's Weekend",
     "image": "season-autumn-collector.jpg",
     "alt": "Autumn light over a quiet collectors' gathering.",
     "copy": "A discreet gathering for pieces with provenance, considered conversation "
             "and a circle that values both."},
    {"index": "04", "label": "Winter", "title": "The Alpine Salon",
     "image": "season-winter-alpine.jpg",
     "alt": "Snow-covered alpine village at dusk.",
     "copy": "A few days above the noise: warm interiors, rare watches and the kind of "
             "company worth travelling for."},
]

JOURNAL = [
    {
        "slug": "a-morning-on-the-riviera",
        "category": "Riviera",
        "title": "A Morning on the Riviera",
        "excerpt": "The coast before the crowds: coffee, salt air and the quiet "
                   "intelligence of an early start.",
        "image": "journal-morning-riviera.jpg",
        "alt": "Early morning light on the Mediterranean coastline.",
        "date": "2026-03-18",
        "meta_description": "The French Riviera before the crowds — why the early hours "
                            "reveal a more intimate coastline, from TORRE Society in Nice.",
        "body": [
            "There is a particular clarity to the Riviera before the day gathers speed. "
            "From the first light on the water to a table kept for those who know to "
            "arrive early, the morning reveals a more intimate coastline — one made of "
            "gestures, rituals and time well spent.",
            "The coast is at its most honest between six and nine. The promenade belongs "
            "to swimmers and runners, the markets are still being set out, and the "
            "cafés serve people who live here rather than people passing through.",
            "It is also, practically speaking, the best time to see a property, to walk "
            "a street you are considering, or to have the kind of conversation that does "
            "not fit into an afternoon.",
        ],
    },
    {
        "slug": "places-worth-knowing",
        "category": "Places",
        "title": "Places Worth Knowing",
        "excerpt": "A considered guide to rooms, roads and addresses that reward "
                   "returning.",
        "image": "journal-places.jpg",
        "alt": "A quiet Riviera terrace at golden hour.",
        "date": "2026-04-02",
        "meta_description": "Rooms, roads and addresses on the French Riviera that reward "
                            "returning — a considered guide from TORRE Society in "
                            "Nice and Monaco.",
        "body": [
            "The places worth knowing are rarely the loudest. They are found in the "
            "details: a view that changes at dusk, a host who remembers, a route taken "
            "for the pleasure of the detour. These are the addresses TORRE Society "
            "returns to.",
            "A good address is not a secret for the sake of being one. It is simply a "
            "place that has decided what it is, and has no interest in being everything "
            "to everyone.",
            "We keep a short list rather than a long one, and we would rather send three "
            "people to the right table than thirty to a fashionable one.",
        ],
    },
    {
        "slug": "from-nice-to-monaco",
        "category": "Riviera",
        "title": "From Nice to Monaco",
        "excerpt": "A short distance, several worlds, and the best way to move between "
                   "them.",
        "image": "journal-nice-monaco.jpg",
        "alt": "The coastal road between Nice and Monaco.",
        "date": "2026-05-14",
        "meta_description": "The coast road from Nice to Monaco: the transitions, pauses "
                            "and private viewpoints that make the journey part of the "
                            "destination.",
        "body": [
            "From the old streets of Nice to the harbour lights of Monaco, the coast "
            "shifts in tone every few kilometres. The pleasure lies in the transitions — "
            "the roads, pauses and private viewpoints that turn a journey into part of "
            "the destination.",
            "Thirty minutes separate the two on a clear morning. The Basse Corniche hugs "
            "the water through Villefranche and Beaulieu; the Moyenne Corniche climbs "
            "for the view; the Grande Corniche is for people who are not in a hurry.",
            "Between them sit Saint-Jean-Cap-Ferrat, Èze and Cap d'Ail — three very "
            "different ideas of what living on this coast can mean.",
        ],
    },
    {
        "slug": "the-watch",
        "category": "Watches",
        "title": "The Watch",
        "excerpt": "Why the right watch is less a statement than a quiet record of time.",
        "image": "journal-the-watch.jpg",
        "alt": "A wristwatch catching golden light above water at sunset.",
        "date": "2026-06-09",
        "meta_description": "Provenance, patience and a well-trained eye — how TORRE "
                            "Society thinks about collectible timepieces between Nice, "
                            "Monaco, Geneva and Dubai.",
        "body": [
            "A watch carries more than precision. It carries a point of view, a history "
            "and the confidence to be noticed only by those who look closely. We consider "
            "the pieces that reward patience, provenance and a well-trained eye.",
            "The collecting world between Nice, Monaco, Geneva and Dubai is small enough "
            "that reputation travels faster than any listing. That is an advantage when "
            "you are introduced, and a disadvantage when you are not.",
            "The right piece is usually the one you stop thinking about after you buy it.",
        ],
    },
    {
        "slug": "private-dinner-monaco",
        "category": "Events",
        "title": "Private Dinner — Monaco",
        "excerpt": "An evening shaped around the table, the view and the people invited "
                   "to share it.",
        "image": "journal-private-dinner.jpg",
        "alt": "An intimate dinner table set for an evening gathering.",
        "date": "2026-07-21",
        "meta_description": "How a private dinner in Monaco is shaped — the table, the "
                            "view and the people invited to share it. Notes from "
                            "TORRE Society on the Riviera.",
        "body": [
            "Some evenings need very little decoration. A considered menu, a room with a "
            "view, a small table and the right conversation are enough. In Monaco, the "
            "most memorable dinners are often the ones that feel discovered rather than "
            "announced.",
            "The work happens before the guests arrive: the guest list, the seating, the "
            "pace of the evening. Done properly, none of it is visible.",
            "Twelve is usually the right number. Beyond that, an evening becomes an "
            "event, and an event is a different thing entirely.",
        ],
    },
    {
        "slug": "a-place-to-return-to",
        "category": "Lifestyle",
        "title": "A Place to Return To",
        "excerpt": "The rarest luxury is an address that feels familiar from the first "
                   "visit.",
        "image": "journal-return.jpg",
        "alt": "Warm interior light in a Riviera residence at dusk.",
        "date": "2026-09-03",
        "meta_description": "The rarest luxury is an address that feels familiar from the "
                            "first visit — on returning, and why it matters more than "
                            "novelty on the French Riviera.",
        "body": [
            "To return is to recognise what matters. The light at a certain hour, the "
            "welcome that never becomes routine, the sense that the place has kept a "
            "small space for you. TORRE Society is built around those rare relationships.",
            "Most of what we do is repeat business in the truest sense: the same people, "
            "over years, in different contexts.",
            "A network is not a list of contacts. It is a short list of people who would "
            "take your call.",
        ],
    },
]

FAQ = [
    ("What is TORRE Society?",
     "TORRE Society is a private network based in Nice, on the French Riviera, founded "
     "by Alexandre Torre. It connects people, places and opportunities across four "
     "worlds: realty, watches, events and lifestyle."),
    ("Where does TORRE Society operate?",
     "The network is based on the French Riviera — Nice, Monaco, Saint-Jean-Cap-Ferrat, "
     "Cannes and Antibes — with connections extending to Monaco, Geneva, Dubai, Paris, "
     "Milan and worldwide."),
    ("Who runs TORRE Society?",
     "Alexandre Torre is the Principal of TORRE Society. He can be reached directly by "
     "email at " + SITE["email"] + " or by telephone on " + SITE["phone_display"] + "."),
    ("What are the four worlds of TORRE Society?",
     "Realty covers architecture, residences and exceptional places. Watches covers "
     "timepieces shaped by precision and heritage. Events covers private gatherings "
     "curated with distinction. Lifestyle covers art de vivre, travel and refined "
     "experiences."),
    ("How do I join or get an introduction?",
     "Access is by private introduction. Send a request through the contact form, write "
     "to " + SITE["email"] + ", or message on WhatsApp. Each enquiry is answered "
     "personally."),
    ("Is TORRE Society an estate agency?",
     "No. TORRE Society is a private network of relationships rather than an agency. It "
     "makes introductions between people, places and opportunities, including "
     "properties that are never publicly listed."),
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
             "This site is hosted by Netlify, Inc. Server logs may record IP addresses "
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
             "Netlify, Inc., 512 2nd Street, Suite 200, San Francisco, CA 94107, "
             "United States — netlify.com."),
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
