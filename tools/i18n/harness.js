/* Exercise every widget, then dump every text node the reader can ever see.
   Async: yields between actions so the i18n MutationObserver (a microtask)
   has run before we read the DOM — otherwise we'd sample pre-translation. */
(function () {
  var D = document;
  var SKIP_TAG = /^(SCRIPT|STYLE|TEXTAREA|PRE|CODE)$/;
  var seen = Object.create(null);
  function tick() { return new Promise(function (r) { setTimeout(r, 0); }); }

  function ownerKey(n) {
    var e = n.parentElement, unit = null, insideSkip = false, host = '';
    while (e) {
      if (SKIP_TAG.test(e.tagName)) insideSkip = true;
      if (e.classList && (e.classList.contains('term') || e.classList.contains('code'))) insideSkip = true;
      if (!unit && e.hasAttribute && e.hasAttribute('data-i18n')) unit = e.getAttribute('data-i18n');
      if (!host && e.id) host = e.id;
      e = e.parentElement;
    }
    return { unit: unit, skip: insideSkip, host: host };
  }

  function harvest(phase) {
    var w = D.createTreeWalker(D.body, NodeFilter.SHOW_TEXT, null), n;
    while ((n = w.nextNode())) {
      var v = n.nodeValue;
      if (!v || !/[A-Za-z]{2}/.test(v)) continue;
      var o = ownerKey(n);
      if (o.skip) continue;
      var t = v.trim();
      if (!seen[t]) seen[t] = { unit: o.unit, host: o.host, phase: phase };
    }
  }

  function fire(el, type) { try { el.dispatchEvent(new Event(type, { bubbles: true })); } catch (e) {} }
  function key(el, k) { try { el.dispatchEvent(new KeyboardEvent('keydown', { key: k, bubbles: true })); } catch (e) {} }
  function click(el) { try { el.click(); } catch (e) {} }

  function clickables() {
    var sel = '#content button, #content [role=button], #content summary, #content .hit, ' +
              '#content [tabindex="0"], #content a.mapcard, #content .trow, #content .tl-dot';
    return Array.prototype.filter.call(D.querySelectorAll(sel), function (el) {
      if (el.closest('.embed')) return false;
      if (el.id === 'z17-launch' || el.id === 'resetprog') return false;
      return true;
    });
  }

  var TEXTS = {
    'ebc-in': ['IBM z17', 'Grüße', 'a'],
    'dsn-in': ['ZUSER01.PROD.PAYROLL.CNTL', 'bad name!!', 'A.VERYVERYLONGQUALIFIER.X', ''],
    'tr-search': ['', 'dataset', 'Datei', 'zzzz'],
    'gloss-filter': ['', 'JCL', 'zzzz'],
    'search': ['', 'LPAR', 'Sicherheit', 'zzzzzz']
  };

  (async function run() {
    harvest('load');
    for (var pass = 1; pass <= 3; pass++) {
      var els = clickables();
      for (var i = 0; i < els.length; i++) {
        click(els[i]);
        await tick();
        harvest('p' + pass + ':' + i);
      }
      var ranges = D.querySelectorAll('#content input[type=range]');
      for (var r = 0; r < ranges.length; r++) {
        var rg = ranges[r], lo = +rg.min || 0, hi = +rg.max || 100;
        var steps = [lo, lo + (hi - lo) * 0.25, lo + (hi - lo) * 0.5, lo + (hi - lo) * 0.75, hi];
        for (var s = 0; s < steps.length; s++) {
          rg.value = String(Math.round(steps[s]));
          fire(rg, 'input'); fire(rg, 'change');
          await tick();
          harvest('range');
        }
      }
      var ids = Object.keys(TEXTS);
      for (var k = 0; k < ids.length; k++) {
        var inp = D.getElementById(ids[k]);
        if (!inp) continue;
        for (var v = 0; v < TEXTS[ids[k]].length; v++) {
          inp.value = TEXTS[ids[k]][v]; fire(inp, 'input');
          await tick();
          harvest('text');
        }
      }
      var term = D.getElementById('term-input');
      if (term) {
        var cmds = ['3', '6', 'LISTC', 'SD', 'ST', 'DA', '=X', 'BOGUS'];
        for (var c = 0; c < cmds.length; c++) {
          term.value = cmds[c]; fire(term, 'input'); key(term, 'Enter');
          await tick();
          harvest('term');
        }
      }
    }
    var refs = Array.prototype.slice.call(D.querySelectorAll('a.zref')).slice(0, 40);
    for (var z = 0; z < refs.length; z++) {
      try { refs[z].dispatchEvent(new MouseEvent('mouseover', { bubbles: true })); } catch (e) {}
      await tick();
      harvest('zpop');
    }
    var out = D.createElement('textarea');
    out.id = 'HARVEST';
    out.textContent = JSON.stringify(seen);
    D.body.appendChild(out);
    D.title = 'HARVEST ' + Object.keys(seen).length;
  })();
})();
