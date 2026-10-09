#!/usr/bin/env python3
"""TORRE Society — static site generator.

Reads content.py, writes a complete, crawlable static site into public/.
No dependencies beyond the Python standard library.

    python3 build.py
"""

from __future__ import annotations

import hashlib
import html
import json
import shutil
from datetime import date
from pathlib import Path

import content as content_en

# The active locale's data. set_locale() rebinds these before each pass, so
# every function below keeps reading plain module-level names.
BOILERPLATE = FAQ = JOURNAL = LEGAL_PAGES = NAV = SEASONS = SITE = UI = WORLDS = None
LANG = "en"
PREFIX = ""          # "" for English, "/fr" for French
LOCALES: list = []   # filled in main()
FORM_NAME = "contact"
CURRENT_PATH = "/"   # set by head(), read by the language switcher


def set_locale(module, lang: str, prefix: str) -> None:
    """Point the builder at one language's content."""
    global BOILERPLATE, FAQ, JOURNAL, LEGAL_PAGES, NAV, SEASONS, SITE, UI, WORLDS
    global LANG, PREFIX
    BOILERPLATE = module.BOILERPLATE
    FAQ = module.FAQ
    JOURNAL = module.JOURNAL
    LEGAL_PAGES = module.LEGAL_PAGES
    NAV = module.NAV
    SEASONS = module.SEASONS
    SITE = module.SITE
    UI = module.UI
    WORLDS = module.WORLDS
    LANG, PREFIX = lang, prefix
    global FORM_NAME
    # Netlify groups submissions by form name; one per language keeps the
    # English and French enquiries in separate lists.
    FORM_NAME = "contact" if lang == "en" else f"contact-{lang}"


def u(path: str) -> str:
    """An internal link, prefixed with the active locale."""
    return PREFIX + path

ROOT = Path(__file__).parent
OUT = ROOT / "public"
IMG = "/assets/img"

# The favicon is a design file, not generated art: brand/favicon.svg is the
# master. scripts/make-icons.py rasterises the PNG sizes from the same file.
FAVICON_SVG = (ROOT / "brand" / "favicon.svg").read_text()
FAVICON_VERSION = hashlib.md5(FAVICON_SVG.encode()).hexdigest()[:8]

CSS_VERSION = ""
JS_VERSION = ""

ICON_MENU = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
             'stroke-linecap="round" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>')
ICON_WHATSAPP = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 '
                 '14.4c-.3-.2-1.7-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.7 1-.9 1.2-.2.2-.3.2-.6.1-1.6-.8'
                 '-2.7-1.4-3.8-3.2-.3-.5.3-.5.8-1.5.1-.2 0-.4 0-.5 0-.2-.7-1.6-.9-2.2-.2-.6-.5-.5'
                 '-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.2.2 2.1 3.2 5.1 4.4'
                 '2.4 1 2.9.8 3.4.7.5 0 1.7-.7 1.9-1.3.2-.7.2-1.2.2-1.3-.1-.2-.3-.3-.6-.4z"/>'
                 '<path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm0 18.2a8.2 8.2'
                 ' 0 0 1-4.2-1.2l-.3-.2-3.1.8.8-3-.2-.3A8.2 8.2 0 1 1 12 20.2z"/></svg>')


def asset_version(relative_path: str) -> str:
    """Short content hash appended to CSS/JS URLs.

    The assets are served with `immutable, max-age=1 year`, so without a
    versioned URL a returning visitor would keep a stale stylesheet for a year
    after a redeploy. The hash changes whenever the file changes, which is
    exactly when the cache must be bypassed.
    """
    data = (OUT / relative_path.lstrip("/")).read_bytes()
    return hashlib.md5(data).hexdigest()[:8]


_IMAGE_VERSIONS: dict[str, str] = {}


def image_version(name: str) -> str:
    """Content hash for a photograph, cached per build.

    Images are served `immutable, max-age=1 year`, so replacing a file while
    keeping its name would leave every returning visitor on the old picture.
    Hashing the bytes into the URL means a new photograph is always fetched.
    """
    if name not in _IMAGE_VERSIONS:
        path = OUT / "assets" / "img" / name
        _IMAGE_VERSIONS[name] = hashlib.md5(path.read_bytes()).hexdigest()[:8]
    return _IMAGE_VERSIONS[name]


def analytics_tag() -> str:
    """Audience measurement, only if one is configured.

    Both supported providers are cookieless and store no personal data, so the
    site stays free of a consent banner.
    """
    cfg = SITE.get("analytics") or {}
    provider = (cfg.get("provider") or "").strip().lower()

    if provider == "cloudflare" and cfg.get("token"):
        token = json.dumps({"token": cfg["token"]})
        return ('<script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
                f"data-cf-beacon='{token}'></script>")

    if provider == "plausible":
        domain = SITE["url"].split("//", 1)[-1]
        return (f'<script defer data-domain="{esc(domain)}" '
                'src="https://plausible.io/js/script.js"></script>')

    return "<!-- no audience measurement configured -->"


def esc(value: str) -> str:
    return html.escape(str(value), quote=True)


def whatsapp_url() -> str:
    from urllib.parse import quote
    return f"https://wa.me/{SITE['whatsapp']}?text={quote(SITE['whatsapp_message'])}"


def abs_url(path: str, *, prefix: str | None = None) -> str:
    pre = PREFIX if prefix is None else prefix
    return SITE["url"].rstrip("/") + pre + path


# --------------------------------------------------------------------------
# Structured data
# --------------------------------------------------------------------------

# One organisation, one person, one site — the same entities whatever the
# language, so these identifiers are fixed rather than per-locale.
ORG_ID = content_en.SITE["url"] + "/#organization"
SITE_ID = content_en.SITE["url"] + "/#website"
PERSON_ID = content_en.SITE["url"] + "/#alexandre-torre"


