"""Quality report on the German edition, by category.

    python3 review.py            # all checks against de_ui_*.new.json / de_js_*.new.json
    python3 review.py --live     # ...against the shipped de_ui_*.json instead
    python3 review.py glue terms # only the named checks

A missing dictionary key silently leaves English on the page and a bad German
compound silently reads as two words, so neither shows up as an error anywhere
else. Everything here exists to make those visible.
"""
import glob
import json
import os
import re
import sys
import html as H
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
EN = json.load(open(HERE + '/en.json', encoding='utf-8'))
BYKEY = {r['key']: r for r in EN}
TERMS = json.load(open(HERE + '/de_terms.json', encoding='utf-8'))

LIVE = '--live' in sys.argv
SUF = '.json' if LIVE else '.new.json'


def load(pat):
    d = {}
    for f in sorted(glob.glob(HERE + '/' + pat)):
        if not LIVE and not f.endswith('.new.json'):
            continue
        if LIVE and '.new.' in f:
            continue
        d.update(json.load(open(f, encoding='utf-8')))
    return d


UI = load('de_ui_*' + SUF)
JS = load('de_js_*' + SUF)


def plain(h):
    return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', '', h))).strip()


def raw(h):
    r"""Tags gone and entities decoded, but whitespace untouched.

    plain() collapses runs of \s, and in Python \s matches U+00A0 -- so the
    non-breaking spaces we just put in would look like ordinary ones.
    """
    return H.unescape(re.sub(r'<[^>]+>', '', h))


def nodes(h):
    return [p for p in re.split(r'<[^>]+>', H.unescape(h)) if p.strip()]


FOUND = Counter()


def hit(cat, key, msg):
    FOUND[cat] += 1
    print('  [%s] %-18s %s' % (cat, key, msg))


# ---------------------------------------------------------------- 1. glued boundaries

def check_glue():
    """Two words run together across an inline tag, or a compound split by a space.

    German compounds legitimately close a boundary English leaves open, so both
    directions are suspicious and both are listed for a human to judge.
    """
    print('\n=== glue: words running together / compounds split ===')
    for k, de in sorted(UI.items()):
        if '@' in k or k not in BYKEY or 'html' not in BYKEY[k]:
            continue
        en = nodes(BYKEY[k]['html'])
        dn = nodes(de)
        if len(en) != len(dn):
            continue
        for i in range(len(dn) - 1):
            a, b = dn[i], dn[i + 1]
            ea, eb = en[i], en[i + 1]
            en_glue = bool(re.search(r'\w$', ea)) and bool(re.match(r'\w', eb))
            de_glue = bool(re.search(r'\w$', a)) and bool(re.match(r'\w', b))
            if de_glue and not en_glue:
                hit('glue', k, 'run together: ...%r|%r...' % (a[-26:], b[:26]))
            # A compound that lost its seam ("<strong>Notfall</strong> kapazität"):
            # English put the space on the *right* of the boundary and German has
            # moved it left, leaving a lower-case tail stranded as its own word.
            if (not de_glue and not en_glue
                    and not re.search(r'\s$', ea) and re.match(r'\s', eb)
                    and re.search(r'\w\s$', a) and re.match(r'[a-zäöüß]', b)):
                hit('split', k, 'compound split? ...%r|%r...' % (a[-26:], b[:26]))


# ---------------------------------------------------------------- 2. terminology

# German that must never appear: DeepL's default where the domain wants another word.
BANNED = [
    (r'Schublade', 'drawer -> Drawer'),
    (r'Arbeitslast', 'workload -> Workload'),
    (r'\bE/A\b', 'I/O stays I/O'),
    (r'\bDB2\b', 'the product is spelled Db2'),
    (r'Kanalpfad', 'channel path -> Channel Path'),
    (r'Kanalsubsystem', 'channel subsystem -> Channel Subsystem'),
    (r'Reaktionszeit', 'response time -> Antwortzeit'),
    (r'Ausfallsicherung', 'failover -> Failover'),
    (r'\bLäden\b|\bLaden\b', 'shop -> Betrieb'),
    (r'Stapelverarbeitungsfenster', 'batch window -> Batch-Fenster'),
    (r'\bAufträge\b|\bAuftrags\b|\bAuftrag\b', 'job -> Job (check: may be a real Auftrag)'),
    (r'\bMitglied(er|s)?\b', 'PDS member -> Member (check: group members are Mitglieder)'),
    (r'numeriert', 'old orthography -> nummeriert'),
    (r'\bmuß\b|\bdaß\b|plazier', 'pre-1996 orthography'),
    (r'\bSpeicherauszug\b', 'dump -> Dump'),
    (r'\bMotor\b|\bMotoren\b', 'engine -> Engine'),
    (r'\bZentralprozessor\b', 'CP expansion stays English'),
    (r'\bGeschäftsvorfall', 'transaction -> Transaktion'),
    (r'\bDatenmenge\b', 'dataset -> Dataset'),
    (r'\bAnklage\b', '"the case against" -> Gegenargumente'),
    (r'Grüner Bildschirm|grüner Bildschirm', 'green screen -> Green Screen'),
]


