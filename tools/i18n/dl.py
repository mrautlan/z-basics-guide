"""DeepL translation harness for the German edition.

The runtime copies text nodes positionally (see engine.js), so a German unit
must have the same number of content text nodes as the English -- and the same
inline structure, or emphasis lands on the wrong words. Everything here exists
to make DeepL's output satisfy that.

Pipeline per unit:

    English HTML
      -> unescape entities, protect code-ish spans in <k>, <br> -> <br/>
      -> DeepL (tag_handling=xml, ignore_tags=[k], formality, glossary, context)
      -> strip <k>, undo quotes DeepL adds around protected runs,
         restore non-breaking spaces by rule, re-escape for the dictionary
      -> validate text-node count + inline structure against the English

Anything that fails validation is reported, never silently shipped.
"""
import html as H
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
KEY = os.environ.get('DEEPL_KEY', '')
API = 'https://api-free.deepl.com/v2'

# How the reader is addressed. The German edition duzt, so this is prefer_less;
# 'prefer_more' would produce the Sie forms. This is the only place it is decided
# -- German T-V affects verb conjugation, imperatives, reflexives and possessives,
# so it has to come from the translator, not from a search and replace afterwards.
FORMALITY = os.environ.get('DEEPL_FORMALITY', 'prefer_less')

# ---------------------------------------------------------------- entities

# DeepL decodes entities anyway, so we do it up front and put them back after.
ENT = [
    ('&mdash;', '—'), ('&ndash;', '–'), ('&rsquo;', '’'),
    ('&lsquo;', '‘'), ('&ldquo;', '“'), ('&rdquo;', '”'),
    ('&bdquo;', '„'), ('&middot;', '·'), ('&hellip;', '…'),
    ('&rarr;', '→'), ('&larr;', '←'), ('&harr;', '↔'),
    ('&#10003;', '✓'), ('&nbsp;', ' '),
]

NBSP = ' '


def unescape(s):
    return H.unescape(s)


def xml_escape_text(s):
    """Escape only what XML needs, outside tags."""
    out, last = [], 0
    for m in re.finditer(r'<[^>]*>', s):
        out.append(_esc(s[last:m.start()]))
        out.append(m.group(0))
        last = m.end()
    out.append(_esc(s[last:]))
    return ''.join(out)


def _esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


# ---------------------------------------------------------------- protection

# Elements whose text is code, not language.
CODEISH = re.compile(
    r'(<span class="mono"[^>]*>)(.*?)(</span>)'
    r'|(<code>)(.*?)(</code>)'
    r'|(<span class="done"[^>]*>)(.*?)(</span>)', re.S)


# Verbatim UI labels: DeepL must not see them (a glossary hit mid-phrase leaves
# debris like "Mehr dazu dazu"), so they are protected and substituted verbatim.
PROT = {}


def protect(h):
    """Wrap code-ish element content in <k> so DeepL leaves it alone."""
    def rep(m):
        for i in (1, 4, 7):
            if m.group(i):
                inner = m.group(i + 1)
                if not inner.strip():
                    return m.group(0)
                return m.group(i) + '<k>' + inner + '</k>' + m.group(i + 2)
        return m.group(0)
    h = CODEISH.sub(rep, h)
    return protect_phrases(h)


def protect_phrases(h):
    """Wrap the verbatim UI labels, outside any tag and outside existing <k>."""
    if not PROT:
        return h
    chunks = re.split(r'(<k>.*?</k>|<[^>]+>)', h, flags=re.S)
    for i, c in enumerate(chunks):
        if c.startswith('<'):
            continue
        for en in sorted(PROT, key=len, reverse=True):
            if en in c:
                c = c.replace(en, '<k>' + en + '</k>')
        chunks[i] = c
    return ''.join(chunks)


def substitute_phrases(h):
    """Swap the protected English labels for their agreed German."""
    for en in sorted(PROT, key=len, reverse=True):
        de = PROT[en]
        if en != de and en in h:
            h = h.replace(en, de)
    return h