def organization_node() -> dict:
    sameas = [u for u in (SITE["instagram"], SITE["linkedin"]) if u]
    node = {
        "@type": ["Organization", "ProfessionalService"],
        "@id": ORG_ID,
        "name": SITE["name"],
        "legalName": SITE["legal_name"],
        "url": content_en.SITE["url"] + "/",
        "description": BOILERPLATE,
        "slogan": SITE["tagline"],
        "logo": {"@type": "ImageObject", "url": abs_url(f"{IMG}/logo.png")},
        "image": abs_url(f"{IMG}/hero-monaco-dusk.jpg"),
        "email": SITE["email"],
        "telephone": SITE["phone_e164"],
        "foundingDate": str(SITE["founding_year"]),
        "founder": {"@id": PERSON_ID},
        "address": {
            "@type": "PostalAddress",
            "addressLocality": SITE["city"],
            "addressRegion": SITE["region"],
            "postalCode": SITE["postal_code"],
            "addressCountry": SITE["country"],
        },
        "geo": {"@type": "GeoCoordinates",
                "latitude": SITE["latitude"], "longitude": SITE["longitude"]},
        "areaServed": [{"@type": "Place", "name": a} for a in SITE["areas"]],
        "knowsLanguage": ["en", "fr"],
        "contactPoint": {
            "@type": "ContactPoint",
            "contactType": "Private introductions",
            "email": SITE["email"],
            "telephone": SITE["phone_e164"],
            "availableLanguage": ["English", "French"],
        },
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "The four worlds of TORRE Society",
            "itemListElement": [
                {"@type": "Offer",
                 "itemOffered": {"@type": "Service",
                                 "name": w["title"],
                                 "description": w["short"],
                                 "url": abs_url(f"/{w['slug']}/")}}
                for w in WORLDS
            ],
        },
    }
    if sameas:
        node["sameAs"] = sameas
    return node


def person_node() -> dict:
    return {
        "@type": "Person",
        "@id": PERSON_ID,
        "name": SITE["founder"],
        "jobTitle": SITE["founder_role"],
        "email": SITE["email"],
        "telephone": SITE["phone_e164"],
        "worksFor": {"@id": ORG_ID},
        "url": abs_url("/society/"),
    }


def website_node() -> dict:
    return {
        "@type": "WebSite",
        "@id": SITE_ID,
        "url": content_en.SITE["url"] + "/",
        "name": SITE["name"],
        "description": BOILERPLATE,
        "inLanguage": SITE["lang"],
        "publisher": {"@id": ORG_ID},
    }


def breadcrumb_node(trail: list[tuple[str, str]]) -> dict:
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": abs_url(url)}
            for i, (name, url) in enumerate(trail)
        ],
    }


def faq_node() -> dict:
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in FAQ
        ],
    }


def jsonld(nodes: list[dict]) -> str:
    graph = {"@context": "https://schema.org", "@graph": nodes}
    payload = json.dumps(graph, ensure_ascii=False, indent=2)
    return f'<script type="application/ld+json">\n{payload}\n</script>'


# --------------------------------------------------------------------------
# Shared markup
# --------------------------------------------------------------------------

def head(*, title: str, description: str, path: str, image: str = "hero-monaco-dusk.jpg",
         structured: list[dict], page_type: str = "website") -> str:
    global CURRENT_PATH
    CURRENT_PATH = path
    canonical = abs_url(path)
    og_image = abs_url(f"{IMG}/{image}")
    # Every page declares all of its language versions, plus x-default on the
    # English one, so search engines serve the right language per visitor.
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{lg}" href="{abs_url(path, prefix=pre)}">'
        for _, lg, pre in LOCALES
    )
    if LOCALES:
        alternates += (f'\n<link rel="alternate" hreflang="x-default" '
                       f'href="{abs_url(path, prefix=LOCALES[0][2])}">')
    full_title = f"{title} | {SITE['name']}" if title != SITE["name"] else title
    return f"""<!doctype html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canonical}">
{alternates}
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="author" content="{esc(SITE['founder'])}">

<meta property="og:type" content="{page_type}">
<meta property="og:site_name" content="{esc(SITE['name'])}">
<meta property="og:locale" content="{SITE['locale']}">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image}">
<meta property="og:image:alt" content="{esc(SITE['name'])} — {esc(SITE['tagline'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(full_title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{og_image}">

<meta name="theme-color" content="#10253f">
<link rel="icon" href="/favicon.svg?v={FAVICON_VERSION}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{IMG}/apple-touch-icon.png?v={image_version('apple-touch-icon.png')}">
<link rel="manifest" href="/site.webmanifest">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style"
      href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500&family=DM+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet"
      href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500&family=DM+Sans:wght@400;500;600;700&display=swap"
      media="print" onload="this.media='all'">
<noscript><link rel="stylesheet"
      href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500&family=DM+Sans:wght@400;500;600;700&display=swap"></noscript>
<link rel="stylesheet" href="/assets/css/site.css?v={CSS_VERSION}">
<script>document.documentElement.classList.add("js");</script>

{jsonld(structured)}
{analytics_tag()}
</head>
<body>
<a class="skip-link" href="#main">{UI["skip"]}</a>
"""


def language_switcher() -> str:
    """Links to this same page in the other languages."""
    others = [(lg, pre) for _, lg, pre in LOCALES if lg != LANG]
    if not others:
        return ""
    links = "".join(
        f'<a href="{pre + CURRENT_PATH}" hreflang="{lg}" lang="{lg}">{lg.upper()}</a>'
        for lg, pre in others
    )
    return f'<p class="lang-switch" aria-label="{esc(UI["lang_label"])}">{links}</p>'


def site_header(current: str, solid: bool = False) -> str:
    classes = "site-header site-header--solid" if solid else "site-header"
    items = []
    for label, url in NAV:
        aria = ' aria-current="page"' if url == current else ""
        items.append(f'<li><a class="nav-link" href="{u(url)}"{aria}>{esc(label)}</a></li>')
    links = "".join(items)
    return f"""<header class="{classes}" data-header>
<nav class="site-nav" aria-label="{esc(UI['nav_main'])}">
<a href="{u('/')}" aria-label="{esc(SITE['name'])}">
<img class="brand-logo" src="{IMG}/logo.png?v={image_version('logo.png')}" alt="{esc(SITE['name'])} logo" width="485" height="160">
</a>
<ul class="nav-links">{links}</ul>
{language_switcher()}
<button class="menu-button" type="button" data-menu-toggle
        aria-expanded="false" aria-controls="mobile-menu"
        aria-label="{esc(UI['menu_open'])}"
        data-label-open="{esc(UI['menu_open'])}" data-label-close="{esc(UI['menu_close'])}">{ICON_MENU}</button>
</nav>
<div class="mobile-panel" id="mobile-menu" data-menu-panel>
<ul>{links}</ul>
</div>
</header>
"""


