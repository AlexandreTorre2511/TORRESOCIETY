#!/usr/bin/env bash
# Resizes and compresses every photograph to the size it is actually displayed at.
# Re-run it after dropping new images into public/assets/img/.
#
#   ./scripts/optimise-images.sh
#
# Widths are derived from the `sizes` attributes in the built pages: a photo
# shown in a quarter-width card never needs to be 2000px wide.

set -euo pipefail
cd "$(dirname "$0")/.."
DIR="public/assets/img"

fit() { # fit <width> <quality> <file...>
  local w=$1 q=$2; shift 2
  for f in "$@"; do
    [ -f "$DIR/$f" ] || continue
    # Never enlarge: sips would happily upscale a 736px photo to the target.
    local long; long=$(sips -g pixelWidth -g pixelHeight "$DIR/$f" 2>/dev/null \
      | awk '/pixel/{print $2}' | sort -rn | head -1)
    if [ -n "$long" ] && [ "$long" -le "$w" ]; then
      printf "  %-32s %5d Ko    déjà à la bonne taille\n" "$f" "$(( $(stat -f%z "$DIR/$f") / 1024 ))"
      continue
    fi
    local before; before=$(stat -f%z "$DIR/$f")
    # cap the LONGEST side: portrait photos need limiting on height, not width
    sips --resampleHeightWidthMax "$w" -s format jpeg -s formatOptions "$q" "$DIR/$f" --out "$DIR/$f" >/dev/null 2>&1
    local after; after=$(stat -f%z "$DIR/$f")
    printf "  %-32s %5d Ko -> %4d Ko\n" "$f" $((before/1024)) $((after/1024))
  done
}

echo "Full-bleed (hero, banners)"
fit 1800 48 hero-monaco-dusk.jpg riviera-monaco-day.jpg

echo "Half-width (world cards, split sections)"
fit 1400 52 realty-villa.jpg watches-chronograph.jpg events-fireworks.jpg \
            lifestyle-dolce-vita.jpg society-port-nice.jpg

echo "Third-width"
# Portrait 1152x2048 at 175 KB already: the guard below leaves it alone.
fit 2048 60 worldwide-first-class.jpg

echo "Journal cards"
fit 1200 55 journal-nice-dawn-beach.jpg journal-eze-rooftops.jpg \
            journal-coast-road-nice.jpg journal-vintage-watch.jpg \
            journal-dinner-table.jpg journal-menton-dusk.jpg

echo "Season cards (quarter width)"
fit 800 55 season-spring-garden.jpg season-summer-monaco.jpg \
           season-autumn-collector.jpg season-winter-alpine.jpg

echo
echo "Total: $(du -sh "$DIR" | cut -f1)"
