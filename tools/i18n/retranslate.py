"""Re-translate the German edition from the English source with DeepL.

    DEEPL_KEY=... python3 retranslate.py units      # de_ui_*.json prose
    DEEPL_KEY=... python3 retranslate.py attrs      # de_ui_*.json  key@attr values
    DEEPL_KEY=... python3 retranslate.py js         # de_js_*.json  widget strings
    DEEPL_KEY=... python3 retranslate.py meta       # de_meta.json
    DEEPL_KEY=... python3 retranslate.py glossaries # (re)build the DeepL glossaries only

Output goes to de_ui_*.new.json / de_js_*.new.json next to the originals, so the
current edition stays intact until the result has been reviewed and promoted.

Each unit is validated against the English for text-node count and inline
structure. A unit that cannot be made to fit is retried with HTML tag handling,
then node-by-node, and only then reported as a failure -- it is never shipped
broken.
"""
import glob
import json
import os
import re
import sys
import html as H

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dl

HERE = os.path.dirname(os.path.abspath(__file__))
TERMS = json.load(open(HERE + '/de_terms.json', encoding='utf-8'))
EN = json.load(open(HERE + '/en.json', encoding='utf-8'))
BYKEY = {r['key']: r for r in EN}

BATCH_N = 40
BATCH_CH = 24000


# ---------------------------------------------------------------- glossaries

# UI labels DeepL never sees; dl.protect() wraps them, dl.post() substitutes them
dl.PROT = dict(TERMS.get('protect', {}))

# Units the English edition keeps on purpose: product names, acronym expansions,
# JES phase names, diagram labels, language names. Carried over from the previous
# edition so the editorial decision is preserved rather than re-litigated.
SKIP = set(TERMS.get('skip', []))

OV = json.load(open(HERE + '/de_overrides.json', encoding='utf-8'))
OV_FIX = [(re.compile(a), b) for a, b in OV.get('fixes', [])]


def overrides(kind, key, s):
    """Hand corrections win over the machine, and global fixes apply to both."""
    hit = OV.get(kind, {}).get(key)
    if isinstance(hit, str):
        s = hit
    for rx, to in OV_FIX:
        s = rx.sub(to, s)
    return s


def base_entries():
    base = dict(TERMS['glossary'])
    # section titles must read the same in prose as in the table of contents
    for k, v in TERMS.get('titles', {}).items():
        base.setdefault(k, v)
    return base


def glossary_for(sec):
    """Activate the glossary for a section. Only one may exist at a time."""
    base = base_entries()
    extra = TERMS['overlay'].get(sec)
    if not extra:
        return dl.glossary_use('ibmz-de-base', base)
    m = dict(base)
    m.update(extra)
    return dl.glossary_use('ibmz-de-' + sec, m)


def build_glossaries():
    """Smoke test: build the base glossary and report what it holds."""
    base = base_entries()
    gid = dl.glossary_use('ibmz-de-base', base)
    print('base glossary: %d entries -> %s' % (len(base), gid))
    for sec, extra in sorted(TERMS['overlay'].items()):
        print('  overlay %-14s +%d entries' % (sec, len(extra)))


def ctx_for(sec):
    c = TERMS['context']
    return c['_base'] + ' ' + c.get(sec, '')


# ---------------------------------------------------------------- pinned strings

PIN = TERMS['pinned']


def apply_pinned(en_html, de_html):
    """Force the agreed German for any text node whose English is pinned."""
    en_nodes = dl.textnodes(dl.unescape(en_html))
    parts = re.split(r'(<[^>]+>)', de_html)
    idx = -1
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip():
            continue
        idx += 1
        if idx >= len(en_nodes):
            break
        e = en_nodes[idx].strip()
        e_plain = H.unescape(e)
        hit = PIN.get(e_plain) or PIN.get(e)
        if hit is None:
            continue
        lead = re.match(r'\s*', p).group(0)
        trail = re.search(r'\s*$', p).group(0)
        parts[i] = lead + hit + trail
    # replacing a text node can strip one half of a German quote pair that DeepL
    # put around the term, so re-balance after substituting, not before
    return dl.balance_quotes(''.join(parts))


