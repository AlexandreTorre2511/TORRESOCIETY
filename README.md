# TORRE Society — site statique

Site refait à partir du code Canva d'origine : **HTML statique multi-pages**,
sans framework, sans étape de build obligatoire, pensé pour le référencement
classique (SEO) et pour les moteurs de réponse IA (GEO).

```
torre-society/
├── content.py          ← tout le contenu éditorial (le seul fichier à modifier)
├── build.py            ← générateur : lit content.py, écrit public/
├── netlify.toml        ← configuration Netlify
├── scripts/
│   └── fetch-images.sh ← télécharge les photos Pexels d'origine
└── public/             ← LE SITE : c'est ce dossier qu'on déploie
    ├── index.html
    ├── realty/  watches/  events/  lifestyle/
    ├── society/  journal/  contact/
    ├── journal/<6 articles>/
    ├── privacy/  legal/  404.html
    ├── robots.txt  sitemap.xml  llms.txt  site.webmanifest
    ├── _headers  _redirects
    └── assets/{css,js,img}
```

## Langues

Le site est bilingue. L'anglais est servi à la racine, le français sous `/fr/`.

| | |
|---|---|
| `content.py` | contenu anglais |
| `content_fr.py` | contenu français, mêmes clés |
| `build.py` | ne contient **aucun texte visible** |

Les deux modules exposent les mêmes noms. `build.py` construit une passe par
langue ; ajouter une troisième langue revient à écrire un `content_xx.py` et à
l'ajouter à la liste `LOCALES` dans `main()`.

Les 101 textes d'interface vivent dans le dictionnaire `UI` de chaque module.
Si une clé manque d'un côté, la génération échoue — c'est voulu.

Les adresses, le téléphone et les coordonnées ne sont définis qu'une fois, dans
`content.py` ; `content_fr.py` les reprend et ne surcharge que ce qui change.

## Vérifier avant de publier

```bash
python3 build.py && python3 scripts/audit.py
```

L'audit contrôle les liens morts, les textes alternatifs manquants, les images
sans empreinte de cache, le JSON-LD, le nombre de `h1`, et les gabarits non
interprétés.

## Modifier le site

Deux façons, au choix :

1. **Éditer directement le HTML** dans `public/`. Rien d'autre à faire.
2. **Éditer `content.py`** puis régénérer :

   ```bash
   python3 build.py
   ```

   La deuxième méthode garantit que les titres, métadonnées, fil d'Ariane,
   `sitemap.xml`, `llms.txt` et les données structurées JSON-LD restent
   cohérents sur les 18 pages.

## Avant la mise en ligne

- [ ] Exporter les visuels Canva — voir `public/assets/img/README.md`
- [ ] Remplacer `logo.svg` par le vrai logo (un substitut typographique est fourni)
- [ ] Renseigner `SITE["instagram"]` et `SITE["linkedin"]` dans `content.py`
- [ ] Vérifier `SITE["latitude"]` / `SITE["longitude"]` et l'adresse postale
- [ ] Compresser les images (viser < 300 Ko, < 450 Ko pour le hero)

## Ce qui a changé par rapport au site Canva

| | Avant | Après |
|---|---|---|
| Rendu | `<body><div id="root"></div></body>` — tout en JavaScript | HTML complet servi directement |
| Pages indexables | 1 | 18 |
| `<title>` | « SITE - TORRE SOCIETY » | unique et descriptif par page |
| `meta description` | absente | présente partout |
| `canonical` | absente | présente partout |
| Données structurées | aucune | Organization, ProfessionalService, Person, Service ×4, BlogPosting ×6, FAQPage, BreadcrumbList |
| `robots.txt` | 404 | présent, avec autorisation explicite des robots IA |
| `llms.txt` | absent | présent |
| Open Graph / Twitter | partiel | complet |
| CSS/JS tiers | Tailwind CDN + Lucide (bloquants) | 0 — CSS et JS maison, ~20 Ko |
| Formulaire | SDK Canva | Netlify Forms (natif, anti-spam inclus) |
| Articles du Journal | modales sans URL | 6 pages avec leur propre URL |
| Mentions légales | liens morts vers `#contact` | pages `/legal/` et `/privacy/` |

## Prévisualiser en local

```bash
python3 -m http.server 8080 --directory public
```

Puis ouvrir http://localhost:8080

## Hébergement

Le site est hébergé par Cloudflare (Workers). Chaque envoi sur la branche `main` le met en ligne automatiquement.
Le formulaire est reçu par `cloudflare/worker.js`, qui envoie la demande par e-mail ; l’adresse de réception se règle dans `wrangler.jsonc` et doit être validée dans Cloudflare (Email Service).
`netlify.toml` est conservé le temps de la transition.
