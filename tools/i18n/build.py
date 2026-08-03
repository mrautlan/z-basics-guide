"""Assemble ibm-z-basics.html with the i18n layer.

Reads the pristine original, injects data-i18n keys, patches the three
language-sensitive spots in the existing JS, adds the switcher + CSS, and
appends the German dictionary and the engine. Re-runnable and self-checking.
"""
import os as _os
HERE = _os.environ.get('I18N_DIR') or _os.path.dirname(_os.path.abspath(__file__))
REPO = _os.path.dirname(_os.path.dirname(HERE))
import json
import os
import re
import sys

TARGET = REPO + '/ibm-z-basics.html'


def sub1(s, old, new, what):
    n = s.count(old)
    assert n == 1, 'expected 1 occurrence of %s, found %d' % (what, n)
    return s.replace(old, new)


# ---------------------------------------------------------------- 0. base
src = open(os.path.join(HERE, 'injected.html'), encoding='utf-8').read()

# ---------------------------------------------------------------- 1. head: lang before first paint
src = sub1(src,
           """    var t = localStorage.getItem('ibmz-theme');
    if (!t) t = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    document.documentElement.setAttribute('data-theme', t);""",
           """    var t = localStorage.getItem('ibmz-theme');
    if (!t) t = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    document.documentElement.setAttribute('data-theme', t);
    /* language, for the same reason: set it before anything paints */
    if (localStorage.getItem('ibmz-lang') === 'de') document.documentElement.setAttribute('lang', 'de');""",
           'theme-init script')

# ---------------------------------------------------------------- 2. CSS
src = sub1(src, '#navtoggle{display:none}', """#navtoggle{display:none}
/* language switch — same shell as .seg, sized to sit on the 40px header row */
#langsw{display:inline-flex;flex:none;height:40px;border:1px solid var(--line);border-radius:9px;overflow:hidden}
#langsw button{
  font:inherit;font-family:var(--mono);font-size:.72rem;font-weight:600;letter-spacing:.06em;
  padding:0 11px;border:none;background:var(--surface);color:var(--muted);cursor:pointer
}
#langsw button+button{border-left:1px solid var(--line)}
#langsw button:hover{background:var(--surface-2);color:var(--ink)}
#langsw button[aria-pressed="true"]{background:var(--blue);color:#fff}""",
           'iconbtn css block')

# ---------------------------------------------------------------- 3. the switcher itself
src = sub1(src, '    <button id="themebtn" class="iconbtn"',
           """    <div id="langsw" data-noi18n role="group" aria-label="Language / Sprache">
      <button type="button" data-lang="en" lang="en" aria-pressed="true" title="English">EN</button>
      <button type="button" data-lang="de" lang="de" aria-pressed="false" title="Deutsch">DE</button>
    </div>
    <button id="themebtn" class="iconbtn\"""",
           'themebtn open tag')

# ---------------------------------------------------------------- 4. core engine: expose search reset
src = sub1(src,
           "W.IBMZ={el:el,$:$,$$:$$,esc:esc,quiz:quiz,hl:hl,highlightAll:highlightAll,flash:flash};",
           "W.IBMZ={el:el,$:$,$$:$$,esc:esc,quiz:quiz,hl:hl,highlightAll:highlightAll,flash:flash,\n"
           "        /* the index caches heading + prose text, so a language switch has to drop it */\n"
           "        resetSearch:function(){searchIdx=[];sres.innerHTML='';sres.classList.remove('on');}};",
           'IBMZ export')

# ---------------------------------------------------------------- 5. hero counter: locale-aware grouping
src = sub1(src,
           "  function fmt(n){ return Math.floor(n).toLocaleString(); }",
           "  function fmt(n){ return Math.floor(n).toLocaleString(root.getAttribute('lang')||'en'); }",
           'hero fmt')

