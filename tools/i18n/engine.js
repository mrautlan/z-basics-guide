/* ============================================================= *
 *  i18n — English <-> Deutsch. One engine, two kinds of dictionary.
 *
 *  1. STATIC PROSE. Every translatable element in the markup carries
 *     data-i18n="<key>"; elements that only need translated attributes
 *     carry data-i18a="<key>". The German value is authored as full HTML
 *     so the sentence reads naturally, but at run time only its TEXT
 *     NODES are copied across, positionally. Elements, ids, classes,
 *     hrefs and inline styles are never replaced -- so nothing a widget
 *     script holds a reference to is destroyed, and links keep working.
 *
 *  2. WIDGET OUTPUT. Everything the 23 section scripts render is
 *     translated on the DOM, by content: exact text-node match first,
 *     then a leading-affix retry ("3. ...", "* ..."), then anchored
 *     regex rules for strings built by concatenation, then a small
 *     ordered set of substring pairs. A MutationObserver re-applies it
 *     whenever a widget re-renders -- which is why the widget scripts
 *     themselves needed no changes at all.
 *
 *  The English original is kept on the node itself (__en) rather than in
 *  a reverse map, so switching back is exact even for text a widget
 *  produced after the switch. Code and terminal panes are never touched.
 * ============================================================= */