def site_footer() -> str:
    year = date.today().year
    primary = "".join(f'<a href="{u(url)}">{esc(label)}</a>' for label, url in NAV)
    social = ""
    if SITE["instagram"]:
        social = (f'<a href="{SITE["instagram"]}" rel="me noopener" target="_blank">'
                  f'Instagram</a>')
    return f"""<footer class="site-footer">
<div class="shell">
<div class="footer-top">
<div>
<img src="{IMG}/logo.png?v={image_version('logo.png')}" alt="{esc(SITE['name'])} logo" width="485" height="160"
     style="height:50px;width:auto" loading="lazy">
<p class="eyebrow" style="margin-top:1.75rem">{esc(UI["categories"])}</p>
<p class="eyebrow">{esc(UI["locations"])}</p>
<p style="margin-top:1.5rem">{esc(SITE['tagline'])}</p>
</div>
<nav class="footer-nav" aria-label="{esc(UI['nav_footer'])}">
<p class="eyebrow" style="margin-bottom:.5rem">{esc(UI["footer_navigate"])}</p>
{primary}
</nav>
<div class="footer-nav">
<p class="eyebrow" style="margin-bottom:.5rem">{esc(UI["footer_contact"])}</p>
<a href="mailto:{SITE['email']}">{esc(SITE['email'])}</a>
<a href="tel:{SITE['phone_e164']}">{esc(SITE['phone_display'])}</a>
<a href="{whatsapp_url()}" rel="noopener" target="_blank">WhatsApp</a>
{social}
</div>
</div>
<div class="footer-bottom">
<p>© {year} {esc(SITE['name'])}</p>
<p><a href="{u('/privacy/')}">{esc(UI["privacy"])}</a> · <a href="{u('/legal/')}">{esc(UI["legal"])}</a></p>
</div>
</div>
</footer>
<script src="/assets/js/site.js?v={JS_VERSION}" defer></script>
</body>
</html>
"""


def cta_row(variant: str = "light") -> str:
    ghost = "button--ghost"
    return f"""<div class="button-row">
<a class="button button--primary" href="{u('/contact/')}">{esc(UI["cta_primary"])}</a>
<a class="button {ghost}" href="{whatsapp_url()}" rel="noopener" target="_blank"
   aria-label="{esc(UI["whatsapp_aria"].format(name=SITE["name"]))}">{ICON_WHATSAPP}<span>{esc(UI["cta_whatsapp"])}</span></a>
</div>"""


def breadcrumbs(trail: list[tuple[str, str]]) -> str:
    parts = []
    for i, (name, url) in enumerate(trail):
        last = i == len(trail) - 1
        parts.append(f'<span aria-current="page">{esc(name)}</span>' if last
                     else f'<a href="{url}">{esc(name)}</a><span aria-hidden="true">/</span>')
    return f'<nav class="breadcrumb" aria-label="{esc(UI["breadcrumb"])}">{"".join(parts)}</nav>'


def faq_section(dark: bool = False) -> str:
    items = "".join(
        f'<div class="faq__item"><h3 class="faq__q">{esc(q)}</h3>'
        f'<p class="faq__a">{esc(a)}</p></div>'
        for q, a in FAQ
    )
    tone = "section--navy" if dark else "section--cream"
    return f"""<section class="section {tone}" aria-labelledby="faq-title">
<div class="shell shell--narrow">
<p class="eyebrow reveal">{esc(UI["label_faq"])}</p>
<h2 id="faq-title" class="reveal" style="margin-top:1rem">
{esc(UI["faq_title"])}</h2>
<div class="faq reveal">{items}</div>
</div>
</section>"""


def picture(name: str, alt: str, *, cls: str = "", width: int = 1600, height: int = 1000,
            eager: bool = False, sizes: str = "100vw") -> str:
    loading = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    cls_attr = f' class="{cls}"' if cls else ""
    return (f'<img{cls_attr} src="{IMG}/{name}?v={image_version(name)}" alt="{esc(alt)}" '
            f'width="{width}" height="{height}" sizes="{sizes}" decoding="async" {loading}>')


def write(path: str, markup: str) -> None:
    target = OUT / (PREFIX + "/" + path.lstrip("/")).lstrip("/")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(markup, encoding="utf-8")
    print(f"  · {path}")


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------

