#!/bin/zsh
set -e
export HERE REPO
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE/../.." && pwd)"
cd "$HERE"
python3 - <<'PY'
import re
src=open(__import__('os').environ['REPO'] + '/ibm-z-basics.html',encoding='utf-8').read()
src=re.sub(r'data:image/[a-z+]*;base64,[A-Za-z0-9+/=]+','',src)
v=open(__import__('os').environ['HERE'] + '/verify.js',encoding='utf-8').read()
# run after everything else, including the linker's DOMContentLoaded handler
src=src.replace('</body>','<script>document.addEventListener("DOMContentLoaded",function(){setTimeout(function(){'+v+'},60);});</script>\n</body>')
open(__import__('os').environ['HERE'] + '/verify.html','w',encoding='utf-8').write(src)
PY
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
rm -rf /tmp/ibmz-verify
perl -e 'alarm 60; exec @ARGV' "$CHROME" --headless=new --disable-gpu --no-first-run \
  --user-data-dir=/tmp/ibmz-verify --enable-logging=stderr --v=1 --virtual-time-budget=12000 \
  --dump-dom "file://$HERE/verify.html" >$HERE/vdom.html 2>$HERE/verr.txt || true
pkill -f "ibmz-verify" || true
python3 - <<'PY'
import re,html,json
d=open(__import__('os').environ['HERE'] + '/vdom.html',encoding='utf-8').read()
m=re.search(r'<textarea id="VERIFY">([\s\S]*?)</textarea>',d)
if not m:
    print('NO VERIFY OUTPUT'); raise SystemExit(1)
o=json.loads(html.unescape(m.group(1)))
keys=list(o['log'][0].keys())
w=max(len(k) for k in keys)
rows=o['log']
print(' '*(w+2)+''.join('%-14s'%r['tag'] for r in rows))
for k in keys:
    if k in ('tag','mismatched','title'): continue
    print('%-*s  %s'%(w,k,''.join('%-14s'%str(r[k]) for r in rows)))
print('\ntitles:', [r['title'][:34] for r in rows])
print('mismatched units:', rows[1]['mismatched'])
print('probe:', json.dumps(o['probe'],ensure_ascii=False))
PY
echo "--- JS errors ---"
grep -aE "Uncaught|ERROR:CONSOLE|TypeError|ReferenceError|SyntaxError" $HERE/verr.txt | grep -avE "GPU|font|DevTools|Autofill|gpu_|Fontconfig" | head -20 || true
echo "--- end ---"
