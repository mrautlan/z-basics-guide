#!/usr/bin/env python3
"""
Add a "What you'll learn" block to the opening page of each of the 14 chapters.

This is the main answer to "you just get a lot of text": every chapter now states
its promise in three lines before the prose starts.

Structure, and why:
    <div class="learn-list">
      <div class="llt">What you&rsquo;ll learn</div>       <- plain text, translated
                                                             once via IBMZ_DE.js
      <ul data-i18n="learn-<chapter>">…</ul>              <- the bullets, one key
    </div>
The label is deliberately NOT a data-i18n unit: it is identical on all 14 pages,
so one js entry beats fourteen duplicate ui keys. The <ul> carries the key, and
the German must contain exactly as many <li> as the English -- the i18n engine
copies text nodes positionally. assert_nodes() below enforces that.

Inserted immediately after the chapter's <h2>, so the rendered order is
heading -> meta line (inserted by the router at runtime) -> what you'll learn.

Idempotent: skips any chapter that already has the block.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.normpath(os.path.join(HERE, '..', '..', 'ibm-z-basics.html'))

LABEL_EN = 'What you&rsquo;ll learn'
LABEL_DE = 'Was du hier lernst'          # js key uses the DOM form (U+2019)

# chapter id -> (English bullets, German bullets)   same count, same order
CHAPTERS = [
    ('orientation', [
        'What a mainframe actually is, and the seven things it is not',
        'Why banks, airlines and insurers still buy them in 2026',
        'Where the platform came from, and why 1960s binaries still run',
    ], [
        'Was ein Mainframe wirklich ist – und die sieben Dinge, die er nicht ist',
        'Warum Banken, Airlines und Versicherer sie 2026 immer noch kaufen',
        'Woher die Plattform kommt und warum Binaries aus den 1960ern noch laufen',
    ]),
    ('language', [
        'The dozen terms that unlock every later chapter',
        'How mainframe vocabulary maps onto Linux and cloud words',
        'Where those analogies stop being safe',
    ], [
        'Die zwölf Begriffe, die dir alle weiteren Kapitel erschließen',
        'Wie sich Mainframe-Vokabular auf Linux- und Cloud-Begriffe abbilden lässt',
        'Wo diese Analogien nicht mehr tragen',
    ]),
    ('hardware', [
        'How a z17 is put together, from frame down to cache',
        'Why every core is identical until IBM characterizes it',
        'How a Parallel Sysplex makes many machines behave as one system',
    ], [
        'Wie ein z17 aufgebaut ist – vom Frame bis zum Cache',
        'Warum jeder Core identisch ist, bis IBM ihn charakterisiert',
        'Wie ein Parallel Sysplex viele Maschinen wie ein System auftreten lässt',
    ]),
    ('virtualization', [
        'How one machine is divided into many, in firmware rather than software',
        'What LPAR weights actually do once the machine is busy',
        'Where z/VM, KVM, containers and OpenShift fit on Z',
    ], [
        'Wie eine Maschine in viele geteilt wird – in Firmware, nicht in Software',
        'Was LPAR-Gewichtungen tatsächlich tun, sobald die Maschine ausgelastet ist',
        'Wo z/VM, KVM, Container und OpenShift auf Z ihren Platz haben',
    ]),
    ('os', [
        'Which of the four operating systems does which job',
        'What happened to z/VSE, and what 21CS VSEn is',
        'How LinuxONE differs from IBM Z',
    ], [
        'Welches der vier Betriebssysteme welche Aufgabe übernimmt',
        'Was aus z/VSE geworden ist und was 21CS VSEn ist',
        'Wie sich LinuxONE von IBM Z unterscheidet',
    ]),
    ('zos', [
        'How z/OS isolates work into address spaces',
        'Datasets, and the naming rules that trip everyone up',
        'How a batch job is really submitted, run, logged and read back',
    ], [
        'Wie z/OS Arbeit in Address Spaces isoliert',
        'Datasets – und die Namensregeln, über die alle stolpern',
        'Wie ein Batch-Job wirklich abgeschickt, ausgeführt, protokolliert und gelesen wird',
    ]),
    ('network', [
        'The two networking heritages you will run into',
        'Which path a connection takes, and why that choice matters',
        'How encryption gets added without touching the application',
    ], [
        'Die zwei Netzwerk-Traditionen, auf die du treffen wirst',
        'Welchen Weg eine Verbindung nimmt und warum diese Wahl wichtig ist',
        'Wie Verschlüsselung dazukommt, ohne die Anwendung anzufassen',
    ]),
    ('cost', [
        'What an MSU is, and why everybody counts them',
        'How the rolling four-hour average makes batch timing political',
        'The levers you actually have on the software bill',
    ], [
        'Was eine MSU ist und warum alle sie zählen',
        'Wie der Rolling Four-Hour Average das Batch-Timing zur Politik macht',
        'Welche Hebel du bei der Softwarerechnung wirklich hast',
    ]),
    ('ops', [
        'Which console does what, and who is allowed near it',
        'How the nightly batch schedule behaves when one job fails',
        'How to read a message ID or an abend code instead of restarting',
    ], [
        'Welche Konsole was macht und wer überhaupt an sie darf',
        'Wie sich der nächtliche Batch-Plan verhält, wenn ein Job scheitert',
        'Wie du eine Message-ID oder einen Abend-Code liest, statt neu zu starten',
    ]),
    ('dev', [
        'What COBOL, REXX, JCL, HLASM and PL/I are each for',
        'How source becomes something the machine will run',
        'The modern toolchain, and the one you will probably actually find',
    ], [
        'Wofür COBOL, REXX, JCL, HLASM und PL/I jeweils da sind',
        'Wie aus Quellcode etwas wird, das die Maschine ausführt',
        'Die moderne Toolchain – und die, die du vermutlich wirklich vorfindest',
    ]),
    ('security', [
        'How RACF decides who is allowed to do what',
        'Why write access to an APF library equals full control of the system',
        'What "encrypt everything" costs here, and why the answer is "little"',
    ], [
        'Wie RACF entscheidet, wer was darf',
        'Warum Schreibzugriff auf eine APF-Bibliothek der vollen Systemkontrolle entspricht',
        'Was „alles verschlüsseln“ hier kostet – und warum die Antwort „wenig“ ist',
    ]),
    ('ai', [
        'Why inference is worth running where the data already lives',
        'The two engines: Telum II on-chip, and IBM Spyre',
        'How a model gets from your laptop to the accelerator',
    ], [
        'Warum es sich lohnt, Inferenz dort auszuführen, wo die Daten schon liegen',
        'Die zwei Engines: Telum II auf dem Chip und IBM Spyre',
        'Wie ein Modell von deinem Laptop auf den Accelerator kommt',
    ]),
    ('against', [
        'The five objections to the platform that genuinely hold up',
        'When moving off actually makes sense',
    ], [
        'Die fünf Einwände gegen die Plattform, die wirklich tragen',
        'Wann ein Wechsel tatsächlich sinnvoll ist',
    ]),
    ('next', [
        'An ordered path from here to actually competent',
        'What the job market looks like, honestly',
        'Where to go for the real documentation',
    ], [
        'Ein geordneter Weg von hier bis zu echter Kompetenz',
        'Wie der Arbeitsmarkt wirklich aussieht',
        'Wo du die echte Dokumentation findest',
    ]),
]


def block(chapter, bullets):
    lis = ''.join('<li>%s</li>' % b for b in bullets)
    return ('\n  <div class="learn-list">'
            '<div class="llt">%s</div>'
            '<ul data-i18n="learn-%s">%s</ul>'
            '</div>' % (LABEL_EN, chapter, lis))


def main():
    with open(TARGET, encoding='utf-8') as fh:
        src = fh.read()

    added = []
    for chapter, en, de in CHAPTERS:
        if 'data-i18n="learn-%s"' % chapter in src:
            print('  = %s already present' % chapter); continue
        # the chapter's opening leaf is the section whose id IS the chapter id
        m = re.search(r'(<section id="%s"[^>]*>.*?</h2>)' % re.escape(chapter), src, re.S)
        if not m:
            sys.exit('FAIL: could not find the <h2> of section#%s' % chapter)
        src = src[:m.end()] + block(chapter, en) + src[m.end():]
        added.append(chapter)

    # ---- German ----------------------------------------------------------
    lines = src.split('\n')
    di = [i for i, l in enumerate(lines) if l.startswith('window.IBMZ_DE=')]
    if len(di) != 1:
        sys.exit('FAIL: expected one window.IBMZ_DE= line')
    i = di[0]
    pack = json.loads(lines[i][len('window.IBMZ_DE='):].rstrip().rstrip(';'))
    pack['js'].setdefault('What you’ll learn', LABEL_DE)
    for chapter, en, de in CHAPTERS:
        pack['ui'].setdefault('learn-%s' % chapter,
                              ''.join('<li>%s</li>' % b for b in de))
    lines[i] = 'window.IBMZ_DE=' + json.dumps(pack, ensure_ascii=False)
    out = '\n'.join(lines)

    # ---- assertions ------------------------------------------------------
    ok = True
    print()
    for chapter, en, de in CHAPTERS:
        good = len(en) == len(de)
        print('  [%s] %-15s bullets en=%d de=%d' % ('OK' if good else '!!', chapter, len(en), len(de)))
        ok = ok and good
    checks = [
        ('14 blocks present', out.count('class="learn-list"') == 14),
        ('14 keys in the dictionary',
         len([k for k in pack['ui'] if k.startswith('learn-')]) == 14),
        ('label translated once', 'What you’ll learn' in pack['js']),
        ('no control bytes', not [c for c in out if ord(c) < 9 or 13 < ord(c) < 32]),
        ('no em dash in the new German',
         not any('—' in b for _, _, de_ in CHAPTERS for b in de_)),
        ('German uses typographic quotes only',
         not any('"' in b for _, _, de_ in CHAPTERS for b in de_)),
    ]
    for name, passed in checks:
        print('  [%s] %s' % ('OK' if passed else '!!', name)); ok = ok and passed
    if not ok:
        sys.exit('\nFAIL: assertions failed — nothing written')
    if not added:
        print('\nnothing to do'); return
    with open(TARGET, 'w', encoding='utf-8') as fh:
        fh.write(out)
    print('\nadded: %s\nwrote %s' % (', '.join(added), TARGET))


if __name__ == '__main__':
    main()
