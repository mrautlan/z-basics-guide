"""Translate the German back to English and rank it against the original.

A fluent mistranslation is invisible to every other check in this directory: the
structure is right, the terminology is right, the German reads well -- and it says
something the English did not. Back-translating and diffing is the cheapest way to
surface those.

    DEEPL_KEY=... python3 roundtrip.py units [N]   # worst N by similarity
    DEEPL_KEY=... python3 roundtrip.py js [N]

Output is a ranked list, not a verdict. Low similarity is often just German word
order surviving two hops; the point is to put the genuinely drifted ones near the
top so a human reads those first. Results are cached in .roundtrip.json.
"""
import difflib
import glob
import html as H
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dl

HERE = os.path.dirname(os.path.abspath(__file__))
EN = {r['key']: r for r in json.load(open(HERE + '/en.json', encoding='utf-8'))}
TERMS = json.load(open(HERE + '/de_terms.json', encoding='utf-8'))
SKIP = set(TERMS.get('skip', []))
CACHE = HERE + '/.roundtrip.json'
MINW = int(os.environ.get('MINWORDS', '1'))


def load(pat):
    d = {}
    for f in sorted(glob.glob(HERE + '/' + pat)):
        d.update(json.load(open(f, encoding='utf-8')))
    return d


def plain(h):
    return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()


def words(t):
    return re.findall(r"[a-z0-9']+", t.lower())


def ratio(a, b):
    return difflib.SequenceMatcher(None, words(a), words(b)).ratio()


def cache():
    return json.load(open(CACHE, encoding='utf-8')) if os.path.exists(CACHE) else {}


def run(kind, topn):
    c = cache()
    c.setdefault(kind, {})
    if kind == 'units':
        src = {k: plain(v) for k, v in load('de_ui_*.new.json').items()
               if '@' not in k and k in EN and 'html' in EN[k] and k not in SKIP}
        ref = {k: plain(EN[k]['html']) for k in src}
        # a one-word label scores ~0 whatever happens to it, which buries the
        # prose drift we are actually hunting for
        keep = [k for k in src if len(words(ref[k])) >= MINW]
        src = {k: src[k] for k in keep}
        ref = {k: ref[k] for k in keep}
    else:
        js = load('de_js_*.new.json')
        src = {k: v for k, v in js.items() if len(words(k)) >= 6}
        ref = {k: k for k in src}

    todo = [k for k in src if k not in c[kind] and src[k].strip()]
    print('%s: %d strings, %d to back-translate' % (kind, len(src), len(todo)))
    B, buf, n = [], [], 0
    for k in todo:
        if buf and (len(buf) >= 40 or n + len(src[k]) > 24000):
            B.append(buf)
            buf, n = [], 0
        buf.append(k)
        n += len(src[k])
    if buf:
        B.append(buf)
    for i, b in enumerate(B):
        back = dl.translate([src[k] for k in b], plain=True, formality=None,
                            src='DE', tgt='EN-GB')
        for k, e in zip(b, back):
            c[kind][k] = e
        json.dump(c, open(CACHE, 'w', encoding='utf-8'), ensure_ascii=False)
        print('  batch %d/%d' % (i + 1, len(B)))

    scored = sorted(((ratio(ref[k], c[kind][k]), k) for k in src if k in c[kind]))
    print('\nmean similarity %.3f over %d strings' % (
        sum(s for s, _ in scored) / max(1, len(scored)), len(scored)))
    print('\n--- %d least similar (read these) ---' % topn)
    for s, k in scored[:topn]:
        print('\n[%.2f] %s' % (s, k[:70]))
        print('  EN   %s' % ref[k][:260])
        print('  BACK %s' % c[kind][k][:260])
    print(dl.usage())


if __name__ == '__main__':
    if not dl.KEY:
        sys.exit('set DEEPL_KEY')
    kind = sys.argv[1] if len(sys.argv) > 1 else 'units'
    topn = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    run(kind, topn)