def unprotect(h):
    """Remove <k> wrappers and the quotes DeepL likes to add around them."""
    # DeepL sometimes renders an ignored run as „<k>X</k>“ or "<k>X</k>"
    h = re.sub(r'[„“‘"«]\s*<k>(.*?)</k>\s*[“”’"»]', r'<k>\1</k>', h, flags=re.S)
    h = h.replace('<k>', '').replace('</k>', '')
    return h


# ---------------------------------------------------------------- non-breaking spaces

# Units and product-name patterns that take a non-breaking space in German.
UNITS = (r'(?:TB|GB|MB|KB|PB|EB|kB|B|%|nm|ms|µs|us|ns|s|GHz|MHz|Hz|Gbps|Mbps|GbE|'
         r'Gbit/s|Mbit/s|Bit/s|'
         r'Bit|Byte|Bytes|Milliarden|Millionen|Billionen|Tausend|Exabytes|Exabyte|'
         r'Terabyte|Terabytes|Gigabyte|Gigabytes|Megabyte|Megabytes|Kilobyte|Kilobytes|'
         r'TOPS|MSU|MIPS|Prozent|CPs|zIIPs|IFLs|Cores|Core|Jahre|Jahren|Monate|Monaten|'
         r'Sekunden|Sekunde|Minuten|Minute|Stunden|Stunde|Tage|Tagen|Wochen)')

PRODUCT_NBSP = [
    (r'\bIBM (Z)\b', 'IBM'), (r'\b(Telum) (II|I)\b', None),
    (r'\b(Emperor|Rockhopper) (\d)\b', None), (r'\b(z1[0-9]|z9|z13|z14|z15|z16|z17) (A0[12]|ML\d|LM\d)\b', None),
    (r'\b(CA) (7)\b', None), (r'\b(RoCE Express) ([\d.]+)\b', None),
    (r'\b(Express) (32S|16S|8S|7S)\b', None),
]

MONTHS = ('Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember')


def renbsp(s):
    """Put non-breaking spaces back where German typography wants them."""
    # number + unit
    s = re.sub(r'(?<![\w.])(\d[\d.,]*) (' + UNITS + r')\b',
               lambda m: m.group(1) + NBSP + m.group(2), s)
    # month + year
    s = re.sub(r'\b(' + MONTHS + r')\s+(\d{4})\b', lambda m: m.group(1) + NBSP + m.group(2), s)
    # product names carrying a number
    s = re.sub(r'\bIBM\s+Z\s+Basics\b', 'IBM' + NBSP + 'Z' + NBSP + 'Basics', s)
    s = re.sub(r'\bIBM\s+Z\b(?!' + NBSP + r'Basics)', 'IBM' + NBSP + 'Z', s)
    s = re.sub(r'\b(Telum)\s+(II|I)\b', lambda m: m.group(1) + NBSP + m.group(2), s)
    s = re.sub(r'\b(Emperor|Rockhopper)\s+(\d)\b', lambda m: m.group(1) + NBSP + m.group(2), s)
    s = re.sub(r'\b(z9|z1[0-7])\s+(A0[12]|ML\d|LM\d)\b', lambda m: m.group(1) + NBSP + m.group(2), s)
    s = re.sub(r'\b(CA)\s+(7)\b', lambda m: m.group(1) + NBSP + m.group(2), s)
    s = re.sub(r'\b(RoCE Express)\s+([\d.]+)\b', lambda m: m.group(1) + NBSP + m.group(2), s)
    s = re.sub(r'\b(ICON Express|OSA-Express)\s+([\d.]+[A-Z]*)\b', lambda m: m.group(1) + NBSP + m.group(2), s)
    return s


# ---------------------------------------------------------------- German typography

def typo(s):
    """Normalise DeepL output to German typographic conventions.

    Duden sets the parenthetical dash as a Halbgeviertstrich (en dash); the
    English source uses em dashes, which read as an anglicism in German.
    """
    # em dash -> en dash, keeping the surrounding spacing
    s = s.replace('—', '–')
    # DeepL leaves a space before punctuation when a tag boundary was involved
    s = re.sub(r'\s+([,;:.!?])(?=\s|$|<)', r'\1', s)
    # German quotes: „ opens, “ closes. Tighten inwards only -- stripping the
    # space *after* a closing “ glues it to the next word.
    s = re.sub(r'„ +', '„', s)
    s = re.sub(r' +“', '“', s)
    s = re.sub(r'„(\s*)“', r'„\1“', s)
    # straight quotes that escaped the German pair
    s = s.replace('«', '„').replace('»', '“')
    # collapse doubled spaces that tag stripping can leave behind
    s = re.sub(r'(?<=\S)  +(?=\S)', ' ', s)
    return balance_quotes(s)


