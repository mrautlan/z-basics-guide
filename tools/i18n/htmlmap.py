"""Minimal offset-preserving HTML tokenizer/tree for ibm-z-basics.html.

Parses to a tree where every element records exact byte offsets into the ORIGINAL
source, so we can inject attributes surgically without ever re-serializing.
"""
import re

VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
        'meta', 'param', 'source', 'track', 'wbr'}
RAW = {'script', 'style'}


class Node:
    __slots__ = ('tag', 'attrs', 'parent', 'kids', 'ts', 'te', 'ce', 'ee', 'raw')

    def __init__(self, tag, attrs, ts, te):
        self.tag = tag          # lowercase tag name, or '#text' / '#comment'
        self.attrs = attrs      # dict (lowercased keys) -> raw value string
        self.parent = None
        self.kids = []
        self.ts = ts            # start-tag start offset
        self.te = te            # start-tag end offset (exclusive; == content start)
        self.ce = te            # content end offset (== end-tag start)
        self.ee = te            # element end offset (exclusive)
        self.raw = False

    def cls(self):
        return (self.attrs.get('class') or '').split()

    def has_class(self, c):
        return c in self.cls()

    def __repr__(self):
        return '<%s %s>' % (self.tag, self.attrs.get('id') or self.attrs.get('class') or '')


TAG_RE = re.compile(r'<(/?)([a-zA-Z][a-zA-Z0-9:-]*)((?:[^>"\']|"[^"]*"|\'[^\']*\')*?)(/?)>', re.S)
ATTR_RE = re.compile(r'([a-zA-Z_:][-a-zA-Z0-9_:.]*)\s*(?:=\s*("[^"]*"|\'[^\']*\'|[^\s"\'>]+))?')


def parse_attrs(s):
    out = {}
    for m in ATTR_RE.finditer(s):
        k = m.group(1).lower()
        v = m.group(2)
        if v and v[0] in '"\'':
            v = v[1:-1]
        out[k] = v if v is not None else ''
    return out


def parse(src):
    root = Node('#root', {}, 0, 0)
    stack = [root]
    i = 0
    n = len(src)
    while i < n:
        lt = src.find('<', i)
        if lt < 0:
            lt = n
        if lt > i:
            t = Node('#text', {}, i, i)
            t.ce = t.ee = lt
            t.parent = stack[-1]
            stack[-1].kids.append(t)
        if lt >= n:
            break
        # comment / doctype / cdata
        if src.startswith('<!--', lt):
            end = src.find('-->', lt)
            end = n if end < 0 else end + 3
            c = Node('#comment', {}, lt, lt)
            c.ce = c.ee = end
            c.parent = stack[-1]
            stack[-1].kids.append(c)
            i = end
            continue
        if src.startswith('<!', lt):
            end = src.find('>', lt)
            i = n if end < 0 else end + 1
            continue
        m = TAG_RE.match(src, lt)
        if not m:
            # stray '<'
            t = Node('#text', {}, lt, lt)
            t.ce = t.ee = lt + 1
            t.parent = stack[-1]
            stack[-1].kids.append(t)
            i = lt + 1
            continue
        closing, tag, attrsrc, selfclose = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        if closing:
            # pop to matching open tag
            for k in range(len(stack) - 1, 0, -1):
                if stack[k].tag == tag:
                    for j in range(len(stack) - 1, k - 1, -1):
                        nd = stack[j]
                        nd.ce = lt if j == k else nd.ce
                        nd.ee = m.end() if j == k else nd.ee
                    del stack[k:]
                    break
            i = m.end()
            continue
        e = Node(tag, parse_attrs(attrsrc), lt, m.end())
        e.parent = stack[-1]
        stack[-1].kids.append(e)
        if tag in VOID or selfclose:
            e.ce = e.ee = m.end()
            i = m.end()
            continue
        if tag in RAW:
            close = re.compile(r'</%s\s*>' % tag, re.I).search(src, m.end())
            if close:
                e.ce = close.start()
                e.ee = close.end()
                e.raw = True
                i = close.end()
            else:
                e.ce = e.ee = n
                i = n
            continue
        stack.append(e)
        i = m.end()
    # unclosed
    for nd in stack[1:]:
        nd.ce = nd.ee = n
    return root


def walk(node):
    yield node
    for k in node.kids:
        yield from walk(k)


def ancestors(node):
    p = node.parent
    while p is not None:
        yield p
        p = p.parent


def inner(src, node):
    return src[node.te:node.ce]


def outer(src, node):
    return src[node.ts:node.ee]
