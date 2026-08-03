#!/bin/zsh
# Harvest the built page in German and report anything still showing English.
set -e
export HERE REPO
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE/../.." && pwd)"
cd "$HERE"
python3 - <<'PY'
import re
src = open(__import__('os').environ['REPO'] + '/ibm-z-basics.html', encoding='utf-8').read()
src = re.sub(r'data:image/[a-z+]*;base64,[A-Za-z0-9+/=]+', '', src)
seed = '<script>try{localStorage.setItem("ibmz-lang","de");}catch(e){}</script>'
src = src.replace('<head>', '<head>' + seed, 1)
h = open(__import__('os').environ['HERE'] + '/harness.js', encoding='utf-8').read()
src = src.replace('</body>', '<script>document.addEventListener("DOMContentLoaded",function(){setTimeout(function(){' + h + '},80);});</script>\n</body>')
open(__import__('os').environ['HERE'] + '/audit.html', 'w', encoding='utf-8').write(src)
PY
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
rm -rf /tmp/ibmz-audit
perl -e 'alarm 180; exec @ARGV' "$CHROME" --headless=new --disable-gpu --no-first-run \
  --user-data-dir=/tmp/ibmz-audit --enable-logging=stderr --v=1 --virtual-time-budget=60000 \
  --dump-dom "file://$HERE/audit.html" >$HERE/adom.html 2>$HERE/aerr.txt || true
pkill -f "ibmz-audit" || true
python3 - <<'PY'
import json, re, html
d = open(__import__('os').environ['HERE'] + '/adom.html', encoding='utf-8').read()
m = re.search(r'<textarea id="HARVEST">([\s\S]*?)</textarea>', d)
if not m:
    print('NO HARVEST — see $HERE/aerr.txt'); raise SystemExit(1)
de = json.loads(html.unescape(m.group(1)))
json.dump(de, open(__import__('os').environ['HERE'] + '/harvest_de.json', 'w'), ensure_ascii=False, indent=1)
print('German harvest text nodes:', len(de))
PY
echo "--- JS errors ---"
grep -aE "Uncaught|ERROR:CONSOLE|TypeError|ReferenceError|SyntaxError" $HERE/aerr.txt | grep -avE "GPU|font|DevTools|Autofill|gpu_|Fontconfig" | head -20 || true
echo "--- end ---"
