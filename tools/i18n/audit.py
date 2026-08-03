"""Report text still showing English after the switch to German."""
import os as _os
HERE = _os.environ.get('I18N_DIR') or _os.path.dirname(_os.path.abspath(__file__))
REPO = _os.path.dirname(_os.path.dirname(HERE))
import json
import re
import sys

en = json.load(open(HERE + '/harvest_en.json', encoding='utf-8'))
de = json.load(open(HERE + '/harvest_de.json', encoding='utf-8'))

# Deliberately English: glossary acronyms, code panes, real z/OS panels,
# product names, RACF keywords, message ids, model numbers.
OK_HOST = {'gloss-list'}
PURE = re.compile(r'^[\s\d.,%+\-/()×~:·→←↔▲▶✓✗]*$')
# a string with no lowercase run of 3+ letters is an identifier, not prose
PROSE = re.compile(r'[a-zäöüß]{3,}')

still = {}
for t, m in de.items():
    if t not in en:
        continue                      # new German text, fine
    if m['host'] in OK_HOST or m['host'].startswith('g-') or m['host'].startswith('kt-'):
        continue
    if PURE.match(t) or not PROSE.search(t):
        continue
    still[t] = m

groups = {}
for t, m in still.items():
    groups.setdefault(m['host'] or '(body)', []).append(t)

print('German harvest: %d nodes · unchanged-from-English with prose: %d' % (len(de), len(still)))
print()
for host in sorted(groups, key=lambda k: -len(groups[k])):
    print('### %s (%d)' % (host, len(groups[host])))
    for t in sorted(groups[host])[:40]:
        print('    ' + json.dumps(t, ensure_ascii=False)[:170])