(function () {
  "use strict";
  var D = document, W = window, root = D.documentElement;
  var PACK = W.IBMZ_DE || {};
  var UI = PACK.ui || {}, JS = PACK.js || {}, RX = PACK.rx || [], PARTS = PACK.parts || [], META = PACK.meta || {};
  var ATTRS = ['aria-label', 'title', 'placeholder', 'alt', 'data-sec', 'data-match'];
  var SKIP_TAG = /^(SCRIPT|STYLE|TEXTAREA|PRE|CODE)$/;
  var LETTER = /[A-Za-zÀ-ɏ]{2}/;
  var AFFIX = /^(\d+\.\s+|·\s+|✓\s+|✗\s+|▶\s+)([\s\S]+)$/;
  var LANG = 'en', busy = false, obs = null;
  var unitEls = [], EN = [], attrEls = [], ENA = [], mismatched = [];
  var enTitle = '', enDesc = '';

  var RULES = [];
  for (var ri = 0; ri < RX.length; ri++) {
    try { RULES.push({ re: new RegExp(RX[ri][0]), to: RX[ri][1], num: RX[ri][2] === 'n' }); } catch (e) {}
  }

  /* ---------- helpers ---------- */
  function skipEl(e) {
    if (!e || e.nodeType !== 1) return false;
    if (SKIP_TAG.test(e.tagName)) return true;
    if (e.hasAttribute('data-noi18n')) return true;
    var c = e.classList;
    return !!(c && (c.contains('term') || c.contains('code') || c.contains('zref') || c.contains('sr-only')));
  }
  function inSkip(e) {
    while (e && e.nodeType === 1) { if (skipEl(e)) return true; e = e.parentElement; }
    return false;
  }
  function contentNodes(node, out) {
    out = out || [];
    for (var c = node.firstChild; c; c = c.nextSibling) {
      if (c.nodeType === 3) { if (/\S/.test(c.nodeValue)) out.push(c); }
      else if (c.nodeType === 1) contentNodes(c, out);
    }
    return out;
  }
  /* 1,234.5 -> 1.234,5 : English separators to German ones */
  function deNum(s) {
    return s.replace(/,/g, '\u0001').replace(/\./g, ',').replace(/\u0001/g, '.');
  }

  /* ---------- 1. static prose ---------- */
  function indexUnits() {
    unitEls = [].slice.call(D.querySelectorAll('[data-i18n]'));
    for (var i = 0; i < unitEls.length; i++) {
      var e = unitEls[i], rec = { t: [], html: e.innerHTML };
      var ns = contentNodes(e);
      for (var j = 0; j < ns.length; j++) rec.t.push(ns[j].nodeValue);
      EN.push(rec);
    }
    attrEls = [].slice.call(D.querySelectorAll('[data-i18a]'));
    for (i = 0; i < attrEls.length; i++) {
      var el = attrEls[i], a = {};
      for (var k = 0; k < ATTRS.length; k++) if (el.hasAttribute(ATTRS[k])) a[ATTRS[k]] = el.getAttribute(ATTRS[k]);
      ENA.push(a);
    }
    enTitle = D.title;
    var md = D.querySelector('meta[name="description"]');
    enDesc = md ? md.getAttribute('content') : '';
  }

  var tpl = D.createElement('div');

  function applyUnits(lang) {
    var de = lang === 'de', i, j;
    for (i = 0; i < unitEls.length; i++) {
      var e = unitEls[i], key = e.getAttribute('data-i18n'), want = EN[i].t, src = null;
      if (de && typeof UI[key] === 'string') {
        src = UI[key];
        tpl.innerHTML = src;
        var ns = contentNodes(tpl);
        want = [];
        for (j = 0; j < ns.length; j++) want.push(ns[j].nodeValue);
      }
      var live = contentNodes(e);
      if (live.length === want.length) {
        for (j = 0; j < live.length; j++) { live[j].nodeValue = want[j]; live[j].__i18n = 1; }
      } else {
        e.innerHTML = (de && src !== null) ? src : EN[i].html;   /* safety net only */
        var nn = contentNodes(e);
        for (j = 0; j < nn.length; j++) nn[j].__i18n = 1;
        if (mismatched.indexOf(key) < 0) mismatched.push(key);
      }
    }
    for (i = 0; i < attrEls.length; i++) {
      var ae = attrEls[i], akey = ae.getAttribute('data-i18a');
      for (var m = 0; m < ATTRS.length; m++) {
        var an = ATTRS[m];
        if (!(an in ENA[i])) continue;
        var v = de ? UI[akey + '@' + an] : null;
        ae.setAttribute(an, typeof v === 'string' ? v : ENA[i][an]);
      }
    }
  }

  /* ---------- 2. widget output ---------- */
  function lookup(t) {
    var hit = JS[t], i;
    if (typeof hit === 'string') return hit;
    /* &nbsp; in the source becomes U+00A0 in the DOM; the dictionary is keyed with plain spaces */
    var flat = t.indexOf('\u00a0') < 0 ? null : t.replace(/\u00a0/g, ' ');
    if (flat !== null) { hit = JS[flat]; if (typeof hit === 'string') return hit; }
    var m = AFFIX.exec(flat === null ? t : flat);
    if (m) { hit = JS[m[2]]; if (typeof hit === 'string') return m[1] + hit; }
    for (i = 0; i < RULES.length; i++) {
      var r = RULES[i], g = r.re.exec(t);
      if (!g) continue;
      return r.to.replace(/\$([1-9])/g, function (_, d) {
        var s = g[+d] == null ? '' : g[+d];
        return r.num ? deNum(s) : s;
      });
    }
    var out = t, any = false;
    for (i = 0; i < PARTS.length; i++) {
      if (out.indexOf(PARTS[i][0]) >= 0) { out = out.split(PARTS[i][0]).join(PARTS[i][1]); any = true; }
    }
    return any ? out : null;
  }

  function doText(n) {
    if (LANG === 'en') {
      if (n.__en != null) { n.nodeValue = n.__en; n.__en = null; }
      return;
    }
    if (n.__en != null || n.__i18n) return;
    var v = n.nodeValue;
    if (!v || !LETTER.test(v)) return;
    var t = v.trim(), de = lookup(t);
    if (de == null || de === t) return;
    var at = v.indexOf(t);
    n.__en = v;
    n.nodeValue = v.slice(0, at) + de + v.slice(at + t.length);
  }

  function doAttrs(e) {
    if (e.hasAttribute('data-i18a') || e.hasAttribute('data-i18n')) return;
    for (var i = 0; i < ATTRS.length; i++) {
      var a = ATTRS[i];
      if (!e.hasAttribute(a)) continue;
      var slot = '__ea_' + i;
      if (LANG === 'en') {
        if (e[slot] != null) { e.setAttribute(a, e[slot]); e[slot] = null; }
        continue;
      }
      if (e[slot] != null) continue;
      var v = e.getAttribute(a);
      if (!v || !LETTER.test(v)) continue;
      var de = lookup(v.trim());
      if (de != null && de !== v.trim()) { e[slot] = v; e.setAttribute(a, de); }
    }
  }

  function sweep(node) {
    if (node.nodeType === 3) { doText(node); return; }
    if (node.nodeType !== 1 || skipEl(node)) return;
    doAttrs(node);
    for (var c = node.firstChild; c; c = c.nextSibling) sweep(c);
  }

  /* ---------- the term auto-linker must be re-run after a switch ---------- */
  function unlink() {
    var refs = [].slice.call(D.querySelectorAll('a.zref')), parents = [], i;
    for (i = 0; i < refs.length; i++) {
      var a = refs[i], p = a.parentNode;
      if (!p) continue;
      p.replaceChild(D.createTextNode(a.textContent), a);
      if (parents.indexOf(p) < 0) parents.push(p);
    }
    for (i = 0; i < parents.length; i++) parents[i].normalize();
    var descs = [].slice.call(D.querySelectorAll('span.sr-only[id^="zdef-"]'));
    for (i = 0; i < descs.length; i++) descs[i].parentNode.removeChild(descs[i]);
    D.body.removeAttribute('data-terms-linked');
  }

  /* ---------- head matter ---------- */
  function applyMeta() {
    var de = LANG === 'de';
    D.title = (de && META.title) ? META.title : enTitle;
    var md = D.querySelector('meta[name="description"]');
    if (md) md.setAttribute('content', (de && META.desc) ? META.desc : enDesc);
    root.setAttribute('lang', de ? 'de' : 'en');
  }

  /* ---------- observer (armed only while German is showing) ---------- */
  function armObserver() {
    if (!('MutationObserver' in W)) return;
    if (!obs) obs = new MutationObserver(onMutate);
    obs.observe(D.body, {
      childList: true, subtree: true, characterData: true,
      attributes: true, attributeFilter: ATTRS
    });
  }
  function onMutate(recs) {
    if (busy || LANG !== 'de') return;
    busy = true;
    try {
      for (var i = 0; i < recs.length; i++) {
        var r = recs[i], j, k;
        if (r.type === 'characterData') {
          var t = r.target;
          if (t.parentElement && !inSkip(t.parentElement)) { t.__en = null; t.__i18n = 0; doText(t); }
        } else if (r.type === 'attributes') {
          if (r.target.nodeType === 1 && !inSkip(r.target)) {
            for (k = 0; k < ATTRS.length; k++) if (ATTRS[k] === r.attributeName) r.target['__ea_' + k] = null;
            doAttrs(r.target);
          }
        } else {
          for (j = 0; j < r.addedNodes.length; j++) {
            var n = r.addedNodes[j];
            if (n.nodeType === 3) { if (!inSkip(n.parentElement)) doText(n); }
            else if (n.nodeType === 1 && !inSkip(n.parentElement)) sweep(n);
          }
        }
      }
    } catch (e) {}
    if (obs) obs.takeRecords();
    busy = false;
  }

  /* ---------- the switch ---------- */
  function paintBtns() {
    var bs = D.querySelectorAll('#langsw button');
    for (var i = 0; i < bs.length; i++) {
      bs[i].setAttribute('aria-pressed', bs[i].getAttribute('data-lang') === LANG ? 'true' : 'false');
    }
  }

  function setLang(next, persist) {
    next = next === 'de' ? 'de' : 'en';
    if (next === LANG) { paintBtns(); return; }
    busy = true;
    if (obs) obs.disconnect();
    LANG = next;
    unlink();
    applyUnits(LANG);
    sweep(D.body);
    applyMeta();
    paintBtns();
    if (W.IBMZ && W.IBMZ.resetSearch) W.IBMZ.resetSearch();
    if (W.IBMZ && W.IBMZ.relinkTerms) W.IBMZ.relinkTerms();
    busy = false;
    if (LANG === 'de') armObserver();
    if (persist !== false) { try { localStorage.setItem('ibmz-lang', LANG); } catch (e) {} }
  }

  /* ---------- boot ---------- */
  indexUnits();
  var want = 'en';
  try { want = localStorage.getItem('ibmz-lang') === 'de' ? 'de' : 'en'; } catch (e) {}
  if (want === 'de') {                 /* prose swaps before the widgets even render */
    LANG = 'de';
    applyUnits('de');
    applyMeta();
  }
  paintBtns();

  D.addEventListener('click', function (ev) {
    var b = ev.target && ev.target.closest ? ev.target.closest('#langsw button') : null;
    if (!b) return;
    ev.preventDefault();
    setLang(b.getAttribute('data-lang'), true);
  });

  /* the widget scripts run inline, so their output exists by DOMContentLoaded */
  D.addEventListener('DOMContentLoaded', function () {
    if (LANG === 'de') { busy = true; sweep(D.body); busy = false; armObserver(); }
    paintBtns();
  });

  W.IBMZ = W.IBMZ || {};
  W.IBMZ.i18n = {
    get: function () { return LANG; },
    set: setLang,
    /* German for an English string, or '' — lets widgets that filter their own
       JS data (the term translator) match what the reader actually sees. */
    tr: function (s) {
      if (LANG !== 'de' || s == null) return '';
      var d = lookup(String(s).trim());
      return d == null ? '' : d;
    },
    audit: function () {
      return { lang: LANG, units: unitEls.length, keys: Object.keys(UI).length, mismatched: mismatched };
    }
  };
})();
