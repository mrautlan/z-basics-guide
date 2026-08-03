"""Apply de_overrides.json to the translated dictionaries in place.

Overrides are hand corrections, so they must not need a re-translation to take
effect. Every unit override is validated against the English the same way the
machine output is -- a correction that breaks the text-node count would break the
page just as thoroughly as a bad translation.

    python3 applyov.py            # de_ui_*.new.json / de_js_*.new.json
    python3 applyov.py --live     # the shipped dictionaries
"""
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dl

HERE = os.path.dirname(os.path.abspath(__file__))
EN = {r['key']: r for r in json.load(open(HERE + '/en.json', encoding='utf-8'))}
OV = json.load(open(HERE + '/de_overrides.json', encoding='utf-8'))
FIX = [(re.compile(a), b) for a, b in OV.get('fixes', [])]
LIVE = '--live' in sys.argv
SUF = '.json' if LIVE else '.new.json'


def files(pat):
    out = []
    for f in sorted(glob.glob(HERE + '/' + pat)):
        if LIVE and '.new.' in f:
            continue
        if not LIVE and not f.endswith('.new.json'):
            continue
        out.append(f)
    return out


def run():
    used, bad, nfix, nq = set(), [], 0, 0
    for f in files('de_ui_*' + SUF):
        d = json.load(open(f, encoding='utf-8'))
        changed = False
        for k in list(d):
            v = d[k]
            hit = OV['units'].get(k)
            if isinstance(hit, str):
                v = hit
                used.add(k)
            for rx, to in FIX:
                nv = rx.sub(to, v)
                if nv != v:
                    nfix += 1
                v = nv
            # attribute values are plain strings, so the markup polish is for units
            nv = dl.balance_quotes(v)
            if '@' not in k:
                nv = dl.polish(nv)
            if nv != v:
                nq += 1
            v = nv
            if v != d[k]:
                # a hand correction has to satisfy the same structural contract
                if '@' not in k and k in EN and 'html' in EN[k]:
                    why = dl.verdict(EN[k]['html'], v)
                    if why:
                        bad.append((k, why))
                        continue
                d[k] = v
                changed = True
        if changed:
            json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
            print('updated %s' % os.path.basename(f))

    for f in files('de_js_*' + SUF):
        d = json.load(open(f, encoding='utf-8'))
        changed = False
        for k in list(d):
            v = d[k]
            hit = OV['js'].get(k)
            if isinstance(hit, str):
                v = hit
                used.add('js:' + k)
            for rx, to in FIX:
                nv = rx.sub(to, v)
                if nv != v:
                    nfix += 1
                v = nv
            nv = dl.polish(dl.balance_quotes(v))
            if nv != v:
                nq += 1
            v = nv
            if v != d[k]:
                d[k] = v
                changed = True
        if changed:
            json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
            print('updated %s' % os.path.basename(f))

    want = set(OV['units']) | set('js:' + k for k in OV['js'])
    want = set(k for k in want if not k.startswith('_'))
    print('\napplied %d overrides, %d global fixes, %d normalised'
          % (len(used), nfix, nq))
    missing = sorted(want - used)
    if missing:
        print('WARNING: %d override(s) matched nothing -- stale key?' % len(missing))
        for k in missing:
            print('   ? ' + k)
    if bad:
        print('REJECTED %d override(s) that break the structure:' % len(bad))
        for k, why in bad:
            print('   x %s: %s' % (k, why))
        sys.exit(1)


run()
