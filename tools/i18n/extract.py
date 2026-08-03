"""Select translatable units in ibm-z-basics.html and report / inject data-i18n keys."""
import os as _os
HERE = _os.environ.get('I18N_DIR') or _os.path.dirname(_os.path.abspath(__file__))
REPO = _os.path.dirname(_os.path.dirname(HERE))
import json
import re
import sys

from htmlmap import parse, walk, ancestors, inner, VOID

SRC = open(HERE + '/base.html', encoding='utf-8').read()

INLINE = {'strong', 'em', 'b', 'i', 'a', 'code', 'span', 'small', 'dfn', 'br', 'sup', 'sub',
          'mark', 'abbr', 'kbd', 'var', 'u', 's', 'time', 'img', 'wbr', 'q', 'cite', 'tspan'}
# containers we descend through
SKIP_TAGS = {'script', 'style', 'pre'}
UNIT_TAGS = {'p', 'li', 'dt', 'dd', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'td', 'th',
             'figcaption', 'summary', 'div', 'button', 'label', 'option', 'caption',
             'text', 'title', 'desc', 'legend', 'a', 'span', 'strong', 'em', 'b', 'i',
             'small', 'dfn', 'code', 'noscript'}

TEXTY = re.compile(r'[A-Za-zÀ-ɏ]{2,}')


def has_text(src, node):
    for d in walk(node):
        if d.tag == '#text' and TEXTY.search(src[d.ts:d.ce]):
            return True
    return False


def skipped(node):
    """True if node (or an ancestor) is a region we must not touch."""
    chain = [node] + list(ancestors(node))
    for a in chain:
        if a.tag in SKIP_TAGS:
            return True
        cs = a.cls()
        if 'term' in cs or 'code' in cs:
            return True
        if 'data-noi18n' in a.attrs:
            return True
    return False


units = []      # (node, key)
orphans = []    # loose text nodes sitting beside block children
seen_ids = {}


def sec_of(node):
    for a in ancestors(node):
        if a.tag == 'section' and a.attrs.get('id'):
            return a.attrs['id']
        if a.tag == 'nav':
            return 'toc'
        if a.tag == 'header':
            return 'top'
        if a.tag == 'footer':
            return 'foot'
    return 'doc'


counters = {}


def key_for(node):
    s = sec_of(node)
    counters[s] = counters.get(s, 0) + 1
    return '%s-%03d' % (s, counters[s])


def descend(node):
    for k in node.kids:
        if k.tag == '#text':
            if TEXTY.search(SRC[k.ts:k.ce]):
                orphans.append(k)
            continue
        if k.tag in ('#comment', '#root'):
            continue
        if k.tag in SKIP_TAGS or skipped(k):
            continue
        # glossary terms (<dt>) stay in English — they are acronyms
        if k.tag == 'dt' and any(a.attrs.get('id') == 'gloss-list' for a in ancestors(k)):
            continue
        elemkids = [c for c in k.kids if c.tag not in ('#text', '#comment')]
        all_inline = all(c.tag in INLINE for c in elemkids)
        if k.tag in UNIT_TAGS and all_inline and has_text(SRC, k):
            units.append(k)
            continue
        descend(k)


root = parse(SRC)
body = next(n for n in walk(root) if n.tag == 'body')
descend(body)

if __name__ == '__main__':
    if sys.argv[1:] == ['report']:
        print('units:', len(units))
        print('orphan text runs:', len(orphans))
        from collections import Counter
        print(Counter(u.tag for u in units).most_common())
        print('--- orphans (first 40) ---')
        for o in orphans[:40]:
            txt = re.sub(r'\s+', ' ', SRC[o.ts:o.ce]).strip()
            print('  [%s > %s] %r' % (sec_of(o), o.parent.tag + '.' + '.'.join(o.parent.cls()), txt[:110]))
        tot = sum(len(re.sub(r'<[^>]+>', ' ', inner(SRC, u)).split()) for u in units)
        print('total words in units:', tot)