def check_terms():
    print('\n=== terms: German the domain does not use ===')
    for name, src in (('ui', UI), ('js', JS)):
        for k, de in sorted(src.items()):
            t = plain(de) if name == 'ui' else de
            for rx, why in BANNED:
                m = re.search(rx, t)
                if m:
                    hit('term', '%s:%s' % (name, k), '%-46s %s' % (m.group(0) + ' -- ' + why, t[:70]))


# ---------------------------------------------------------------- 3. leftover English

STOPKEYS = set(TERMS.get('skip', []))


def check_english():
    print('\n=== english: German identical to the English (possible gap) ===')
    for k, de in sorted(UI.items()):
        if '@' in k or k not in BYKEY or 'html' not in BYKEY[k] or k in STOPKEYS:
            continue
        e, d = plain(BYKEY[k]['html']), plain(de)
        if e == d and len(e.split()) >= 5:
            hit('english', k, e[:90])
    for k, de in sorted(JS.items()):
        if k.strip() == de.strip() and len(k.split()) >= 5:
            hit('english', 'js:' + k[:24], k[:90])


# ---------------------------------------------------------------- 4. typography

def check_typo():
    print('\n=== typography ===')
    for name, src in (('ui', UI), ('js', JS)):
        for k, de in sorted(src.items()):
            # strip the markup first: class="wt" is not a straight quote in the prose,
            # but keep the whitespace as-is so NBSP checks mean something
            t = de if name == 'js' else raw(de)
            key = '%s:%s' % (name, k[:26])
            if re.search(r'\s[,;:.!?](\s|$)', t):
                hit('typo', key, 'space before punctuation: %r' % t[:70])
            if '—' in t:
                hit('typo', key, 'em dash; German uses the en dash')
            if re.search(r'(?<!\\)"', t):
                hit('typo', key, 'straight double quote: %r' % t[:70])
            if t.count('„') != t.count('“'):
                hit('typo', key, 'unbalanced German quotes: %r' % t[:70])
            # the English uses a double space before a parenthetical in the search
            # placeholders, so only flag it where the English does not
            src = BYKEY.get(k.split('@')[0], {})
            en_txt = src.get('attrs', {}).get(k.split('@')[-1], '') if '@' in k else plain(src.get('html', ''))
            if re.search(r'[^\s]  +[^\s]', t) and not re.search(r'[^\s]  +[^\s]', en_txt or k):
                hit('typo', key, 'double space: %r' % t[:70])
            # "99,999 %" is the German decimal, so only a grouped number counts
            if re.search(r'\d(,\d{3}){2,}', t):
                hit('typo', key, 'English thousands separator: %r' % t[:70])
            if re.search(r'\d\.\d\s*(GHz|ms|nm|TB|GB)', t):
                hit('typo', key, 'English decimal point: %r' % t[:70])
            if re.search(r'(?<=\d) (TB|GB|MB|KB|GHz|ms|nm|MSU|TOPS|Milliarden|Millionen)\b', t):
                hit('typo', key, 'missing non-breaking space before unit: %r' % t[:70])


# ---------------------------------------------------------------- 5. consistency

