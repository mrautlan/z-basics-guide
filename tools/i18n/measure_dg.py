#!/usr/bin/env python3
"""Measure every diagram <text> against the box that contains it.

Renders the guide in a real Chrome (Playwright, `chrome` channel) with the
language seeded in localStorage, then reports, per SVG label, how much room is
left between the end of the text and the right edge of its box. German labels
are longer than the English ones the diagrams were drawn for, so this is what
tells us which boxes actually need to grow and by how much -- rather than
eyeballing a screenshot.

Everything is measured with getBoundingClientRect, i.e. in rendered CSS pixels
after CSS geometry overrides and group transforms have been applied, then
divided back down by the diagram's scale so the numbers read in the same units
the diagrams are authored in. Reading the x/width *attributes* would miss both
the html[lang="de"] width overrides and the column transforms.

usage: measure_dg.py [de|en] [--json out.json]
"""
import json
import os
import sys
import tempfile

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(REPO, 'ibm-z-basics.html')

JS = r"""
() => {
  const out = [];
  const svgs = [...document.querySelectorAll('svg.dg, #cpc-svg svg')];
  svgs.forEach((svg, si) => {
    const host = svg.closest('[id]') ? svg.closest('[id]').id : ('dg' + si);
    const vb = (svg.getAttribute('viewBox') || '').split(/\s+/).map(Number);
    const box0 = svg.getBoundingClientRect();
    const scale = box0.width / vb[2];          // px per authored unit
    const u = v => +(v / scale).toFixed(1);    // px -> authored units
    const rects = [...svg.querySelectorAll('rect')].map(r => {
      const b = r.getBoundingClientRect();
      return { l: b.left, r: b.right, t: b.top, b: b.bottom, w: b.width,
               cls: r.getAttribute('class') || '' };
    });
    [...svg.querySelectorAll('text')].forEach(t => {
      const txt = t.textContent.trim();
      if (!txt) return;
      const b = t.getBoundingClientRect();
      if (!b.width) return;
      const cx = b.left + b.width / 2, cy = b.top + b.height / 2;
      let box = null;                          // smallest rect containing the text's centre
      rects.forEach(r => {
        if (cx >= r.l - 1 && cx <= r.r + 1 && cy >= r.t - 1 && cy <= r.b + 1) {
          if (!box || r.w < box.w) box = r;
        }
      });
      out.push({
        svg: host, vb: svg.getAttribute('viewBox'), scale: +scale.toFixed(3),
        text: txt, cls: t.getAttribute('class') || '',
        width: u(b.width),
        boxW: box ? u(box.w) : null,
        boxCls: box ? box.cls : null,
        inset: box ? u(b.left - box.l) : null,
        rightGap: box ? u(box.r - b.right) : null,
        svgRightGap: u(box0.right - b.right),
      });
    });
  });
  return out;
}
"""


def build(lang):
    src = open(SRC, encoding='utf-8').read()
    seed = ('<script>try{localStorage.setItem("ibmz-lang","%s");'
            'localStorage.setItem("ibmz-theme","light");}catch(e){}</script>' % lang)
    src = src.replace('<head>', '<head>' + seed, 1)
    fd, path = tempfile.mkstemp(suffix='.html', dir=HERE, prefix='.measure_')
    with os.fdopen(fd, 'w', encoding='utf-8') as f:
        f.write(src)
    return path


def main():
    lang = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ('de', 'en') else 'de'
    path = build(lang)
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(channel='chrome')
            pg = b.new_page(viewport={'width': 1440, 'height': 1200})
            pg.goto('file://' + path)
            pg.wait_for_selector('#cpc-svg svg', timeout=15000)
            pg.wait_for_timeout(1500)
            rows = pg.evaluate(JS)
            b.close()
    finally:
        os.unlink(path)

    if '--json' in sys.argv:
        json.dump(rows, open(sys.argv[sys.argv.index('--json') + 1], 'w',
                             encoding='utf-8'), ensure_ascii=False, indent=1)

    inbox = [r for r in rows if r['boxW'] is not None]
    print('lang=%s  labels=%d (%d inside a box)' % (lang, len(rows), len(inbox)))
    seen = {}
    for r in rows:
        seen.setdefault(r['svg'], r['vb'] + '  scale=%.3f' % r['scale'])
    for k, v in seen.items():
        print('   %-16s %s' % (k, v))

    # a label fits when the room left on its right is at least its left inset
    bad = sorted([r for r in inbox if r['rightGap'] < r['inset']],
                 key=lambda r: r['rightGap'] - r['inset'])
    print('\n%-10s %-46s %6s %6s %6s %6s' % ('svg', 'text', 'boxW', 'inset', 'gap', 'need'))
    for r in bad:
        print('%-10s %-46s %6.0f %6.1f %6.1f %+6.1f'
              % (r['svg'], r['text'][:46], r['boxW'], r['inset'], r['rightGap'],
                 r['inset'] - r['rightGap']))
    print('\noverflowing/tight: %d of %d in-box labels' % (len(bad), len(inbox)))

    # anything at all that spills past the canvas edge
    spill = [r for r in rows if r['svgRightGap'] < 0]
    print('past the canvas right edge: %d' % len(spill))
    for r in spill:
        print('   %-10s %-52s over by %.1f' % (r['svg'], r['text'][:52], -r['svgRightGap']))

    free = [r for r in rows if r['boxW'] is None]
    print('\nlabels not inside any box: %d' % len(free))
    for r in free:
        print('   %-10s %-52s w=%-6.0f canvasGap=%.0f'
              % (r['svg'], r['text'][:52], r['width'], r['svgRightGap']))


if __name__ == '__main__':
    main()
