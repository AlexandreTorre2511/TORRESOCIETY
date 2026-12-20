#!/usr/bin/env bash
# Re-downloads the free Pexels photographs used by the site and places them
# under public/assets/img/ with the filenames the build expects.
#
# Only the Pexels-sourced photographs are listed here. The others
# (hero-monaco-dusk, riviera-monaco-day, realty-villa, watches-chronograph,
# events-fireworks, lifestyle-dolce-vita, worldwide-first-class,
# season-summer-monaco and the logo) are committed to the repository and are
# not fetched by this script.
#
# Several photographs are portrait at the source and are served in landscape
# slots, so they are cropped by Pexels on the way down — that is what the
# h= and fit=crop parameters are for. Do not drop them: without the crop the
# subject ends up outside the frame the CSS shows.
#
# The widths are not decoration either. Each one is the longest side the
# layout can actually use, at 2× for retina — see scripts/optimise-images.py,
# which carries the same numbers. Asking Pexels for the right width is how
# these files stay under 300 KB: one compression from their master, instead of
# downloading something oversized and squeezing it afterwards.

set -euo pipefail
cd "$(dirname "$0")/.."
DIR="public/assets/img"
mkdir -p "$DIR"

get() { # get <pexels-id> <target.jpg> [extra-query]
  echo "  ↓ $2"
  curl -sSL "https://images.pexels.com/photos/$1/pexels-photo-$1.jpeg?auto=compress&cs=tinysrgb&${3:-w=2400}" \
    -o "$DIR/$2"
}

echo "Seasons — home page cards (quarter width, object-fit cover on 3:4)"
get 21255276 season-spring-terrace.jpg
get 31383441 season-autumn-yachts.jpg
get 15485078 season-winter-menton.jpg     "w=800&h=1200&fit=crop"

echo "How it works — home split panel (capped at 28rem by site.css)"
get 37621245 how-it-works-old-nice.jpg    "w=900&h=1200&fit=crop"

echo "The Society — home split panel and /society/ banner"
get 21255282 society-port-nice.jpg        "w=1400&h=933&fit=crop"

echo "Journal — article cards and article banners (landscape, 3:2)"
get 36202514 journal-nice-dawn-beach.jpg  "w=1400&h=933&fit=crop"
get 36287038 journal-eze-rooftops.jpg     "w=1400&h=933&fit=crop"
get 20841509 journal-coast-road-nice.jpg  "w=1400&h=933&fit=crop&crop=bottom"
get 29300746 journal-vintage-watch.jpg    "w=1400&h=933&fit=crop"
get 19986463 journal-dinner-table.jpg     "w=1400&h=933&fit=crop"
get 32568261 journal-menton-dusk.jpg      "w=1400&h=933&fit=crop"

echo
echo "Done. See public/assets/img/README.md for what each file is used for."