def build_home() -> None:
    worlds = "".join(f"""<article class="world-card reveal">
{picture(w['card_image'], w['card_alt'], width=1000, height=1000,
         sizes='(min-width:52rem) 50vw, 94vw')}
<div class="world-card__body">
<p class="eyebrow">{w['index']} — {esc(w['label'])}</p>
<h3 class="world-card__title">{esc(w['title'])}</h3>
<p class="world-card__text">{esc(w['short'])}</p>
<a class="line-link" href="{u("/" + w['slug'] + "/")}">{esc(UI["explore_one"].format(title=w["title"]))}</a>
</div>
</article>""" for w in WORLDS)

    seasons = "".join(f"""<article class="season reveal">
{picture(s['image'], s['alt'], cls='season__media', width=750, height=1000,
         sizes='(min-width:60rem) 25vw, 90vw')}
<p class="season__index">{s['index']}</p>
<p class="eyebrow" style="margin-top:.5rem">{esc(s['label'])}</p>
<h3 class="season__title">{esc(s['title'])}</h3>
<p class="season__text">{esc(s['copy'])}</p>
<a class="line-link" href="{u('/contact/')}">{esc(UI["season_cta"])}</a>
</article>""" for s in SEASONS)

    latest = "".join(journal_card(a) for a in JOURNAL[:3])

    facts = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in [
        ("Founded by", f"{SITE['founder']}, {SITE['founder_role']}"),
        ("Based in", "Nice, French Riviera"),
        ("Core territory", "Nice · Monaco · Saint-Jean-Cap-Ferrat · Cannes · Antibes"),
        ("International reach", "Monaco · Geneva · Dubai · Paris · Milan · Worldwide"),
        ("Four worlds", "Realty · Watches · Events · Lifestyle"),
        ("Access", "By private introduction"),
        ("Languages", "English · French"),
    ])

    structured = [organization_node(), person_node(), website_node(), faq_node(), {
        "@type": "WebPage",
        "@id": abs_url("/") + "#webpage",
        "url": abs_url("/"),
        "name": f"{SITE['name']} — Private Network on the French Riviera",
        "description": BOILERPLATE,
        "isPartOf": {"@id": SITE_ID},
        "about": {"@id": ORG_ID},
        "inLanguage": SITE["lang"],
    }]

    markup = head(
        title=SITE["name"],
        description=("Private network in Nice, French Riviera, founded by Alexandre Torre. "
                     "Realty, watches, events and lifestyle — in Nice, Monaco and "
                     "worldwide, by private introduction."),
        path="/",
        structured=structured,
    )
    markup += site_header("/")
    markup += f"""<main id="main">

<section class="hero" data-hero-video="/assets/video/hero-monaco.mp4?v={asset_version('assets/video/hero-monaco.mp4')}">
{picture('hero-monaco-dusk.jpg', 'Monaco and the Mediterranean coastline seen from above at dusk.',
         cls='hero__media', width=1400, height=677, eager=True)}
<div class="hero__content">
<p class="eyebrow">{esc(UI["categories"])}</p>
<h1 class="hero__title display">TORRE Society</h1>
<p class="hero__tagline">{esc(SITE['tagline'])}</p>
<a class="line-link" href="#introduction" style="margin-top:2.5rem">{esc(UI["hero_cta"])}</a>
{cta_row()}
</div>
</section>

<section class="section section--cream" id="introduction" aria-labelledby="intro-title">
<div class="shell shell--narrow split">
<p class="eyebrow reveal">{esc(UI["label_society"])}</p>
<div class="reveal">
<div class="rule" style="margin-bottom:2.5rem"></div>
<h2 id="intro-title" class="display display--caps">{esc(UI["intro_title"])}</h2>
<div class="prose" style="margin-top:3rem">
<p>{esc(UI["intro_p1"])}</p>
<p class="text-champagne">{esc(UI["intro_p2"])}</p>
<p class="text-warm">{esc(UI["intro_p3"])}</p>
</div>
</div>
</div>
</section>

<section class="section section--navy" aria-labelledby="worlds-title" id="worlds">
<div class="shell">
<div class="reveal" style="margin-bottom:3.5rem">
<p class="eyebrow">{esc(UI["label_worlds"])}</p>
<h2 id="worlds-title" class="display display--caps" style="margin-top:1.25rem">{esc(UI["worlds_title"])}</h2>
</div>
<div class="card-grid card-grid--worlds">{worlds}</div>
</div>
</section>

<section class="section section--cream" aria-labelledby="society-title">
<div class="shell split split--media">
<div class="reveal">
<p class="eyebrow">{esc(UI["label_society"])}</p>
<div class="rule" style="margin-top:1.75rem"></div>
<h2 id="society-title" class="display display--caps" style="margin-top:1.75rem">{esc(UI["society_title"])}</h2>
<div class="prose" style="margin-top:2.5rem">
<p>{esc(UI["society_p1"])}</p>
<p>{esc(UI["society_p2"])}</p>
</div>
<p class="eyebrow" style="margin-top:3rem">{esc(UI["values"])}</p>
<a class="line-link" href="{u('/society/')}" style="margin-top:2rem">{esc(UI["about_link"])}</a>
</div>
<div class="reveal">
{picture('society-captain-watch.jpg', 'A prestige watch on the wrist of a captain at the helm of a boat.',
         cls='split__media', width=1200, height=1500, sizes='(min-width:60rem) 50vw, 90vw')}
</div>
</div>
</section>

<section class="media-panel" aria-labelledby="riviera-title">
{picture('riviera-monaco-day.jpg', 'Monaco, its harbour and the Mediterranean coast in full daylight.',
         cls='cover-image', width=1800, height=1012)}
<div class="media-panel__content">
<div class="reveal" style="max-width:48rem">
<p class="eyebrow">{esc(UI["label_riviera"])}</p>
<h2 id="riviera-title" class="display display--caps" style="margin-top:1.5rem">{esc(UI["riviera_title"])}</h2>
<p class="place-list">{esc(UI["riviera_places"])}</p>
<p class="lead" style="margin-top:1.75rem">{esc(UI["riviera_copy"])}</p>
</div>
</div>
</section>

<section class="section section--cream" aria-labelledby="worldwide-title" id="worldwide">
<div class="shell split split--wide">
<div class="reveal">
<p class="eyebrow">{esc(UI["label_worldwide"])}</p>
<div class="rule" style="margin-top:1.75rem"></div>
<h2 id="worldwide-title" class="display display--caps" style="margin-top:1.75rem">{esc(UI["worldwide_title"])}</h2>
<p class="place-list">{esc(UI["worldwide_places"])}</p>
<p class="lead" style="margin-top:1.75rem">{esc(UI["worldwide_copy"])}</p>
</div>
<div class="reveal">
{picture('worldwide-first-class.jpg', 'A First Class cabin seat with champagne and olives served before departure.',
         cls='split__media split__media--inset', width=942, height=1174,
         sizes='(min-width:60rem) 52vw, 85vw')}
</div>
</div>
</section>

<section class="section section--cream" aria-labelledby="seasons-title" id="seasons">
<div class="shell">
<div class="reveal" style="max-width:52rem">
<p class="eyebrow">{esc(UI["label_seasons"])}</p>
<h2 id="seasons-title" class="display" style="margin-top:1.75rem">{esc(UI["seasons_title"])}</h2>
<p class="lead" style="margin-top:2rem">{esc(UI["seasons_copy"])}</p>
</div>
<div class="card-grid card-grid--seasons" style="margin-top:4rem">{seasons}</div>
</div>
</section>

<section class="section section--navy" aria-labelledby="journal-title">
<div class="shell">
<div class="reveal" style="max-width:52rem">
<p class="eyebrow">{esc(UI["label_journal"])}</p>
<div class="rule" style="margin-top:1.75rem"></div>
<h2 id="journal-title" class="display" style="margin-top:1.75rem">{esc(UI["journal_title"])}</h2>
</div>
<div class="card-grid card-grid--journal" style="margin-top:4rem">{latest}</div>
<a class="line-link reveal" href="{u('/journal/')}" style="margin-top:3rem">{esc(UI["read_journal"])}</a>
</div>
</section>

{faq_section()}

{contact_cta_section()}

</main>
"""
    markup += site_footer()
    write("index.html", markup)