INLINE = r'b|strong|em|i|small'


def polish(s):
    """Two tidy-ups that only make sense once the German is final.

    DeepL quotes tokens it does not recognise, which inside a code-styled span is
    redundant noise the English never had; and it can leave the space that
    separates two words *inside* the emphasis rather than beside it.

    Whitespace is only ever moved, never removed, and never off the front of the
    string -- a leading whitespace-only run would not count as a text node and
    the positional copy would go out of step.
    """
    # „<span class="mono">FB</span>“ -> <span class="mono">FB</span>
    s = re.sub(r'„\s*(<(?:span class="mono"[^>]*|code)>.*?</(?:span|code)>)\s*“',
               r'\1', s, flags=re.S)
    # <b> rotate</b> -> <b>rotate</b>, with the space put back where it belongs
    s = re.sub(r'(?<=\S)(<(?:' + INLINE + r')>)[ ]+', r' \1', s)
    s = re.sub(r'[ ]+(</(?:' + INLINE + r')>)(?=\S)', r'\1 ', s)
    return s


def balance_quotes(s):
    """Drop orphaned German quotes.

    DeepL likes to quote a term it does not recognise, and the quote can end up
    on the far side of an inline tag from its partner -- or the partner can be
    dropped when a pinned term replaces that text node. Either way a lone „ or “
    is visible on the page, so remove it.
    """
    if s.count('„') == s.count('“'):
        return s
    # Match them like brackets and drop only the ones with no partner, so a
    # correctly quoted phrase elsewhere in the string is left intact.
    open_at, orphans = [], []
    for i, ch in enumerate(s):
        if ch == '„':
            open_at.append(i)
        elif ch == '“':
            if open_at:
                open_at.pop()
            else:
                orphans.append(i)
    orphans.extend(open_at)
    return ''.join(c for i, c in enumerate(s) if i not in set(orphans))


# ---------------------------------------------------------------- sentinels

# Markup turned into content. DeepL keeps these markers and carries them with
# the phrase they wrap, but -- unlike tag handling -- it never merges two text
# runs into one, so the node count survives even when German reorders heavily.
SENT_O = '⟦%s⟧'
SENT_C = '⟦/%s⟧'
SENT_RX = re.compile(r'⟦/?\d+⟧')


def to_sentinels(h):
    """HTML -> prose with ⟦n⟧ markers. Returns (text, tags)."""
    parts = re.split(r'(<[^>]+>)', unescape(h))
    tags, stack, out = [], [], []
    for p in parts:
        if not p.startswith('<'):
            out.append(p)
            continue
        if re.match(r'</', p):
            i = stack.pop() if stack else None
            out.append(SENT_C % i if i is not None else '')
        elif re.match(r'<(br|img|wbr|hr|input)\b', p) or p.endswith('/>'):
            tags.append((p, None))
            out.append(SENT_O % (len(tags) - 1))
        else:
            tags.append((p, re.match(r'<([a-zA-Z][\w]*)', p).group(1)))
            i = len(tags) - 1
            stack.append(i)
            out.append(SENT_O % i)
    return ''.join(out), tags


def from_sentinels(t, tags):
    """Prose with ⟦n⟧ markers -> HTML. None if a marker went missing."""
    # DeepL sometimes pads the inside of a marker pair; push the padding out
    t = re.sub(r'(⟦\d+⟧) +', r'\1', t)
    t = re.sub(r' +(⟦/\d+⟧)', r'\1', t)
    seen = set()

    def rep(m):
        s = m.group(0)
        closing = s[1] == '/'
        i = int(s.strip('⟦⟧/'))
        if i >= len(tags):
            return ''
        tag, name = tags[i]
        if closing:
            return '</%s>' % name if name else ''
        seen.add(i)
        return tag
    out = SENT_RX.sub(rep, t)
    # every element must still be there, exactly once, and balanced
    for i, (tag, name) in enumerate(tags):
        if name is None:
            if out.count(tag) != 1:
                return None
        else:
            if i not in seen or out.count('</%s>' % name) < 1:
                return None
    if SENT_RX.search(out) or '⟦' in out or '⟧' in out:
        return None
    return out


