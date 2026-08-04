#!/usr/bin/env python3
"""
Three reader-visible strings became FALSE when the guide stopped being one long
scroll. Fix them in both languages.

  hero-010  "Fourteen sections ... a short quiz in each"
  hero-014  "it follows you as you scroll"      <- the sharpest one; there is no
                                                   scroll-following contents list
                                                   any more
  toc-022   "Sections 1-13 tick off when you finish their quiz"

The i18n engine copies text nodes POSITIONALLY, so each German value must keep
exactly the same number of content text nodes, in the same order, as its English
element. hero-014 contains 7 (text, <strong>, text, <a>, text, <a>, text) and only
the third changes here -- the rewrite is deliberately confined to one node so the
contract cannot break.

Idempotent: re-running finds the new text already in place and reports no change.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.normpath(os.path.join(HERE, '..', '..', 'ibm-z-basics.html'))

# --- English, in the static markup ----------------------------------------
EN = [
    ('hero-010',
     'Fourteen sections, plus a couple dozen interactive widgets and a short quiz in each &mdash; comfortably a couple of sittings.',
     'Fourteen chapters, split into 48 short pages, with a couple dozen interactive widgets and a knowledge check at the end of each chapter &mdash; comfortably a couple of sittings.'),
    ('hero-014',
     ' to move around &mdash; it follows you as you scroll and remembers which sections you&rsquo;ve finished. The search box at the top searches the whole page, including the glossary. If you only have five minutes, read ',
     ' to move around &mdash; it shows where you are in the guide and remembers which chapters you&rsquo;ve finished. The search box at the top searches every chapter, including the glossary, and jumps you straight to the page. If you only have five minutes, read '),
    ('toc-022',
     'Sections 1&ndash;13 tick off when you finish their quiz',
     'Chapters 1&ndash;13 tick off when you finish their knowledge check'),
]

# --- German, in window.IBMZ_DE.ui -----------------------------------------
DE = [
    ('hero-010',
     'Vierzehn Abschnitte, dazu jeweils ein paar Dutzend interaktive Widgets und ein kurzes Quiz – das lässt sich bequem in ein paar Sitzungen bewältigen.',
     'Vierzehn Kapitel, aufgeteilt auf 48 kurze Seiten, dazu ein paar Dutzend interaktive Widgets und am Ende jedes Kapitels eine Wissensüberprüfung – das lässt sich bequem in ein paar Sitzungen bewältigen.'),
    ('hero-014',
     ', um dich zurechtzufinden – es folgt dir beim Scrollen und merkt sich, welche Abschnitte du bereits gelesen hast. Das Suchfeld oben durchsucht die gesamte Seite, einschließlich des Glossars. Wenn du nur fünf Minuten Zeit hast, lies ',
     ', um dich zurechtzufinden – es zeigt dir, wo im Leitfaden du gerade bist, und merkt sich, welche Kapitel du bereits gelesen hast. Das Suchfeld oben durchsucht alle Kapitel, einschließlich des Glossars, und bringt dich direkt auf die passende Seite. Wenn du nur fünf Minuten Zeit hast, lies '),
    ('toc-022',
     'Die Abschnitte 1–13 werden abgehakt, sobald du das dazugehörige Quiz abgeschlossen hast („Wie es weitergeht“ ist eine Zusammenfassung und hat daher kein Quiz).',
     'Die Kapitel 1–13 werden abgehakt, sobald du die dazugehörige Wissensüberprüfung abgeschlossen hast („Wie es weitergeht“ ist eine Zusammenfassung und hat daher keine).'),
]


def count_nodes(html_str):
    """Content text nodes, the way the i18n engine counts them."""
    txt = re.sub(r'<[^>]+>', '\x00', html_str)
    return len([p for p in txt.split('\x00') if p.strip()])


def main():
    with open(TARGET, encoding='utf-8') as fh:
        src = fh.read()

    changed = []
    for key, old, new in EN:
        if new in src:
            print('  = en %s already updated' % key); continue
        if src.count(old) != 1:
            sys.exit('FAIL: en %s: expected 1 occurrence of the old text, found %d'
                     % (key, src.count(old)))
        src = src.replace(old, new, 1); changed.append('en:' + key)

    lines = src.split('\n')
    di = [i for i, l in enumerate(lines) if l.startswith('window.IBMZ_DE=')]
    if len(di) != 1:
        sys.exit('FAIL: expected one window.IBMZ_DE= line')
    i = di[0]
    pack = json.loads(lines[i][len('window.IBMZ_DE='):].rstrip().rstrip(';'))

    for key, old, new in DE:
        cur = pack['ui'].get(key)
        if cur is None:
            sys.exit('FAIL: de %s missing from the dictionary' % key)
        if new in cur:
            print('  = de %s already updated' % key); continue
        if old not in cur:
            sys.exit('FAIL: de %s: old German not found' % key)
        pack['ui'][key] = cur.replace(old, new, 1); changed.append('de:' + key)

    lines[i] = 'window.IBMZ_DE=' + json.dumps(pack, ensure_ascii=False)
    out = '\n'.join(lines)

    # --- the positional contract, checked per key --------------------------
    ok = True
    print()
    for key, _, _ in EN:
        m = re.search(r'data-i18n="' + re.escape(key) + r'"[^>]*>(.*?)</(?:p|div)>', out, re.S)
        en_n = count_nodes(m.group(1)) if m else -1
        de_n = count_nodes(pack['ui'][key])
        good = en_n == de_n and en_n > 0
        print('  [%s] %-9s text nodes en=%d de=%d' % ('OK' if good else '!!', key, en_n, de_n))
        ok = ok and good

    checks = [
        ('no control bytes', not [c for c in out if ord(c) < 9 or 13 < ord(c) < 32]),
        ('no em dash in the new German',
         not any('—' in n for _, _, n in DE)),
        ('no stale "follows you as you scroll"', 'follows you as you scroll' not in out),
        ('no stale "folgt dir beim Scrollen"', 'folgt dir beim Scrollen' not in out),
    ]
    for name, passed in checks:
        print('  [%s] %s' % ('OK' if passed else '!!', name)); ok = ok and passed

    if not ok:
        sys.exit('\nFAIL: assertions failed — nothing written')
    if not changed:
        print('\nnothing to do'); return
    with open(TARGET, 'w', encoding='utf-8') as fh:
        fh.write(out)
    print('\nchanged: %s\nwrote %s' % (', '.join(changed), TARGET))


if __name__ == '__main__':
    main()
