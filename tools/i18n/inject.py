"""Inject data-i18n keys (units + attribute carriers) into the HTML, surgically."""
import os as _os
HERE = _os.environ.get('I18N_DIR') or _os.path.dirname(_os.path.abspath(__file__))
REPO = _os.path.dirname(_os.path.dirname(HERE))
import json
import re

from extract import SRC, units, root, sec_of
from htmlmap import walk, ancestors, inner

ATTRS = ['aria-label', 'title', 'placeholder', 'alt', 'data-sec', 'data-match']

body = next(n for n in walk(root) if n.tag == 'body')

# ---- assign keys in document order across units + attribute carriers ----
carriers = {}          # id(node) -> node
for u in units:
    carriers[id(u)] = u
attr_nodes = []
for n in walk(body):
    if n.tag.startswith('#'):
        continue
    if any(n.attrs.get(a) and re.search(r'[A-Za-z]{2,}', n.attrs[a]) for a in ATTRS):
        carriers[id(n)] = n
        attr_nodes.append(n)

ordered = sorted(carriers.values(), key=lambda n: (n.ts, -n.ee))
counters = {}
keys = {}
for n in ordered:
    s = sec_of(n)
    if n.tag == 'section':
        s = n.attrs.get('id') or s
    counters[s] = counters.get(s, 0) + 1
    keys[id(n)] = '%s-%03d' % (s, counters[s])

# ---- build the English manifest ----
unit_ids = set(id(u) for u in units)
manifest = []
for n in ordered:
    k = keys[id(n)]
    rec = {'key': k, 'sec': sec_of(n), 'tag': n.tag,
           'cls': n.attrs.get('class') or '', 'eid': n.attrs.get('id') or ''}
    if id(n) in unit_ids:
        cn = [d for d in walk(n) if d.tag == '#text' and re.search(r'\S', SRC[d.ts:d.ce])]
        rec['html'] = inner(SRC, n)
        rec['ntext'] = len(cn)
    rec['attrs'] = {a: n.attrs[a] for a in ATTRS
                    if n.attrs.get(a) and re.search(r'[A-Za-z]{2,}', n.attrs[a])}
    manifest.append(rec)

json.dump(manifest, open(HERE + '/en.json', 'w'), ensure_ascii=False, indent=1)

# ---- surgical injection, back to front ----
# data-i18n  = element whose TEXT is translated (a unit)
# data-i18a  = element that only carries translatable ATTRIBUTES
overlap = [n for n in ordered if id(n) in unit_ids and
           any(n.attrs.get(a) and re.search(r'[A-Za-z]{2,}', n.attrs[a]) for a in ATTRS)]
print('elements that are both a unit and an attribute carrier:', len(overlap),
      [ (n.tag, n.attrs.get('class')) for n in overlap ])
edits = []
for n in ordered:
    mark = 'data-i18n' if id(n) in unit_ids else 'data-i18a'
    edits.append((n.te - 1, ' %s="%s"' % (mark, keys[id(n)])))
    if id(n) in unit_ids and n in overlap:
        edits.append((n.te - 1, ' data-i18a="%s"' % keys[id(n)]))
# hero counter: never observed / never translated
tick = next(n for n in walk(body) if n.attrs.get('id') == 'tick')
edits.append((tick.te - 1, ' data-noi18n'))

out = SRC
for pos, text in sorted(edits, key=lambda e: -e[0]):
    assert out[pos] == '>', (pos, out[pos - 40:pos + 5])
    out = out[:pos] + text + out[pos:]

open(HERE + '/injected.html', 'w', encoding='utf-8').write(out)
print('units:', len(units), '· attr carriers:', len(attr_nodes), '· keys:', len(keys))
print('injected bytes added:', len(out) - len(SRC))
print('sections keyed:', sum(1 for n in ordered if n.tag == 'section'))