# ---------------------------------------------------------------- structure checks

TAG = re.compile(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)')


def textnodes(h):
    """Exactly what check.py / the runtime's contentNodes() count."""
    return [p for p in re.split(r'<[^>]+>', h) if p.strip()]


def structure(h):
    return [(m.group(1) or '') + m.group(2).lower() for m in TAG.finditer(h)]


def edge_ok(a, b):
    """Boundary whitespace must survive or German compounds glue words together."""
    bad = []
    for i, (x, y) in enumerate(zip(a, b)):
        if bool(re.match(r'\s', x)) != bool(re.match(r'\s', y)) or \
           bool(re.search(r'\s$', x)) != bool(re.search(r'\s$', y)):
            bad.append(i)
    return bad


def fix_edges(en_nodes, h):
    """Stop words gluing together across an inline-tag boundary.

    German word order legitimately differs from English, so we do NOT copy the
    English spacing onto the German. We only look at each boundary: if the
    English does not run the two runs together, the German must not either.
    Boundaries the English *does* glue on purpose (``<i>1</i>Orientation``) are
    left alone, and existing whitespace is never removed.
    """
    parts = re.split(r'(<[^>]+>)', h)
    slots = [i for i, p in enumerate(parts) if not p.startswith('<') and p.strip()]
    if len(slots) != len(en_nodes):
        return h
    for n in range(len(slots) - 1):
        a, b = parts[slots[n]], parts[slots[n + 1]]
        ea, eb = en_nodes[n], en_nodes[n + 1]
        en_glued = bool(re.search(r'\w$', ea)) and bool(re.match(r'\w', eb))
        de_glued = bool(re.search(r'\w$', a)) and bool(re.match(r'\w', b))
        # A German compound legitimately closes a boundary English leaves open
        # ("<strong>disaster</strong> capacity" -> "<strong>Notfall</strong>kapazität"),
        # and a compound tail continues in lower case. Only split where the right
        # side starts a word of its own; anything else is reported, not guessed at.
        if de_glued and not en_glued and re.match(r'[A-ZÄÖÜ0-9]', b):
            parts[slots[n]] = a + ' '
    # a bracket DeepL opened at a node edge that the English never opened
    for n, i in enumerate(slots):
        p, e = parts[i], en_nodes[n]
        if p.rstrip().endswith('(') and not e.rstrip().endswith('('):
            parts[i] = re.sub(r'\(\s*$', '', p)
        if p.lstrip().startswith(')') and not e.lstrip().startswith(')'):
            parts[i] = re.sub(r'^\s*\)', '', parts[i])
    return ''.join(parts)


# ---------------------------------------------------------------- API

def _post(path, body, tries=6):
    data = json.dumps(body).encode('utf-8')
    req = urllib.request.Request(API + path, data=data, headers={
        'Authorization': 'DeepL-Auth-Key ' + KEY,
        'Content-Type': 'application/json',
    })
    for a in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            msg = e.read().decode('utf-8', 'replace')[:400]
            if e.code in (429, 500, 502, 503, 504) and a < tries - 1:
                time.sleep(2 ** a)
                continue
            raise RuntimeError('HTTP %d %s\nbody=%s' % (e.code, msg, data[:600]))
        except (urllib.error.URLError, TimeoutError):
            if a < tries - 1:
                time.sleep(2 ** a)
                continue
            raise
    raise RuntimeError('unreachable')


