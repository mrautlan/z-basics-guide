#!/bin/zsh
# shot.sh <lang> <outfile> [selector-to-isolate] [theme]
set -e
export HERE REPO
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE/../.." && pwd)"
cd "$HERE"
LANG_=${1:-de}; OUT=${2:-$HERE/shot.png}; ISO=${3:-}; TH=${4:-light}
python3 - "$LANG_" "$ISO" "$TH" <<'PY'
import re, sys
lang, iso, th = sys.argv[1], sys.argv[2], sys.argv[3]
src = open(__import__('os').environ['REPO'] + '/ibm-z-basics.html', encoding='utf-8').read()
seed = ('<script>try{localStorage.setItem("ibmz-lang","%s");'
        'localStorage.setItem("ibmz-theme","%s");}catch(e){}</script>' % (lang, th))
src = src.replace('<head>', '<head>' + seed, 1)
if iso:
    css = ('<style>#hero,#orientation,#language,#hardware,#virtualization,#os,#zos,#network,#cost,'
           '#ops,#dev,#security,#ai,#against,#next,#glossary,#sources,.part-rule{display:none!important}'
           + iso + '{display:block!important}</style>')
    src = src.replace('</head>', css + '</head>', 1)
open(__import__('os').environ['HERE'] + '/shot.html', 'w', encoding='utf-8').write(src)
PY
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
rm -rf /tmp/ibmz-shot
perl -e 'alarm 45; exec @ARGV' "$CHROME" --headless=new --disable-gpu --no-first-run \
  --user-data-dir=/tmp/ibmz-shot --hide-scrollbars --window-size=1440,1400 \
  --virtual-time-budget=9000 --screenshot="$OUT" "file://$HERE/shot.html" >/dev/null 2>&1 || true
pkill -f "ibmz-shot" || true
ls -la "$OUT"
