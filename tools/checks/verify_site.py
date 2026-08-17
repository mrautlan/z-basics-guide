#!/usr/bin/env python3
"""Pre-flight checks for the published site.

The guide's defining constraint is that it is ONE self-contained file that works
from `file://`, from an email attachment, and from a GitHub Pages project URL.
Each of those is easy to break by accident and none of them fails loudly:

  * a `<script src>` or web font added "just for now" still works on the author's
    machine and silently breaks the emailed copy;
  * a root-relative `/img/x.png` works at a user site (`owner.github.io`) and
    404s at a project site (`owner.github.io/repo/`);
  * a renamed section id turns an in-page link into a dead click.

So this runs in CI before deploying, and locally with:

    python3 tools/checks/verify_site.py

Exit code 0 = safe to publish. It reads files only; it never touches the network.
"""
from __future__ import annotations

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

# What actually gets published. Anything else in the repo is tooling.
SITE_FILES = ['index.html', 'ibm-z-basics.html', '404.html', '.nojekyll']
HTML_FILES = [f for f in SITE_FILES if f.endswith('.html')]

problems: list[str] = []
notes: list[str] = []


def fail(msg: str) -> None:
    problems.append(msg)


def read(name: str) -> str:
    with open(os.path.join(ROOT, name), encoding='utf-8') as fh:
        return fh.read()


# ---------------------------------------------------------------- 1. files exist
for name in SITE_FILES:
    if not os.path.exists(os.path.join(ROOT, name)):
        fail(f'missing site file: {name}')
if problems:                      # nothing else can be trusted without them
    print('\n'.join('  ✗ ' + p for p in problems))
    sys.exit(1)

pages = {name: read(name) for name in HTML_FILES}


# ------------------------------------------------- 2. no external subresources
# Fetching a stylesheet, script, font or image over the network is exactly what
# "self-contained" rules out. Anchor links to ibm.com are fine and expected --
# those are the reader clicking away, not the page loading something.
SUBRESOURCE = re.compile(
    r'<(?:script|img|iframe|source|track|embed|audio|video)\b[^>]*?\bsrc\s*=\s*["\']([^"\']+)',
    re.I)
STYLESHEET = re.compile(
    r'<link\b[^>]*?\brel\s*=\s*["\'][^"\']*(?:stylesheet|preload|prefetch|preconnect)[^"\']*["\'][^>]*?>',
    re.I)
CSS_URL = re.compile(r'url\(\s*["\']?([^"\')]+)', re.I)
CSS_IMPORT = re.compile(r'@import\b', re.I)

for name, src in pages.items():
    for url in SUBRESOURCE.findall(src):
        if url.startswith(('data:', '#')):
            continue
        fail(f'{name}: loads an external subresource: {url[:80]}')
    for tag in STYLESHEET.findall(src):
        fail(f'{name}: external stylesheet/preload: {tag[:100]}')
    if CSS_IMPORT.search(src):
        fail(f'{name}: CSS @import — pulls in a second file')
    for url in CSS_URL.findall(src):
        if not url.startswith('data:') and not url.startswith('#'):
            fail(f'{name}: CSS url() points off-file: {url[:80]}')

# The one deliberate exception: the z17 360° tour, which the reader opts into by
# clicking. It must be a same-page *launch*, never loaded on arrival.
guide = pages['ibm-z-basics.html']
if 'demo360' in guide and 'embed-launch' not in guide:
    fail('ibm-z-basics.html: the ibm.com tour embed lost its click-to-launch button')


# ------------------------------------------- 3. nothing root-relative or absolute
# A project site lives at /<owner>/<repo>/, so "/foo" escapes it.
ATTR_URL = re.compile(r'\b(?:href|src|action|poster|formaction)\s*=\s*["\'](/[^/"\'][^"\']*)["\']', re.I)
for name, src in pages.items():
    for url in ATTR_URL.findall(src):
        fail(f'{name}: root-relative URL breaks at a project subpath: {url[:80]}')
    if re.search(r'\b(?:href|src)\s*=\s*["\']file://', src, re.I):
        fail(f'{name}: hard-coded file:// URL')