# ---------------------------------------------------------------- 6. term linker: re-runnable
src = sub1(src, """  function slug(s){return s.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'');}""",
           """  /* run() is called again after a language switch, so the popover element and the
     document-level listeners must be created once and then reused. */
  var pop=null, wired=false;

  function slug(s){return s.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'');}""",
           'linker slug fn')

src = sub1(src, """    /* ---- 5. Shared, clip-safe tooltip popover ---- */
    var pop=D.createElement('div');
    pop.className='zpop'; pop.setAttribute('role','tooltip'); pop.hidden=true;
    D.body.appendChild(pop);""",
           """    /* ---- 5. Shared, clip-safe tooltip popover ---- */
    if(!pop){
      pop=D.createElement('div');
      pop.className='zpop'; pop.setAttribute('role','tooltip');
      D.body.appendChild(pop);
    }
    pop.hidden=true;""",
           'linker popover')

src = sub1(src, """    D.addEventListener('mouseover',function(e){var a=ref(e.target);if(a)place(a);});
    D.addEventListener('mouseout',function(e){var a=ref(e.target);if(a){var to=e.relatedTarget;if(!to||!ref(to))hide();}});
    D.addEventListener('focusin',function(e){var a=ref(e.target);if(a)place(a);});
    D.addEventListener('focusout',function(e){if(ref(e.target))hide();});
    D.addEventListener('keydown',function(e){if(e.key==='Escape')hide();});
    W.addEventListener('scroll',hide,{passive:true});
    W.addEventListener('resize',hide);""",
           """    if(!wired){
      D.addEventListener('mouseover',function(e){var a=ref(e.target);if(a)place(a);});
      D.addEventListener('mouseout',function(e){var a=ref(e.target);if(a){var to=e.relatedTarget;if(!to||!ref(to))hide();}});
      D.addEventListener('focusin',function(e){var a=ref(e.target);if(a)place(a);});
      D.addEventListener('focusout',function(e){if(ref(e.target))hide();});
      D.addEventListener('keydown',function(e){if(e.key==='Escape')hide();});
      W.addEventListener('scroll',hide,{passive:true});
      W.addEventListener('resize',hide);
    }""",
           'linker hover listeners')

src = sub1(src, """    /* ---- 6. Click = jump + flash (mirrors the search-box term jump) ---- */
    D.addEventListener('click',function(e){
      var a=ref(e.target); if(!a)return;
      var href=a.getAttribute('href'); if(!href||href.charAt(0)!=='#')return;
      var target=D.getElementById(href.slice(1));
      if(target){e.preventDefault();hide();target.scrollIntoView({block:'center'});if(IBMZ.flash)IBMZ.flash(target);}
    });
  }

  if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',run); else run();""",
           """    /* ---- 6. Click = jump + flash (mirrors the search-box term jump) ---- */
    if(!wired){
      D.addEventListener('click',function(e){
        var a=ref(e.target); if(!a)return;
        var href=a.getAttribute('href'); if(!href||href.charAt(0)!=='#')return;
        var target=D.getElementById(href.slice(1));
        if(target){e.preventDefault();hide();target.scrollIntoView({block:'center'});if(IBMZ.flash)IBMZ.flash(target);}
      });
    }
    wired=true;
  }

  /* the i18n engine calls this after it has swapped the prose, so the
     definitions and surface forms are re-read in the new language */
  (window.IBMZ=window.IBMZ||{}).relinkTerms=run;

  if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',run); else run();""",
           'linker click + boot')

# ---------------------------------------------------------------- 6b. translator: search German too
src = sub1(src,
           """    return !f||t.mf.toLowerCase().indexOf(f)>=0||t.alt.toLowerCase().indexOf(f)>=0||t.what.toLowerCase().indexOf(f)>=0;""",
           """    if(!f)return true;
    /* the visible rows are translated, so the filter has to see the German too */
    var hay=t.mf+' '+t.alt+' '+t.what;
    var tr=(window.IBMZ&&window.IBMZ.i18n&&window.IBMZ.i18n.tr)?window.IBMZ.i18n.tr:null;
    if(tr)hay+=' '+tr(t.mf)+' '+tr(t.alt)+' '+tr(t.what)+' '+tr(t.cat);
    return hay.toLowerCase().indexOf(f)>=0;""",
           'translator filter')

