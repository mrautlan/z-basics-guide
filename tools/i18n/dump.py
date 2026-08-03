"""Print the English units of a section, ready to translate."""
import os as _os
HERE = _os.environ.get('I18N_DIR') or _os.path.dirname(_os.path.abspath(__file__))
REPO = _os.path.dirname(_os.path.dirname(HERE))
import json
import re
import sys

en = json.load(open(HERE + '/en.json', encoding='utf-8'))
want = sys.argv[1] if len(sys.argv) > 1 else None
mode = sys.argv[2] if len(sys.argv) > 2 else 'text'

if want == '--sections':
    from collections import Counter
    c = Counter(r['sec'] for r in en if 'html' in r)
    words = {}
    for r in en:
        if 'html' in r:
            words[r['sec']] = words.get(r['sec'], 0) + len(re.sub(r'<[^>]+>', ' ', r['html']).split())
    tot = 0
    for s in ['doc', 'top', 'toc', 'foot', 'hero', 'orientation', 'language', 'hardware', 'virtualization',
              'os', 'zos', 'network', 'cost', 'ops', 'dev', 'security', 'ai', 'against', 'next',
              'glossary', 'sources']:
        if s in c:
            print('%-16s %4d units  %6d words' % (s, c[s], words[s]))
            tot += words[s]
    print('%-16s %4d units  %6d words' % ('TOTAL', sum(c.values()), tot))
    raise SystemExit

rows = [r for r in en if r['sec'] == want]
lo = int(sys.argv[3]) if len(sys.argv) > 3 else 0
hi = int(sys.argv[4]) if len(sys.argv) > 4 else 10 ** 9
n = 0
for r in rows:
    if 'html' in r:
        n += 1
        if not (lo < n <= hi):
            continue
        print('%s  <%s%s> [%d]' % (r['key'], r['tag'], (' .' + r['cls']) if r['cls'] else '', r['ntext']))
        print('   ' + r['html'].replace('\n', '\n   '))
    if r['attrs']:
        for a, v in r['attrs'].items():
            if not (lo < n <= hi) and 'html' in r:
                continue
            print('%s@%s  = %s' % (r['key'], a, v))
print('\n--- %d units in %s (showing %d..%d) ---' % (len([r for r in rows if 'html' in r]), want, lo + 1, min(hi, n)))
