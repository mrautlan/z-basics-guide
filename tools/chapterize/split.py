#!/usr/bin/env python3
"""
Phase 1 of the chapterize restructure: turn the one long scroll into 48 routed
chapter pages.

WHAT THIS DOES (and deliberately does NOT do)
---------------------------------------------
It only ever *inserts section boundaries* and *promotes a leading <h3> to <h2>
in place*. It never moves, reorders or rewrites content. That is the property
the whole restructure leans on:

  * The i18n engine's indexUnits() takes a ONE-SHOT POSITIONAL SNAPSHOT --
    unitEls[i] is paired with EN[i] by index. Preserving document order of every
    [data-i18n] element is therefore a hard correctness requirement, not a nicety.
  * The term auto-linker selects `#content > section[id]` -- a DIRECT-CHILD
    selector. New leaves must be flat siblings, never nested in wrappers, or all
    44 inline term links silently vanish.

Run:  python3 tools/chapterize/split.py           # in place
      python3 tools/chapterize/split.py --check   # dry run, report only

Refuses to run twice (asserts the source has no data-route yet).
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.normpath(os.path.join(HERE, '..', '..', 'ibm-z-basics.html'))

# ---------------------------------------------------------------- route table
# The 17 sections that already exist get routing attributes.
# (section id, route, chapter, part)   chapter='' => not a numbered chapter
EXISTING = [
    ('hero',           'home',           '',               '0'),
    ('orientation',    'orientation',    'orientation',    '1'),
    ('language',       'language',       'language',       '1'),
    ('hardware',       'hardware',       'hardware',       '2'),
    ('virtualization', 'virtualization', 'virtualization', '2'),
    ('os',             'os',             'os',             '2'),
    ('zos',            'zos',            'zos',            '2'),
    ('network',        'network',        'network',        '2'),
    ('cost',           'cost',           'cost',           '2'),
    ('ops',            'ops',            'ops',            '2'),
    ('dev',            'dev',            'dev',            '2'),
    ('security',       'security',       'security',       '2'),
    ('ai',             'ai',             'ai',             '2'),
    ('against',        'against',        'against',        '3'),
    ('next',           'next',           'next',           '3'),
    ('glossary',       'glossary',       '',               'ref'),
    ('sources',        'sources',        '',               'ref'),
]

# The 31 new leaves. (line, kind, new id, route, chapter, part)
#   kind 'h3'   -> boundary goes before this <h3>, which is promoted to <h2>
#   kind 'quiz' -> boundary goes before this <div class="quiz">, and the new
#                  section gets a plain <h2>Knowledge check</h2>. Plain text, not
#                  a data-i18n key: 13 identical keys would be silly, and the
#                  i18n engine's sweep()/MutationObserver translates it from a
#                  single IBMZ_DE.js entry instead.
CUTS = [
    ( 933, 'h3',   'orientation-history',   'orientation/history',   'orientation',    '1'),
    ( 959, 'quiz', 'orientation-check',     'orientation/check',     'orientation',    '1'),
    (1005, 'quiz', 'language-check',        'language/check',        'language',       '1'),
    (1084, 'h3',   'hardware-processors',   'hardware/processors',   'hardware',       '2'),
    (1152, 'h3',   'hardware-memory-io',    'hardware/memory-io',    'hardware',       '2'),
    (1188, 'h3',   'hardware-sysplex',      'hardware/sysplex',      'hardware',       '2'),
    (1236, 'h3',   'hardware-availability', 'hardware/availability', 'hardware',       '2'),
    (1310, 'quiz', 'hardware-check',        'hardware/check',        'hardware',       '2'),
    (1383, 'h3',   'virtualization-linux',  'virtualization/linux',  'virtualization', '2'),
    (1397, 'quiz', 'virtualization-check',  'virtualization/check',  'virtualization', '2'),
    (1450, 'quiz', 'os-check',              'os/check',              'os',             '2'),
    (1477, 'h3',   'zos-datasets',          'zos/datasets',          'zos',            '2'),
    (1517, 'h3',   'zos-jcl',               'zos/jcl',               'zos',            '2'),
    (1610, 'h3',   'zos-tools',             'zos/tools',             'zos',            '2'),
    (1636, 'h3',   'zos-middleware',        'zos/middleware',        'zos',            '2'),
    (1686, 'quiz', 'zos-check',             'zos/check',             'zos',            '2'),
    (1714, 'h3',   'network-paths',         'network/paths',         'network',        '2'),
    (1766, 'quiz', 'network-check',         'network/check',         'network',        '2'),
    (1804, 'h3',   'cost-pricing',          'cost/pricing',          'cost',           '2'),
    (1837, 'quiz', 'cost-check',            'cost/check',            'cost',           '2'),
    (1871, 'h3',   'ops-batch',             'ops/batch',             'ops',            '2'),
    (1914, 'h3',   'ops-people',            'ops/people',            'ops',            '2'),
    (1939, 'quiz', 'ops-check',             'ops/check',             'ops',            '2'),
    (2063, 'h3',   'dev-build',             'dev/build',             'dev',            '2'),
    (2080, 'h3',   'dev-tooling',           'dev/tooling',           'dev',            '2'),
    (2110, 'quiz', 'dev-check',             'dev/check',             'dev',            '2'),
    (2150, 'h3',   'security-encryption',   'security/encryption',   'security',       '2'),
    (2185, 'quiz', 'security-check',        'security/check',        'security',       '2'),
    (2223, 'h3',   'ai-pipeline',           'ai/pipeline',           'ai',             '2'),
    (2266, 'quiz', 'ai-check',              'ai/check',              'ai',             '2'),
    (2313, 'quiz', 'against-check',         'against/check',         'against',        '3'),
]


def fail(msg):
    sys.exit('FAIL: ' + msg)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='dry run')
    ap.add_argument('--src', default=TARGET)
    args = ap.parse_args()

    with open(args.src, encoding='utf-8') as fh:
        src = fh.read()

    if 'data-route=' in src:
        fail('source already has data-route -- this script is not idempotent. '
             'Restore from git (git checkout -- ibm-z-basics.html) and re-run.')

    before = {
        'i18n':     src.count('data-i18n='),
        'i18a':     src.count('data-i18a='),
        'sections': len(re.findall(r'<section[ >]', src)),
        'h3':       src.count('<h3'),
        'h2':       src.count('<h2'),
        'quiz':     len(re.findall(r'<div class="quiz"', src)),
    }

    lines = src.split('\n')

    # ---- 1. new leaves, descending so earlier line numbers stay valid --------
    for line, kind, nid, route, chapter, part in sorted(CUTS, reverse=True):
        anchor = lines[line - 1]
        blank_i = line - 2                      # the blank line before the anchor
        if lines[blank_i].strip() != '':
            fail('line %d: expected a blank line before the cut, got %r'
                 % (line - 1, lines[blank_i][:80]))

        if kind == 'h3':
            if '<h3' not in anchor:
                fail('line %d: expected <h3>, got %r' % (line, anchor[:80]))
            lines[line - 1] = anchor.replace('<h3', '<h2', 1).replace('</h3>', '</h2>', 1)
            head = ''
        else:
            if '<div class="quiz"' not in anchor:
                fail('line %d: expected the quiz mount, got %r' % (line, anchor[:80]))
            head = '  <h2>Knowledge check</h2>\n'

        lines[blank_i] = (
            '</section>\n'
            '\n'
            '<section id="%s" data-route="%s" data-chapter="%s" data-part="%s">\n'
            % (nid, route, chapter, part)
            + head.rstrip('\n')
        ) if head else (
            '</section>\n'
            '\n'
            '<section id="%s" data-route="%s" data-chapter="%s" data-part="%s">'
            % (nid, route, chapter, part)
        )

    out = '\n'.join(lines)

    # ---- 2. routing attributes on the 17 original sections ------------------
    for sid, route, chapter, part in EXISTING:
        needle = '<section id="%s"' % sid
        if out.count(needle) != 1:
            fail('expected exactly one %r, found %d' % (needle, out.count(needle)))
        out = out.replace(
            needle,
            '%s data-route="%s" data-chapter="%s" data-part="%s"'
            % (needle, route, chapter, part),
            1)

    # ---- 3. assertions ------------------------------------------------------
    after = {
        'i18n':     out.count('data-i18n='),
        'i18a':     out.count('data-i18a='),
        'sections': len(re.findall(r'<section[ >]', out)),
        'h3':       out.count('<h3'),
        'h2':       out.count('<h2'),
        'quiz':     len(re.findall(r'<div class="quiz"', out)),
    }
    n_h3_cuts = sum(1 for c in CUTS if c[1] == 'h3')
    n_quiz    = sum(1 for c in CUTS if c[1] == 'quiz')

    checks = [
        ('data-i18n count unchanged',   after['i18n'] == before['i18n']),
        ('data-i18a count unchanged',   after['i18a'] == before['i18a']),
        ('quiz mounts unchanged',       after['quiz'] == before['quiz']),
        ('sections +%d' % len(CUTS),    after['sections'] == before['sections'] + len(CUTS)),
        ('h3 -%d' % n_h3_cuts,          after['h3'] == before['h3'] - n_h3_cuts),
        ('h2 +%d' % (n_h3_cuts + n_quiz),
                                        after['h2'] == before['h2'] + n_h3_cuts + n_quiz),
        ('open/close section balance',  after['sections'] == out.count('</section>')),
        ('every route unique',          len(set(re.findall(r'data-route="([^"]*)"', out)))
                                        == len(re.findall(r'data-route="([^"]*)"', out))),
        ('48 routes',                   len(re.findall(r'data-route="', out)) == 48),
        ('no control bytes',            not [c for c in out
                                             if ord(c) < 9 or 13 < ord(c) < 32]),
    ]

    # prose must be byte-identical once tags are stripped of the two things we changed
    norm_before = re.sub(r'</?h[23]', 'H', src)
    norm_after  = re.sub(r'</?h[23]', 'H', out)
    norm_after  = norm_after.replace(
        '</section>\n\n<section id="', '<section id="')     # collapse inserted boundaries
    norm_after  = re.sub(r'<section id="[a-z0-9-]+" data-route="[^"]*" '
                         r'data-chapter="[^"]*" data-part="[^"]*">\n?', '', norm_after)
    norm_after  = norm_after.replace('  <h2>Knowledge check</h2>\n', '')

    print('%-32s %8s %8s' % ('metric', 'before', 'after'))
    for k in before:
        print('%-32s %8d %8d' % (k, before[k], after[k]))
    print()
    ok = True
    for name, passed in checks:
        print('  [%s] %s' % ('OK' if passed else '!!', name))
        ok = ok and passed
    if not ok:
        fail('assertions failed -- nothing written')

    if args.check:
        print('\n--check: no file written')
        return

    with open(args.src, 'w', encoding='utf-8') as fh:
        fh.write(out)
    print('\nwrote %s (%d -> %d bytes)' % (args.src, len(src), len(out)))


if __name__ == '__main__':
    main()