def check_consistency():
    """One English term rendered several ways across the guide."""
    print('\n=== consistency: same English term, different German ===')
    probe = ['dataset', 'datasets', 'workload', 'workloads', 'job', 'jobs', 'core', 'cores',
             'drawer', 'drawers', 'batch', 'record', 'records', 'member', 'members',
             'shop', 'shops', 'engine', 'engines', 'message', 'messages', 'profile',
             'availability', 'throughput', 'response time', 'failover', 'utility', 'utilities']
    seen = defaultdict(Counter)
    for k, de in UI.items():
        if '@' in k or k not in BYKEY or 'html' not in BYKEY[k]:
            continue
        e, d = plain(BYKEY[k]['html']).lower(), plain(de)
        for p in probe:
            if re.search(r'\b%s\b' % re.escape(p), e):
                for w in re.findall(r'\b\w{4,}\b', d):
                    seen[p][w] += 0     # registered, counted below
    # count only the German words that plausibly render the term
    RENDER = {
        'dataset': ['Dataset', 'Datasets', 'Datei', 'Dateien', 'Datensatz', 'Datenmenge'],
        'workload': ['Workload', 'Workloads', 'Arbeitslast', 'Auslastung'],
        'job': ['Job', 'Jobs', 'Auftrag', 'Aufträge', 'Aufgabe'],
        'core': ['Core', 'Cores', 'Kern', 'Kerne', 'Prozessorkern'],
        'drawer': ['Drawer', 'Drawers', 'Schublade', 'Schubladen', 'Einschub'],
        'record': ['Satz', 'Sätze', 'Datensatz', 'Datensätze', 'Aufzeichnung', 'Protokoll'],
        'member': ['Member', 'Mitglied', 'Mitglieder'],
        'shop': ['Betrieb', 'Betriebe', 'Haus', 'Häuser', 'Laden', 'Unternehmen', 'Standort', 'Standorten'],
        'engine': ['Engine', 'Engines', 'Motor', 'Maschine'],
        'message': ['Meldung', 'Meldungen', 'Nachricht', 'Nachrichten'],
        'failover': ['Failover', 'Ausfallsicherung', 'Umschaltung'],
        'utility': ['Dienstprogramm', 'Dienstprogramme', 'Hilfsprogramm', 'Utility', 'Utilities', 'Werkzeug'],
    }
    tally = defaultdict(Counter)
    for k, de in UI.items():
        if '@' in k or k not in BYKEY or 'html' not in BYKEY[k]:
            continue
        e, d = plain(BYKEY[k]['html']).lower(), plain(de)
        for stem, cands in RENDER.items():
            if not re.search(r'\b%ss?\b' % stem, e):
                continue
            for c in cands:
                if re.search(r'\b%s' % c, d):
                    tally[stem][c] += 1
    for stem in sorted(tally):
        c = tally[stem]
        if len(c) > 1:
            print('  [consistency] %-10s %s' % (stem, dict(c.most_common())))


# ---------------------------------------------------------------- 6. attributes

def check_attrs():
    print('\n=== attributes: entities would show literally ===')
    for k, v in sorted(UI.items()):
        if '@' not in k:
            continue
        if re.search(r'&(amp|mdash|ndash|nbsp|middot|bdquo|ldquo|rsquo|lsquo|rdquo|#\d+);', v):
            hit('attr', k, 'entity in attribute: %r' % v)


# ---------------------------------------------------------------- 7. facts

# English words that are upper case only because they sit in a display label, and
# acronyms the German edition expands on purpose. Neither is a lost identifier.
CAPS_WORDS = set(
    'ON THE OFF CHIP CARD SINCE YOU ARRIVED NOT AND OR IN OUT UP TO NEW OLD YES NO'
    ' ALL ONE TWO WHY HOW WHAT WHEN WHO IS ARE IT AT AS BY OF FOR WITH SPEED SIZE'
    ' COST WORK DATA REAL FAST SLOW HERE THIS THAT NOW'.split())
ACRO_TRANSLATED = {'AI', 'OS', 'ML', 'DB', 'US', 'HA', 'GA', 'IT', 'AC'}


def numbers(t):
    """Digit runs with separators removed, so 3,159,340 == 3.159.340 and 5.5 == 5,5.

    Single digits are skipped: German routinely spells them out ("two per system"
    -> "zwei pro System"), which is correct and not a lost fact.
    """
    out = Counter()
    for m in re.findall(r'\d[\d.,\u00a0 ]*\d|\d', t):
        n = re.sub(r'[.,\u00a0 ]', '', m)
        if len(n) >= 2:
            out[n] += 1
    return out


def acronyms(t):
    """Genuine identifiers only -- an inflected "IBMs" still counts as IBM."""
    out = Counter()
    for m in re.findall(r'\b[A-Z][A-Z0-9]+(?:/[A-Z0-9]+)?s?\b', t):
        if m.endswith('s'):
            m = m[:-1]
        if len(m) < 2 or re.fullmatch(r'[IVXLC]+', m):
            continue
        if m in CAPS_WORDS or m in ACRO_TRANSLATED:
            continue
        out[m] += 1
    return out


def check_facts():
    """A number or an identifier that changed is a factual error, not a style one."""
    print('\n=== facts: numbers and identifiers must survive ===')
    for k, de in sorted(UI.items()):
        if '@' in k or k not in BYKEY or 'html' not in BYKEY[k] or k in STOPKEYS:
            continue
        e, d = plain(BYKEY[k]['html']), plain(de)
        ne, nd = numbers(e), numbers(d)
        lost = [x for x in ne if ne[x] > nd.get(x, 0)]
        if lost:
            hit('fact', k, 'number(s) %s missing from the German: %s' % (lost, d[:60]))
        ae, ad = acronyms(e), acronyms(d)
        gone = [x for x in ae if ae[x] > ad.get(x, 0)]
        if gone:
            hit('fact', k, 'identifier(s) %s missing: %s' % (gone, d[:60]))