# ---------------------------------------------------------------- batching

def batches(items, keyfn=lambda x: x):
    cur, n = [], 0
    for it in items:
        c = len(keyfn(it))
        if cur and (len(cur) >= BATCH_N or n + c > BATCH_CH):
            yield cur
            cur, n = [], 0
        cur.append(it)
        n += c
    if cur:
        yield cur


# ---------------------------------------------------------------- units

def do_units():
    # keep the existing file -> key grouping so the diff stays reviewable
    filemap = {}
    for f in sorted(glob.glob(HERE + '/de_ui_*.json')):
        if '.new.' in f:
            continue
        for k in json.load(open(f, encoding='utf-8')):
            filemap[k] = os.path.basename(f)

    units = [r for r in EN if 'html' in r and r['key'] not in SKIP]
    out, failed, retried = {}, [], []
    print('translating %d units (%d kept in English on purpose)' % (len(units), len(SKIP)))

    bysec = {}
    for r in units:
        bysec.setdefault(r['sec'], []).append(r)

    for sec in sorted(bysec):
        rows = bysec[sec]
        g = glossary_for(sec)
        ctx = ctx_for(sec)
        done = 0
        for b in batches(rows, lambda r: r['html']):
            payload = [dl.prep(r['html']) for r in b]
            res = dl.translate(payload, glossary=g, context=ctx)
            for r, o in zip(b, res):
                de = dl.post(o, r['html'])
                de = apply_pinned(r['html'], de)
                v = dl.verdict(r['html'], de)
                if v:
                    fixed = repair(r, g, ctx)
                    if fixed is None:
                        failed.append((r['key'], v))
                        continue
                    de, why = fixed
                    retried.append((r['key'], why))
                out[r['key']] = overrides('units', r['key'], de)
                done += 1
        print('%-14s %d/%d' % (sec, done, len(rows)))

    # write back into the original file grouping
    groups = {}
    for k, v in out.items():
        groups.setdefault(filemap.get(k, 'de_ui_extra.json'), {})[k] = v
    for fn, d in sorted(groups.items()):
        p = HERE + '/' + fn.replace('.json', '.new.json')
        json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
        print('wrote %s (%d)' % (os.path.basename(p), len(d)))

    print('\ntranslated %d units; %d needed a repair pass; %d failed' %
          (len(out), len(retried), len(failed)))
    for k, w in retried[:60]:
        print('  ~ %s (%s)' % (k, w))
    for k, v in failed:
        print('  x %s: %s' % (k, v))
    json.dump({'failed': failed, 'retried': retried},
              open(HERE + '/.units_report.json', 'w'), indent=1, ensure_ascii=False)
    print(dl.usage())


def repair(r, g, ctx):
    """Try harder to get a structurally valid translation for one unit.

    Escalates deliberately: the earlier strategies keep the German fluent, the
    last one only guarantees the structure. Node-by-node translation of a
    sentence that has emphasis in the middle of it produces broken grammar
    ("ist ein <em>konzipiert</em> Abbildung"), so it really is a last resort.
    """
    en = r['html']
    # 1. Markers instead of tags: keeps the sentence whole, so this is both the
    #    most reliable fix and the one that reads best.
    try:
        de = realign(r, g, ctx)
        if de and not dl.verdict(en, de):
            return de, 'sentinels'
    except Exception as e:
        print('   sentinels failed for %s: %s' % (r['key'], e))
    # 2. The same text under different knobs: HTML tag handling keeps inline tags
    #    where XML handling moves them, and formality changes the phrasing enough
    #    to land the tags differently.
    for label, kw in (('html', {'html': True}),
                      ('html strict', {'html': True, 'formality': 'less'}),
                      ('xml strict', {'formality': 'less'})):
        try:
            payload = (dl.unescape(en).replace('<br>', '<br/>')
                       if kw.get('html') else dl.prep(en))
            o = dl.translate([payload], glossary=g, context=ctx, **kw)[0]
            de = apply_pinned(en, dl.post(o, en))
            if not dl.verdict(en, de):
                return de, 'retry ' + label
        except Exception:
            pass
    # 3. node by node: guarantees the structure, at some cost in fluency
    try:
        nodes = dl.textnodes(dl.unescape(en))
        strip = [n.strip() for n in nodes]
        keep = [bool(re.search(r'[A-Za-z]{2}', s)) for s in strip]
        todo = [s for s, k in zip(strip, keep) if k]
        got = dl.translate(todo, glossary=g, context=ctx, html=True) if todo else []
        it = iter(got)
        de_nodes = [next(it) if k else s for s, k in zip(strip, keep)]
        de = rebuild(dl.unescape(en), nodes, de_nodes)
        de = dl.typo(de)
        de = dl.renbsp(de)
        de = re.sub(r'&(?!amp;|nbsp;|lt;|gt;)', '&amp;', de).replace(dl.NBSP, '&nbsp;')
        de = apply_pinned(en, de)
        if not dl.verdict(en, de):
            return de, 'node by node'
    except Exception as e:
        print('   repair failed for %s: %s' % (r['key'], e))
    return None


