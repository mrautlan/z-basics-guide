"""Group the harvested widget strings for translation."""
import os as _os
HERE = _os.environ.get('I18N_DIR') or _os.path.dirname(_os.path.abspath(__file__))
REPO = _os.path.dirname(_os.path.dirname(HERE))
import json
import re
import sys

h = json.load(open(HERE + '/harvest_en.json', encoding='utf-8'))
widget = {t: m for t, m in h.items() if not m['unit']}

# glossary <dt> acronyms stay English; so do pure numbers / codes / SVG geometry
SKIP_HOST = {'gloss-list'}
PURE = re.compile(r'^[\s\d.,%+\-/()×~:]*$')
CODEY = re.compile(r'^[A-Z0-9$#@.\-/ ]+$')          # all-caps identifiers
STAGE = re.compile(r'^(STAGE|STEP)\s+\d+$')

groups = {}
for t, m in widget.items():
    if m['host'] in SKIP_HOST:
        continue
    if PURE.match(t) or STAGE.match(t):
        continue
    groups.setdefault(m['host'] or '(body)', []).append(t)

want = sys.argv[1] if len(sys.argv) > 1 else None
total = 0
for host in sorted(groups, key=lambda k: (-len(groups[k]), k)):
    items = sorted(groups[host], key=len)
    total += len(items)
    if want and want != host:
        continue
    print('\n### %s  (%d)' % (host, len(items)))
    for t in items:
        print('  ' + json.dumps(t, ensure_ascii=False))
if not want:
    print('\n--- %d strings in %d groups ---' % (total, len(groups)))
