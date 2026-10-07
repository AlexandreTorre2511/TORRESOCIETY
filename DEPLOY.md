# Déployer TORRE Society sur Netlify

Le site est **déjà construit** : aucune compilation, aucune dépendance npm.
Le dossier à publier est `public/`.

---

## Méthode A — Glisser-déposer (2 minutes, pour tester)

1. Aller sur **https://app.netlify.com/drop**
2. Glisser le dossier **`public/`** dans la zone de la page
   (⚠️ le dossier `public`, pas le dossier `torre-society`)
3. Netlify donne immédiatement une URL de test du type
   `https://charming-kelpie-a1b2c3.netlify.app`

Limite : pour mettre à jour, il faut re-glisser le dossier à chaque fois.
Pour un site de production, préférer la méthode B.

---

## Méthode B — GitHub + Netlify (recommandé)

### 1. Mettre le projet sur GitHub

```bash
cd torre-society
git init
git add .
git commit -m "Nouveau site TORRE Society"
```

Créer un dépôt **privé** `torre-society` sur github.com, puis :

```bash
git remote add origin https://github.com/AlexandreTorre2511/torre-society.git
git branch -M main
git push -u origin main
```

### 2. Connecter Netlify

1. https://app.netlify.com → **Add new site** → **Import an existing project**
2. **Deploy with GitHub** → autoriser → choisir `torre-society`
3. Netlify lit `netlify.toml` et pré-remplit tout seul :

   | Champ | Valeur |
   |---|---|
   | Branch to deploy | `main` |
   | Build command | *(vide)* |
   | Publish directory | `public` |

4. **Deploy site**

Désormais, chaque `git push` redéploie le site automatiquement, et chaque
pull request génère une preview isolée (déjà configurée en `noindex`).

### 3. Mettre à jour plus tard

```bash
# après avoir modifié content.py
python3 build.py
git add -A && git commit -m "Mise à jour du Journal" && git push
```

---

## Méthode C — Netlify CLI

```bash
npm install -g netlify-cli
netlify login
netlify init        # la première fois : lie le dossier à un site Netlify
netlify deploy --prod
```

---

## Brancher le domaine torresociety.com

### Votre configuration actuelle (vérifiée le 07/10/2026)

| | |
|---|---|
| Registrar | **OVH** |
| Serveurs DNS | `dns200.anycast.me` / `ns200.anycast.me` (DNS OVH) |
| `torresociety.com` → | `103.169.142.6` (**Canva**) |
| `www.torresociety.com` → | `103.169.142.6` (**Canva**) |
| E-mail | MX `mx1/mx2/mx3.mail.ovh.net` + SPF `include:mx.ovh.com` |
| TTL | 300 s → la bascule prend environ 5 minutes |

> ⚠️ **Ne pas déléguer les serveurs DNS à Netlify.** Une messagerie OVH est
> active sur ce domaine. Changer les serveurs de noms couperait la réception
> des e-mails tant que les MX ne seraient pas recréés côté Netlify. On garde
> donc le DNS chez OVH et on modifie seulement deux enregistrements.

### Étape 1 — Déclarer le domaine dans Netlify

1. Netlify → votre site → **Domain management** → **Add a domain**
2. Saisir `torresociety.com` → **Verify** → **Add domain**
3. Netlify ajoute automatiquement `torresociety.com` *et* `www.torresociety.com`
4. Les deux apparaissent en **« Awaiting External DNS »** — c'est normal,
   on s'en occupe à l'étape suivante
5. Noter l'URL technique du site, du type `nom-du-site.netlify.app` :
   elle sert à l'étape 2

### Étape 2 — Modifier la zone DNS chez OVH

OVH Manager → **Web Cloud** → **Noms de domaine** → `torresociety.com`
→ onglet **Zone DNS**

**a) L'enregistrement A du domaine racine**

Repérer la ligne `torresociety.com.` de type **A** qui vaut `103.169.142.6`
→ bouton **…** → **Modifier** → remplacer la cible par :

```
75.2.60.5
```

**b) L'enregistrement de www**

Repérer la ligne `www` de type **A** (valeur `103.169.142.6`)
→ **Supprimer**, puis **Ajouter une entrée** → type **CNAME** :

| Champ | Valeur |
|---|---|
| Sous-domaine | `www` |
| Cible | `nom-du-site.netlify.app.` |

⚠️ Le **point final** après `.netlify.app` est obligatoire chez OVH.

**c) Ce qu'il ne faut surtout pas toucher**