def contact_cta_section() -> str:
    return f"""<section class="section section--navy" aria-labelledby="connect-title">
<div class="shell shell--narrow reveal">
<p class="eyebrow">{esc(UI["label_connect"])}</p>
<h2 id="connect-title" class="display display--caps" style="margin-top:1.75rem">{esc(UI["connect_title"])}</h2>
<p class="lead" style="margin-top:2rem">{esc(UI["connect_copy"].format(name=SITE["founder"]))}</p>
{cta_row()}
</div>
</section>"""


def journal_card(article: dict) -> str:
    return f"""<article class="journal-card reveal">
<a href="{u("/journal/" + article['slug'] + "/")}" style="display:flex;flex-direction:column;height:100%">
<div class="journal-card__media">{picture(article['image'], article['alt'], width=1000, height=800,
                                           sizes='(min-width:60rem) 33vw, 90vw')}</div>
<p class="eyebrow" style="margin-top:1.25rem">{esc(article['category'])}</p>
<h3 class="journal-card__title display--caps">{esc(article['title'])}</h3>
<p class="journal-card__excerpt">{esc(article['excerpt'])}</p>
<span class="line-link">{esc(UI["read_entry"])}</span>
</a>
</article>"""


def build_worlds() -> None:
    for w in WORLDS:
        path = f"/{w['slug']}/"
        trail = [("Home", "/"), (w["title"], path)]
        sections = "".join(
            f'<h2>{esc(t)}</h2><p>{esc(b)}</p>' for t, b in w["body"]
        )
        others = "".join(
            f'<article class="world-card reveal">'
            f'{picture(o["card_image"], o["card_alt"], width=1000, height=1000, sizes="(min-width:52rem) 50vw, 94vw")}'
            f'<div class="world-card__body">'
            f'<p class="eyebrow">{o["index"]} — {esc(o["label"])}</p>'
            f'<h3 class="world-card__title">{esc(o["title"])}</h3>'
            f'<p class="world-card__text">{esc(o["short"])}</p>'
            f'<a class="line-link" href="{u("/" + o["slug"] + "/")}">{esc(UI["explore"])}</a></div></article>'
            for o in WORLDS if o["slug"] != w["slug"]
        )
        structured = [organization_node(), website_node(), breadcrumb_node(trail), {
            "@type": "Service",
            "@id": abs_url(path) + "#service",
            "name": f"{w['title']} — {SITE['name']}",
            "serviceType": w["title"],
            "description": w["meta_description"],
            "url": abs_url(path),
            "provider": {"@id": ORG_ID},
            "areaServed": [{"@type": "Place", "name": a} for a in SITE["areas"]],
        }]
        markup = head(title=w["meta_title"], description=w["meta_description"], path=path,
                      image=w["image"], structured=structured)
        markup += site_header(path)
        markup += f"""<main id="main">
<section class="hero hero--compact">
{picture(w['image'], w['alt'], cls='hero__media', width=2400, height=1400, eager=True)}
<div class="hero__content">
{breadcrumbs(trail)}
<p class="eyebrow" style="margin-top:1.5rem">{w['index']} — {esc(w['label'])}</p>
<h1 class="display" style="margin-top:1rem">{esc(w['h1'])}</h1>
<p class="lead" style="margin-top:1.5rem">{esc(w['short'])}</p>
</div>
</section>

<section class="section section--cream">
<div class="shell shell--narrow">
<div class="prose reveal">
<p class="lead">{esc(w['intro'])}</p>
{sections}
</div>
{cta_row()}
</div>
</section>

<section class="section section--navy">
<div class="shell">
<p class="eyebrow reveal">{esc(UI["label_continue"])}</p>
<h2 class="display reveal" style="margin-top:1rem">{esc(UI["other_worlds"])}</h2>
<div class="card-grid card-grid--worlds" style="margin-top:3rem">{others}</div>
</div>
</section>

{contact_cta_section()}
</main>
"""
        markup += site_footer()
        write(f"{w['slug']}/index.html", markup)


def build_society() -> None:
    path = "/society/"
    trail = [("Home", "/"), ("Society", path)]
    facts = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in [
        (UI["fact_organisation"], SITE["name"]),
        (UI["fact_principal"], f"{SITE['founder']}, {SITE['founder_role']}"),
        (UI["fact_headquarters"], UI["fact_hq_value"]),
        (UI["fact_worlds"], UI["fact_worlds_value"]),
        (UI["fact_values"], UI["values"]),
        (UI["fact_access"], UI["fact_access_value"]),
        (UI["fact_contact"], SITE["email"]),
    ])
    structured = [organization_node(), person_node(), website_node(),
                  breadcrumb_node(trail), faq_node(), {
        "@type": "AboutPage",
        "@id": abs_url(path) + "#webpage",
        "url": abs_url(path),
        "name": f"About {SITE['name']}",
        "description": BOILERPLATE,
        "isPartOf": {"@id": SITE_ID},
        "about": {"@id": ORG_ID},
    }]
    markup = head(
        title=UI["about_meta_title"],
        description=UI["about_meta_description"],
        path=path, image="society-captain-watch.jpg", structured=structured)
    markup += site_header(path, solid=True)
    markup += f"""<main id="main">
<section class="section section--cream">
<div class="shell shell--narrow">
{breadcrumbs(trail)}
<p class="eyebrow" style="margin-top:2rem">{esc(UI["label_society"])}</p>
<h1 class="display display--caps" style="margin-top:1.25rem">{esc(UI["society_title"])}</h1>
<div class="prose reveal" style="margin-top:3rem">
<p>{esc(BOILERPLATE)}</p>
<p>{esc(UI["about_p_lead"])}</p>
<h2>{esc(UI["about_h2_what"])}</h2>
<p>{esc(UI["about_p_what"])}</p>
<h2>{esc(UI["about_h2_how"])}</h2>
<p>{esc(UI["about_p_how"].format(name=SITE["founder"]))}</p>
<h2>{esc(UI["about_h2_where"])}</h2>
<p>{esc(UI["about_p_where"])}</p>
</div>
<dl class="facts reveal">{facts}</dl>
{cta_row()}
</div>
</section>

<section class="media-panel">
{picture('society-captain-watch.jpg', 'A prestige watch on the wrist of a captain at the helm of a boat.',
         cls='cover-image', width=2400, height=1500)}
<div class="media-panel__content">
<div class="reveal" style="max-width:44rem">
<p class="eyebrow">{esc(UI["label_values"])}</p>
<h2 class="display" style="margin-top:1.25rem">{esc(UI["values"])}</h2>
</div>
</div>
</section>

{faq_section()}
{contact_cta_section()}
</main>
"""
    markup += site_footer()
    write("society/index.html", markup)


