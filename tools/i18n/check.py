"""Merge and validate the hand-authored German dictionaries."""
import os as _os
HERE = _os.environ.get('I18N_DIR') or _os.path.dirname(_os.path.abspath(__file__))
REPO = _os.path.dirname(_os.path.dirname(HERE))
import glob
import json
import os
import re
import sys
from collections import Counter

en = json.load(open(HERE + '/en.json', encoding='utf-8'))
bykey = {r['key']: r for r in en}

TAG = re.compile(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)')
VOID = {'br', 'img', 'wbr', 'input', 'hr'}


def textnodes(h):
    """Count content text nodes exactly the way the runtime's contentNodes() does."""
    parts = re.split(r'<[^>]+>', h)
    return [p for p in parts if p.strip()]


def structure(h):
    return [(m.group(1) or '') + m.group(2).lower() for m in TAG.finditer(h)]


def main():
    ui, problems, warn = {}, [], []
    files = sorted(glob.glob(HERE + '/de_ui_*.json'))
    for f in files:
        d = json.load(open(f, encoding='utf-8'))
        for k, v in d.items():
            if k in ui:
                problems.append('duplicate key %s (in %s)' % (k, os.path.basename(f)))
            ui[k] = v

    for k, v in sorted(ui.items()):
        base, _, attr = k.partition('@')
        r = bykey.get(base)
        if r is None:
            problems.append('unknown key: %s' % k)
            continue
        if attr:
            if attr not in r.get('attrs', {}):
                problems.append('%s: element has no %s attribute' % (k, attr))
            # setAttribute() does not decode entities, so they would show literally
            if re.search(r'&(amp|mdash|ndash|nbsp|middot|bdquo|ldquo|rsquo|lsquo|rdquo|harr|larr|rarr|hellip|#\d+);', v):
                problems.append('%s: HTML entity in an attribute value: %r' % (k, v))
            continue
        if 'html' not in r:
            problems.append('%s: not a text unit' % k)
            continue
        a, b = textnodes(r['html']), textnodes(v)
        if len(a) != len(b):
            problems.append('%s: text-node count %d EN vs %d DE\n      EN %r\n      DE %r'
                            % (k, len(a), len(b), r['html'][:150], v[:150]))
            continue
        sa, sb = structure(r['html']), structure(v)
        if sa != sb:
            warn.append('%s: inline structure differs\n      EN %s\n      DE %s' % (k, sa, sb))
        # boundary whitespace must survive or words glue together
        for i, (x, y) in enumerate(zip(a, b)):
            if bool(re.match(r'\s', x)) != bool(re.match(r'\s', y)) or \
               bool(re.search(r'\s$', x)) != bool(re.search(r'\s$', y)):
                warn.append('%s[%d]: edge whitespace differs\n      EN %r\n      DE %r' % (k, i, x, y))
        if '<script' in v.lower() or 'javascript:' in v.lower() or ' on' in re.sub(r'[^<]*(<[^>]*>)', r'\1', v).lower().replace(' only', ''):
            pass
        if '<script' in v.lower() or 'javascript:' in v.lower():
            problems.append('%s: unsafe markup' % k)

    js = {}
    for f in sorted(glob.glob(HERE + '/de_js_*.json')):
        d = json.load(open(f, encoding='utf-8'))
        for k, v in d.items():
            if k in js and js[k] != v:
                problems.append('conflicting js key %r: %r vs %r' % (k, js[k], v))
            js[k] = v

    rx = []
    for f in sorted(glob.glob(HERE + '/de_rx_*.json')):
        rx += json.load(open(f, encoding='utf-8'))
    for r in rx:
        try:
            re.compile(r[0])
        except re.error as e:
            problems.append('bad regex %r: %s' % (r[0], e))

    parts = []
    for f in sorted(glob.glob(HERE + '/de_parts_*.json')):
        parts += json.load(open(f, encoding='utf-8'))
    parts.sort(key=lambda p: -len(p[0]))

    json.dump(ui, open(HERE + '/de_ui.json', 'w'), ensure_ascii=False, indent=0, sort_keys=True)
    json.dump(js, open(HERE + '/de_js.json', 'w'), ensure_ascii=False, indent=0, sort_keys=True)
    json.dump(rx, open(HERE + '/de_rx.json', 'w'), ensure_ascii=False, indent=0)
    json.dump(parts, open(HERE + '/de_parts.json', 'w'), ensure_ascii=False, indent=0)

    units = [r for r in en if 'html' in r]
    done = set(k for k in ui if '@' not in k)
    print('UI units translated : %d / %d' % (len(done), len(units)))
    print('UI attribute values  : %d' % len([k for k in ui if '@' in k]))
    print('JS strings           : %d' % len(js))
    print('regex rules          : %d   substring pairs: %d' % (len(rx), len(parts)))
    missing = Counter(r['sec'] for r in units if r['key'] not in done)
    if missing:
        print('\nuntranslated units by section:')
        for s, c in missing.most_common():
            print('   %-16s %d' % (s, c))
    if warn:
        print('\n%d WARNINGS' % len(warn))
        for w in warn[:40]:
            print('  ! ' + w)
    if problems:
        print('\n%d PROBLEMS' % len(problems))
        for p in problems[:40]:
            print('  x ' + p)
        sys.exit(1)
    print('\nvalidation OK')


main()
