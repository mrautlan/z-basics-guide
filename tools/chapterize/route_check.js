/* Drive the chapter router and prove the invariants hold.
   Injected before </body> by run_routecheck.sh and dumped via a <textarea>.
   Async throughout: a hash change is delivered as a task, and the i18n
   MutationObserver runs as a microtask, so every assertion must be made after
   yielding — otherwise we sample the pre-navigation DOM. */
(function () {
  var D = document, W = window, out = { checks: [], errors: [] };
  function tick(ms) { return new Promise(function (r) { setTimeout(r, ms || 0); }); }
  function ck(name, got, want) {
    out.checks.push({ name: name, got: got, want: want, ok: String(got) === String(want) });
  }
  function visible() {
    return [].slice.call(D.querySelectorAll('#content > section[data-route]'))
      .filter(function (s) { return s.offsetParent !== null || s.classList.contains('is-active'); })
      .map(function (s) { return s.getAttribute('data-route'); });
  }
  async function goto(hash) { W.location.hash = hash; await tick(40); }

  (async function () {
    try {
      var R = W.IBMZ;
      ck('html.routed', D.documentElement.classList.contains('routed'), true);
      ck('data-router-ok', D.documentElement.hasAttribute('data-router-ok'), true);
      ck('routes registered', R.leaves().length, 48);
      ck('tocstatic hidden', getComputedStyle(D.getElementById('tocstatic')).display, 'none');

      /* exactly one leaf visible at a time */
      ck('one section active', D.querySelectorAll('#content > section.is-active').length, 1);
      ck('landed on home', R.route().route, 'home');

      /* the tree */
      ck('tree chapters', D.querySelectorAll('#navtree .nt-chapter').length, 14);
      ck('tree leaves', D.querySelectorAll('#navtree [data-leaf]').length, 48);
      ck('part labels', D.querySelectorAll('#navtree .nt-partlabel').length, 4);

      /* deep navigation */
      await goto('#/hardware/processors');
      ck('nav to hardware/processors', R.route().route, 'hardware/processors');
      ck('only that leaf active', visible().join(), 'hardware/processors');
      ck('chapter resolved', R.route().chapter, 'hardware');
      ck('crumb count (ancestors only)', D.querySelectorAll('#crumbs li').length, 3);
      ck('crumb last is chapter', (D.querySelector('#crumbs li:last-child').textContent || '').trim(), 'Hardware');
      ck('selected leaf marked', D.querySelectorAll('#navtree .nt-leaf.is-selected').length, 1);
      ck('aria-current set', D.querySelectorAll('#navtree .nt-leaf[aria-current="page"]').length, 1);
      ck('ancestor expanded',
        D.querySelector('#navtree .nt-chapter[data-chapter="hardware"]').getAttribute('data-open'), 'true');
      ck('meta line present', D.querySelectorAll('#content section.is-active > .chapter-meta').length, 1);
      out.metaText = (D.querySelector('#content section.is-active > .chapter-meta') || {}).textContent;
      ck('pager has two cards', D.querySelectorAll('#pager a').length, 2);
      out.pagerText = [].slice.call(D.querySelectorAll('#pager .pg-t')).map(function (n) { return n.textContent; });
      out.railCount = D.querySelectorAll('#rail-list a').length;
      out.railEmpty = D.getElementById('rail').classList.contains('is-empty');

      /* legacy anchors must still land correctly */
      await goto('#hardware');
      ck('legacy #hardware', R.route().route, 'hardware');
      await goto('#z17-tour');
      ck('legacy #z17-tour -> owning page', R.route().route, 'hardware');
      await goto('#zos');
      ck('legacy #zos', R.route().route, 'zos');
      await goto('#glossary');
      ck('legacy #glossary', R.route().route, 'glossary');
      await goto('#nonsense-xyz');
      ck('unknown hash -> home', R.route().route, 'home');

      /* a hit inside a hidden chapter must navigate, not silently do nothing */
      await goto('#/orientation');
      var s = D.getElementById('search');
      s.value = 'rolling four-hour'; s.dispatchEvent(new Event('input', { bubbles: true }));
      await tick(20);
      var first = D.querySelector('#search-results a');
      out.searchLabel = first ? first.textContent.slice(0, 60) : '(none)';
      if (first) { first.click(); await tick(60); }
      ck('search navigated out of orientation', R.route().route !== 'orientation', true);
      out.searchLanded = R.route().route;

      /* inline term link into the glossary */
      await goto('#/zos');
      var z = D.querySelector('#content section.is-active a.zref');
      out.zrefHref = z ? z.getAttribute('href') : '(none)';
      if (z) { z.click(); await tick(60); }
      out.zrefLanded = R.route().route;

      /* pager endpoints */
      await goto('#/home');
      ck('home has no Previous', D.querySelectorAll('#pager .pg-prev').length, 0);
      await goto('#/sources');
      ck('last leaf has no Next', D.querySelectorAll('#pager .pg-next').length, 0);

      /* knowledge check page */
      await goto('#/hardware/check');
      ck('check page active', R.route().route, 'hardware/check');
      ck('check page holds the quiz', D.querySelectorAll('#content section.is-active .quiz .q').length > 0, true);
      ck('rail empty on check page', D.getElementById('rail').classList.contains('is-empty'), true);

      /* quiz completion keys on the chapter, not the leaf */
      var opts = D.querySelectorAll('#content section.is-active .quiz .q');
      for (var qi = 0; qi < opts.length; qi++) {
        var btns = opts[qi].querySelectorAll('button.opt');
        for (var bi = 0; bi < btns.length; bi++) { btns[bi].click(); if (btns[bi].classList.contains('correct')) break; }
      }
      await tick(30);
      var prog = {}; try { prog = JSON.parse(localStorage.getItem('ibmz-progress') || '{}'); } catch (e) {}
      out.progressKeys = Object.keys(prog);
      ck('progress keyed on chapter id', prog.hardware === true, true);
      ck('nav tick painted',
        D.querySelectorAll('#navtree .nt-chapter[data-chapter="hardware"].is-complete').length, 1);
      out.progCount = (D.querySelector('.np-count') || {}).textContent;

      /* language switch keeps place and translates the chrome */
      await goto('#/hardware/processors');
      R.i18n.set('de', false); await tick(60);
      ck('still on the same page after switch', R.route().route, 'hardware/processors');
      out.deCrumbs = (D.querySelector('#crumbs') || {}).textContent;
      out.deMeta = (D.querySelector('#content section.is-active > .chapter-meta') || {}).textContent;
      out.dePager = [].slice.call(D.querySelectorAll('#pager .pg-dir')).map(function (n) { return n.textContent; });
      out.deRailTitle = (D.querySelector('#rail .rt') || {}).textContent;
      out.deTreeSample = [].slice.call(D.querySelectorAll('#navtree .nt-link .nt-t')).slice(0, 5)
        .map(function (n) { return n.textContent; });
      out.deLeafSample = [].slice.call(D.querySelectorAll('#navtree .nt-leaf')).slice(1, 4)
        .map(function (n) { return n.textContent.trim(); });
      out.dePartLabels = [].slice.call(D.querySelectorAll('#navtree .nt-partlabel'))
        .map(function (n) { return n.textContent; });
      ck('audit clean in de', JSON.stringify(R.i18n.audit().mismatched), '[]');
      R.i18n.set('en', false); await tick(60);
      ck('back to en, same page', R.route().route, 'hardware/processors');
      out.enRailTitle = (D.querySelector('#rail .rt') || {}).textContent;

      /* nav expand/collapse must use the shared zSlide accordion.
         Use a chapter this harness has never navigated to: visiting one
         auto-expands its ancestor and leaves it open (which is correct), so a
         previously-visited chapter is not in a known collapsed state. */
      await goto('#/home');
      ck('zSlide is available', typeof W.zSlide, 'function');
      var chap = D.querySelector('#navtree .nt-chapter[data-chapter="security"]');
      var kids = chap.querySelector(':scope > ol.nt-kids');
      var twisty = chap.querySelector(':scope > .nt-row > .nt-twisty');
      ck('unvisited chapter starts collapsed', chap.getAttribute('data-open'), 'false');
      ck('collapsed list is hidden', getComputedStyle(kids).display, 'none');

      twisty.click(); await tick(0);
      ck('opening shows the list first', chap.getAttribute('data-open'), 'true');
      ck('opening runs a zSlide animation', kids._slide && kids._slide.playState, 'running');
      ck('opening clips while animating', kids.style.overflow, 'hidden');
      ck('aria-expanded true on open', twisty.getAttribute('aria-expanded'), 'true');
      await tick(600);
      ck('open settles, styles cleaned up', kids.style.overflow || '', '');
      ck('open leaves the list visible', chap.getAttribute('data-open'), 'true');

      twisty.click(); await tick(0);
      /* the list must stay displayed while collapsing, or there is nothing to animate */
      ck('closing keeps it displayed during the slide', chap.getAttribute('data-open'), 'true');
      ck('closing runs a zSlide animation', kids._slide && kids._slide.playState, 'running');
      await tick(600);
      ck('close finishes hidden', chap.getAttribute('data-open'), 'false');
      ck('aria-expanded false on close', twisty.getAttribute('aria-expanded'), 'false');

      /* hero regressions */
      ck('no meta line on home', D.querySelectorAll('#content section.is-active .chapter-meta').length, 0);
      out.heroDisplay = getComputedStyle(D.getElementById('hero')).display;
      ck('hero keeps its own flex layout', out.heroDisplay, 'flex');
      var fig = D.querySelector('#hero > figure.hero-shot');
      var copy = D.querySelector('#hero > .hero-copy');
      out.heroFigTop = Math.round(fig.getBoundingClientRect().top);
      out.heroCopyTop = Math.round(copy.getBoundingClientRect().top);
      ck('photo sits beside the intro, not under it',
         Math.abs(out.heroFigTop - out.heroCopyTop) < 320, true);
      var tick_ = D.getElementById('tick');
      out.tickerTop = Math.round(tick_.getBoundingClientRect().top);
      ck('transaction ticker is above the fold', out.tickerTop < W.innerHeight, true);

      /* --- nav row hover surface + hierarchy indent --- */
      await goto('#/orientation');
      var oChap = D.querySelector('#navtree .nt-chapter[data-chapter="orientation"]');
      var oRow  = oChap.querySelector(':scope > .nt-row');
      var oKids = oChap.querySelector(':scope > ol.nt-kids');
      var oLeaf = oKids.querySelector('.nt-leaf.is-selected');
      out.rowLeft  = Math.round(oRow.getBoundingClientRect().left);
      out.leafLeft = Math.round(oLeaf.getBoundingClientRect().left);
      /* the child pill must sit to the RIGHT of the parent row, never left of it */
      ck('child indented inside parent', out.leafLeft > out.rowLeft, true);
      ck('sub-list is actually indented',
         parseInt(getComputedStyle(oKids).paddingLeft, 10) > 0, true);
      /* the hover surface is the row, so the chevron is inside it */
      ck('row is the hover surface, not the link',
         getComputedStyle(oRow).borderTopLeftRadius !== '0px', true);
      var twStyle = getComputedStyle(oChap.querySelector('.nt-twisty'));
      ck('chevron paints no background of its own',
         twStyle.backgroundColor, 'rgba(0, 0, 0, 0)');

      /* --- rail entries must light up when clicked --- */
      await goto('#/hardware');
      var railLinks = D.querySelectorAll('#rail-list a');
      out.railN = railLinks.length;
      ck('rail has entries here', railLinks.length > 1, true);
      ck('first entry current on arrival',
         railLinks[0].classList.contains('is-current'), true);
      var target = railLinks[railLinks.length - 1];
      target.click(); await tick(80);
      ck('clicked rail entry becomes current', target.classList.contains('is-current'), true);
      ck('exactly one rail entry is current',
         D.querySelectorAll('#rail-list a.is-current').length, 1);
      ck('aria-current set on rail', target.getAttribute('aria-current'), 'true');
      var hid = target.getAttribute('href').slice(1);
      out.headingTop = Math.round(D.getElementById(hid).getBoundingClientRect().top);
      /* scroll-margin-top must clear the sticky header rather than parking under it */
      ck('heading clears the sticky header', out.headingTop > 40, true);

      /* --- reading measure vs shell --- */
      /* skip .chapter-meta and .lede: both are deliberately max-width:none/wider,
         so picking the first <p> measures the column, not the reading measure */
      var pEl = [].slice.call(D.querySelectorAll('#content section.is-active p'))
        .filter(function (n) { return !n.className && n.textContent.length > 120; })[0];
      out.proseW = Math.round(pEl.getBoundingClientRect().width);
      out.shellW = Math.round(D.querySelector('.wrap').getBoundingClientRect().width);
      out.bodyPx = getComputedStyle(D.body).fontSize;
      out.proseCh = Math.round(out.proseW / (parseFloat(out.bodyPx) * 0.5));
      ck('prose measure stays readable', out.proseW >= 640 && out.proseW <= 740, true);

      /* --- nav vertical rhythm: parent row must not touch its first child --- */
      await goto('#/orientation');
      var rc = D.querySelector('#navtree .nt-chapter[data-chapter="orientation"]');
      var rcRow = rc.querySelector(':scope > .nt-row');
      var rcK = rc.querySelector(':scope > ol.nt-kids');
      var firstLeaf = rcK.querySelector('.nt-leaf');
      out.rowGap = Math.round(firstLeaf.getBoundingClientRect().top
                              - rcRow.getBoundingClientRect().bottom);
      ck('gap between chapter row and first child', out.rowGap >= 3, true);
      var leaves = rcK.querySelectorAll('.nt-leaf');
      out.leafGap = Math.round(leaves[1].getBoundingClientRect().top
                               - leaves[0].getBoundingClientRect().bottom);
      ck('gap between sibling leaves', out.leafGap >= 1, true);

      /* --- the sidebar must sit flush left, not float in a centred shell --- */
      out.navLeft = Math.round(D.getElementById('toc').getBoundingClientRect().left);
      ck('sidebar is flush to the viewport edge', out.navLeft <= 1, true);
      out.railRight = Math.round(W.innerWidth
                                 - D.getElementById('rail').getBoundingClientRect().right);
      ck('rail is flush to the other edge', out.railRight <= 1, true);

      /* --- no chapter may share its name with one of its own pages --- */
      var dupes = [];
      [].slice.call(D.querySelectorAll('#navtree .nt-chapter')).forEach(function (li) {
        var name = (li.querySelector('.nt-link .nt-t') || {}).textContent || '';
        [].slice.call(li.querySelectorAll('.nt-leaf')).forEach(function (a) {
          var t = a.textContent.replace('\u2713', '').trim();
          if (t && t.toLowerCase() === name.trim().toLowerCase()) dupes.push(name.trim());
        });
      });
      out.dupeLabels = dupes;
      ck('no chapter repeats its own name as a page', dupes.length, 0);

      /* filter */
      var f = D.getElementById('navfilter');
      f.value = 'dataset'; f.dispatchEvent(new Event('input', { bubbles: true })); await tick(20);
      out.filterVisible = D.querySelectorAll('#navtree [data-leaf]:not(.nt-filtered)').length;
      f.value = ''; f.dispatchEvent(new Event('input', { bubbles: true })); await tick(20);
      ck('filter clears', D.querySelectorAll('#navtree [data-leaf]:not(.nt-filtered)').length, 48);
    } catch (e) {
      out.errors.push(String(e && e.stack || e));
    }
    var ta = D.createElement('textarea');
    ta.id = 'ROUTECHECK'; ta.textContent = JSON.stringify(out);
    D.body.appendChild(ta);
  })();
})();
