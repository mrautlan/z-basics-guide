# i18n tooling — how the German edition is produced and checked

The shipped guide is **self-contained**: the German dictionary is inline in
`ibm-z-basics.html` and can be edited there directly. These files are the
source of truth used to *generate* that dictionary, plus the harness that
proves nothing is left untranslated. Nothing here is needed to view the guide.

See **§13 of `ibm-z-basics-HANDOVER.md`** for the architecture. Short version:
static prose is keyed with `data-i18n` and translated by swapping text nodes
positionally; widget output is translated on the DOM by content, re-applied by
a MutationObserver.

The German is produced with the **DeepL API** (`model_type=quality_optimized`,
`formality=prefer_less`, so the edition **duzt**), steered by a domain glossary,
then reviewed and hand-corrected. It is not a hand translation and not a raw
machine one.

The register lives in **one place**: `FORMALITY` in `dl.py` (override with
`DEEPL_FORMALITY`). It is not a post-processing step and must not become one --
German T-V affects verb conjugation, imperatives, reflexives and possessives
(`Sie haben` → `du hast`, `Klicken Sie auf` → `klicke auf`, `Ihrem Workload` →
`deinem Workload`), so it has to come from the translator. `review.py register`
is the check that nothing formal survived; note that a sentence-initial `Sie` is
often a legitimate *they* (systems, LPARs, people), so it lists those for a human
rather than rewriting them.

## The translation source

| File | Contents |
|---|---|
| `de_ui_*.json` | `data-i18n` key → German HTML (and `key@attr` → German attribute value) |
| `de_js_*.json` | exact widget text → German text |
| `de_rx_*.json` | `[pattern, replacement, "n"?]` for text a widget builds by concatenation. `"n"` reformats captured numbers to German separators |
| `de_meta.json` | German `<title>` and meta description |
| `de_terms.json` | terminology control for the DeepL pass — see below |
| `de_overrides.json` | hand corrections applied last, each with a comment saying why |
| `en.json` | generated English manifest: every unit key, its tag/class and its English HTML. Used for validation |

### `de_terms.json`

- **`glossary`** — EN→DE entries sent to DeepL as a glossary. Only terms whose
  DeepL default is wrong for this domain. Over-forcing produces exactly the
  stilted German this pipeline exists to avoid.
- **`overlay`** — per-section additions, because one English word is two German
  words depending on section: a *message* is a **Meldung** on the console and a
  **Nachricht** in MQ; a *record* is a **Satz** in z/OS and an **Aufzeichnung**
  in an audit log.
- **`protect`** — verbatim UI labels DeepL never sees. A glossary hit in the
  middle of a phrase leaves debris (`Mehr dazu dazu`), so these are masked
  before translation and substituted after.
- **`titles`** — section titles, fed to the glossary so a cross-reference in
  prose reads the same as the table of contents.
- **`pinned`** — exact text node → exact German, applied after DeepL.
- **`context`** — per-section hint passed to DeepL. Not translated; it just says
  what the text is about, which is what makes *drawer* a **Drawer** and not a
  **Schublade**.
- **`skip`** — the 65 units the English edition keeps on purpose (product names,
  acronym expansions, JES phase names, diagram labels, language names).

## Everyday tasks

```sh
cd tools/i18n

python3 check.py            # merge + validate the dictionaries (run this first, always)
python3 dump.py --sections  # unit/word counts per section
python3 dump.py hardware    # print a section's English units, ready to translate
python3 jsdump.py           # widget strings grouped by widget
python3 review.py --live    # quality report on the shipped German, by category
python3 applyov.py --live   # re-apply de_overrides.json + normalisation in place
python3 inject_dict.py      # write the merged dictionary into the guide
```

`check.py` fails the build on: unknown keys, a German unit whose **text-node
count** differs from the English (the runtime swaps text nodes positionally, so
the counts must match), and HTML entities in attribute values (`setAttribute`
does not decode them, so `&amp;` would show literally). It warns — correctly —
when German compounding drops a boundary space.

## Re-translating from English

```sh
export DEEPL_KEY=...              # never commit this
python3 retranslate.py units      # de_ui_*.new.json prose
python3 retranslate.py attrs      # de_ui_attrs.new.json  key@attr values
python3 retranslate.py js         # de_js_*.new.json widget strings
python3 retranslate.py meta       # de_meta.new.json
```

Output goes to `*.new.json` so the shipped edition stays intact until the result
has been reviewed. Promote by renaming, then `check.py`, then `inject_dict.py`.

`dl.py` is the harness underneath. Three things in it are not obvious:

1. **Markup survives via XML tag handling with `<k>` protected.** `ignore_tags`
   is silently ignored under `tag_handling=html`, and it must be sent as a JSON
   **array**, not a comma-separated string. Code-ish spans (`.mono`, `<code>`)
   are wrapped in `<k>` so DeepL leaves them alone.
