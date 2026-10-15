#!/usr/bin/env bash
# Downloads the free Pexels photographs used by the original design and places
# them under public/assets/img/ with the filenames the site expects.
#
# The remaining slots came from Canva assets that cannot be downloaded here.
# They are filled with a temporary stand-in so the layout renders; replace them
# with your own exports (see public/assets/img/README.md).

set -euo pipefail
cd "$(dirname "$0")/.."
DIR="public/assets/img"
mkdir -p "$DIR"

get() { # get <pexels-id> <target.jpg>
  echo "  ↓ $2"
  curl -sSL "https://images.pexels.com/photos/$1/pexels-photo-$1.jpeg?auto=compress&cs=tinysrgb&w=2400" -o "$DIR/$2"
}

echo "Downloading Pexels photographs…"
get 2261165  lifestyle-riviera.jpg
get 2261165  journal-places.jpg
get 21255276 season-spring-terrace.jpg
get 31383441 season-autumn-yachts.jpg
get 15485078 season-winter-menton.jpg
get 37621245 how-it-works-old-nice.jpg
get 21255276 journal-nice-monaco.jpg
get 11956743 journal-morning-riviera.jpg
get 1503520  journal-private-dinner.jpg

echo "Creating temporary stand-ins for the Canva assets…"
for f in hero-nice-riviera.jpg riviera-dive.jpg society-captain-watch.jpg \
         worldwide-skyline.jpg season-summer-monaco.jpg journal-return.jpg; do
  [ -f "$DIR/$f" ] || cp "$DIR/journal-morning-riviera.jpg" "$DIR/$f"
done
for f in realty-villa.jpg watches-blue-dial.jpg events-fireworks.jpg journal-the-watch.jpg; do
  [ -f "$DIR/$f" ] || cp "$DIR/journal-private-dinner.jpg" "$DIR/$f"
done

echo
echo "Done. Replace these with your own exports before launch:"
sed -n '/^| /p' "$DIR/README.md" 2>/dev/null || true
