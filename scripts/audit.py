#!/usr/bin/env python3
"""Checks the built site. Run after every build.

    python3 scripts/audit.py
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).parent.parent / "public"
problems = []
descriptions = {}

for page in sorted(ROOT.rglob("*.html")):
    name = page.relative_to(ROOT)
    html = page.read_text()

    # Unrendered template syntax — a plain string where an f-string was meant.
    for leak in re.findall(r"\{(?:esc|u)\(|\{UI\[|\{SITE\[", html):
        problems.append(f"{name}: gabarit non interprété ({leak})")
        break

    for link in re.findall(r'(?:href|src|data-hero-video)="(/[^"]+)"', html):
        target = ROOT / link.split("?")[0].lstrip("/")
        if link.endswith("/"):
            target = target / "index.html"
        if not target.exists():
            problems.append(f"{name}: lien mort {link}")

    for img in re.findall(r'<img[^>]*>', html):
        if 'alt="' not in img:
            problems.append(f"{name}: image sans alt")
        src = re.search(r'src="([^"]+)"', img)
        if src and src.group(1).endswith((".jpg", ".png")) and "?v=" not in src.group(1):
            problems.append(f"{name}: image sans empreinte {src.group(1)}")

    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            json.loads(block)
        except Exception as exc:
            problems.append(f"{name}: JSON-LD invalide ({exc})")

    if len(re.findall(r"<h1[ >]", html)) != 1:
        problems.append(f"{name}: {len(re.findall(r'<h1[ >]', html))} éléments h1")

    if '<meta charset="utf-8">' not in html:
        problems.append(f"{name}: charset manquant")

    if 'rel="canonical"' not in html:
        problems.append(f"{name}: canonical manquant")

    meta = re.search(r'<meta name="description" content="(.*?)"', html, re.S)
    if meta:
        descriptions[str(name)] = meta.group(1)

# A French page serving the English description means a string was left
# hard-coded in build.py instead of living in content.py / content_fr.py.
# That is exactly how the home page shipped an English sentence to French
# search results, with every other check passing.
for fr_name, text in descriptions.items():
    if fr_name.startswith("fr/") and descriptions.get(fr_name[3:]) == text:
        problems.append(f"{fr_name}: description identique à la version anglaise")

pages = len(list(ROOT.rglob("*.html")))
if problems:
    print(f"{pages} pages — {len(problems)} problème(s) :")
    for p in problems:
        print("  ✗", p)
    sys.exit(1)
print(f"{pages} pages — aucun problème.")
