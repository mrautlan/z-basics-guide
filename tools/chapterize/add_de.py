#!/usr/bin/env python3
"""
Add the German for the chapter-navigation chrome to window.IBMZ_DE.

Hand-written rather than generated: there is no DEEPL_KEY in this environment, so
tools/i18n/retranslate.py cannot run. These are short UI labels, and they follow
the conventions in handover sections 14.4 and 15:
  * du-form (informal), never "Sie"
  * en dash for parentheticals, not em dash
  * non-breaking space before a unit ("4 Min. Lesezeit")
  * terms German practitioners keep in English stay in English

Idempotent: existing keys are left alone and reported.

  python3 tools/chapterize/add_de.py [--check]
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.normpath(os.path.join(HERE, '..', '..', 'ibm-z-basics.html'))

# --- static markup: data-i18n / data-i18a keys -> German -------------------
UI = {
    'rail-001':            'In diesem Artikel',
    'nav-002':             'Dein Fortschritt',
    # Attribute values are applied with setAttribute, so these must be literal
    # characters and never HTML entities.
    'nav-001@placeholder': 'Nach Titel filtern…',
    'nav-001@aria-label':  'Inhalt filtern',
}

# --- text the router builds at runtime; translated by content -------------
# Checked for collisions first: none of these appear as a text node anywhere else
# in the document ('Home' occurs only in `e.key === "Home"` comparisons, and the
# static "Reference" carries data-i18n="toc-019" so applyUnits owns it).
JS = {
    # "Quiz" is deliberately absent: it is the same word in German, and an
    # identity mapping would just make doText do nothing.
    'Home':               'Start',
    'Reference':          'Referenz',
    'Previous':           'Zurück',
    'Next':               'Weiter',
    'Expand or collapse': 'Aus- und einklappen',
    'No matching pages':  'Keine passenden Seiten',
}

# --- composed strings: each fact is its own <span>, so one anchored rule each --
RX = [
    [r'^Chapter (\d+)$',            'Kapitel $1'],
    [r'^page (\d+) of (\d+)$',      'Seite $1 von $2'],
    [r'^(\d+) min read$',           '$1 Min. Lesezeit'],
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()

    with open(TARGET, encoding='utf-8') as fh:
        src = fh.read()

    lines = src.split('\n')
    idx = [i for i, l in enumerate(lines) if l.startswith('window.IBMZ_DE=')]
    if len(idx) != 1:
        sys.exit('FAIL: expected exactly one window.IBMZ_DE= line, found %d' % len(idx))
    i = idx[0]
    raw = lines[i][len('window.IBMZ_DE='):].rstrip()
    if raw.endswith(';'):
        raw = raw[:-1]
    pack = json.loads(raw)

    added, skipped = [], []
    for k, v in UI.items():
        if k in pack['ui']:
            skipped.append('ui:' + k)
        else:
            pack['ui'][k] = v; added.append('ui:' + k)
    for k, v in JS.items():
        if k in pack['js']:
            skipped.append('js:' + k)
        else:
            pack['js'][k] = v; added.append('js:' + k)
    have = {r[0] for r in pack['rx']}
    for rule in RX:
        if rule[0] in have:
            skipped.append('rx:' + rule[0])
        else:
            pack['rx'].append(rule); added.append('rx:' + rule[0])

    # json.dumps(..., ensure_ascii=False) reproduces this file's dictionary line
    # byte-for-byte (verified), and dicts preserve insertion order in py3.7+, so
    # new keys land at the end and the diff stays minimal. Never sort_keys: it
    # would rewrite all 344 KB for no benefit.
    out_json = 'window.IBMZ_DE=' + json.dumps(pack, ensure_ascii=False)
    lines[i] = out_json
    out = '\n'.join(lines)

    # ---- assertions -------------------------------------------------------
    checks = [
        ('single line preserved',  out_json.count('\n') == 0),
        ('parses back',            _reparse(out_json)),
        ('no control bytes',       not [c for c in out if ord(c) < 9 or 13 < ord(c) < 32]),
        ('no HTML entities in attribute values',
            not [v for k, v in pack['ui'].items() if '@' in k and re.search(r'&[a-zA-Z#][a-zA-Z0-9]*;', v)]),
        ('em dash not used in new German',
            not [v for v in list(UI.values()) + list(JS.values()) if '—' in v]),
    ]
    print('added   : %d' % len(added))
    for a in added:   print('   + ' + a)
    if skipped:
        print('skipped : %d (already present)' % len(skipped))
        for s in skipped: print('   = ' + s)
    print()
    ok = True
    for name, passed in checks:
        print('  [%s] %s' % ('OK' if passed else '!!', name)); ok = ok and passed
    print('\nui=%d js=%d rx=%d' % (len(pack['ui']), len(pack['js']), len(pack['rx'])))
    if not ok:
        sys.exit('FAIL: assertions failed — nothing written')
    if args.check:
        print('\n--check: no file written'); return
    with open(TARGET, 'w', encoding='utf-8') as fh:
        fh.write(out)
    print('\nwrote %s' % TARGET)


def _reparse(line):
    try:
        json.loads(line[len('window.IBMZ_DE='):])
        return True
    except Exception:
        return False


if __name__ == '__main__':
    main()
