"""Swap the German dictionary inside the shipped ibm-z-basics.html.

build.py rebuilds the whole file from the pre-i18n original, which this repo no
longer carries. The dictionary is a single self-contained assignment, though, so
replacing just that is both sufficient and far less risky: nothing else in the
file moves.

Run check.py first -- it is what writes the merged de_ui/de_js/de_rx/de_parts
files this reads.

    python3 inject_dict.py [--dry-run]
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
TARGET = REPO + '/ibm-z-basics.html'
DRY = '--dry-run' in sys.argv

ANCHOR = 'window.IBMZ_DE='


def load(name, default):
    p = os.path.join(HERE, name)
    if not os.path.exists(p):
        sys.exit('missing %s -- run check.py first' % name)
    return json.load(open(p, encoding='utf-8'))


pack = {
    'ui': load('de_ui.json', {}),
    'js': load('de_js.json', {}),
    'rx': load('de_rx.json', []),
    'parts': load('de_parts.json', []),
    'meta': load('de_meta.json', {}),
}

src = open(TARGET, encoding='utf-8').read()
n = src.count(ANCHOR)
assert n == 1, 'expected exactly 1 %s, found %d' % (ANCHOR, n)
i = src.index(ANCHOR)
j = src.index('\n', i)
old = src[i:j]
assert old.endswith(';'), 'dictionary assignment does not end in a semicolon'

# JSON is valid JS, so dumping it keeps every quote and backslash correct
new = ANCHOR + json.dumps(pack, ensure_ascii=False, sort_keys=True) + ';'
out = src[:i] + new + src[j:]

# ---- the same self-checks build.py makes, for the same reasons ----
assert '\x00' not in out, 'NUL byte in output'
bad = sorted({hex(ord(c)) for c in out if ord(c) < 9 or 13 < ord(c) < 32})
assert not bad, 'control characters in output: %s' % bad
for tag in ('div', 'section', 'p', 'li', 'td', 'script', 'span', 'button'):
    o = len(re.findall(r'<%s[\s>]' % tag, out))
    c = len(re.findall(r'</%s>' % tag, out))
    assert o == c, 'tag imbalance %s: %d open / %d close' % (tag, o, c)
# the payload must still parse as JSON, i.e. as JS
rt = json.loads(new[len(ANCHOR):-1])
assert set(rt) == set(pack), 'round-trip lost a key'

print('old payload: %d bytes' % len(old))
print('new payload: %d bytes' % len(new))
print('dictionary : ui=%d  js=%d  rx=%d  parts=%d  meta=%d'
      % (len(pack['ui']), len(pack['js']), len(pack['rx']),
         len(pack['parts']), len(pack['meta'])))
if DRY:
    print('\n--dry-run: nothing written')
else:
    open(TARGET, 'w', encoding='utf-8').write(out)
    print('\nwrote %s (%d bytes)' % (TARGET, len(out)))