2. **Non-breaking spaces do not survive.** DeepL decodes `&nbsp;` to a plain
   space, so `renbsp()` puts them back **by rule** (number + unit, month + year,
   product + number) — which is what German typography wants anyway.
3. **When tag handling loses a text node, `repair()` escalates.** Sentinels
   first (`⟦n⟧` markers instead of tags — DeepL carries them with the phrase and
   never merges two runs, so this both preserves the structure and reads best),
   then the same text under different knobs, then node-by-node as a last resort.
   Node-by-node translates fragments out of context and produces broken grammar
   (`ist ein <em>konzipiert</em> Abbildung`), so anything that lands there is
   worth reading by hand.

Only the DeepL glossary limit is awkward: the **Free tier allows exactly one**,
so `dl.glossary_use()` deletes and recreates it as sections change.

## Reviewing

`review.py` groups findings so the real ones are not buried:

| Check | Catches |
|---|---|
| `glue` | words run together across an inline tag, or a compound split by a space (`Notfall kapazität`) |
| `terms` | German the domain does not use (`Schublade`, `Arbeitslast`, `E/A`, `DB2`) |
| `articles` | wrong gender on a pinned English noun (`die Workload` — it is *der* Workload) |
| `register` | formal `Sie`/`Ihr` forms surviving in an edition that duzt |
| `typo` | em dashes, straight quotes, orphaned German quotes, missing NBSP, English separators |
| `facts` | a number or identifier that did not survive translation |
| `consistency` | one English term rendered several ways across the guide |
| `english` | German identical to the English (a possible gap) |

```sh
DEEPL_KEY=... MINWORDS=12 python3 roundtrip.py units 20
```

`roundtrip.py` translates the German **back** to English and ranks it against
the original. A fluent mistranslation passes every other check in this
directory — the structure is right, the terminology is right, the German reads
well, and it says something the English did not. Back-translation is how those
surface. Mean similarity ≈0.68 over the prose units is normal for a double hop;
read the tail, not the score. Results cache in `.roundtrip.json`.

## Verification (do not skip)

A missing dictionary key is **not an error** — it silently leaves that string in
English. The audit is the only way to know you are complete.

```sh
./run_verify.sh                                  # en→de→en→de→en round trip; link/id/widget integrity
./run_harvest.sh ../../ibm-z-basics.html         # baseline: every text node the English page can show
./run_audit.sh                                   # same, in German
python3 audit.py                                 # diff → what is still English
```

`run_verify.sh` should show every count identical across all five columns and
`mismatched units: []` — that last one means the engine never had to fall back
to replacing a unit's `innerHTML`.

`audit.py` should report only product names, acronym expansions, book titles,
Unix commands and glossary terms. Anything that reads like a sentence is a gap.

Also worth running after any edit:

```sh
node -e 'const fs=require("fs"),vm=require("vm");
 const h=fs.readFileSync("../../ibm-z-basics.html","utf8");let m,i=0,bad=0;
 const re=/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/gi;
 while((m=re.exec(h))){i++;try{new vm.Script(m[1])}catch(e){bad++;console.log("#"+i,e.message)}}
 console.log("scripts:",i,"errors:",bad)'
```

`./shot.sh de out.png "#zos" dark` screenshots one section in a given language
and theme. **Do look at the screenshots.** Two of the worst defects found in the
current edition — the virtual-storage widget calling *the Bar* a *Durchschnitt*,
and `sites` becoming `Websites` — were invisible to every automated check and
obvious on sight.

## Regenerating the whole file

`build.py` starts from a **pristine** copy of the guide (before any `data-i18n`
keys), re-injects the keys, applies eight anchored source patches, and writes
the dictionary + engine into the target file. It asserts every anchor matches
exactly once, so it fails loudly rather than silently mangling the file. It
needs the pre-i18n original, which this repo no longer carries:

```sh
git show <pre-i18n-commit>:ibm-z-basics.html > base.html
python3 extract.py report    # sanity: 0 orphan text runs, 0 nested units
python3 inject.py            # writes injected.html + en.json
python3 build.py             # writes ../../ibm-z-basics.html
```

For a dictionary-only change, `inject_dict.py` is the safer path: the dictionary
is one self-contained assignment, so nothing else in the file moves.

## Three traps

1. **The harness must yield between an interaction and reading the DOM.**
   MutationObserver callbacks are microtasks; a synchronous read samples
   *pre-translation* text and reports hundreds of false gaps. `harness.js`
   awaits a macrotask after every click, drag and keystroke.
2. **Editing tools have written raw control bytes into JS on this machine**
   (see handover §10.6). `build.py` and `inject_dict.py` assert the output
   contains no NUL and no stray control characters. Keep those assertions.
3. **CSS generated content is out of reach.** `content:"Key idea"` on
   `.widget.key` is not a text node, so no dictionary entry can touch it. The
   engine does set `lang` on `<html>`, so the German for it lives in a
   `html[lang="de"]` rule next to the original — if another `::before` label is
   ever added, it needs the same treatment.