# ---------------------------------------------------------------- 8. articles

# Masculine loanwords whose plural ends in -s. A bare singular after a feminine or
# neuter article therefore cannot be a plural and must be a gender slip -- the
# characteristic cost of pinning an English noun into German prose.
MASC = ('Workload|Job|Core|Batch|Sysplex|Cache|Commit|Chip|Stack|Dump|Lock'
        '|Scheduler|Drawer|Frame')
ART = [
    (r'\b(die|eine|diese|jede|Ihre|keine|welche)\s+(' + MASC + r')\b(?![-\w]|\s+[A-Z])',
     'feminine article on a masculine loanword'),
    (r'\b(das|dieses|jedes)\s+(' + MASC + r')\b(?![-\w]|\s+[A-Z])',
     'neuter article on a masculine loanword'),
    (r'\b(Ihrer|einer|keiner)\s+(' + MASC + r')\b(?![-\w]|\s+[A-Z])',
     'feminine dative on a masculine loanword'),
]


def check_articles():
    print('\n=== articles: German gender on the pinned English terms ===')
    for name, src in (('ui', UI), ('js', JS)):
        for k, de in sorted(src.items()):
            t = de if name == 'js' else plain(de)
            for rx, why in ART:
                for m in re.finditer(rx, t):
                    hit('article', '%s:%s' % (name, k[:20]),
                        '%-24s %s' % (m.group(0), why))


# ---------------------------------------------------------------- 9. register

# The edition duzt. Formal address is unmistakable in the possessives and in the
# dative "Ihnen"; a capitalised "Sie" is only ambiguous at the start of a sentence,
# where it may legitimately be "they" (systems, LPARs, people).
FORMAL = [
    (r'\bIhnen\b', 'Ihnen -> dir'),
    (r'\bIhre[mnrs]?\b', 'Ihr… -> dein…'),
    (r'\bIhr\b(?=\s+[A-ZÄÖÜ]?[a-zäöü])', 'Ihr -> dein'),
    (r'(?<![.!?:”“„]\s)(?<!^)\bSie\b', 'Sie -> du (mid-sentence, so formal address)'),
]
# Formal "Sie" always takes a PLURAL verb. So a sentence-initial "Sie" with a
# singular verb ("Sie ist", "Sie kostet") is provably 3rd-person "it/she" for a
# feminine noun, not address -- and only the plural-verb cases need a human look,
# where "Sie sind/haben/werden" is ambiguous with "they".
SIE_PLURAL = re.compile(
    r'(?:^|[.!?:]\s+|„)Sie\s+('
    r'sind|haben|werden|können|müssen|sollten|wollen|dürfen|brauchen|'
    r'finden|sehen|lesen|nutzen|verwenden|erhalten|bekommen|zahlen|wissen|'
    r'betreiben|ergänzen|rufen|unterscheiden|schützen|koordinieren|verbinden)\b')


def check_register():
    print('\n=== register: the edition duzt, so no Sie/Ihr forms ===')
    for name, src in (('ui', UI), ('js', JS)):
        for k, de in sorted(src.items()):
            t = plain(de) if name == 'ui' else de
            for rx, why in FORMAL:
                m = re.search(rx, t)
                if m:
                    a = max(0, m.start() - 40)
                    hit('register', '%s:%s' % (name, k[:20]),
                        '%-34s …%s…' % (why, t[a:m.end() + 30]))
                    break
            else:
                m = SIE_PLURAL.search(t)
                if m:
                    hit('register', '%s:%s' % (name, k[:20]),
                        'Sie + plural verb -- "they" or formal? …%s…' % m.group(0).strip())


CHECKS = {
    'glue': check_glue, 'terms': check_terms, 'english': check_english,
    'typo': check_typo, 'consistency': check_consistency, 'attrs': check_attrs,
    'facts': check_facts, 'articles': check_articles, 'register': check_register,
}

if __name__ == '__main__':
    want = [a for a in sys.argv[1:] if not a.startswith('--')] or list(CHECKS)
    print('reviewing %s  (ui=%d  js=%d)' % ('LIVE' if LIVE else 'NEW', len(UI), len(JS)))
    for name in want:
        CHECKS[name]()
    print('\n--- totals ---')
    for c, n in FOUND.most_common():
        print('  %-12s %d' % (c, n))
