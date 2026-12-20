#!/usr/bin/env bash
# Keeps every photograph under its weight budget. Re-run it after dropping new
# images into public/assets/img/.
#
#   ./scripts/optimise-images.sh
#   ./scripts/optimise-images.sh --dry-run
#
# The work is in scripts/optimise-images.py — same Python the build already
# needs. The earlier version of this script drove `sips`, which exists only on
# macOS, so it could not be re-run from the Windows machine the site is also
# edited from. What each file is allowed to weigh, and the longest side the
# layout can actually use, are documented there.

set -euo pipefail
cd "$(dirname "$0")/.."

# `command -v python3` is not enough on Windows: it finds the Microsoft Store
# stub, which exits 49 instead of running anything. Ask the interpreter.
for py in python3 python py; do
  if "$py" -c "" >/dev/null 2>&1; then
    exec "$py" scripts/optimise-images.py "$@"
  fi
done

echo "python3 introuvable — il est déjà nécessaire pour build.py." >&2
exit 1
