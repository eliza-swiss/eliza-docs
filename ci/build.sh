#!/usr/bin/env bash
# Ein leerer Ausgabeordner verhindert alte Dateien aus einem früheren Build.
set -euo pipefail
cd "$(dirname "$0")/.."
case "${1:-}" in
  vorschau) url=http://127.0.0.1:18082/ ;;
  release) url=https://docs.eliza.swiss/ ;;
  *) echo "Bitte vorschau oder release angeben." >&2; exit 2 ;;
esac
if [[ -e public || -L public ]]; then
  echo "public existiert bereits. Bitte in einem sauberen Checkout bauen." >&2
  exit 1
fi
hugo version | grep -F 'v0.147.0-' | grep -F '+extended'
export HUGO_ENV=production HUGO_ENVIRONMENT=production
python3 ci/handbuch_daten.py
hugo --minify --baseURL "$url"
test -d public && test ! -L public
test -s public/index.html
test -s public/docs/index.html
grep -Fq "<loc>$url" public/sitemap.xml
if [[ -n $(find public \( -name '.*' -o ! -type f ! -type d \) -print -quit) ]]; then
  echo "Versteckte Datei, Link oder Sonderdatei in public." >&2
  exit 1
fi
if [[ $1 == release ]] && grep -rEl --include='*.html' 'https?://(localhost|127\.0\.0\.1):1808[12]' public; then
  echo "Lokaler Vorschaulink im Release." >&2
  exit 1
fi
python3 ci/check_seo.py "$url"
echo "Geprüft für $url"