# ----------------------------------------------------- 4. local links must exist
LOCAL = re.compile(r'\b(?:href|src)\s*=\s*["\']([^"\'#][^"\']*)["\']', re.I)
for name, src in pages.items():
    for url in LOCAL.findall(src):
        if url.startswith(('http://', 'https://', 'data:', 'mailto:', '//')):
            continue
        target = url.split('?', 1)[0].split('#', 1)[0]
        if not target:
            continue
        if not os.path.exists(os.path.join(ROOT, target)):
            fail(f'{name}: links to a file that is not here: {target}')


# --------------------------------------------- 5. in-page anchors must resolve
# The router accepts a bare "#section-id" as well as "#/route", so both forms are
# valid targets. Ids minted at run time (glossary g-*, widget internals) are not
# in the static HTML, so only statically-authored fragments are checked.
ids = set(re.findall(r'\bid\s*=\s*["\']([^"\']+)["\']', guide))
routes = set(re.findall(r'\bdata-route\s*=\s*["\']([^"\']+)["\']', guide))
# Only literal fragments: the file also contains JS that *builds* hrefs
# (href="#/' + route + '"), and those are not links yet.
LITERAL_FRAG = re.compile(r'^[A-Za-z0-9._/-]+$')
for frag in set(re.findall(r'\bhref\s*=\s*["\']#([^"\']+)["\']', guide)):
    if not LITERAL_FRAG.match(frag):
        continue
    if frag == '/':                       # the home route
        continue
    if frag.startswith('/'):
        if frag[1:] not in routes:
            fail(f'ibm-z-basics.html: link to #{frag} — no such route')
    elif frag not in ids:
        fail(f'ibm-z-basics.html: link to #{frag} — no such id')


# --------------------------------------------------- 6. the redirect still works
index = pages['index.html']
m = re.search(r'location\.replace\(\s*["\']([^"\']+)["\']', index)
if not m:
    fail('index.html: lost its JS redirect into the guide')
elif not os.path.exists(os.path.join(ROOT, m.group(1))):
    fail(f'index.html: redirects to a missing file: {m.group(1)}')
if 'http-equiv="refresh"' not in index:
    fail('index.html: lost its <meta refresh> (the no-JavaScript fallback)')
for keep in ('location.search', 'location.hash'):
    if keep not in index:
        fail(f'index.html: redirect drops {keep} — deep links would lose their target')


# ------------------------------------------------------------- 7. sanity, cheap
if '<html' not in guide.lower() or '</html>' not in guide.lower():
    fail('ibm-z-basics.html: does not look like a complete document')
if guide.count('<style') != guide.count('</style>'):
    fail('ibm-z-basics.html: unbalanced <style> tags')
if guide.count('<script') != guide.count('</script>'):
    fail('ibm-z-basics.html: unbalanced <script> tags')
if '\x00' in guide:
    fail('ibm-z-basics.html: contains a NUL byte')

size_mb = os.path.getsize(os.path.join(ROOT, 'ibm-z-basics.html')) / 1024 / 1024
if size_mb > 95:                  # GitHub Pages rejects individual files over 100 MB
    fail(f'ibm-z-basics.html is {size_mb:.1f} MB — too close to the 100 MB file limit')
notes.append(f'guide is {size_mb:.2f} MB, {len(guide.splitlines())} lines')
notes.append(f'{len(routes)} routes, {len(ids)} static ids')
notes.append(f'{len(set(re.findall(chr(34) + r"(https?://[^" + chr(34) + r"]+)", guide)))} outbound links '
             '(not checked here — run with the workflow\'s link job for that)')


# ------------------------------------------------------------------- report
print('site check —', ', '.join(SITE_FILES))
for n in notes:
    print('  · ' + n)
if problems:
    print('\n%d problem%s:' % (len(problems), '' if len(problems) == 1 else 's'))
    for p in problems:
        print('  ✗ ' + p)
    sys.exit(1)
print('\n✓ all checks passed — safe to publish')
