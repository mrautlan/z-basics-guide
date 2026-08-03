#!/bin/zsh
# Build a light temp copy (images stripped) + harness, run headless Chrome, extract the harvest.
set -e
export HERE REPO
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE/../.." && pwd)"
cd "$HERE"
IN=${1:-injected.html}
OUT=${2:-harvest_en.json}
python3 - "$IN" <<'PY'
import re, sys
src = open(sys.argv[1], encoding='utf-8').read()
src = re.sub(r'data:image/[a-z+]*;base64,[A-Za-z0-9+/=]+', '', src)
h = open(__import__('os').environ['HERE'] + '/harness.js', encoding='utf-8').read()
src = src.replace('</body>', '<script>document.addEventListener("DOMContentLoaded",function(){setTimeout(function(){' + h + '},80);});</script>\n</body>')
open(__import__('os').environ['HERE'] + '/harvest.html', 'w', encoding='utf-8').write(src)
PY
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
rm -rf /tmp/ibmz-harvest
perl -e 'alarm 150; exec @ARGV' "$CHROME" --headless=new --disable-gpu --no-first-run \
  --user-data-dir=/tmp/ibmz-harvest --enable-logging=stderr --v=1 --virtual-time-budget=60000 \
  --dump-dom "file://$HERE/harvest.html" >$HERE/dom.html 2>$HERE/err.txt || true
pkill -f "ibmz-harvest" || true
python3 - "$OUT" <<'PY'
import json, re, sys, html
d = open(__import__('os').environ['HERE'] + '/dom.html', encoding='utf-8').read()
m = re.search(r'<textarea id="HARVEST">([\s\S]*?)</textarea>', d)
if not m:
    print('NO HARVEST FOUND — see $HERE/err.txt'); raise SystemExit(1)
obj = json.loads(html.unescape(m.group(1)))
json.dump(obj, open(__import__('os').environ['HERE'] + '/' + sys.argv[1], 'w'), ensure_ascii=False, indent=1)
print('harvested text nodes:', len(obj))
PY
echo "--- JS errors ---"
grep -aE "Uncaught|ERROR:CONSOLE|TypeError|ReferenceError" $HERE/err.txt | grep -avE "GPU|font|DevTools|Autofill|gpu_|Fontconfig" | head -20 || true
echo "--- done ---"