def realign(r, g, ctx):
    """Translate the unit as continuous prose, with the markup carried as ⟦n⟧ markers.

    Tag handling makes DeepL re-insert tags into a translation it produced
    separately, and when German reorders the sentence it can merge two text runs
    into one -- which breaks the positional copy the runtime does. Markers are
    content instead: DeepL carries them along with the phrase they wrap and never
    collapses them, so the structure survives and the prose stays whole.

    Returns None if any marker did not come back intact; a half-applied marker
    would put the emphasis on the wrong words.
    """
    en = r['html']
    text, tags = dl.to_sentinels(en)
    if not tags:
        return None
    out = dl.translate([text], glossary=g, context=ctx, plain=True)[0]
    de = dl.from_sentinels(out, tags)
    if de is None:
        return None
    de = dl.substitute_phrases(de)
    de = dl.typo(de)
    de = dl.renbsp(de)
    en_nodes = dl.textnodes(dl.unescape(en))
    if len(dl.textnodes(de)) == len(en_nodes):
        de = dl.fix_edges(en_nodes, de)
    de = re.sub(r'&(?!amp;|nbsp;|lt;|gt;)', '&amp;', de).replace(dl.NBSP, '&nbsp;')
    return apply_pinned(en, de)


def rebuild(en_plain, en_nodes, de_nodes):
    """Substitute translated text back into the English markup, node for node."""
    parts = re.split(r'(<[^>]+>)', en_plain)
    idx = -1
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip():
            continue
        idx += 1
        if idx >= len(de_nodes):
            break
        lead = re.match(r'\s*', p).group(0)
        trail = re.search(r'\s*$', p).group(0)
        parts[i] = lead + de_nodes[idx] + trail
    return ''.join(parts)


# ---------------------------------------------------------------- attributes

# data-match is the auto-linker's surface forms -- wiring, not language.
# data-sec is NOT: it labels the section in search results, so the reader sees it.
# Its values are exactly the section titles, so PIN supplies them and a re-run
# cannot silently drop them (it did once, which is why this is spelled out).
ATTR_SKIP = ('data-match',)


