#!/bin/zsh
# Functional test for the chapter router. Mirrors tools/i18n/run_verify.sh:
# strip the base64 images (speed only), inject route_check.js, run headless
# Chrome with --dump-dom, then parse the JSON the harness leaves in a <textarea>.
set -e
export HERE REPO
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE/../.." && pwd)"
cd "$HERE"

python3 - <<'PY'
import os, re
src = open(os.environ['REPO'] + '/ibm-z-basics.html', encoding='utf-8').read()
src = re.sub(r'data:image/[a-z+]*;base64,[A-Za-z0-9+/=]+', '', src)
js = open(os.environ['HERE'] + '/route_check.js', encoding='utf-8').read()
# run after every DOMContentLoaded handler, including the term linker's
src = src.replace('</body>',
  '<script>document.addEventListener("DOMContentLoaded",function(){setTimeout(function(){'
  + js + '},80);});</script>\n</body>')
open(os.environ['HERE'] + '/routecheck.html', 'w', encoding='utf-8').write(src)
PY

CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
rm -rf /tmp/ibmz-route
perl -e 'alarm 90; exec @ARGV' "$CHROME" --headless=new --disable-gpu --no-first-run \
  --user-data-dir=/tmp/ibmz-route --enable-logging=stderr --v=1 --virtual-time-budget=25000 \
  --window-size=1600,1200 \
  --dump-dom "file://$HERE/routecheck.html" >"$HERE/rdom.html" 2>"$HERE/rerr.txt" || true
pkill -f "ibmz-route" || true

python3 - <<'PY'
import os, re, html, json, sys
d = open(os.environ['HERE'] + '/rdom.html', encoding='utf-8').read()
m = re.search(r'<textarea id="ROUTECHECK">([\s\S]*?)</textarea>', d)
if not m:
    print('NO ROUTECHECK OUTPUT — the harness did not run'); sys.exit(1)
o = json.loads(html.unescape(m.group(1)))
bad = [c for c in o['checks'] if not c['ok']]
w = max(len(c['name']) for c in o['checks'])
for c in o['checks']:
    print(('  [OK] ' if c['ok'] else '  [!!] ') + c['name'].ljust(w)
          + ('' if c['ok'] else '   got=%r want=%r' % (c['got'], c['want'])))
print('\n%d checks / %d failed' % (len(o['checks']), len(bad)))
print()
for k, v in o.items():
    if k in ('checks', 'errors'): continue
    print('%-18s %s' % (k, v))
if o['errors']:
    print('\nHARNESS ERRORS:'); [print(e) for e in o['errors']]
sys.exit(1 if (bad or o['errors']) else 0)
PY
echo "--- console/JS errors ---"
grep -aE "Uncaught|ERROR:CONSOLE|TypeError|ReferenceError|SyntaxError" "$HERE/rerr.txt" \
  | grep -avE "GPU|font|DevTools|Autofill|gpu_|Fontconfig" | head -20 || true
echo "--- end ---"