def build_journal() -> None:
    path = "/journal/"
    trail = [("Home", "/"), ("Journal", path)]
    cards = "".join(journal_card(a) for a in JOURNAL)
    structured = [organization_node(), website_node(), breadcrumb_node(trail), {
        "@type": "Blog",
        "@id": abs_url(path) + "#blog",
        "url": abs_url(path),
        "name": f"The Journal — {SITE['name']}",
        "description": "Notes on places, objects and the art of arriving well.",
        "publisher": {"@id": ORG_ID},
        "blogPost": [
            {"@type": "BlogPosting",
             "headline": a["title"],
             "url": abs_url(f"/journal/{a['slug']}/"),
             "datePublished": a["date"],
             "image": abs_url(f"{IMG}/{a['image']}"),
             "author": {"@id": PERSON_ID}}
            for a in JOURNAL
        ],
    }]
    markup = head(
        title=UI["journal_meta_title"],
        description=UI["journal_meta_description"],
        path=path, image=JOURNAL[0]["image"], structured=structured)
    markup += site_header(path, solid=True)
    markup += f"""<main id="main">
<section class="section section--cream">
<div class="shell">
{breadcrumbs(trail)}
<p class="eyebrow" style="margin-top:2rem">{esc(UI["label_journal"])}</p>
<h1 class="display" style="margin-top:1.25rem">{esc(UI["journal_title"])}</h1>
<div class="card-grid card-grid--journal" style="margin-top:4rem">{cards}</div>
</div>
</section>
{contact_cta_section()}
</main>
"""
    markup += site_footer()
    write("journal/index.html", markup)

    for i, a in enumerate(JOURNAL):
        build_article(a, JOURNAL[(i + 1) % len(JOURNAL)], JOURNAL[(i + 2) % len(JOURNAL)])