def do_attrs():
    jobs = {}
    for r in EN:
        for a, v in sorted(r.get('attrs', {}).items()):
            if a in ATTR_SKIP or not re.search(r'[A-Za-z]{2}', v):
                continue
            jobs.setdefault(r['sec'], []).append((r, a, v))
    out = {}
    for sec in sorted(jobs):
        g = glossary_for(sec)
        b = jobs[sec]
        res = dl.translate([j[2] for j in b], glossary=g,
                           context=ctx_for(sec), html=True)
        for (r, a, v), o in zip(b, res):
            s = dl.typo(dl.renbsp(dl.unescape(o)))
            # en.json keeps the attribute as authored, so "Cost &amp; licensing"
            # has to be unescaped before it can match a pinned title
            s = PIN.get(H.unescape(v).strip(), PIN.get(v.strip(), s))
            k = '%s@%s' % (r['key'], a)
            # setAttribute does not decode entities, so these stay literal
            out[k] = overrides('units', k, s)
    json.dump(out, open(HERE + '/de_ui_attrs.new.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1, sort_keys=True)
    print('wrote de_ui_attrs.new.json (%d)' % len(out))
    for k, v in sorted(out.items()):
        print('  %-24s %s' % (k, v))


# ---------------------------------------------------------------- widget strings

def js_section(s):
    """Best-effort section for a widget string, for glossary/context choice."""
    return JS_SEC.get(s, '_base')


JS_SEC = {}


def do_js():
    src = {}
    for f in sorted(glob.glob(HERE + '/de_js_*.json')):
        if '.new.' in f:
            continue
        d = json.load(open(f, encoding='utf-8'))
        for k in d:
            src.setdefault(k, os.path.basename(f))

    keys = sorted(src)
    # group by the file they came from -- widgets1..6 / quiz / translator
    bygroup = {}
    for k in keys:
        bygroup.setdefault(src[k], []).append(k)

    out = {}
    for fn, ks in sorted(bygroup.items()):
        sec = JS_GROUP_SEC.get(fn, '_base')
        g = glossary_for(sec)
        ctx = ctx_for(sec if sec != '_base' else '')
        n = 0
        for b in batches(ks, lambda k: k):
            res = dl.translate(b, glossary=g, context=ctx, html=True)
            for k, o in zip(b, res):
                s = dl.typo(dl.unescape(o))
                s = dl.renbsp(s)
                s = PIN.get(k.strip(), s)
                out[k] = overrides('js', k, s)
                n += 1
        print('%-26s %d' % (fn, n))

    groups = {}
    for k, v in out.items():
        groups.setdefault(src[k], {})[k] = v
    for fn, d in sorted(groups.items()):
        p = HERE + '/' + fn.replace('.json', '.new.json')
        json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
        print('wrote %s (%d)' % (os.path.basename(p), len(d)))
    print(dl.usage())


JS_GROUP_SEC = {
    'de_js_quiz1.json': '_base',
    'de_js_quiz2.json': '_base',
    'de_js_quiz3.json': '_base',
    'de_js_translator.json': 'language',
    'de_js_widgets1.json': 'hardware',
    'de_js_widgets2.json': 'virtualization',
    'de_js_widgets3.json': 'zos',
    'de_js_widgets4.json': 'ops',
    'de_js_widgets5.json': 'security',
    'de_js_widgets6.json': 'ai',
}


# ---------------------------------------------------------------- meta

def do_meta():
    gid = {'_base': glossary_for('_base')}
    cur = json.load(open(HERE + '/de_meta.json', encoding='utf-8'))
    src = {}
    import re as _re
    h = open(os.path.dirname(os.path.dirname(HERE)) + '/ibm-z-basics.html', encoding='utf-8').read(400000)
    m = _re.search(r'<title>(.*?)</title>', h, _re.S)
    src['title'] = H.unescape(m.group(1)).strip() if m else ''
    m = _re.search(r'<meta name="description" content="(.*?)"', h, _re.S)
    src['desc'] = H.unescape(m.group(1)).strip() if m else ''
    print('EN title:', src['title'])
    print('EN desc :', src['desc'])
    res = dl.translate([src['title'], src['desc']], glossary=gid['_base'],
                       context=ctx_for('hero'), html=True)
    out = {'title': dl.typo(dl.unescape(res[0])), 'desc': dl.typo(dl.unescape(res[1]))}
    print('old:', json.dumps(cur, ensure_ascii=False))
    print('new:', json.dumps(out, ensure_ascii=False))
    json.dump(out, open(HERE + '/de_meta.new.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1, sort_keys=True)


if __name__ == '__main__':
    if not dl.KEY:
        sys.exit('set DEEPL_KEY')
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'units'
    {'units': do_units, 'attrs': do_attrs, 'js': do_js, 'meta': do_meta,
     'glossaries': build_glossaries}[cmd]()
