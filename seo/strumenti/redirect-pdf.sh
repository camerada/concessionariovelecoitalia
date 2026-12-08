#!/bin/sh
# Rifà seo/redirect-easyscooter.pdf, la copia da mandare a Giorgio.
# Taglia via tutto quello che sta dalla «Nota interna (non per Giorgio)» in poi:
# SiteGround, le 190 pagine provincia, i nomi nostri. Non togliere questo taglio.
# Serve pandoc e il Chromium di Playwright (già nell'ambiente cloud).
set -e
cd "$(dirname "$0")/../.."
tmp=$(mktemp -d)
python3 -I - "$tmp" <<'PY'
import sys
t = open('seo/redirect-easyscooter.md', encoding='utf-8').read()
tag = '## Nota interna (non per Giorgio)'
assert tag in t, 'la nota interna non c\'e\' piu\': controllare il documento'
t = t[:t.index(tag)].rstrip().rstrip('-').rstrip()
for vietata in ('SiteGround', 'Maurizio', '190 pagine'):
    assert vietata not in t, vietata
open(sys.argv[1] + '/giorgio.md', 'w', encoding='utf-8').write(t + '\n')
PY
pandoc "$tmp/giorgio.md" -f markdown -t html5 -o "$tmp/corpo.html"
{
  printf '<!DOCTYPE html>\n<html lang="it">\n<head>\n<meta charset="utf-8">\n'
  printf '<title>Reindirizzamenti Veleco — pagine Veleco di easyscootergenova.it</title>\n<style>\n'
  cat seo/strumenti/redirect-pdf.css
  printf '\n</style>\n</head>\n<body>\n'
  cat "$tmp/corpo.html"
  printf '\n</body>\n</html>\n'
} > "$tmp/giorgio.html"
cat > "$tmp/rendi.js" <<'JS'
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + process.argv[2], { waitUntil: 'load' });
  await p.pdf({ path: process.argv[3], format: 'A4', printBackground: true,
    displayHeaderFooter: true, headerTemplate: '<div></div>',
    footerTemplate: '<div style="font:8pt DejaVu Sans,sans-serif;color:#777;width:100%;text-align:center;">Reindirizzamenti Veleco · CAME Comunicazione · pagina <span class="pageNumber"></span> di <span class="totalPages"></span></div>',
    margin: { top: '16mm', bottom: '16mm', left: '14mm', right: '14mm' } });
  await b.close();
})();
JS
node "$tmp/rendi.js" "$tmp/giorgio.html" "$PWD/seo/redirect-easyscooter.pdf"
rm -rf "$tmp"
echo "fatto: seo/redirect-easyscooter.pdf"
