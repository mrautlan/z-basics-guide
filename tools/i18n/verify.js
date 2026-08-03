/* Switch languages back and forth and prove nothing degrades. */
(function () {
  var D = document, log = [];
  function snap(tag) {
    return {
      tag: tag,
      lang: D.documentElement.getAttribute('lang'),
      title: D.title,
      zref: D.querySelectorAll('a.zref').length,
      zdef: D.querySelectorAll('span.sr-only[id^="zdef-"]').length,
      zpop: D.querySelectorAll('.zpop').length,
      units: D.querySelectorAll('[data-i18n]').length,
      bodyText: D.getElementById('content').textContent.replace(/\s+/g, ' ').trim().length,
      /* structural integrity: ids and links must survive innerHTML-free swapping */
      ids: D.querySelectorAll('#content [id]').length,
      links: D.querySelectorAll('#content a[href]').length,
      ranges: D.querySelectorAll('#content input[type=range]').length,
      buttons: D.querySelectorAll('#content button').length,
      mismatched: (window.IBMZ.i18n.audit().mismatched || []).slice(0, 12)
    };
  }
  log.push(snap('load-en'));
  window.IBMZ.i18n.set('de', false); log.push(snap('after-de'));
  window.IBMZ.i18n.set('en', false); log.push(snap('back-en'));
  window.IBMZ.i18n.set('de', false); log.push(snap('de-again'));
  window.IBMZ.i18n.set('en', false); log.push(snap('en-again'));

  /* widgets must still respond after the round trip */
  var probe = {};
  try {
    var hit = D.querySelector('#cpc-svg .hit'); hit.dispatchEvent(new MouseEvent('click', { bubbles: true }));
    probe.cpcDetail = D.getElementById('cpc-detail').textContent.trim().slice(0, 60);
    var r = D.querySelector('#content input[type=range]');
    r.value = r.max; r.dispatchEvent(new Event('input', { bubbles: true }));
    probe.rangeOk = true;
    var s = D.getElementById('search'); s.value = 'LPAR'; s.dispatchEvent(new Event('input', { bubbles: true }));
    probe.searchHits = D.querySelectorAll('#search-results a').length;
    var z = D.querySelector('a.zref');
    z.dispatchEvent(new MouseEvent('mouseover', { bubbles: true }));
    probe.tooltipShown = !D.querySelector('.zpop').hidden;
    probe.tooltipText = D.querySelector('.zpop').textContent.slice(0, 50);
  } catch (e) { probe.error = String(e); }

  var out = D.createElement('textarea');
  out.id = 'VERIFY';
  out.textContent = JSON.stringify({ log: log, probe: probe }, null, 1);
  D.body.appendChild(out);
})();