def translate(texts, glossary=None, context=None, html=False, formality=-1,
              plain=False, src='EN', tgt='DE'):
    """Translate a batch.

    plain=True  -- no tag handling at all; the text is prose (used by the
                   sentinel strategy, where markup has become ⟦n⟧ markers).
    html=True   -- HTML tag handling.
    otherwise   -- XML tag handling with <k> protected.
    """
    body = {
        'text': texts,
        'source_lang': src,
        'target_lang': tgt,
        'model_type': 'prefer_quality_optimized',
    }
    if not plain:
        body['tag_handling'] = 'html' if html else 'xml'
        if not html:
            body['ignore_tags'] = ['k']
    if formality == -1:
        formality = FORMALITY
    if formality:
        body['formality'] = formality
    if glossary:
        body['glossary_id'] = glossary
    if context:
        body['context'] = context
    out = _post('/translate', body)
    return [t['text'] for t in out['translations']]


def usage():
    req = urllib.request.Request(API + '/usage', headers={'Authorization': 'DeepL-Auth-Key ' + KEY})
    return json.load(urllib.request.urlopen(req))


# ---------------------------------------------------------------- glossary

def glossary_list():
    req = urllib.request.Request(API + '/glossaries', headers={'Authorization': 'DeepL-Auth-Key ' + KEY})
    return json.load(urllib.request.urlopen(req)).get('glossaries', [])


def glossary_drop_all():
    for g in glossary_list():
        d = urllib.request.Request(API + '/glossaries/' + g['glossary_id'],
                                   headers={'Authorization': 'DeepL-Auth-Key ' + KEY}, method='DELETE')
        try:
            urllib.request.urlopen(d)
        except urllib.error.HTTPError:
            pass


_active = {'name': None, 'id': None}


def glossary_use(name, entries):
    """The Free tier allows exactly one glossary, so swap it as sections change.

    Creating a glossary is free and fast; only the active one is kept.
    """
    if _active['name'] == name:
        return _active['id']
    glossary_drop_all()
    tsv = '\n'.join('%s\t%s' % (k, v) for k, v in entries.items())
    out = _post('/glossaries', {'name': name, 'source_lang': 'en', 'target_lang': 'de',
                                'entries': tsv, 'entries_format': 'tsv'})
    _active['name'], _active['id'] = name, out['glossary_id']
    return _active['id']


# ---------------------------------------------------------------- unit driver

def prep(en_html):
    """English unit HTML -> XML payload for DeepL."""
    s = unescape(en_html)
    s = s.replace('<br>', '<br/>')
    s = protect(s)
    return xml_escape_text(s)


def post(de_xml, en_html):
    """DeepL output -> dictionary-ready German HTML."""
    s = unescape(de_xml)
    s = unprotect(s)
    s = substitute_phrases(s)
    s = s.replace('<br/>', '<br>').replace('<br />', '<br>')
    s = typo(s)
    s = renbsp(s)
    en_nodes = textnodes(unescape(en_html))
    if len(textnodes(s)) == len(en_nodes):
        s = fix_edges(en_nodes, s)
    # back to the dictionary's conventions: entities for & and nbsp only
    s = re.sub(r'&(?!amp;|nbsp;|lt;|gt;)', '&amp;', s)
    s = s.replace(NBSP, '&nbsp;')
    return s


def verdict(en_html, de_html):
    """'' if the German is structurally safe, else a description of the problem.

    Only node count and inline structure are hard failures -- the runtime copies
    text nodes positionally, so those two must match. Edge whitespace is left to
    warn(): German word order legitimately puts a space where English has a
    comma, and fix_edges() has already ruled out words gluing together.
    """
    a, b = textnodes(unescape(en_html)), textnodes(unescape(de_html))
    if len(a) != len(b):
        return 'nodes %d!=%d' % (len(a), len(b))
    sa, sb = structure(en_html), structure(de_html)
    if sa != sb:
        return 'structure %s != %s' % (sa, sb)
    return ''


def warn(en_html, de_html):
    """Non-fatal observations worth a human glance."""
    a, b = textnodes(unescape(en_html)), textnodes(unescape(de_html))
    out = []
    if len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            if re.search(r'\w$', x) and re.match(r'\w', y):
                continue
            if bool(re.search(r'\w$', y)) and i + 1 < len(b) and re.match(r'\w', b[i + 1]):
                out.append('glued at %d' % i)
    return out


if __name__ == '__main__':
    if not KEY:
        sys.exit('set DEEPL_KEY')
    print(json.dumps(usage()))