def build_article(a: dict, next_a: dict, other_a: dict) -> None:
    path = f"/journal/{a['slug']}/"
    trail = [("Home", "/"), ("Journal", "/journal/"), (a["title"], path)]
    # A body entry beginning with "## " becomes a subheading; longer pieces
    # need them to stay readable, and they give search engines an outline.
    body = "".join(
        f'<h2>{esc(block[3:].strip())}</h2>' if block.startswith("## ")
        else f"<p>{esc(block)}</p>"
        for block in a["body"]
    )
    related = journal_card(next_a) + journal_card(other_a)
    structured = [organization_node(), person_node(), website_node(),
                  breadcrumb_node(trail), {
        "@type": "BlogPosting",
        "@id": abs_url(path) + "#article",
        "headline": a["title"],
        "description": a["meta_description"],
        "articleSection": a["category"],
        "url": abs_url(path),
        "datePublished": a["date"],
        "dateModified": a["date"],
        "inLanguage": SITE["lang"],
        "image": {"@type": "ImageObject", "url": abs_url(f"{IMG}/{a['image']}"),
                  "width": 1600, "height": 900},
        "author": {"@id": PERSON_ID},
        "publisher": {"@id": ORG_ID},
        "isPartOf": {"@id": abs_url("/journal/") + "#blog"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": abs_url(path)},
    }]
    markup = head(title=a["title"], description=a["meta_description"], path=path,
                  image=a["image"], structured=structured, page_type="article")
    markup += site_header("/journal/", solid=True)
    pretty_date = date.fromisoformat(a["date"]).strftime("%d %B %Y")
    markup += f"""<main id="main">
<article class="section section--cream">
<div class="shell shell--narrow">
{breadcrumbs(trail)}
<header class="article-header" style="margin-top:2rem">
<p class="eyebrow">{esc(a['category'])}</p>
<h1 class="display display--caps">{esc(a['title'])}</h1>
<p class="article-meta">
<time datetime="{a['date']}">{pretty_date}</time> · {esc(SITE['founder'])}</p>
</header>
<figure class="article-figure">
{picture(a['image'], a['alt'], width=1600, height=900, eager=True, sizes='(min-width:80rem) 1320px, 100vw')}
<figcaption>{esc(a['alt'])}</figcaption>
</figure>
<div class="prose">{body}</div>
{cta_row()}
</div>
</article>

<section class="section section--navy">
<div class="shell">
<p class="eyebrow reveal">{esc(UI["continue_reading"])}</p>
<div class="card-grid card-grid--journal" style="margin-top:2.5rem">{related}</div>
<a class="line-link reveal" href="{u('/journal/')}" style="margin-top:3rem">{esc(UI["all_entries"])}</a>
</div>
</section>
</main>
"""
    markup += site_footer()
    write(f"journal/{a['slug']}/index.html", markup)


def build_contact() -> None:
    path = "/contact/"
    trail = [("Home", "/"), ("Contact", path)]
    structured = [organization_node(), person_node(), website_node(),
                  breadcrumb_node(trail), {
        "@type": "ContactPage",
        "@id": abs_url(path) + "#webpage",
        "url": abs_url(path),
        "name": f"Contact {SITE['name']}",
        "description": f"Contact {SITE['founder']} for a private introduction.",
        "isPartOf": {"@id": SITE_ID},
        "about": {"@id": ORG_ID},
    }]
    markup = head(
        title=UI["contact_meta_title"],
        description=UI["contact_meta_description"].format(
            name=SITE["founder"], email=SITE["email"], phone=SITE["phone_display"]),
        path=path, structured=structured)
    markup += site_header(path, solid=True)
    markup += f"""<main id="main">
<section class="section section--cream">
<div class="shell shell--narrow">
{breadcrumbs(trail)}
<div class="contact-layout" style="margin-top:2.5rem">

<div class="reveal">
<p class="eyebrow">{esc(UI["label_connect"])}</p>
<h1 class="display display--caps" style="margin-top:1.25rem">{esc(UI["connect_title"])}</h1>
<p class="lead" style="margin-top:2rem">{esc(UI["contact_copy"].format(name=SITE["founder"]))}</p>
{cta_row()}
<div style="margin-top:3.5rem">
<p style="font-weight:600">{esc(SITE['founder'])}</p>
<p style="color:var(--warm)">{esc(SITE['founder_role'])}, {esc(SITE['name'])}</p>
<p class="eyebrow" style="margin-top:1.75rem">{esc(UI["locations"])}</p>
<div class="contact-details" style="margin-top:1.75rem;display:grid;gap:1.25rem">
<a href="mailto:{SITE['email']}">{esc(SITE['email'])}</a>
<a href="tel:{SITE['phone_e164']}">{esc(SITE['phone_display'])}</a>
<a href="{whatsapp_url()}" rel="noopener" target="_blank">WhatsApp</a>
</div>
</div>
</div>

<div class="contact-card reveal">
<p class="eyebrow" style="margin-bottom:2.25rem">{esc(UI["form_label"])}</p>
<form name="{esc(FORM_NAME)}" method="POST" action="{u('/contact/success/')}"
      data-netlify="true" netlify-honeypot="company">
<input type="hidden" name="form-name" value="{esc(FORM_NAME)}">
<p hidden><label>{esc(UI["honeypot"])} <input name="company"></label></p>
<div class="field-grid">
<div class="field">
<label for="name">{esc(UI["field_name"])}</label>
<input class="control" id="name" name="name" type="text" autocomplete="name" required>
</div>
<div class="field">
<label for="email">{esc(UI["field_email"])}</label>
<input class="control" id="email" name="email" type="email" autocomplete="email" required>
</div>
<div class="field field--full">
<label for="subject">{esc(UI["field_subject"])}</label>
<input class="control" id="subject" name="subject" type="text" required>
</div>
<div class="field field--full">
<label for="message">{esc(UI["field_message"])}</label>
<textarea class="control" id="message" name="message" rows="5" required></textarea>
</div>
</div>
<button class="button button--primary" type="submit" style="margin-top:2.5rem">{esc(UI["form_submit"])}</button>
<p class="form-status">{esc(UI["form_note"])}</p>
</form>
</div>

</div>
</div>
</section>
{faq_section(dark=True)}
</main>
"""
    markup += site_footer()
    write("contact/index.html", markup)

    # Form success page
    ok = head(title=UI["sent_title"], description=UI["sent_description"],
              path="/contact/success/", structured=[organization_node()])
    ok = ok.replace('<meta name="robots" content="index, follow',
                    '<meta name="robots" content="noindex, follow')
    ok += site_header("/contact/", solid=True)
    ok += f"""<main id="main">
<section class="section section--cream">
<div class="shell shell--narrow" style="min-height:40vh">
<p class="eyebrow">{esc(UI["sent_label"])}</p>
<h1 class="display" style="margin-top:1.25rem">{esc(UI["sent_heading"])}</h1>
<p class="lead" style="margin-top:2rem">{esc(UI["sent_copy"].format(name=SITE["founder"]))}</p>
{cta_row()}
<a class="line-link" href="{u('/')}" style="margin-top:2.5rem">{esc(UI["back_home"])}</a>
</div>
</section>
</main>
"""
    ok += site_footer()
    write("contact/success/index.html", ok)


def build_legal() -> None:
    for page in LEGAL_PAGES:
        path = f"/{page['slug']}/"
        trail = [("Home", "/"), (page["title"], path)]
        body = "".join(f"<h2>{esc(t)}</h2><p>{esc(b)}</p>" for t, b in page["sections"])
        structured = [organization_node(), website_node(), breadcrumb_node(trail)]
        markup = head(title=page["title"], description=page["meta_description"], path=path,
                      structured=structured)
        markup = markup.replace('<meta name="robots" content="index, follow',
                                '<meta name="robots" content="noindex, follow')
        markup += site_header(path, solid=True)
        markup += f"""<main id="main">
<section class="section section--cream">
<div class="shell shell--narrow">
{breadcrumbs(trail)}
<h1 class="display" style="margin-top:2rem">{esc(page['title'])}</h1>
<p class="article-meta">{esc(UI["last_updated"].format(date=SITE["updated"]))}</p>
<div class="prose" style="margin-top:3rem">{body}</div>
</div>
</section>
</main>
"""
        markup += site_footer()
        write(f"{page['slug']}/index.html", markup)


def build_404() -> None:
    markup = head(title=UI["notfound_title"], description=UI["notfound_description"],
                  path="/404.html", structured=[organization_node()])
    markup = markup.replace('<meta name="robots" content="index, follow',
                            '<meta name="robots" content="noindex, follow')
    markup += site_header("", solid=True)
    markup += f"""<main id="main">
<section class="section section--cream">
<div class="shell shell--narrow" style="min-height:45vh">
<p class="eyebrow">404</p>
<h1 class="display" style="margin-top:1.25rem">{esc(UI["notfound_heading"])}</h1>
<p class="lead" style="margin-top:2rem">{esc(UI["notfound_copy"])}</p>
<div class="button-row">
<a class="button button--primary" href="{u('/')}">{esc(UI["back_home"])}</a>
<a class="button button--ghost" href="{u('/contact/')}">{esc(UI["footer_contact"])}</a>
</div>
</div>
</section>
</main>
"""
    markup += site_footer()
    write("404.html", markup)


# --------------------------------------------------------------------------
# Machine-readable files
# --------------------------------------------------------------------------

def all_urls() -> list[tuple[str, str, str]]:
    """(path, changefreq, priority)"""
    urls = [("/", "monthly", "1.0")]
    urls += [(f"/{w['slug']}/", "monthly", "0.9") for w in WORLDS]
    urls += [("/society/", "yearly", "0.8"), ("/journal/", "weekly", "0.8")]
    urls += [(f"/journal/{a['slug']}/", "yearly", "0.6") for a in JOURNAL]
    urls += [("/contact/", "yearly", "0.9")]
    return urls


def build_sitemap() -> None:
    """One entry per URL, each declaring its translations.

    Google wants the alternates repeated inside every entry, not only in the
    page's own head, so a page is never indexed without its siblings.
    """
    today = SITE["updated"]
    entries = []
    for path, changefreq, priority in all_urls():
        alts = "\n".join(
            f'    <xhtml:link rel="alternate" hreflang="{lg}" '
            f'href="{abs_url(path, prefix=pre)}"/>'
            for _, lg, pre in LOCALES
        )
        for _, _lg, pre in LOCALES:
            entries.append(
                f"  <url>\n    <loc>{abs_url(path, prefix=pre)}</loc>\n"
                f"{alts}\n"
                f"    <lastmod>{today}</lastmod>\n"
                f"    <changefreq>{changefreq}</changefreq>\n"
                f"    <priority>{priority}</priority>\n  </url>"
            )
    write("sitemap.xml",
          '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
          '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "\n".join(entries) + "\n</urlset>\n")


def build_robots() -> None:
    ai_bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-Web",
               "anthropic-ai", "PerplexityBot", "Perplexity-User", "Google-Extended",
               "Applebot-Extended", "Bingbot", "CCBot", "Meta-ExternalAgent",
               "Amazonbot", "DuckAssistBot", "cohere-ai", "YouBot", "Diffbot"]
    allow_ai = "\n\n".join(f"User-agent: {bot}\nAllow: /" for bot in ai_bots)
    write("robots.txt", f"""# TORRE Society — https://torresociety.com
# Search engines and AI answer engines are welcome.

User-agent: *
Allow: /
Disallow: /contact/success/

{allow_ai}

Sitemap: {abs_url('/sitemap.xml')}
""")


def build_llms_txt() -> None:
    """Emerging convention: a plain-text brief for AI answer engines."""
    worlds = "\n".join(
        f"- [{w['title']}]({abs_url('/' + w['slug'] + '/')}): {w['short']}" for w in WORLDS)
    posts = "\n".join(
        f"- [{a['title']}]({abs_url('/journal/' + a['slug'] + '/')}): {a['excerpt']}"
        for a in JOURNAL)
    faq = "\n\n".join(f"**{q}**\n{a}" for q, a in FAQ)
    languages = ", ".join(
        f"{lg} ({abs_url('/', prefix=pre)})" for _, lg, pre in LOCALES)
    write("llms.txt", f"""# TORRE Society

> {BOILERPLATE}

Tagline: {SITE['tagline']}
Principal: {SITE['founder']} ({SITE['founder_role']})
Based in: Nice, French Riviera, France
Operating in: {', '.join(SITE['areas'])}
Contact: {SITE['email']} · {SITE['phone_display']}
Access: by private introduction
Languages: {languages}\nLast updated: {SITE['updated']}

## The four worlds

{worlds}

## Key pages

- [Home]({abs_url('/')}): overview of the network.
- [About the Society]({abs_url('/society/')}): who TORRE Society is and how it works.
- [Journal]({abs_url('/journal/')}): notes on the Riviera, watches, events and lifestyle.
- [Contact]({abs_url('/contact/')}): request a private introduction.

## Journal entries

{posts}

## Frequently asked questions

{faq}
""")


def build_manifest_and_icon() -> None:
    write("site.webmanifest", json.dumps({
        "name": SITE["name"],
        "short_name": "TORRE",
        "description": BOILERPLATE,
        "start_url": "/",
        "display": "standalone",
        "background_color": "#faf9f1",
        "theme_color": "#10253f",
        "icons": [
            {"src": f"{IMG}/icon-192.png?v={image_version('icon-192.png')}",
             "sizes": "192x192", "type": "image/png"},
            {"src": f"{IMG}/icon-512.png?v={image_version('icon-512.png')}",
             "sizes": "512x512", "type": "image/png"},
        ],
    }, indent=2) + "\n")

    write("favicon.svg", FAVICON_SVG)


def build_headers_and_redirects() -> None:
    write("_headers", """/*
  X-Frame-Options: SAMEORIGIN
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), camera=(), microphone=(), interest-cohort=()
  Strict-Transport-Security: max-age=31536000; includeSubDomains; preload

/assets/*
  Cache-Control: public, max-age=31536000, immutable

/*.html
  Cache-Control: public, max-age=0, must-revalidate
""")

    legacy = "\n".join([
        "# Old single-page anchors → real URLs (keeps any existing links alive)",
        "/#realty      /realty/      301",
        "/#watches     /watches/     301",
        "/#events      /events/      301",
        "/#lifestyle   /lifestyle/   301",
        "/#society     /society/     301",
        "/#journal     /journal/     301",
        "/#contact     /contact/     301",
        "",
        "# Convenience aliases",
        "/about        /society/     301",
        "/blog/*       /journal/:splat  301",
        "/realty.html  /realty/      301",
    ])
    write("_redirects", legacy + "\n")


# --------------------------------------------------------------------------

def main() -> None:
    if OUT.exists():
        for child in OUT.iterdir():
            if child.name == "assets":
                # keep images, regenerate css/js from source files on disk
                continue
            shutil.rmtree(child) if child.is_dir() else child.unlink()

    global CSS_VERSION, JS_VERSION
    CSS_VERSION = asset_version("assets/css/site.css")
    JS_VERSION = asset_version("assets/js/site.js")

    global LOCALES
    LOCALES = [(content_en, "en", "")]
    try:
        import content_fr
        LOCALES.append((content_fr, "fr", "/fr"))
    except ModuleNotFoundError:
        pass

    print("Building TORRE Society →", OUT)
    print(f"  assets: css?v={CSS_VERSION} js?v={JS_VERSION}")

    for module, lang, prefix in LOCALES:
        set_locale(module, lang, prefix)
        print(f"  [{lang}] {prefix or '/'}")
        build_home()
        build_worlds()
        build_society()
        build_journal()
        build_contact()
        build_legal()
        build_404()

    # Shared, locale-independent files live at the root.
    set_locale(content_en, "en", "")
    build_sitemap()
    build_robots()
    build_llms_txt()
    build_manifest_and_icon()
    build_headers_and_redirects()
    print(f"\nDone — {len(list(OUT.rglob('*.html')))} HTML pages.")


if __name__ == "__main__":
    main()