# ---------------------------------------------------------------- 6c. noscript: bilingual (no JS = no switcher)
src = sub1(src, """<noscript>
  <div class="noscript" data-i18n="doc-002">""", """<noscript>
  <div class="noscript">""", 'noscript open')
src = sub1(src, """quizzes &mdash; need JavaScript and will appear empty. Nothing is loaded from the network to run them.
  </div>
</noscript>""", """quizzes &mdash; need JavaScript and will appear empty. Nothing is loaded from the network to run them.
    <br><br>
    <strong lang="de">JavaScript ist ausgeschaltet.</strong> <span lang="de">Der geschriebene Teil dieses Leitfadens ist
    vollst&auml;ndig und auch so lesbar, aber die interaktiven Teile &mdash; und damit auch die Sprachumschaltung &mdash;
    brauchen JavaScript. Aus dem Netz wird daf&uuml;r nichts geladen.</span>
  </div>
</noscript>""", 'noscript body')

# ---------------------------------------------------------------- 6d. stale count: there are seven myth cards
src = sub1(src, 'five myths worth killing', 'seven myths worth killing', 'myth count')

# ---------------------------------------------------------------- 7. dictionary + engine
def load(name, default):
    p = os.path.join(HERE, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default


pack = {
    'ui': load('de_ui.json', {}),
    'js': load('de_js.json', {}),
    'rx': load('de_rx.json', []),
    'parts': load('de_parts.json', []),
    'meta': load('de_meta.json', {}),
}
engine = open(os.path.join(HERE, 'engine.js'), encoding='utf-8').read()

# JSON is valid JS; dumping it keeps every quote and backslash correct.
dict_js = ('<script>\n'
           '/* ============================================================= *\n'
           ' *  German dictionary (de-DE). Generated — see the i18n section of\n'
           ' *  the handover doc for how it is produced and validated.\n'
           ' *    ui    : data-i18n key            -> German HTML (text nodes only are used)\n'
           ' *            data-i18a key + "@attr"  -> German attribute value\n'
           ' *    js    : exact widget text        -> German text\n'
           ' *    rx    : [pattern, replacement, "n"?] for text built by concatenation\n'
           ' *    parts : ordered [English, German] substring pairs, last resort\n'
           ' *  A missing key simply leaves the English in place.\n'
           ' * ============================================================= */\n'
           'window.IBMZ_DE=' + json.dumps(pack, ensure_ascii=False, sort_keys=True) + ';\n'
           '</script>\n\n'
           '<script>\n' + engine + '\n</script>\n')

anchor = "})();\n</script>\n\n<script>\n/* ---------- shared expand/collapse slide"
assert src.count(anchor) == 1, 'core-engine/script-2 boundary not found'
src = src.replace(anchor, "})();\n</script>\n\n" + dict_js + "\n<script>\n/* ---------- shared expand/collapse slide")

# ---------------------------------------------------------------- 8. checks
assert '\x00' not in src, 'NUL byte in output'
bad = [hex(ord(c)) for c in src if ord(c) < 9 or 13 < ord(c) < 32]
assert not bad, 'control characters in output: %s' % bad[:5]
for tag in ('div', 'section', 'p', 'li', 'td', 'script', 'span', 'button'):
    o = len(re.findall(r'<%s[\s>]' % tag, src))
    c = len(re.findall(r'</%s>' % tag, src))
    assert o == c, 'tag imbalance %s: %d open / %d close' % (tag, o, c)

open(TARGET, 'w', encoding='utf-8').write(src)
print('wrote %s  (%d bytes)' % (TARGET, len(src)))
print('dictionary: ui=%d  js=%d  rx=%d  parts=%d' %
      (len(pack['ui']), len(pack['js']), len(pack['rx']), len(pack['parts'])))