- les 3 enregistrements **MX** (`mx1`, `mx2`, `mx3.mail.ovh.net`) → vos e-mails
- le TXT **SPF** `v=spf1 include:mx.ovh.com -all` → vos e-mails
- les enregistrements **NS** → la zone elle-même

**d) Facultatif, une fois la migration terminée**

Supprimer le TXT `canva-domain-verify=…` et le TXT `1|www.torresociety.com`,
qui ne servaient qu'à Canva.

Valider avec **Appliquer la configuration**.

### Étape 3 — Attendre et vérifier

Le TTL est à 300 secondes : comptez **5 à 30 minutes** (jusqu'à 24 h dans le
pire des cas chez certains fournisseurs d'accès).

```bash
dig +short A torresociety.com        # doit renvoyer 75.2.60.5
dig +short CNAME www.torresociety.com # doit renvoyer nom-du-site.netlify.app.
dig +short MX torresociety.com        # doit TOUJOURS renvoyer les mx*.mail.ovh.net
```

### Étape 4 — Activer le HTTPS

Dès que `dig` renvoie `75.2.60.5` :

1. Netlify → **Domain management** → **HTTPS** → **Verify DNS configuration**
2. Puis **Provision certificate** — Let's Encrypt, automatique et gratuit
3. Patienter 1 à 2 minutes, puis ouvrir `https://torresociety.com`

### Étape 5 — Fixer le domaine principal

**Domain management** → à côté de `torresociety.com` → **Options** →
**Set as primary domain**. La redirection `www` → domaine racine est déjà
écrite dans `netlify.toml`.

## Activer le formulaire de contact

Le formulaire utilise **Netlify Forms** — rien à coder, mais une case à cocher :

1. **Site configuration → Forms → Enable form detection**
2. Redéployer une fois (Netlify scanne le HTML au déploiement et détecte
   l'attribut `data-netlify="true"`)
3. Envoyer un message test depuis `/contact/`
4. Les réponses apparaissent dans **Forms → contact**
5. **Forms → Form notifications → Add notification → Email notification**
   → destinataire : `alexandretorrepro@gmail.com`

Un champ pot-de-miel (`company`) filtre déjà les robots. Pour aller plus loin :
**Forms → Spam filtering → Enable reCAPTCHA**.

Quota gratuit : 100 soumissions par mois.

---

## Après la mise en ligne — référencement

### Google Search Console
1. https://search.google.com/search-console → **Ajouter une propriété**
   → *Préfixe d'URL* → `https://torresociety.com`
2. Validation : méthode **Balise HTML**. Coller la balise fournie dans la
   fonction `head()` de `build.py`, régénérer, redéployer.
   (Ou méthode **DNS**, plus propre, si le DNS est chez Netlify.)
3. **Sitemaps** → soumettre `sitemap.xml`
4. **Inspection d'URL** → coller `https://torresociety.com/` → *Demander
   l'indexation*. Répéter pour les 4 pages univers.

### Bing Webmaster Tools
https://www.bing.com/webmasters → importer depuis Search Console en un clic.
**Bing alimente aussi ChatGPT Search et Copilot** — c'est le levier GEO le
plus direct.

### Google Business Profile
Créer une fiche **Nice, France** pour TORRE Society et y mettre
`https://torresociety.com` en site web. C'est ce qui fait apparaître
l'entreprise sur les requêtes locales (« réseau privé Nice », « Côte d'Azur »).

### Vérifications techniques

| Outil | À contrôler |
|---|---|
| https://pagespeed.web.dev | viser 95+ sur mobile |
| https://search.google.com/test/rich-results | les données structurées sont lues |
| https://validator.schema.org | le JSON-LD est valide |
| https://www.opengraph.xyz | l'aperçu des partages est correct |
| `curl -s https://torresociety.com \| grep "<h1"` | le H1 est bien dans le HTML servi |

Cette dernière commande est le test décisif : avec l'ancien site Canva elle ne
renvoyait rien, parce que la page était entièrement construite en JavaScript.

---

## Dépannage

| Symptôme | Cause probable |
|---|---|
| Page blanche | mauvais *publish directory* — doit être `public` |
| CSS absent | le dossier `assets/` n'a pas été envoyé |
| Formulaire sans effet | *form detection* non activée, ou pas de redéploiement depuis |
| 404 sur `/realty/` | `pretty_urls` désactivé dans Netlify |
| HTTPS en échec | DNS pas encore propagé — attendre puis *Verify DNS configuration* |
