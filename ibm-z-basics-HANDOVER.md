# Handover — `ibm-z-basics.html` (interactive IBM Z beginner's guide)

**For:** the next AI agent (or human) picking up this work.
**Status:** ✅ Complete and validated. Single HTML file, now **bilingual (EN/DE)** — see §13. Session 2 added embedded z17 photos, an **AI on Z** section, and one opt-in external embed (IBM's z17 360° tour).
**Deliverable (current working copy):** `/Users/maximilianrautland/Downloads/new_to_z_html/ibm-z-basics.html` (~1.32 MB).
**Original plan file:** `/Users/maximilianrautland/.claude/plans/task-build-a-curried-dongarra.md`
**Date built:** 2026-07-28. **Last updated:** 2026-08-17 (Session 6c — theme switch simplified to a crossfade, see §21; Pages deploy §20; review pass §19).

> ⚠️ **The page is now bilingual — read [§13](#13-session-5-2026-07-31--the-guide-is-now-bilingual-english--german) before you touch any reader-visible text.** Adding English prose without its German key silently ships an untranslated string.
>
> ⚠️ **Read [§10](#10-session-2-2026-07-28-continued--everything-changed-since-the-first-build) first.** A second session changed a lot. Where §10 disagrees with §1–§9, **§10 wins** — especially on the AI products (watsonx Code Assistant for Z is gone → **IBM Bob**; **watsonx Assistant for Z** added), the relaxed offline/imagery constraints, and the environment/tooling notes (WebSearch is blocked, not WebFetch).

---

## 1. What this is and why it exists

An onboarding resource for people with **zero mainframe background** (new hires, distributed/cloud engineers, students). Goal: after reading it they understand what a mainframe is, why it exists, how the hardware+software stack fits together, can hold a conversation using correct terms, and know where to learn more. It must feel **playable**, not like a PDF in a browser — real hand-built widgets that teach things hard to convey in prose.

### Hard constraints (do not break these)
- **One self-contained `.html` file.** All CSS + JS **inline**, **vanilla** — no build step, no npm, no framework, **no CDN, no external fetch of any kind.** Must open from `file://` and survive being emailed.
- **System font stacks only** (IBM-Plex-evoking sans + system mono). No web fonts.
- **All diagrams are hand-authored inline SVG**; all widgets hand-rolled in plain JS. No stock imagery, no emoji, no clip art.
- **Accuracy over completeness.** Do not invent model numbers, capacities, dates, or release levels. If unsourced, leave it out or mark `[VERIFY]`. Playful tone never overrides this.
- **Design language:** "Modern IBM editorial" — light-first, confident hierarchy, **IBM-blue primary**; terminal/**phosphor-green is used ONLY inside code + widget panes** (heritage as accent, never novelty). Dark mode included. *(This was chosen by the user; keep it.)*
- **Widget scope (user choice):** full suite + 2 additions. All present — see §5.

> **Session 2 relaxed two of the above (user request) — see §10.0:** the page now embeds **real IBM z17 product photos** (as base64 data URIs — still offline-safe) and includes **one external iframe** (IBM's z17 360° tour, click-to-load with a link fallback). Everything else here still holds. The user also offered a framework/backend; it was deliberately kept a single vanilla file.

---

## 2. Current IBM Z ground-truth (verified — don't regress these)

The source decks were **out of date** (one said "today's z15", another treated z16 as newest). Verified against IBM Documentation (ibm.com/docs, machine-type pages) and a March-2026 deck built on IBM's z17 Technical Leadership Library:

- **Current generation: IBM z17**, Model **ME1**, machine type **9175**, announced **8 April 2025**.
- Processor **Telum II**, **5 nm**, **5.5 GHz**; up to **208 configurable PUs** (228 active); up to **64 TB** memory.
- Packaging: **8 GP cores + 1 DPU per chip, 2 chips per DCM, 4 DCMs per CPC drawer, up to 4 CPC drawers (16 DCMs)**. Feature codes 0571–0575 = Max43/90/136/183/208.
- Cache: L1 128 KB/core, **L2 36 MB/core**, virtual L3 ~360 MB/chip, virtual L4 ~2.88 GB/drawer.
- Prior gens: **z16** (3931/3932, Telum, 2022) · **z15** (8561/8562, 2019).
- On-chip AI: Telum II 2nd-gen accelerator; optional **Spyre** cards for large generative models.
- LinuxONE equivalent of z17 = **Emperor 5 (Model ML1)** / Rockhopper 5.

**Corrections already baked into the page** (surfaced in the in-page "Sources & corrections" appendix — keep them correct if you edit):
- Lead with **z17**, not z15/z16.
- **Availability:** ~**five nines** for a single z/OS system; **seven nines** (~3.15 *seconds*/yr) is a *designed* figure for full Parallel Sysplex + GDPS + HyperSwap. One deck's "3.15 *milliseconds*/yr" is a typo (would be ten nines) — **never assert it**; it's only cited as a correction.
- **AI throughput** is "~300 billion inferences per **day** at ~1 ms", NOT "per second" — page describes it qualitatively.
- Terminology: **CEC = Central Electronic Complex** (a deck said "Computing Engine Complex"); **ISPF = Interactive System Productivity Facility** (not "Panel"); **RMF = Resource Measurement Facility** (not "Monitor"); use **Db2** (not "DB2"); replace legacy **ESCON / processor "books" / zAAP / ETR** with **FICON / CPC drawers / zIIP / STP**.
- Market/reliability stats (68% workloads, ~30 B tx/day, ~80% corporate data, skills-shortage %s) are **cited IBM/ITIC/BMC/Forrester figures shown with attribution** — directional, not audited.

---

## 3. Sources used

### Vault — primary (read in full; under `05-misc/New to Z/`)
- `IBM Z - Mainframe Basics.pdf` (SVA, dated 04.03.2026, 116 slides) — **backbone**: orientation, history, z17 specs, processor + virtualization deep-dives, z/OS fundamentals, security, sysplex, Linux, skills.
- `What is a Mainframe - Basic Architecture and Hardware ... Roland Trauner.pdf` (IBM, 1Q2023, 71 pp) — **hardware backbone**: CPC anatomy, PU characterization, cache, RAIM, on-chip accel, RAS. (z16-era; treat specs as one gen behind.)
- `IBM Z - Vocabulary.pdf` (SVA, 08.06.2025, 9 pp) — z/OS-term ↔ UNIX-analogy table → powers the **translator** widget + glossary.
- `Mainframe Basics.pdf` (IBM, F. Schwanzara, 8 pp) — orientation stats + the PR/SM→LPAR→OS→workload stack model.

### Vault — supporting (under `05-misc/`)
`Allgemein/zOS Basics Workshop.md`, `Allgemein/SDSF.md`, `Allgemein/Buzzwords.md`, `Allgemein/Unicode, UTF-8, UTF-16.md`, `Allgemein/App Entwicklung.md`, `Allgemein/ADDI.md`, `Allgemein/zOS DevOps Workshop.md`, `Reference/Running LLMs on IBM Z.md` (Telum II/Spyre confirmation), `Reference/Mainframe Application Development of the Future.md` (modernization toolchain), `Reference/Reference.md`, `Other/New Onboarding/Topics I'm interested in.md`, `Blogeinträge/Blogeintrag Z Young Talent.md` (audience/tone).
**Not usable:** `Other/Linksammlung.md` (internal IBM HR/incentive links only).

### External (verified live via the zskills MCP — see §7 for how)
IBM Documentation machine-type/feature-code pages (9175/ME1, 3931/3932, 8561/8562), z/OS 3.1–3.2 pages, DS8000 CKD/FB + TS7700 storage pages (the decks had **no storage section** — that content is external). Redbooks **SG24-8580** (z17 Technical Introduction), **SG24-6366** (Introduction to the New Mainframe: z/OS Basics). Also found IBM's **z/OS basic skills** collection (`ibm.com/docs/en/zos-basic-skills`).

---

## 4. File architecture (how to safely edit it)

Single file, top to bottom:

1. `<head>`: meta/title/description, `<link rel="icon" href="data:,">` (suppresses favicon fetch), a **tiny theme-init `<script>`** (sets `data-theme` from `localStorage['ibmz-theme']` or `prefers-color-scheme` before first paint to avoid flash), then one big **`<style>`** with all CSS.
2. `<body>`: skip-link → `#progress` bar → `header.top` (nav toggle, brand, `#search`+`#search-results`, `#themebtn`) → `#scrim` (mobile) → `.wrap` grid = `nav.toc#toc` (static TOC) + `main#content` (all sections) → `footer.foot`.
3. **Core engine `<script>`** (one IIFE) at end of body — defines `window.IBMZ` and wires all chrome.
4. **Per-section `<script>` blocks** (one per content section) — each an IIFE that inits that section's widgets. They run *after* the core script and *after* DOM parse.

### CSS conventions
- Theming via CSS custom properties on `:root` (light) and `html[data-theme="dark"]`. Use the variables (`--paper --surface --ink --ink-2 --muted --blue --blue-strong --blue-soft --blue-tint --accent --ok --warn --danger`) — never hard-code colors.
- **Terminal palette** (`--term-bg --term-green --term-amber --term-cyan --term-blue --term-comment` …) is only for `.code` / `.term` panes.
- Reusable blocks: `.card`, `.callout` (+`.myth .fun .warn`), `.widget`(`>.wh`,`>.wb`), `.quiz`, `.seg` (segmented toggle), `.bar` (`>span` fill), `.pill`, `.docs-link`, `table.data`, `details.deeper` (Go-deeper collapsibles), `pre.code`/`.term` (with `.win` fake title bar + `.dot`), token classes `.t-kw .t-op .t-str .t-num .t-fn .t-lbl .t-dd .t-com`.
- Responsive: `@media (max-width:920px)` turns the TOC into a slide-in drawer (`nav.toc.open` + `.scrim.on`); `@media print` hides chrome/controls, expands `details`, and appends an "[interactive element]" note to widgets.

### `window.IBMZ` API (use these when adding widgets)
- `IBMZ.el(tag, attrs, kids)` — element factory. `attrs`: `class`, `html`, `text`, `on<Event>` (e.g. `onclick`), any other key → attribute. `kids` = array of nodes/strings.
- `IBMZ.$ (sel, root)` / `IBMZ.$$ (sel, root)` — querySelector / querySelectorAll-as-array.
- `IBMZ.esc(str)` — HTML-escape.
- `IBMZ.quiz(mountSelector, title, questions)` — renders a quiz; `questions = [{q:'…', opts:['…'], a:<correctIndex>, why:'explanation'}]`. On completing all questions it marks the **enclosing `<section id>`** complete (ticks the TOC entry, updates progress, persists to `localStorage['ibmz-progress']`).
- `IBMZ.hl(code, lang)` — returns syntax-highlighted HTML. `lang ∈ {jcl, cobol, rexx, bash, yaml}`.
- `IBMZ.highlightAll(root)` — highlights every `pre.code > code[data-lang]` under `root`. Runs on `DOMContentLoaded`; **call again** if you inject a code block after load. Static code blocks: `<pre class="code"><code data-lang="cobol">…raw…</code></pre>` (raw text is visible even if JS is off).
- `IBMZ.flash(node)` — brief highlight (used by search jump-to-term).

### Rules for adding a section/widget
1. Add the `<section id="…" data-sec="Nice Name">` inside `<main>` (before `</main>`), with a `.kicker`, `<h2>`, prose, a `.widget` shell, a `.docs-link` out to IBM Docs, and (for major sections) a `<div class="quiz" id="quiz-…">`.
2. Add a matching `<li><a href="#…"><span class="n">Nice Name</span><span class="done">✓</span></a></li>` to `nav.toc#toc`.
3. Add a **new `<script>` block at the end of `<body>`** (after the core engine, before `</body>`) — an IIFE that grabs `window.IBMZ` and inits the widget by the IDs you put in the section. Scroll-spy/search/progress pick it up automatically (they query the DOM at load).
4. Keep green confined to code/widgets; use CSS variables; no external resources.

---

## 5. Section + widget inventory (what's implemented)

| # | Section `id` | Widgets (all vanilla JS, no dead buttons) |
|---|---|---|
| Hero | `hero` | animated "transactions/second" counter (sourced 2021 figure) |
| 1 | `orientation` | 6 myth **flip-cards** · **timeline scrubber** (S/360→z17) · quiz |
| 2 | `language` | **mainframe↔distributed translator** (~25 terms, search + "where the analogy breaks down") |
| 3 | `hardware` | **explorable CPC SVG** (frame→drawer→DCM→chip→core→cache→AI→I/O, click to explain) · **specialty-engine calculator** · **sysplex failure demo** · **EBCDIC↔ASCII byte viewer** · **"why MIPS misleads" explainer** · quiz |
| 4 | `virtualization` | **LPAR partitioning sandbox** (weights + idle-donation) · quiz |
| 5 | `os` | **workload→OS picker** · quiz |
| 6 | `zos` | **virtual-storage Line/Bar/16 EB explorer** · **dataset-name builder/validator** · **annotated JCL walkthrough + fake JES lifecycle** (real `IEFBR14` job) · **green-screen ISPF/SDSF emulator** (real Primary Option Menu; commands: `3`,`6`,`LISTC`,`SD`,`=X`; SDSF job list) · quiz |
| 7 | `dev` | **tabbed code viewer** (COBOL/REXX/JCL/Python, highlighted) · quiz |
| 8 | `security` | **encryption explorer** (at rest / in flight / in use / quantum-safe) · quiz |
| 9 | `next` | **ordered learning-path roadmap** (expandable steps) + resource cards |
| 10 | `glossary` | **filterable glossary** (~90 acronyms; also indexed by the top search box) |
| — | `sources` | Sources & corrections appendix (prose) |

Global chrome: sticky scroll-spy TOC, `/`-focus search over headings + glossary, light/dark toggle (persisted), top progress bar, per-section quiz completion ticks (persisted), print CSS, mobile drawer TOC.

The 2 additions beyond the user's original list = the **EBCDIC byte viewer** and the **MIPS explainer**.

---

## 6. How to validate after editing (commands that worked here)

There is **no jsdom/puppeteer and no npm network** on this machine, but **Google Chrome is installed** and `node` (v24) is available.

**A. JS syntax (all inline scripts):**
```bash
cd "/Users/maximilianrautland/Downloads/Obsidian Notizen/Notes"
node -e 'const fs=require("fs"),vm=require("vm");const h=fs.readFileSync("ibm-z-basics.html","utf8");
let m,i=0,bad=0,re=/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/gi;
while((m=re.exec(h))){i++;try{new vm.Script(m[1]);}catch(e){bad++;console.log("#"+i,e.message);}}
console.log("scripts:",i,"errors:",bad);'
```

**B. Runtime + widget rendering (headless Chrome):** load the file, dump the post-JS DOM, strip `<script>` blocks, then confirm widget-injected strings are present in the *live* DOM. Also grep Chrome stderr for JS errors.
```bash
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
URL="file:///Users/maximilianrautland/Downloads/Obsidian%20Notizen/Notes/ibm-z-basics.html"
"$CHROME" --headless=new --disable-gpu --no-first-run --user-data-dir=/tmp/ibmz-chrome \
  --enable-logging=stderr --v=1 --virtual-time-budget=6000 --dump-dom "$URL" \
  >/tmp/dom.html 2>/tmp/err.txt
pkill -f "ibmz-chrome"      # the hero setInterval keeps the renderer alive; kill YOUR profile only
grep -aE "Uncaught|ERROR:CONSOLE|TypeError|ReferenceError" /tmp/err.txt | grep -avE "GPU|font|DevTools"
# then strip scripts from /tmp/dom.html and grep for injected strings (e.g. "tl-range", "19-inch rack",
# "ISPF Primary Option Menu", "RECOMMENDED", "Where the analogy breaks down") to prove widgets ran.
```
> Note: Chrome's renderer lingers because the hero counter uses `setInterval`; that's **not** a page bug. Kill only `-f ibmz-chrome` (your throwaway profile), never the user's Chrome.

**C. Offline-safety + link hygiene + accuracy greps:**
```bash
grep -aoE "<link[^>]*>" ibm-z-basics.html          # expect only the data: favicon
grep -aoE "src=|@import|url\(http" ibm-z-basics.html # expect none
# every outbound http link should have target=_blank AND rel=noopener (counts should match)
grep -aoc 'target="_blank"' ibm-z-basics.html; grep -ao 'rel="noopener"' ibm-z-basics.html | wc -l
grep -aoc "inferences per second" ibm-z-basics.html  # must be 0 (known deck error)
```

Last run results: **13 scripts / 0 syntax errors · 0 runtime errors · 17/17 widgets rendered · 25 links all with target+rel · 0 asserted deck errors · valid UTF-8.**

---

## 7. Environment notes (important for the next agent)

- **`WebSearch` and `WebFetch` are BLOCKED** on this model/environment (WebFetch gets 403 from ibm.com anyway). Use the MCP tools instead:
  - `mcp__zskills__search_ibm_docs` (query) and `mcp__zskills__fetch_page` (url) — **these work for `ibm.com/docs`** and are how the z17 specs/URLs were verified. Prefer these for any IBM fact-check.
  - `mcp__product-knowledge__search` (Milvus over `ibm_docs`/`redbooks`/`seismic`) — pass explicit `sources` + `mode:"keyword"`; `search_all` threw an enum error, so use `search`.
- **No jsdom/puppeteer**, **no npm network**. Chrome headless (path above) is the runtime test.
- **The PDFs are readable** via the `Read` tool with a `pages` param (≤20 pages/request). The big decks were mined with `Explore` subagents (page-range splits) — see the plan file.
- **This is an Obsidian vault** that **auto-commits** every few minutes ("vault backup" commits). New files get committed automatically — **do not run git yourself** unless asked. The starting `git status` had unrelated staged deletions (copilot notes) — not part of this task.
- Effort was set to `xhigh`; the user is an **IBM Brand Technical Specialist** (main products WXA4Z & Bob for Z) per memory — audience-savvy, values accuracy and design.

---

## 8. Known limitations / candidate next steps (nothing is broken; these are enhancements)

- File is ~175 KB. Adding widgets grows it; still trivially emailable.
- Some z17 per-feature details aren't printed (e.g. Max43=16 TB … Max208=64 TB memory ladder). Could add a small table, sourced from the ibm.com/docs feature-code pages.
- Resource URLs: most verified; **IBM Z Xplore** (`ibm.com/z/xplore`) and **IBM Training/TechXchange** links couldn't be confirmed through the blocked WebFetch — used stable/known URLs. A next agent with browser access could re-verify and deep-link.
- Possible additions the brief hinted at but that were kept lean: JES2-vs-JES3 nuance, PDS-vs-PDSE "compress" mechanics, a deeper "harvest-now-decrypt-later" visual, richer ISPF sub-panels (3.4 dslist), more languages in the code viewer, a formal a11y pass on the SVG interactions (basic ARIA/roles/tabindex + keyboard handlers are present, but not audited).
- `IBMZ.hl` highlighters are small regex tokenizers (good enough for display, not full parsers) — extend carefully.
- Under jsdom the hero counter's direct `matchMedia(...)` call would throw (no such shim); it's fine in real browsers. If you ever add a jsdom harness, shim `window.matchMedia`.

---

## 9. TL;DR for the next agent
The page is **done, correct, and validated**. If you extend it: keep it a **single vanilla file** (now with embedded base64 images + one opt-in external embed — see §10.0), reuse the **`window.IBMZ` API** and **CSS variables**, keep **green only in code/widgets**, **verify every IBM fact via `mcp__zskills__fetch_page` or `curl`** (WebSearch is blocked, and ibm.com 403s WebFetch — §10.6), never assert the known accuracy traps (§2 **and §10.5**), and re-run the **§6 validation** (node syntax → headless-Chrome DOM check → offline/link greps) before declaring done. **Then read §10 — the AI-product story changed substantially.**

---

## 10. Session 2 (2026-07-28, continued) — everything changed since the first build

A second working session made the fixes and additions below, all requested by the user (the IBM Brand Technical Specialist). **Where this disagrees with §1–§9, this section wins.**

### 10.0 Two hard constraints were deliberately relaxed (user request)
- **Imagery:** the page now shows **real IBM z17 product photos** (pulled from `assets.ibm.com` / the z17 product page), **embedded as base64 JPEG data URIs** — so the file stays self-contained and offline-safe, but is no longer "no imagery / hand-drawn SVG only." Hero = angled single-frame z17; Hardware section = four-frame z17. (Downloaded with `curl`, resized/recompressed with macOS **`sips`** to ~40–85 KB each before base64-embedding via a small Python script. Attribution "Image: IBM".)
- **One external dependency:** the **IBM z17 interactive 360° tour** (`https://www.ibm.com/demos/it-infrastructure/demo360.html#20/2000;C1999`) is embedded in the Hardware section (`#z17-tour`) as a **click-to-load facade** — a poster/button that swaps in an `<iframe>` on click, plus an always-present "open on ibm.com" link. Chosen because the demo host sits behind **Akamai Bot Manager**, so an auto-loaded cross-origin iframe is unreliable (nothing in the response headers blocks framing — no `X-Frame-Options`/`frame-ancestors` — but bot-challenge/JS can). This is the **only** network call the page makes; everything else still works from `file://`.
- The user offered a framework/backend; **kept single-file vanilla on purpose** (emailable onboarding doc; nothing needed a server).
- Everything else from the §1 hard constraints still holds: single file, inline vanilla CSS/JS, system fonts, `window.IBMZ`, green only in code/widgets, CSS variables.

### 10.1 New section: "AI on Z" (now Section 9)
Added a full **`<section id="ai" data-sec="AI on Z">`** after Security. Renumbered kickers: Where-to-go-next → **Section 10**, Glossary → **Section 11** (Sources stays "Appendix"). Added the TOC entry and an "AI on IBM Z" resource card in "Where to go next". The page now has **13 `<section>`s** (12 TOC entries + hero).
Contents: why AI on Z (data gravity / in-transaction inference) · **Two engines** (Telum II on-chip Integrated Accelerator for AI + IBM Spyre) · an interactive **inference-pipeline** widget (`#w-aipipe`: train → ONNX → zDLC → zDNN → accelerator → score) · **AI for Z** (IBM Bob / Db2 AI for z/OS / IBM Z Anomaly Analytics) · a **three-lenses** toggle (`#w-lenses`) · business use cases · an accuracy callout · a quiz (`#quiz-ai`). Glossary gained the AI terms. Research used a **Workflow** fanned out over IBM Docs / Seismic / Redbooks (see the guardrails in §10.5).

### 10.2 Bug fixes (widgets & rendering)
- **Scroll-on-load fixed.** The z/OS ISPF emulator's init called `setTab('ispf')` → `input.focus()`, which scrolled the page down on load. Fix: `setTab(t, focusInput)` (default `true`), init calls `setTab('ispf', false)`, and focus uses `{preventScroll:true}`. Verified: loads at scrollY 0, `activeElement` = BODY.
- **"Speak the language" translator.** Its term-list buttons reused class `.opt`, but `.opt` is only styled under `.quiz` → they rendered as ugly native grey buttons. Added `#tr-list .opt` styling (transparent rows, blue-tint hover/selected).
- **Specialty-engine calculator.** The zIIP Off/On `.seg` toggle stretched full-width because `.control` is a flex **column** (default `align-items:stretch`). Fix: `.control .seg{align-self:flex-start}`.
- **CPC explorer (`#w-cpc`) — several passes:**
  - Labels/layout: "AI accel" → **"AI accelerator"** (box widened); SVG made fully responsive (`min-width:0`, `preserveAspectRatio`) so it never clips; AI/IO boxes moved clear of the cores/cache to remove a collision.
  - Styling aligned to the page's cards: outer **`.panel`** (surface) + inner **`.bx`** (paper) "cards", consistent radii (12/8), removed the lone blue drawer and a dead `.ai .bx` rule, added a blue-accent **`.bxa`** AI box.
  - Selection/hover: reduced selected stroke (2.6 → **1.8**) and **removed the browser default focus outline** (the heavy black ring on click) via `outline:none` + a clean **`:focus-visible`** style.
  - **Frame contents corrected (IBM docs):** "iPDU power" → **"PDU power"** (z17 uses Power Distribution Units; BPA is discontinued), "cooling" → **"Radiator cooling"** (9175 is radiator/air-cooled, AC only), "Support Elem ×2" → **"Support Elements"** (dual 2461-SE3 by default). Bare floating labels became proper boxes; `EX.frame` detail text updated to match.
- **"Real code on z/OS" code viewer (`#w-code`).** The Python tab was tagged `data-lang="bash"` (mis-highlighted) — added a proper **`python`** highlighter. The **COBOL & REXX** highlighters had a real bug: their `"[^"]*"` string step matched the `"t-kw"` inside the `<span class="t-kw">` tags the keyword step had just inserted → literal `"t-kw">` garbage on screen. Fixed all three (COBOL/REXX/Python) with a **placeholder technique** (stash comments+strings as `ZzZ<n>ZzZ` tokens before inserting any tags, restore last). Deleted a dead `wrapComments` helper holding a stray NUL byte. Upgraded all four samples to realistic code (compound-interest COBOL/REXX, compile+conditional-run JCL, ZOAU dataset/job Python) sharing an `INTCALC` program.

### 10.3 Content/accuracy corrections (verified against IBM Documentation)
- **RAIM** was glossed as if it *meant* "RAID for RAM." Corrected everywhere to **Redundant Array of Independent Memory** (kept "like RAID, but for memory" only as an analogy).
- **z17 max memory = 64 TB** (per `ibm.com/products/z17`). *(An intermediate edit wrongly used 40 TB from the z/OS **support** table — reverted. z15/z16 timeline cards correctly stay at 40 TB. Nuance added: z/OS today supports 40 TB RAIM/server and 16 TB per LPAR.)*
- **z17 = up to 85 LPARs**, 6 channel subsystems, 4 subchannel sets/CSS (model ME1).
- **Sysplex demo** — "member(s)" → **"system(s)"** in all user-facing text (avoids clash with PDS *members*). PDS "members" left as-is (correct there).
- **z/OS middleware cards** (§6 "middleware") — dropped the confusing "The *X* problem" lead-ins (CICS/IMS/Db2/MQ) for plain descriptions ("Runs your live transactions", etc.).

### 10.4 The AI-product story (this changed a lot — get it right)
- **watsonx Code Assistant for Z (WCA4Z) is retired from the page.** Per the user it's an old product. **Every** occurrence was replaced by the **IBM Bob premium package for Z** (IBM Bob = IBM's agentic "AI SDLC partner" that works in your codebase; the Z premium package bundles in **ADDI** — Application Discovery and Delivery Intelligence). Source: `ibm.com/products/bob`. If a source deck still says "WCA4Z," do **not** reinstate it — use IBM Bob.
- **IBM Bob's models run OFF-platform** (IBM Cloud, or on-prem in IBM Software Hub). Bob is a *development-time* assistant; it does **not** run inference on the z17 accelerator. It belongs to the **"AI for Z"** lens only.
- **IBM watsonx Assistant for Z** was added — this is the product that **runs AI models ON z17**: an agentic/generative assistant that runs **IBM Granite** foundation models on the **Spyre** Accelerator (uses watsonx Orchestrate). It belongs to the **"AI with watsonx"** lens (it's a watsonx product) and is the on-platform generative-AI example in the Spyre discussion. Sources: `ibm.com/docs/en/watsonx/waz`, `ibm.com/products/watsonx-assistant-for-z`.
- **Spyre inferencing is NOT "containerized through zCX"** (corrected). Mainstream path: models are **served on Linux on Z via Red Hat OpenShift AI / Red Hat AI Inference Server** (Spyre Operator), **deployed and routed by the AI Optimizer for IBM Z and LinuxONE** (Advanced/Spyre edition — an SSC-LPAR appliance in current releases). **zCX with Red Hat AI Inference Server** is a *separate, narrow z/OS-side* option (that one needs z/OS 3.1+). The universal requirement is **z17**. Sources: `ibm.com/docs/en/ai-optimizer-for-z`, `ibm.com/docs/en/zcxrhaiis`.
- **Three-lenses card (`#w-lenses`) taxonomy — keep clean, one product per lens:**
  - **AI on Z** = *your* models run on the platform → Telum II accelerator, Spyre, Machine Learning for z/OS. (No product names.)
  - **AI for Z** = AI that builds/operates Z → IBM Bob, Db2 AI for z/OS, IBM Z Anomaly Analytics.
  - **AI with watsonx** = IBM's watsonx products → watsonx Assistant for Z (runs on z17), watsonx.ai, watsonx.data.

### 10.5 Accuracy guardrails for the AI content (do not regress)
- On-chip AI = **IBM Integrated Accelerator for AI** (zAIU), reached via the **NNPA** instruction; data types **DLFLOAT16** (z16+) and **INT8** (Telum II/z17). Describe latency only as **"consistent low latency"** — **no millisecond figure** for the on-chip engine, and **no "inferences per second"** number (grep must stay 0).
- **Spyre Accelerator:** PCIe card, 32 AI cores, up to 128 GB, **300+ TOPS *per card*** (per **card**, *not* the on-chip engine), clusters up to 8; complements (does not replace) Telum II; requires **z17**.
- **COBOL→Java via IBM Bob is selective / service-by-service**, never one-click whole-app.
- Don't cite customer names or ROI; don't claim z16 suffices for Spyre.

### 10.6 Tooling notes for the next agent (env differs from §7)
- **`WebSearch` is BLOCKED** on this model (`claude-opus-4-8` → HTTP 400). **`WebFetch` works** for most sites, **but ibm.com marketing/product pages 403 WebFetch** — read them with **`curl` + a browser User-Agent** (how the z17 images, `ibm.com/products/bob`, `watsonx-assistant-for-z`, and the 64 TB spec were verified). **MCP works:** `mcp__zskills__search_ibm_docs` / `fetch_page` (best for `ibm.com/docs`) and `mcp__product-knowledge__search` (Seismic/Redbooks; pass explicit `sources` + `mode:"keyword"`).
- **Edit-tool NUL gotcha:** on this machine a couple of `Edit` calls wrote **NUL bytes** where spaces were intended (inside certain JS-string/regex contexts), which broke the highlighter *and* future exact-match edits. For fiddly JS-string edits, use **small Python scripts** (anchor-based `str.index` slicing, verify each match count, assert no `\x00`, then write). Always check after tricky edits: `python3 -c "print(open('ibm-z-basics.html','rb').read().count(b'\x00'))"` → must be 0.
- **Headless-Chrome validation still works, but `--dump-dom` hangs** (the hero counter's `setInterval` keeps the renderer alive). Wrap Chrome in a hard timeout: `perl -e 'alarm 25; exec @ARGV' "$CHROME" --headless=new … --dump-dom URL >dom.html 2>err.txt`, then `pkill -f <your --user-data-dir>`. To **screenshot one widget**, write a temp copy that hides other sections via injected CSS (`#hero,#orientation,…{display:none!important}`, and e.g. `#ai>*{display:none!important}#ai>#w-lenses{display:block!important}`); optionally inject `setTimeout(()=>btn.click(),600)` to open a tab/`<details>`; then `--screenshot`.
- Re-run §6, **plus**: `grep -aoc "inferences per second"` (0), `grep -aoc "watsonx Code Assistant"` (0 — it's IBM Bob now), `grep -aoc "RAID for RAM"` (0), and confirm `target="_blank"` / `rel="noopener"` counts still match.

### 10.7 New/updated IDs & CSS (quick map)
- New section `#ai`; widgets `#w-aipipe` (inference pipeline) and `#w-lenses` (three lenses); quiz `#quiz-ai`; collapsible z17 spec sheet `#z17-specs`; interactive-tour embed `#z17-tour` (+ `#z17-launch`, `#z17-frame`).
- New CSS: `figure.shot` / `figure.shot img` (embedded imagery), `.embed` / `.embed .frame` / `.embed-launch` / `.btnlink` (tour facade), `#tr-list .opt` (translator list), `.control .seg` (compact toggle), and the reworked `#cpc-svg` classes (`.panel`, `.bx`, `.bxa`, hover/`:focus-visible`).
- `IBMZ.hl` now supports **`python`**; the COBOL/REXX/Python branches use the placeholder technique. `lang ∈ {jcl, cobol, rexx, python, bash, yaml}`.

---

## 11. Session 3 (2026-07-29) — wayfinding, more imagery, terms primer + hover/jump

Requested by the user (the IBM Brand Technical Specialist). Three additions; nothing removed. File grew ~387 KB → ~818 KB (5 embedded JPEGs now; still trivially emailable). All §1 hard constraints still hold. **Layout decision (confirmed by the user): keep the single long-scroll page** — it preserves Ctrl-F / print / single-file email; the fix for "endless scroll" is wayfinding + visual anchors, not tabs.

### 11.1 Wayfinding (Workstream A)
- **Hero "The whole tour at a glance"** jump-grid: `#tour-map` (11 `<a class="card mapcard">`, numbered) — a visual map complementing the sidebar TOC. Replaced the old one-line "Jump in" list (kept a shorter one below the grid, now including `#key-terms`).
- **Back-to-top** button `#toTop` (after `#scrim`), shown after `scrollY>640`; its own tiny IIFE before `</body>`. Hidden in `@media print`.
- New CSS: `a.mapcard` + `.mc-n/.mc-t/.mc-d` (all **`display:block`** — they're spans), `#toTop` (+ `.on`).

### 11.2 More real IBM Z imagery (Workstream B)
Three additional **real** IBM photos, sourced exactly like Session 2 (curl w/ browser UA from `assets.ibm.com` → `sips` resize+JPEG → base64), embedded via a Python token-replace script (tokens `__IMG_RACK__/__IMG_POUGH__/__IMG_DRAWER__`; verified 0 NUL bytes):
- **z17 rack-mount (Model MER, 9176)** → Hardware §3, after the four-frame figure — a form-factor companion. NB: `IBM z17 rack.png` from the product page is the **rack-mount system in a standard 19-inch rack**, NOT a frame with covers off (corrected 2026-07-29 after review; the product page carries three form-factor images: single-frame, multi-frame, rack-mount).
- **Engineer servicing a running z17** (Poughkeepsie) → Hardware "How five nines is achieved" (RAS / repaired-while-running). `figure.shot.narrow`.
- **CPC processor-drawer render** (`security.png` on the z17 page) → **AI on Z §9** intro. Captioned conservatively as "an IBM Z processor drawer" — did **not** assert a specific part/Telum claim.
- **Software imagery:** by user choice, **no new software raster screenshots** (IBM marketing pages serve abstract brand art, not clean UI; the hand-built ISPF/SDSF emulator + JCL walkthrough + code viewer remain the authentic software visuals). Real z17 image URLs found on `ibm.com/products/z17`: `IBM z17- singleframe.png`, `multifame_IBMz17.png`, `IBM z17 rack.png`, `Thomas_Prior_...Poughkeepsie...jpg`, `security.png` (a drawer render).

### 11.3 Key-terms primer + inline hover/jump (Workstream C — the big one)
- **Primer** `#key-terms` = an intro block **inside Section 2 `#language`** (chosen to avoid renumbering kickers/TOC/`data-sec`). `#kt-grid` holds ~17 `<div class="card kt-row" id="kt-…" data-match="A|B">` cards (`<dfn class="kt-term">` + `<p class="kt-def">`). `data-match` (pipe-separated surface forms, `|`) drives the linker; anchor id = `kt-<slug>`. Defs authored here are the source of truth for terms with no glossary `dt` (IBM Z, mainframe, z17, batch/online, TSO/ISPF, MIPS/MSU).
- **Auto-linker** (new IIFE right after the translator script, runs on `DOMContentLoaded`): builds `MAP[surfaceForm]→{def,anchor,ci}` from primer cards (win) then selected glossary terms (`GLOSS_LINK` array; each `#gloss-list dt` gets a JS-assigned `id="g-<slug>"` — **textContent unchanged so `buildSearch`/`go` don't regress**). Walks `p/li/td` text nodes under `#content`, wraps **first occurrence per section** in `<a class="zref" href="#… " aria-describedby="zdef-…" data-def="…">`. Excludes (`SEL`): `a,.zref,pre,code,.term,.widget,h1-h4,.kicker,summary,.src,.callout .tag,#glossary,#key-terms,#kt-grid,figcaption,script,style,[data-nolink]`. Longest-first alternation, explicit boundary groups `(^|[^A-Za-z0-9])(…)(?![A-Za-z0-9])` (not `\b`, for `z/OS`/`PR/SM`/`Db2`), spaces in forms → `[\s ]+` (handles `IBM&nbsp;Z`), hybrid case (all-lowercase words case-insensitive w/ Cap/plural variants, else case-sensitive). Collect-nodes-then-mutate; idempotent.
- **Tooltip** = one shared body-level `.zpop` (`position:fixed;z-index:80`), shown on `mouseover`/`focusin`, **positioned synchronously** (measure via `getBoundingClientRect`, flip/clamp to viewport — no `rAF`, which was unreliable under headless), hidden on leave/blur/Esc/scroll/resize, `pointer-events:none`. `.sr-only` per-term `#zdef-…` description for AT via `aria-describedby`. Click mirrors search's `go()`: `scrollIntoView({block:'center'})` + `IBMZ.flash`.
- New CSS: `#key-terms`, `.kt-row`(+`:target`), `.kt-term`, `.kt-def`, `.zref`, `.zpop`(+`.zpop-t/.zpop-hint`), `.sr-only`; print overrides added (`#toTop,.zpop{display:none}`, `.zref` underline/color reset).

### 11.4 Verification run (all green)
`node` inline-script syntax: **17 scripts / 0 errors**. Headless Chrome (`alarm`-wrapped): **0 runtime errors**; live DOM shows **100 functional `zref` links** (16 primer + glossary), shared `.zpop` created + correctly positioned (dump showed `top/left` set), **34 `#zdef-` descriptions**, **11 mapcards**, `#toTop`. Adversarial check: **`bad=0`** `zref` inside any excluded region. Offline/hygiene: images all `data:` URIs, `target`/`rel` balanced **33/33**, **0 NUL bytes**, accuracy traps still 0 (`inferences per second`, `watsonx Code Assistant`, `RAID for RAM`). Tooltip styling confirmed in light + dark.
Screenshot gotcha (unchanged from §10.6): headless `--screenshot` snapshots paint **before** JS-triggered shows, so a dynamically-shown `.zpop` won't appear in a shot even though `--dump-dom` proves it's shown — use dump-dom / static-element renders to verify dynamic UI.

### 11.5 New IDs & CSS quick map (Session 3)
- IDs: `#key-terms`, `#kt-grid`, `.kt-row#kt-*` (primer), `#tour-map`, `#toTop`; runtime-created `.zpop`, `.zref`, `#zdef-*`, glossary `dt#g-*`.
- Do **not** reuse the `.term`/`term-*` namespace (terminal pane). New linker names: `zref`/`zpop`/`zdef`/`sr-only`; primer: `kt-*`.
- To add a term to the hover/jump system: add a primer card with `data-match` (authoritative), or add its acronym to the `GLOSS_LINK` array in the auto-linker IIFE (def+anchor pulled from the glossary).

### 11.6 Source-verification pass (2026-07-29) + corrections applied
Fact-checked **all 282 factual claims** across the 11 sections against **IBM Documentation** (zskills MCP `search_ibm_docs`/`fetch_page`) and live IBM product/newsroom pages via `curl`. **The product-knowledge / Seismic MCP was DOWN this session** (`-32602` on every call) — do not rely on it; use zskills + curl. Result: **263 CONFIRMED, 0 high-severity errors**, 1 contradicted, 9 incomplete, 9 unverified (mostly the directional marketing stats, already flagged in-page).
**Corrections applied (all verified against IBM Docs):**
1. Glossary **TSO/E**: "Time Sharing Option (Extended)" → "…and its **Extensions** (TSO/E)".
2. **PR/SM** (×3 — primer, virtualization prose, glossary): "Processor Resource/System Manager" → "**Systems** Manager".
3. Glossary **zEDC**: added expansion "**zEnterprise Data Compression** — on-chip (z15 and later)…".
4. Security §8 **quantum-safe**: removed the incorrect "in CPACF and…" — PQC (CRYSTALS-Kyber/Dilithium) is delivered via the **Crypto Express8S HSM**, not CPACF (which is symmetric/hash only).
5. z17 spec-sheet **machine-type row**: added the rest of the family — single-frame **9176 · ME2**, rack-mount **9176 · MER**, LinuxONE **Rockhopper 5 (9176 ML2/MLR)** (was 9175/ME1 only). NB: IBM Docs confirms 9176 ME2/MER at 4.8 GHz / up to 82 engines / 18 TB / 2 CPC drawers.
6. **Hero counter** reconciled (user choice): was `target=1157407` "IBM figure, 2021" (unsourced, and = 100 B/day, contradicting the section's ~30 B/day prose) → **`target=347222`** (= ~30 billion/day ÷ 86,400 s) with attribution "from IBM's '~30 billion a day' (directional)". Now internally consistent.
### 11.7 Code viewer: added HLASM + PL/I (2026-07-29)
The "Real code on z/OS" widget (`#w-code`) now has **6 tabs** (added **HLASM** and **PL/I** after JCL). The tab switcher is generic (toggles `[data-pane]` by `data-p`), so it needed only: two `<button data-p="hlasm"|"pli">` in `#code-tabs` (added `flex-wrap:wrap` so 6 tabs don't clip on mobile), two `<div data-pane>` panes with `<code data-lang="hlasm"|"pli">`, and two new `IBMZ.hl` branches. Both new snippets compute the same **INTCALC** compound-interest calc as the others (HLASM uses packed-decimal `ZAP`/`MP`/`SRP` with standard STM/LM entry linkage; PL/I uses `FIXED DEC`). Highlighters use the same placeholder technique (`ZzZnZzZ`) — HLASM: full-line `*` comments + `'…'` literals + opcode/directive keywords + numeric operands (register equates not needed; numeric registers used); PL/I: `/* */` comments + `'…'` strings + keywords (`gi`) + numbers. `IBMZ.hl` lang set is now **{jcl, cobol, rexx, python, hlasm, pli, bash, yaml}**. `highlightAll` colors `display:none` panes fine (querySelectorAll ignores display). Verified: 0 JS/runtime errors, literals survive highlighting (no tag-mangling), renders cleanly light/dark.

**Deliberately left as-is** (defensible / user declined): "Z = zero downtime" (branding, unsourceable to a URL); z/VM CP-67 "1967" (IBM redbook says V1 1968, CP-40 ~1964); z/VSE listed among z17 OSes (z17's supported set per SG24-8580 is z/OS/z/VM/z/TPF/Linux/KVM; z/VSE's successor is VSEn); "EAL5+" (IBM docs say EAL5; BSI cert is augmented); quantum-safe presented as a 4th "state of data" (pedagogical); the verbatim "MIPS tables are NOT adequate…" quote (LSPR substance confirmed; exact wording is on login-gated ResourceLink); directional stats 30 B/day and ~80% corporate data (already labelled directional/unaudited in-page).

---

## 12. Session 4 (2026-07-31) — coverage-gap pass (new **Networking** section + 8 subsections)

A thorough concept-coverage review of the guide against IBM Documentation (and IBM's own *z/OS basic skills* curriculum) found several genuine gaps. All were implemented. **Note: §1–§11 above are now stale on section numbering — the page has 14 numbered sections, not 13.**

> The Seismic-backed `mcp__product-knowledge__*` MCP was **unreachable** this session (DNS: `ENOTFOUND …cirrus.ibm.com`). All facts were verified with `mcp__zskills__search_ibm_docs`. That MCP has now been down/unavailable in two consecutive sessions — do not plan around it.

### 12.1 New section 7 · Networking (`#network`)
The largest gap: the guide had physical connectivity (FICON/OSA/RoCE) but nothing on how traffic reaches an application. IBM's own beginner curriculum devotes a whole part to networking. Added: **z/OS Communications Server** (both stacks in one product), **SNA/VTAM** + **LU** + **Enterprise Extender**, **TN3270** (and why 3270 panels shaped the UI), **HiperSockets** (IQD CHPID, internal LAN) / **SMC-D** / **SMC-R** / OSA, **static VIPA → DVIPA → Sysplex Distributor** (the network half of the sysplex promise), **AT-TLS**, plus a go-deeper on file transfer (FTP, Connect:Direct) tied back to the EBCDIC trap.
Widgets: `#w-netpath` (endpoint → sensible mechanism, with latency/CPU bars) and `#w-sdflow` (5-stage inbound request flow + click-to-fail systems). Quiz `#quiz-network`.

**Renumbering done:** Cost 7→8, Ops 8→9, Dev 9→10, Security 10→11, AI 11→12, Case-against 12→13, Next 13→14. Updated: kickers (literal `·`, *not* `&middot;`), `data-n` (zero-padded), section divider comments, TOC `<i>n</i>` labels + new `#network` entry, the "Sections 1–13 tick off" note, hero "Fourteen sections", and **five in-prose `Section N` cross-references**. Stale `/* Section N */` script comments were left alone (they were already inconsistent before this session).

### 12.2 Additions inside existing sections
- **Hardware §3:** "Capacity you own but haven't switched on" — **Capacity on Demand** (On/Off CoD, **CBU**, **CPE**), framed off the existing "every core is identical" idea. **IODF/HCD** named in the I/O-subsystem paragraph. **STP** added to the sysplex block as the time-sync prerequisite. New "Surviving the loss of a whole site" — **RPO/RTO**, **Metro Mirror** (sync) / **Global Mirror** (async) / **Metro/Global Mirror** (3-site), GDPS + HyperSwap as the automation layer, DR tests. Widget `#w-dr` (distance slider × replication mode → RPO + added write latency; uses the ~1 ms per 100 km round-trip rule of thumb, labelled as such).
- **z/OS §6:** **RECFM/LRECL** ("a dataset knows what a record is"); **DFSMS** classes + **DFSMShsm** (why a cold dataset is slow to open); **GDGs** with relative `(0)/(-1)/(+1)` + widget `#w-gdg`; a utilities table (**IDCAMS, DFSORT, IEBGENER/IEBCOPY, ADRDSSU**) framed as the platform's `cp`/`sort`; a go-deeper on **SYS1.PARMLIB / PROCLIB / LINKLIB** + concatenation; **zFS** in the USS sentence. Middleware deepened from four one-paragraph cards to include **CICS regions / CICSPlex / transaction IDs / COMMAREA vs channels+containers**, **IMS DB vs IMS TM**, **Db2 BIND / access path / RUNSTATS+REORG**, and **two-phase commit / syncpoint / RRS** — the actual mechanism behind the guide's repeated integrity claims. Go-deeper on **Db2 Analytics Accelerator (IDAA)** and **Data Virtualization Manager**.
- **Ops §9:** "The batch schedule" — schedulers by name (**IBM Workload Scheduler**/TWS/OPC, **BMC Control-M**, **CA 7**), **batch window**, **critical path**, and why downstream jobs stopping is the design working. Widget `#w-sched` is a mini-Gantt: click a job to fail it (downstream → "did not run"), plus a multiplier on the POST job that pushes the finish past 06:00 to teach the critical path. "When it goes wrong" — **SYSLOG/OPERLOG**, **LOGREC**, dumps + **IPCS**, **Health Checker**. "Reading the system's own language" — widget `#w-msgid` decodes `IEF403I`, `IEE600I`, `ICH70001I`, `IEF238D`, `$HASP395`, `S0C7`, `S0C4`, `U4038` into prefix / number / type, with the `I W E A D` suffix legend.
- **Dev §10:** "From source to something that runs" (compile → link-edit/**binder** → **load module**/program object → **Db2 BIND**, and why DBB exists). "The tool you will probably actually find" — **Endevor**, **ChangeMan ZMF**, **ISPW**, and the honest framing that migrating to Git is about relocating approvals and audit, not files. "Testing and debugging" — **zUnit**, **z/OS Debugger**, **Fault Analyzer**, **File Manager**, test-data masking, plus **Wazi aaS** and **ZD&T**.
- **Cost §8:** **SCRT** named; **WLC/AWLC/EWLC**, **Country Multiplex Pricing**, **Container Pricing**; cross-reference that a CoD decision *is* a licensing decision.
- **Orientation §1:** 7th myth card — **"Mainframe, AS/400 — same thing"** (IBM i is Power, not Z). Sustainability/energy bullet added to "why organizations still run them", labelled as vendor-marketed.
- **Virtualization §4:** **DPM** (Dynamic Partition Manager) note.

### 12.8 `#w-sdflow` redesigned to match the house pattern (2026-07-31, follow-up)
The first build of "Follow a request in" reused the **quiz option** class (`.opt` + `.sel`) for its stage buttons and put the step number inline with a long title. `.opt` is styled for quiz answers, not for a stage rail, so the chips came out cramped, unevenly sized and visually unlike anything else on the page.
Rebuilt to mirror the **existing stage explorer** in the AI section (`#aipipe-stages`, `.aip-chip`) exactly — that is the guide's established pattern for this shape of widget, so it should be copied rather than reinvented:
- Chips are `flex:1 1 140px;min-width:140px`, `padding:9px 11px`, `border-radius:9px`, `1px solid var(--line)` on `var(--surface)`; content is a mono `STAGE n` label (`.66rem`, `letter-spacing:.08em`, `var(--blue)`) over a `font-weight:600` short title in `var(--ink)`. Selected → `background:var(--blue-tint)` + `border-color:var(--blue)`, plus `aria-pressed`.
- Stage titles were split into a **short** chip label (`s`) and the **full** heading (`t`, formatted `n · Title`) — long titles were much of why the old version looked bad.
- Arrow separators match aipipe's: `align-self:center;color:var(--muted);font-weight:700`, `aria-hidden="true"`.
- The detail pane is now a `.card` (`padding:16px 18px`, `font-weight:650` title, body in `var(--ink-2)`) instead of a `.callout`.
- The SYS1/SYS2/SYS3 fail/restore chips reuse the same chip recipe (mono status label over bold name) instead of `.opt`/`.wrong`: up = `var(--ok)` label on `var(--surface)`, down = `var(--danger)` label + border with `opacity:.8`. They sit below a `border-top:1px solid var(--line-soft)` divider so the two interactions read as separate.
No new CSS and no new classes beyond the JS hooks `.sdf-chip` / `.sdf-sys`. Verified in light and dark, plus the active states (stage 3 selected, SYS2 down → status correctly reads `SYS1, SYS3`). Classes `.sd-stage` / `.sd-sysbtn` and the `.opt`/`.arw` usage are gone (grep count 0).

### 12.9 Diagram sizing fix — the four SVGs were scaling up (2026-07-31, follow-up)
**Symptom:** the four hand-authored diagrams (CPC explorer, Parallel Sysplex, PR/SM & LPARs, JCL/JES pipeline) looked huge next to everything else, and their labels were bigger than body text.
**Cause:** all four are authored in a **720-unit viewBox** but had only `width:100%` and **no `max-width`** (`.dg{width:100%…}`, and an inline `style="width:100%…"` on the CPC SVG). So they stretched to the full *content* column, not the prose column. Measured at a 1440px viewport: content column 1155px, diagrams **1040px = 1.44× scale**, so the authored `.dg .lbl` 13px rendered at **18.8px** — larger than the 17px body — and the diagrams were ~46% wider than the **714px** prose column (`p{max-width:var(--measure)}`, 70ch). The 720-unit viewBox ≈ 714px is clearly deliberate: they were drawn to sit 1:1 against the prose.
**Fix — and note the false start, because the width convention here is easy to get wrong.**
This stylesheet has **two** width conventions, and diagrams belong to the second:
- **Prose** (`p`) is pinned to `--measure` (70ch ≈ **714px**) and does *not* grow with the viewport.
- **Structural components** (`table.data`, `.widget`, `.grid`, `figure`) fill the **whole content column** — 1040px at a 1440px viewport, **1507px at 1920px**.

The first attempt capped the diagrams at `--measure`, which made them 714px — visibly *too small*, because a diagram is a structural component, not prose. But they cannot simply fill the column either: unlike a table (whose text is fixed-px HTML and doesn't care how wide its box is), **everything inside a viewBox scales together**, so at 1920px a full-width diagram is 2.09× and the 13px labels would render at ~27px. Diagrams therefore need a cap — just a much larger one than the prose measure.
- Added **`--dia-max:900px`** to `:root` as the single knob, used by `.dg`, `.svgwrap` and `.svgwrap + figcaption`. 900 ÷ 720 = **1.25×**, so the authored 13px labels render at **~16.3px** — just under the 17px body text, and matching the visual weight of the adjacent `table.data` text. Retune in one place if needed.
- `.svgwrap + figcaption{max-width:var(--dia-max);text-align:left}` — captions match the diagram's width and left edge rather than being centred across the full column (same reasoning as `figure.shot.narrow figcaption`). Figure diagrams stay **left-aligned**, so their left edge lines up with the prose, tables and widgets.
- The CPC SVG's inline style is `max-width:100%` (so the wrapper's `--dia-max` governs it — don't reintroduce a hard px value there) plus `#cpc-svg{margin-inline:auto}`: it is the one diagram inside a **widget pane** rather than the prose flow, so it centres in its pane instead of leaving a large gap on the right. (`#cpc-svg` *is* the `.svgwrap` div; the JS injects the `<svg>` into it.)
**Verified by measurement, not eyeball** — 900×413 / 900×400 / 900×250 / 900×550 at both 1440px **and 1920px** (the cap holds, so wide monitors no longer inflate the text), 0.97× at 768px, no horizontal overflow at any width, `.svgwrap` never scrolls. Checked in light and dark.
**Measuring gotcha:** the temp harness page is a *copy* of the HTML. After editing, **regenerate it** — measuring a stale copy once made a working fix look like it had no effect.
**Known, pre-existing:** below ~500px the diagrams shrink to ~0.6× (labels ~8px), because `width:100%` has no lower bound. That behaviour is unchanged by this fix (a `max-width` only caps the top end). `.svgwrap{overflow:auto}` suggests the original author may have intended a `min-width` + horizontal scroll on phones instead; deliberately **not** changed here, as it is a separate tradeoff and was not part of the reported problem.

### 12.3 Glossary
**+65 entries → 184 total** (`#gloss-count` renders "184 terms"). Then **re-sorted the entire `<dl id="gloss-list">`** by a normalized key (strip non-alphanumerics, lowercase) — a pure reorder, verified **0 byte delta** and identical row multiset. Do this again if you add entries: inserting relative only to *existing* rows leaves new rows unsorted against each other, which is what happened on the first pass. Also added to `GLOSS_LINK` (hover/jump linker): `HiperSockets, Sysplex Distributor, AT-TLS, GDG, IPCS, zFS, SCRT, DVIPA, TN3270, Two-phase commit`.

### 12.4 New IDs
Section `#network`; widgets `#w-netpath`/`#netpath-body`, `#w-sdflow`/`#sdflow-body` (+`#sd-sys`, `#sd-status`), `#w-dr`/`#dr-body`, `#w-gdg`/`#gdg-body`, `#w-sched`/`#sched-body`, `#w-msgid`/`#msgid-body`; quiz `#quiz-network`. No new CSS was needed — everything reuses `.widget/.wh/.wb`, `.card`, `.tile`, `.callout(.warn/.fun)`, `.grid two|three`, `.seg`, `.bar`, `.opt(.sel/.wrong)`, `.control`, `.lbl`, `.mono`, `.note`, `.src`, `table.data`, `details.deeper` and the CSS variables.

### 12.5 Verification (all green)
`node` inline-script syntax: **23 scripts / 0 errors**. Headless Chrome (`alarm`-wrapped, own `--user-data-dir`, then `pkill`): **0 runtime errors**; live DOM confirms every new widget rendered (mechanism card, stage detail, system chips, RPO tiles, GDG table, Gantt rows, message breakdown) and **zref 37→45, zdef 36→44, quiz questions 49→53** vs the pre-edit baseline. Tag balance checked across the whole document (div 548/548, section 17/17, p 276/276, li 124/124, td 68/68 …). Hygiene: **0 NUL bytes**, `target="_blank"`/`rel="noopener"` **37/37**, no `src="http"`/`@import`/`url(http`, accuracy traps still **0** (`inferences per second`, `watsonx Code Assistant`, `RAID for RAM`). All five in-prose `Section N` cross-references manually re-verified against the new numbering.

### 12.7 Scrollbar theming fix (2026-07-31, follow-up)
**Symptom:** in light mode the scrollbars were too dark; dark mode looked fine.
**Cause:** the page declared only `<meta name="color-scheme" content="light dark">` and had **no** CSS `color-scheme`. That meta tells the browser the page supports both, so the browser rendered native UI (scrollbars, form controls) from the **OS** `prefers-color-scheme` — not from the page's `data-theme`. An OS-dark reader toggling the page to light therefore got dark scrollbars on a white page (and the inverse bug existed too: OS-light + page-dark gave light scrollbars on a dark page).
**Fix — two declarations, no hard-coded colors, no new selectors:**
- `color-scheme:light` added inside `:root` (which is `html`, and is also the JS-off default) and `color-scheme:dark` inside `html[data-theme="dark"]`. Native UI now follows the page theme in both directions. Specificity is already correct (`0,1,1` beats `0,1,0`).
- `color-scheme:dark` added to the `.code,.term` rule, because those panes use `--term-bg` and are **dark in both themes** — without it, light mode would have put a light scrollbar on a black code pane.
Scrollable regions audited before fixing: the document, `nav.toc`, `#search-results`, `.svgwrap` (all theme surfaces → inherit from `html`) and `.code,.term` (always dark → the override). Verified by screenshot in both modes, including a code pane forced to show vertical *and* horizontal scrollbars in light mode: pane scrollbars stay dark, page scrollbar is light. If you add another permanently-dark scrollable surface, give it `color-scheme:dark` too.

### 12.6 Deliberately hedged
Vendor attributions for **ChangeMan ZMF** and **ISPW** were left off (both products changed hands; Endevor→Broadcom is safe). GDPS variant names and any specific kilometre limit for synchronous replication were **not** asserted — distance is described qualitatively plus the physics rule of thumb. Sustainability percentages were not quoted, only the direction. Nothing in `New to Z/` was re-mined; this pass was gap-driven and IBM-Docs-verified.


---

## 13. Session 5 (2026-07-31) — the guide is now bilingual (English ⇄ German)

A full German translation and an in-page language switch. **Nothing was removed and no widget script was rewritten.** File grew ~1.02 MB → **~1.32 MB** (the German dictionary is ~300 KB of inline JS; the 5 embedded JPEGs are still the bulk). All §1 hard constraints still hold: one self-contained file, inline vanilla CSS/JS, system fonts, no new external resources.

### 13.1 What the reader gets
- An `EN | DE` segmented control in the header (`#langsw`, styled from the existing `.seg` recipe, sized to the 40 px header row). Choice persists in `localStorage['ibmz-lang']` and is applied to `<html lang>` **in the head script, before first paint**, next to the existing theme init.
- The switch is **in-place**: no reload, no navigation, scroll position kept.
- Translated: all prose, headings, TOC, part rules, footer, hero, glossary definitions, every widget's output, all 13 quizzes, the term-hover tooltips, search-result kind labels, `aria-label` / `title` / `placeholder` / `alt` / `data-sec`, `<title>` and the meta description. Numbers use German conventions (hero counter → `3.159.340`; `5,5 GHz`; `2,88 GB`).
- **Deliberately left English** (translating these would be wrong): code samples in `#w-code`, the ISPF/SDSF green-screen panels and console output, message IDs, RACF keywords (`NONE`…`ALTER`, `UACC`, `SPECIAL`), glossary `<dt>` acronyms (the German `<dd>` explains them), product names, Redbook titles, `IBM Documentation:` link labels, and the quiz's fake RAS expansions.
- Tone: **“du”** (see §15 — this was formal “Sie” until Session 7), IBM-German register. Technical terms German practitioners actually use stay English (Mainframe, Dataset, Batch, Job, LPAR, Sysplex, Core, Cache, Drawer, Frame, Workload, Storage).

### 13.2 Architecture — two dictionaries, one engine
The engine is a single new IIFE inserted **immediately after the core engine script**, preceded by the generated dictionary script. Read the comment block at the top of it; the short version:

**(1) Static prose — `data-i18n` + positional text-node swap.**
Every translatable element carries `data-i18n="<sec>-<nnn>"` (1083 of them); elements that only need translated attributes carry `data-i18a="<key>"` (52). The German value is authored as **full HTML** so the sentence reads naturally, but at run time only its **text nodes are copied across, positionally**. Elements, ids, classes, `href`s and inline styles are **never replaced** — so nothing a widget script holds a reference to is destroyed and no link breaks. There is an `innerHTML` fallback if the structure ever mismatches; `IBMZ.i18n.audit().mismatched` must stay empty (it does).

> **Consequence for translators:** the German must keep the **same number of content text nodes in the same order** as the English. In practice that means keeping every `<strong>`/`<em>`/`<a>`/`<span>` in place and phrasing around them. German compounding often removes a leading space (`</strong>-Kapazität`); that is fine and expected.

**(2) Widget output — translated on the DOM, by content.**
The 23 section scripts were **not touched**. Everything they render is translated by looking the text up: exact text-node match → `&nbsp;`-flattened retry → leading-affix retry (`"3. …"`, `"· …"`, `"▶ …"`, `"✓ …"`) → 32 anchored regex rules for strings built by concatenation (`"Check yourself · 4 questions"`, `"3,000 req/s"`, `"85% delivered"`, `"STAGE 2"`) → an (unused) substring-pair list as a last resort. A **MutationObserver** re-applies it on every re-render, which is why no widget needed a change. Regex rules may carry a `"n"` flag to reformat captured numbers to German separators.

**(3) Reverting is exact.** The English original is stored **on the node** (`__en`) rather than in a reverse map, so switching back is byte-exact even for text a widget produced *after* the switch. Verified: `#content` textContent length returns to exactly 166 116 chars on every round trip.

### 13.3 The five places existing JS had to change (all small)
1. **Core engine** — `W.IBMZ` now also exports `resetSearch()`; the search index caches heading + prose text, so a switch must drop it.
2. **Hero counter** — `fmt()` now passes the page language to `toLocaleString()`.
3. **Term auto-linker (`#4`)** — made **re-runnable**: `pop` and the document-level listeners are created once (`var pop=null, wired=false;` outside `run()`), and `run` is exposed as `IBMZ.relinkTerms`. On a switch the engine unwraps every `a.zref`, `normalize()`s the affected parents, deletes the `#zdef-*` spans, clears `data-terms-linked`, swaps the prose, then re-runs the linker — so definitions and surface forms are re-read in the new language. Counts stay stable across switches (44 zrefs / 44 zdefs / 1 `.zpop`), which is the regression test.
4. **Translator filter** — it filtered its own English JS data, so a German query found nothing. It now also matches `IBMZ.i18n.tr(...)` of each field. (Typing `Datei` finds `Dataset`.)
5. **`<noscript>`** — now bilingual and no longer a translation unit (with JS off there is no switcher).

Also fixed while in there: the Orientation heading said “five myths” but there are **seven** cards (the AS/400 one was added in Session 4 without updating the count).

### 13.4 How it was produced (tooling lives in `/tmp/i18n`, regenerate if needed)
Everything is generated by a re-runnable `build.py` that starts from the **pristine** original and applies: key injection → 8 anchored `sub1()` patches → CSS → switcher markup → dictionary + engine. Supporting scripts: an offset-preserving HTML tokenizer (`htmlmap.py`) so the hand-authored markup is **never re-serialized** (verified byte-identical round trip), `extract.py`/`inject.py` (unit selection — proved **0 orphan text runs, 0 nested units, 0 uncovered prose text nodes**), `check.py` (validates keys exist, text-node counts match, no HTML entities in attribute values — `setAttribute` would show them literally), and an async headless-Chrome harness that clicks/drags/types through every widget and dumps every text node it can produce.

### 13.5 Verification (all green, and how to repeat it)
- `node` inline-script syntax: **25 scripts / 0 errors**.
- Round trip `en→de→en→de→en` in headless Chrome: **0 JS errors**; `zref` 44, `zdef` 44, `zpop` 1, `[data-i18n]` 1082, `#content [id]` 348, links 124, ranges 8, buttons 358 — **all constant**; `mismatched: []`; German body 186 718 chars, English restores to **exactly** 166 116 every time.
- Coverage audit: harvest every text node in English, harvest again in German, diff. **3 146 → 3 166 nodes; 201 unchanged**, and every one of those 201 is a product name, acronym expansion, book title, Unix command or glossary term that must stay English. (The audit skips hosts `gloss-list`, `g-*`, `kt-*` and code/terminal panes.)
- Hygiene: **0 NUL bytes, 0 stray control characters**, only the `data:` favicon `<link>`, no `src="http"`/`@import`/`url(http`, `target="_blank"` / `rel="noopener"` **37/37**, accuracy traps still 0 (`inferences per second`, `watsonx Code Assistant`, `RAID for RAM`).
- Screenshots checked in German: hero, §2, §6, §9 in **dark** mode, plus header/TOC. Terminal panes correctly remain English.

> **Two gotchas worth knowing.** (a) The harness must `await` a macrotask between an interaction and reading the DOM — MutationObserver callbacks are microtasks, so a synchronous read samples *pre-translation* text and produces a huge false-positive list. (b) The §10.6 control-byte hazard is real: writing the engine's `deNum()` via the editing tool left two raw `U+0001` bytes. Assert `[hex(ord(c)) for c in src if ord(c)<9 or 13<ord(c)<32] == []` after any tricky JS edit — `build.py` does.

### 13.6 Adding or changing text from now on
- **New prose:** give the element a `data-i18n="<sec>-<nnn>"` key and add the German to `IBMZ_DE.ui`. Keep the text-node count identical.
- **New attribute text:** `data-i18a` on the element, dictionary key `"<key>@aria-label"`. Use **literal characters, not HTML entities** — attributes are applied with `setAttribute`.
- **New widget text:** add the exact English string to `IBMZ_DE.js`. If it is built by concatenation around a value, add an anchored rule to `IBMZ_DE.rx` instead.
- **A missing key is not an error** — it silently leaves that string English. So the only way to know you are complete is the coverage audit in §13.5. Run it.
- Never translate inside `pre`, `code`, `.code`, `.term`, `.zref`, `.sr-only` or anything marked `data-noi18n` (the hero counter is) — the engine skips those on purpose.

---

## 14. Session 6 (2026-07-31) — the German was re-translated with DeepL

The §13 German was LLM-authored in one pass. Its *terminology* was already right
(Drawer, Satz, Job, Dataset, Core, Workload kept), but the prose read as
translationese: English idioms carried over word for word (`Zwei Attribute
reisen mit`, `Eine stille Voraussetzung`, `Verfügbarkeitstrick`, `der tiefste
Unterschied`), and there was at least one pre-1996 spelling (`numeriert`). This
session replaced all of it. **Nothing outside the dictionary changed** except one
CSS rule (§14.5) — the engine, the widget scripts and the markup are untouched.

### 14.1 What was produced
- **1017 prose units** re-translated from the English (the same 65 stay English
  on purpose — that list is now recorded as `skip` in `de_terms.json` rather
  than being an accident of coverage).
- **41 attribute values** (`aria-label`, `title`, `placeholder`, `alt`,
  `data-sec`). `data-sec` labels the section in **search results**, so it is
  reader-visible and is translated; `data-match` is the auto-linker's surface
  forms and stays English.
- **958 widget strings**, **32 regex rules**, `<title>` + meta description.
- ~200 k characters through the DeepL API; ~582 k including the back-translation
  pass, against the 1 M free-tier monthly limit.

### 14.2 How it is produced now
`tools/i18n/retranslate.py` over `tools/i18n/dl.py`, steered by
`de_terms.json` (glossary / per-section overlays / protected labels / pinned
strings / per-section context / skip list) and finished by `de_overrides.json`
(hand corrections, each carrying the reason). `tools/i18n/README.md` is the
operating manual. Four things there are not guessable:

1. **`ignore_tags` is silently ignored under `tag_handling=html`, and must be a
   JSON array** (`["k"]`) not a comma-separated string. The pipeline therefore
   uses XML tag handling with code-ish spans wrapped in `<k>`.
2. **`&nbsp;` does not survive DeepL** — it comes back as a plain space. It is
   restored *by rule* (number + unit, month + year, product + number), which is
   what DIN 5008 wants anyway.
3. **Per-section glossaries matter more than a big one.** A *message* is a
   **Meldung** on the console and a **Nachricht** in MQ; a *record* is a
   **Satz** in z/OS and an **Aufzeichnung** in an audit log. One glossary for the
   whole guide gets one of each pair wrong. The Free tier allows exactly one
   glossary to exist, so it is deleted and recreated as sections change.
4. **`context` is the single highest-leverage parameter.** Without it *drawer*
   is a **Schublade**; with a sentence of section context it is a **Drawer**.

### 14.3 Keeping the positional text-node contract
44 of 1017 units came back from tag handling with a different text-node count
(German reorders, and DeepL merges two runs into one). `repair()` escalates:

1. **Sentinels** — markup replaced by `⟦n⟧` markers and translated as continuous
   prose. DeepL carries the markers with the phrase they wrap and never collapses
   two runs, so structure survives *and* the German reads best. Fixed 43 of 44.
2. Same text under different knobs (HTML handling, strict formality).
3. **Node-by-node — last resort.** It translates fragments out of context and
   produces broken grammar (`ist ein <em>konzipiert</em> Abbildung`). Exactly one
   unit landed here (`cost-024`) and was then written by hand.

`check.py` reports **0 problems** and **0 "inline structure differs"** warnings —
emphasis lands on the same words as the English throughout. The 40 remaining
edge-whitespace warnings are legitimate German word order; `fix_edges()` only
ever *adds* a space, and only where the right-hand run starts a word of its own,
because a German compound is *supposed* to close a boundary English leaves open
(`<em>Notfall</em>kapazität`).

### 14.4 German typography, deliberately
- **En dash, not em dash.** Duden sets the parenthetical dash as a
  Halbgeviertstrich; the English source's em dashes read as an anglicism. The
  German edition uses `–` throughout and the English still uses `—`.
- `„…“` quotes, `3.336.805` / `5,5 GHz` separators, non-breaking space before
  every unit and before `%`.
- Orphaned quotes are removed with a **bracket-matching** pass, not by counting:
  DeepL likes to quote a term it does not recognise, and replacing that text node
  with a pinned term can strip one half of the pair. Counting removes the wrong
  one — `„Alles verschlüsseln“` lost its closing quote that way.

### 14.5 One thing the engine cannot reach
`.widget.key > .wh .wt::before { content:"Key idea" }` is **CSS generated
content**, not a text node, so no dictionary entry can touch it — it was English
in the §13 edition too. The engine does set `lang` on `<html>`, so the German now
lives in a rule right next to the original:

```css
html[lang="de"] .widget.key > .wh .wt::before{content:"Kernidee"}
```

Any future `::before` label needs the same treatment.

### 14.6 What the automated checks could not see
`tools/i18n/review.py` (categorised: glue / terms / articles / typography /
facts / consistency / leftover English) and `roundtrip.py` (German → English,
ranked against the original) between them found the mechanical faults: a
compound split by a space, `die Workload` where German wants *der*, `E/A` for
`I/O`, `DB2` for `Db2`, and four TOC entries whose number `<i>` had swallowed the
first word of the title (`<i>10Dev</i> Entwicklung …`).

**Two of the worst defects were only visible in a screenshot.** The
virtual-storage widget had translated the z/OS terms of art *the Line* and *the
Bar* as `Zeile` (a line of text) and `Durchschnitt` (an average) — while the
prose two paragraphs above correctly kept `die Line` and `die Bar`. And in
§11, `generics are how real sites stay sane` had become `reale Websites`;
`site` means a mainframe installation everywhere else in the guide
(`Standort`). Both passed structure, terminology and round-trip checks.
**Run `./shot.sh de … ` and look at the result.**

### 14.7 Verification (all green)
- `node` inline-script syntax: **25 scripts / 0 errors**.
- `check.py`: **validation OK**, 0 problems.
- `run_verify.sh` `en→de→en→de→en`: 0 JS errors; `zref` 44, `zdef` 44, `zpop` 1,
  `[data-i18n]` 1082, ids 348, links 124, ranges 8, buttons 358 — **all constant
  across all five columns**; `mismatched: []`; German body 210 854 chars,
  English restores to **exactly** 166 116 every time; search, tooltip and range
  probes all pass.
- `audit.py`: 3 207 German text nodes, 148 unchanged from English — all product
  names, acronym expansions, book titles, Unix commands, the bilingual
  `<noscript>`, and the distributed-world column of the translator. Nothing
  sentence-like is untranslated.
- Screenshots reviewed in German: hero, §2, §3, §6, §8, §9, §10, §11, §12.

### 14.8 If you change reader-visible text
Unchanged from §13.6 — but the dictionary is now *generated*, so prefer editing
`de_terms.json` / `de_overrides.json` and re-running
`check.py` → `applyov.py` → `inject_dict.py`, rather than hand-editing
`de_ui_*.json`. `applyov.py` validates every hand correction against the English
text-node count and **refuses** one that would break the page.

---

## 15. Session 7 (2026-08-01) — the German now duzt

The edition addressed the reader as **“Sie”**; it now uses **“du”** throughout.

**This was a re-translation, not a find-and-replace.** German T-V distinction
reaches into verb conjugation, imperatives, reflexives and possessives all at
once — `Sie haben` → `du hast`, `Klicken Sie auf` → `klicke auf`, `Sie sich` →
`du dich`, `Ihrem Workload` → `deinem Workload` — so patching the German would
have produced agreement errors everywhere. DeepL's `formality` parameter does it
grammatically, so everything was re-translated with `prefer_less`.

### 15.1 Where the register is decided
`FORMALITY` in `tools/i18n/dl.py` (env override `DEEPL_FORMALITY`). One constant,
one place. `repair()`'s retry knobs were changed from *neutral* formality to
*strict* — neutral falls back to DeepL's German default, which is `Sie`, so the
retries used to be able to silently reintroduce it.

### 15.2 What had to be redone by hand
- **14 of the 51 unit overrides** and 1 js override were written in Sie-form and
  were rewritten. `applyov.py` re-validates each against the English text-node
  count, so a bad rewrite fails loudly rather than shipping.
- **`de_terms.json` → `context._base`** now instructs informal address; the
  context string is what keeps DeepL from drifting back mid-batch.
- **`de_rx_extra.json`**'s prose rule still carried `doch Sie erkaufen` — regex
  replacements are not units and are not covered by the unit checks, so they need
  looking at separately.
- **`review.py`**'s BANNED list had a rule *requiring* Sie. It fired on all 223
  correct `du` forms. Inverted checks are worse than no checks.

### 15.3 Two traps this exposed
1. **`do_attrs()` silently dropped the 16 `data-sec` values.** They had been
   hand-added on top of a generated file, and the re-run overwrote it — attribute
   coverage fell 41 → 25 and nothing failed. `data-sec` is now generated from the
   pinned section titles (it is *not* wiring: it labels the section in search
   results), so a re-run cannot lose it again. If you hand-add to a generated
   file, expect to lose it.
2. **A sentence-initial `Sie` is usually *they*.** `check_register()` flags them
   separately rather than rewriting: all five hits were English `They have run…`,
   `They are applied…`, `They're not competitors…` — correct German. A blind
   replace would have broken every one.

### 15.4 Imperative style
DeepL mixes short and long du-imperatives. The guide settled on the **-e form**
where the verb allows it (`Wähle`, `Nutze`, `Ändere`, `Erhöhe`), so `Klick` was
normalised to `Klicke` — anchored on the following word, because `„Ein-Klick“-
Neuschreiben` is a noun compound. `Lies` and `Gib` have no -e form; `Probier` and
`Schau` are left short, where the long form reads stilted.

### 15.5 Verification
- `check.py` **validation OK**; 1017 units, 41 attribute values, 958 widget
  strings, 32 regex rules.
- 25 inline scripts / 0 parse errors.
- `run_verify.sh`: all counts constant across `en→de→en→de→en`,
  `mismatched: []`, German body 203 017 chars (down from 210 847 — du-forms are
  shorter), English restores to exactly 166 116.
- Register: **432 du/dir/dich/dein forms, 0 `Ihnen`/`Ihre` forms.** 20 capitalised
  `Sie` remain and every one is third person: 7 take a *singular* verb
  (`Sie ist`, `Sie kostet`, `Sie kommuniziert` — "it", a feminine noun) and 13 a
  plural verb matching an English `They…`. Formal address takes the plural, which
  is what makes the singular cases provable; `check_register()` now uses exactly
  that rule and lists only the 11 plural cases for a human.
- `audit.py`: 3 201 German text nodes, 153 unchanged from English — all
  deliberate. `review.py --live` otherwise clean apart from the documented false
  positives.
- Screenshots reviewed: hero, §6, §9.

## 16. Session 8 (2026-08-03) — German diagram labels overran their boxes

**Symptom:** in the German edition, labels in the hand-authored SVG diagrams were
wider than the boxes holding them — the words spilled out over the box edges.

**Cause:** the four diagrams are drawn to fit their *English* labels 1:1, with no
horizontal slack anywhere. German compounds run 15–45 % longer
(`Input queue` → `Eingabewarteschlange`, `Radiator cooling` →
`Kühlung über Kühlrippen`), and nothing in the page reflows an SVG — a `<text>`
neither wraps nor shrinks, so it simply drew past its `<rect>`.

Measured with the new `tools/i18n/measure_dg.py` (below): **14 of 73 in-box
labels overflowed or went tight in German; 0 in English.** Worst case
`Eingabewarteschlange`, needing **+51 units in a 116-unit box**.

### 16.1 The fix — a wider canvas for `de`, not smaller type
Making the text smaller was not an option: fitting `Eingabewarteschlange` into
116 units needs roughly 0.65× font, far below the rest of the page. So the boxes
grow instead, and the canvas grows with them:

| diagram | viewBox `en` | viewBox `de` | rendered `en` → `de` |
|---|---|---|---|
| JES pipeline (`.dg-jes`) | 720×200 | **844**×200 | 900px → 1040px |
| PR/SM & LPARs (`.dg-lpar`) | 720×320 | **836**×320 | 900px → 1040px |
| CPC explorer (`#cpc-svg`) | 720×440 | **754**×440 | 900px → 940px |
| Parallel Sysplex (`.dg-sysplex`) | 720×330 | *unchanged* | 900px (unchanged) |

The rendered width grows **in step with the canvas**, so every diagram still
renders at ~1.25× the units it was drawn at, in both languages. That is the
property worth protecting: at the 1440px design width German labels measure
**16.0–16.3px against English's 16.3px** — identical type size, identical stroke
weights, identical gaps between boxes. Only the boxes get roomier. The German
diagrams are correspondingly 40–140px wider on the page, which puts the widest at
1040px inside a 1055px content column — the same full-column width the tables and
widgets already use, so this does not introduce a new width convention.

The Sysplex diagram needed only its shared-DASD panel widened (270 → 300 units)
and there was already free canvas to its right, so it keeps 720 and its
`--dia-max`. Don't "fix" its asymmetry with the other three.

### 16.2 Where each piece lives
- **Geometry: CSS**, in the `German diagram fit` block next to the `.dg` rules.
  Box widths use SVG2 geometry properties (`rect{width:…}`), column shifts use
  `transform:translateX()` on `<g>` wrappers, and the JES divider uses
  `d:path()`. Being CSS keyed on `html[lang="de"]`, it reverts by itself on a
  switch back to English and needs no hook of its own — which is also what makes
  it work for the CPC diagram, whose SVG is built by JS in English and then
  translated on the DOM.
- **Canvas: `dgFit()`** in the i18n module. CSS cannot set `viewBox`, so this
  swaps it from `data-vb-de` on the four SVGs. It stashes the authored English
  value on the element the first time it runs, so English restores exactly what
  was authored rather than a hardcoded copy. Called from `applyMeta()` (every
  switch) and again on `DOMContentLoaded` — at boot the CPC explorer has not
  injected its `<svg>` yet.
- **Markup:** the JES stages are wrapped in `<g class="st1…st5">` and the LPAR
  columns in `<g class="lp lp1…lp4">`, so one transform moves a whole column —
  box, sub-labels, incoming arrow and phase caption together. The arrow *into* a
  stage lives inside that stage's group, which is what makes the shifts come out
  right with the gaps unchanged.

**No `data-i18n` element's tag or class was touched** — the phase captions and
the CF-links label are wrapped in a `<g>` carrying the class rather than having
one added to the keyed `<text>`. `en.json` records each unit's tag/class, so
adding a class there would have silently desynced the manifest from the HTML.
Verified: all 1082 live units still match `en.json` on tag and class.

### 16.3 `tools/i18n/measure_dg.py` (new)
Renders the guide in Chrome and reports, per diagram label, the room left
between the end of the text and the right edge of its box — the check that says
which boxes need to grow and by how much. `measure_dg.py de|en`.

It measures with `getBoundingClientRect`, i.e. after the CSS width overrides and
group transforms have applied, then divides by the diagram's scale so numbers
read in authored units. **Reading the `x`/`width` attributes instead is the trap**
— they still say 720/116 and everything looks fine. The pass condition is a
right-hand gap no smaller than the label's left inset, so a label that merely
touches its border still counts as too tight.

### 16.4 Verification
- `measure_dg.py de`: **0 of 73 in-box labels tight, 0 past the canvas edge**
  (was 14). `measure_dg.py en`: still 0, all four viewBoxes back at 720, scale
  1.250 — English is untouched.
- `run_verify.sh`: all counts constant across `en→de→en→de→en`,
  `mismatched: []`, German body 203 017, English restores to 166 116 — the same
  figures as §15. No JS errors.
- `check.py` **validation OK**.
- viewBox round-trip asserted over `en→de→en→de`: swaps to the `de` value and
  back to the authored one, four times, no drift.
- CPC explorer still interactive in German: every hotspot selects and shows its
  German detail text.
- Screenshots reviewed in both languages, light and dark.

**Known, unchanged:** below ~1100px the diagrams are governed by `width:100%`
rather than `--dia-max` and shrink without a floor (§12.9 records this and left
it alone). Because the German canvas holds more units in the same rendered box,
German labels there are ~15 % smaller than English — 11.4px vs 13.4px at 1100px,
5.4px vs 6.3px at 390px. Nothing overflows at any width (the scale is uniform, so
fit is width-independent); this is legibility on small screens, and it was
already poor in English. The real fix is the `min-width` + horizontal scroll that
`.svgwrap{overflow:auto}` hints at, for both languages at once.

## 17. Session 9 (2026-08-03) — the German Networking section, `#w-sdflow`

Reported: the widget title read **“Verfolge eine Anfrage in”** (nothing after
“in”), and the status badge **“ARBEIT ANNEHMEN”** sounded wrong. Both were real,
and pulling on them found a cluster: **22 strings** in and around that one widget.
Retranslated with DeepL under a written context, then hand-corrected — 3 unit
overrides, 17 js overrides, 2 strings that had never been translated at all.

### 17.1 The English was broken too
`network-034`'s title was literally `Follow a request in`. Every other widget
title is a complete phrase (`Sysplex failure demo`, `Which network path?`), so
this was a truncation, and the German had faithfully reproduced it. Completed to
**`Follow a request in the sysplex`** — in the HTML *and* in `en.json`, so the
manifest does not drift. English body text 166 116 → **166 128** (+12, exactly
those two words); that is the expected new `run_verify.sh` baseline.

### 17.2 What was actually wrong, by cause
**Wrong sense of an ambiguous word** — DeepL had no way to know the domain:
- `Reach the distributor` → *“Wende dich an den **Vertriebspartner**”* — a sales
  distributor. It is the Sysplex Distributor. → `Den Distributor erreichen`
- `the same one address` → *“die gleiche **Ansprache**”* — a speech. → `dieselbe
  einzige Adresse`
- `Clients still use` → *“**Kunden**”* — paying customers. → `Clients`
- `DOWN` → *“**AB**”*, `Everything down` → *“**Alles nach unten**”*. → `AUSGEFALLEN`,
  `Alles ausgefallen`. `UP` (which had been left English) became `AKTIV` so the
  pill reads as a pair; that pill is shared with the sysplex failure demo in §4,
  which is why both widgets change.

**Glossary over-forcing** — the documented failure mode, now with a real example:
`de_terms.json` maps `the Line` → `die Line` for the z/OS storage term. It fired
inside *through-line* and produced **“Die rote Line”** in `network-023`. The idiom
is *der rote Faden*. Re-running a translation will reintroduce this, which is why
the fix is an override, not an edit to the machine output.

**Bare verb phrases read as imperatives to the reader.** The five flow-step chips
are descriptions of what the system does, but `formality=prefer_less` turned them
into du-commands (*“Löse den Namen auf”*, *“Wähle ein Ziel”*). All five are now
nominal — `Den Namen auflösen`, `Den Distributor erreichen`, `Ein Ziel auswählen`,
`Auf diesem Member ausführen`, `Gemeinsam genutzte Daten` — which is what German
uses for process steps, and it reads as one set.

**Fragments translated separately, then joined.** `dl.py`'s node-by-node fallback
is documented as producing broken grammar; here is what that looks like shipped:

> Verbindungen, die **bereits geöffnet** auf dem ausgefallenen System **ist
> tatsächlich ausgefallen**.

Three text nodes around an `<em>`, each translated alone. Fixed by translating the
**whole sentence** and splitting the German back at the `<em>`. German word order
puts the emphasis later, so `auf dem ausgefallenen System` moves out of the third
node into the first — that is allowed, because the contract is the node *count* and
order, not which node holds which words.

**Never translated.** The `Everything down` callout body was still English. It
only renders when the reader fails all three systems, so nobody had seen it. Two
new keys in `de_js_widgets3.json` (overrides only replace existing keys — a new
string in `de_overrides.json` is reported as a stale key and applied to nothing).

### 17.3 Using DeepL for this
The context string is what fixed the ambiguous words — it says the diagram is
about Sysplex Distributor, that *distributor* is not a sales distributor, that
*address* is an IP address, and that `DOWN`/`ACCEPTING WORK` are status badges.
Worth writing out properly; it did more work than the glossary.

Where DeepL could not help, and the value is hand-written:
- **All-caps input comes back untranslated.** `ACCEPTING WORK` returned verbatim.
  → `NIMMT ARBEIT AN`, a 3rd-person status rather than the bare infinitive it was.
  The caps have to be in the string: `.mono` sets no `text-transform` (unlike
  `.callout .tag`, which uppercases in CSS, so those values stay sentence case).
- **House style.** DeepL offered *“Probier's mal aus: Klick auf …”*; the guide's
  ~28 other widgets use `Ausprobieren:` + the -e imperative (§15.4), so
  `Ausprobieren: Klicke auf eine Stufe …`.
- **Register.** `Choose a target` came back as a reader-imperative even with
  context; made nominal by hand for parallelism with the other four.

Each override records its reason in a new top-level **`_why`** map in
`de_overrides.json` — the file's own header asks for a reason per entry and there
was nowhere to put one. `applyov.py` reads only `units`/`js`/`fixes` and already
skips `_`-prefixed keys, so this is inert.

### 17.4 Verification
- `applyov.py --live`: 94 applied, 0 rejected, 0 stale. `check.py` **validation
  OK**. `inject_dict.py`: ui=1058, js=960 (+2).
- `run_verify.sh`: counts constant across `en→de→en→de→en`, `mismatched: []`,
  German 202 998, English 166 128 both ways. No JS errors.
- `review.py --live`: totals unchanged from before the pass (register 11, term 6,
  fact 5, english 2, glue 1) — nothing new introduced, and `english` did not grow.
- Widget walked in German through all five stages and all four failure states
  (0/1/2/3 systems down), dumping every text node: **no English left**, both
  callout bodies grammatical. Both pills checked in both languages
  (`AKTIV`/`AUSGEFALLEN` vs `UP`/`DOWN`).
- §16's diagram fit re-measured after the dictionary was re-injected: still 0 of
  73 labels tight.

**Left alone, deliberately:** the rest of the section is weaker in places without
being wrong — `Raumheizer` for *space heater*, *panel* → `Fenster` in
`network-016`, `eine CHPID IQD` (English has *an IQD CHPID*), and
`Netzwerk-Hälfte der Geschichte der Verfügbarkeit`. Also noted outside this
section: `Decode a message — and an abend` renders as **„und einen Abend“** — an
*abend* is an abnormal end, not an evening. That one is a genuine mistranslation
and worth a fix, in `ops`.

---

## 18. Session 10 (2026-08-04) — the guide is now 48 routed chapter pages

The one long scroll became a Microsoft-Learn-shaped documentation site:
breadcrumb, a hierarchical left nav, one chapter page at a time, an
"In this article" right rail, and a prev/next pager. **Still one
self-contained file** — no build step, no framework, no external fetch, opens
from `file://`. All §1 hard constraints hold.

### 18.1 The rule that shapes everything

Sections stay **flat direct children of `#content`**. The term auto-linker
selects `#content > section[id]`; nesting leaves inside wrapper `<div>`s would
silently delete all 44 inline term links. So splitting a chapter means
**inserting a `</section><section …>` boundary** at an existing `<h3>` — never
moving or reordering content. `tools/chapterize/split.py` is that transform and
asserts it.

17 sections → **48**. Each carries `data-route`, `data-chapter`, `data-part`.
The 18 `<h3>`s that begin a new leaf were promoted to `<h2>` **in the source**,
which is safe; the "never re-tag" rule applies to *runtime* replacement, which
orphans an entry in the cached `unitEls` array.

### 18.2 Where the code lives

| Piece | Location |
|---|---|
| `html.routed` set before first paint, + watchdog | head init script (~line 22) |
| Routed layout CSS | one block after the `nav.toc` rules, plus three `@media` overrides appended last |
| Router + nav/crumb/rail/pager builders | **one IIFE between the core engine and the German dictionary** |
| Route-aware search `go()` | core engine |
| Route-aware term jump | term auto-linker's click handler |
| `rebuildNav()` hook + second `sweep` | i18n `setLang()` |

**The router's position is load-bearing.** It must be *after* the core engine
(needs `window.IBMZ`) and *before* the i18n engine (`indexUnits()` snapshots
`[data-i18n]` exactly once and is not re-runnable).

### 18.3 Two-stage boot

Label text depends on the language, so:

1. **At parse time** — read the route table from the DOM, assign heading ids,
   reveal the active leaf. No text involved, so it cannot flash English.
2. **At `DOMContentLoaded`** — build the nav chrome. By then the i18n engine has
   run `applyUnits()` synchronously, so every heading is already in the right
   language and the chrome just *reads* it.

`html.routed` is added in the **head** script so the stylesheet hides the other
47 chapters before first paint. Because that risks a blank page if anything
downstream throws, the head script also arms a watchdog: if the router has not
set `data-router-ok` by `DOMContentLoaded`, the class is removed and the page
degrades to the full scroll. With JS off the class is never added at all.

### 18.4 Why almost no new dictionary entries were needed

Nav labels, breadcrumbs, rail entries and pager titles are **read from the live
`<h2>`/`<h3>` text**, which `applyUnits()` has already translated. `setLang()`
calls `IBMZ.rebuildNav()` and the whole nav re-reads itself in the new language.
Part labels come from the three existing `.part-rule` elements (`doc-005/6/7`).

Only 14 chrome strings + 14 chapter intros needed German. **Note `lookup()`
never consults `ui`** — so a JS-built label cannot be translated through a
`data-i18n` key; it must either be copied from an already-translated element (as
here) or have a `js`/`rx` entry.

**Two traps this exposed.**

1. **`setLang` order.** It disconnects the MutationObserver and runs
   `sweep(D.body)` *before* the `rebuildNav()` hook, so every node the rebuild
   creates would stay English. `setLang` therefore sweeps **a second time** after
   `rebuildNav()`; `__i18n`/`__en` make the repeat pass idempotent. If you add
   more JS-built chrome, it is covered by that second sweep — don't move it.
2. **Rail anchors must be language-stable.** Heading ids are
   `'h-' + heading.getAttribute('data-i18n')`, never a slug of the visible text —
   a slug would differ in German and break every rail link on a switch. Setting
   `id` fires no observer record (`id` is not in `attributeFilter`).

### 18.5 Progress compatibility

`IBMZ.quiz` now keys completion on `section.dataset.chapter || section.id`. A
quiz lives in its own `#<chapter>-check` leaf, but `localStorage['ibmz-progress']`
still uses the original 14 chapter ids, so progress saved by earlier versions of
the page keeps working. **Don't change this key.**

### 18.6 Deep links and back-compat

Hash-only routing — **no `pushState`**, which can throw `SecurityError` on
`file://`. Resolution order: `#/slug` → a `data-route` → otherwise
`getElementById(hash).closest('#content > section[data-route]')` → else Home.
That last fallback is what makes the 17 legacy targets, the ~184 runtime `g-*`
glossary ids and every widget-injected id land on the right page without a
hard-coded table. Note `id="ah"` is an SVG `<marker>`, not navigable.

### 18.7 `zSlide` guard

`zSlide` measures `el.scrollHeight`, which is **0** under a `display:none`
ancestor, so an animated open would run 0→0 and leave a `.deeper` body collapsed.
An `if(!el.offsetParent)` guard now jumps to the final state. Unreachable today
(all callers are gesture-driven) but reachable the moment anything pre-opens a
collapsible in a leaf that has not been shown.

### 18.8 Never delete these ids

`#toc`, `#navtoggle`, `#scrim`, `#themebtn`, `#progress`, `#search`,
`#search-results`. `paintTheme()` has no null guard, so a missing id throws
before `window.IBMZ` is assigned — which takes all 21 widget scripts with it.

### 18.9 Tooling (`tools/chapterize/`)

| File | Does |
|---|---|
| `split.py` | the section-boundary transform; refuses to run twice; asserts `data-i18n` count, section balance, 48 unique routes, no control bytes |
| `add_de.py` | appends the chrome German to `IBMZ_DE`; idempotent. `json.dumps(..., ensure_ascii=False)` reproduces the dictionary line byte-for-byte — **never `sort_keys`** |
| `add_learn_lists.py` | the 14 "What you'll learn" blocks, EN + DE, with a bullet-count assertion |
| `fix_stale_copy.py` | the three strings the restructure falsified |
| `run_routecheck.sh` + `route_check.js` | 36-check functional harness: routing, crumbs, rail, pager, legacy anchors, quiz keys, language switch, filter |

### 18.10 Verification

- `node --check` on all inline scripts: **26 / 0 errors**; 0 control bytes.
- `tools/chapterize/run_routecheck.sh`: **36 / 36**.
- `tools/i18n/run_verify.sh`: `zref` 44, `zdef` 44, `zpop` 1, `mismatched: []`,
  and `#content` textContent restores **byte-exact** across `en→de→en→de→en`.

> That byte-exact restore is the most valuable single check in the repo — it
> caught a duplicate `.chapter-meta` accumulating on the home page (the hero's
> `<h1>` sits inside `.hero-copy`, so a `':scope >'` cleanup missed it) that
> nothing else would have noticed. Run it after any chrome change.

### 18.11 Still open

- The home page is still the old hero. It was going to be rebuilt as three
  learning-path cards (one per part) with chapter counts and a "Start here" CTA.
- The rail lists `h3` + `h4` when a page has fewer than two `h3`s; it does not
  nest them.
- The nav filter matches leaf titles and chapter names, not body text.

### 18.12 Follow-up (2026-08-04) — nav animation + hero repair

**The left nav now animates.** Expanding or collapsing a chapter uses the same
`window.zSlide` height+opacity accordion as the "Go deeper" blocks, via a
`setOpen(li, open, animate)` helper in the router:

- Opening sets `data-open="true"` first (the CSS hides the list on `"false"`, so
  it must be displayed before there is anything to animate), then slides.
- Closing slides first and only sets `data-open="false"` in the completion
  callback — the reverse order would hide the list instantly and animate nothing.
- `window.zSlide` is defined in a **later** script block, so it is resolved at
  click time, never captured at router parse time.
- Two cases deliberately do *not* animate: the very first paint (`firstPaint`
  flag — an accordion unfolding during load reads as a glitch), and the nav
  filter's bulk expand (one keystroke would otherwise fire ~14 slides at once).
- `clearSlide()` wipes any inline height/opacity a cancelled slide left behind.

**The hero was broken by this session's own CSS, and is fixed.**
`html.routed #content > section.is-active` set `display:block`, which
out-specified `#hero{display:grid}` and silently collapsed the hero into one
column — pushing the photo under the intro and the live ticker below the fold,
with a wide empty gutter on the right. Two fixes:

1. The hide rule is now `section[data-route]:not(.is-active){display:none}` and
   the active-leaf rule **never sets `display`**, so a section keeps whatever
   layout its own rules give it. *Do not reintroduce `display` there.*
2. The hero split is now **flex-wrap, not a viewport media query**. The old
   `@media (min-width:1180px)` no longer described anything useful: the content
   column is flanked by a 270px nav and a 260px rail, so at a 1180px window the
   column is only ~650px and the h1 got 330px. `#hero > .hero-copy{flex:1 1 400px}`
   measures the real space instead, and the photo drops below the copy exactly
   when the copy can no longer hold 400px.

Also: `figure.shot.hero-shot img` went `4/5` → `5/7`. Because `object-fit` is
`cover`, a narrower box crops more of the source render's empty margins, so the
machine appears larger *without* being upscaled, and the figure is ~50px shorter,
which lifts the ticker further up the first screen. The `<h1>` measure went
`16ch` → `19ch`. The landing page no longer gets a meta line ("1 min read" on a
home page is noise) — that is a `rec.route === ROUTES[0]` early return in
`buildMeta`.

`run_routecheck.sh` grew to **53 checks**, including the animation
(`kids._slide.playState === 'running'` on both directions, `overflow:hidden`
during, styles cleaned up after), that the photo sits beside the intro rather
than under it, and that `#tick` is above the fold.

### 18.13 Follow-up (2026-08-05) — nav hover, rail scroll-spy, reading measure

**Nav rows.** Two faults, both visible as one ugly artefact:

1. Only the `<a>` carried the hover background, so the 22px chevron sat *outside*
   the pill and the row looked broken. The hover surface is now `.nt-row`; the
   chevron and link paint no background of their own.
2. **A specificity trap.** `.navtree ol{padding:0}` is (0,0,1,1) and
   `.nt-kids{padding-left:22px}` is (0,0,1,0), so the sub-list was **never
   indented, at any source order** — a selected child's pill started further LEFT
   than its parent's row, which read as inverted hierarchy. The selector is now
   `.navtree ol.nt-kids`. If you add nav levels, out-specify `.navtree ol`.

**Rail scroll-spy.** Clicking an "In this article" entry scrolled the text but
never lit the entry. Three causes, all fixed:

- `h2`/`h3`/`h4` had **no `scroll-margin-top`** (only `section` did), so
  `scrollIntoView` parked the heading at y=0 — under the sticky header *and*
  above the observer's band. They now carry `calc(var(--hdr) + 24px)`.
- The band was a fixed `-20% 0px -70%`; the top edge sat *below* where a clicked
  heading lands. It is now computed from the measured `--hdr`.
- A click now marks its entry immediately rather than waiting for the observer —
  the last heading on a page may never enter the band at all, because there is
  nothing below it left to scroll.

**Reading measure.** The complaint was "the text is small because the rail takes
space". The rail does not affect type size — prose is capped by `--measure` — but
the *ratio* was wrong: a 1600px shell around a ~660px text column left the text
looking lost, especially past 1900px. Changed:

| | was | now |
|---|---|---|
| `--shell-max` | 1600px | **1400px** — sized to hug its contents, not the window |
| `--rail-w` | 260px | 240px |
| `body font-size` | 17px | **18px** |
| `main` padding | `clamp(16px,4vw,64px)` | `clamp(16px,3vw,44px)` |
| `--measure` | 70ch | **66ch** |

> The `--measure` change is the non-obvious one. `ch` scales with font-size, and
> **IBM Plex is not installed on most machines**, so `ch` resolves against the
> system fallback (~0.6em on macOS) — 70ch at 18px measured **756px**, well past a
> comfortable line. 66ch holds the physical measure near where it was (713px)
> while putting *fewer* characters on each line. If you change the base size
> again, re-measure; do not assume `ch` is 0.5em.

The rail was kept. It is the strongest in-page orientation signal, it already
auto-hides below two headings, and the space it costs was not what made the text
feel small. `run_routecheck.sh` is now **64 checks**, including the parent/child
indent ordering, the chevron being inside the hover surface, click-to-current on
the rail, that a clicked heading clears the header, and that the prose measure
stays between 640 and 740px.

### 18.14 Follow-up (2026-08-05) — nav rhythm, sidebar position, duplicate title

**Nav vertical rhythm.** `.navtree li{margin:0}` left a chapter row flush against
its first child, so the two pills read as one broken block. Added
`.navtree li + li{margin-top:2px}` and `margin:5px 0 9px` on `ol.nt-kids`.
Asserted in the harness by measuring the actual gap between the parent row's
bottom and the first leaf's top, rather than by trusting the declaration.

**The sidebar is flush left again.** Capping `.wrap` at `--shell-max` and
centring it left the sidebar floating mid-window with a wide empty band to its
left. The fix is to **cap the reading column, not the shell**:

```css
html.routed .wrap{grid-template-columns:var(--sidebar-w) minmax(0,1fr) var(--rail-w)}
html.routed main{max-width:var(--content-max);margin-inline:auto}   /* 1000px */
```

`--shell-max` is gone; `--content-max` replaces it. Rails now sit on the viewport
edges and only the content is centred — which also lands the text at the optical
centre of the window, because the two rails are near-equal widths (240/270).
The harness asserts `#toc` left ≈ 0 and `#rail` right ≈ 0.

**Chapter 2 no longer repeats its own name.** `section#language` had
`data-sec="Speak the language"` *and* `<h2>Speak the language</h2>`, so the nav
showed the same string as chapter and as its first page. The chapter name is
unchanged (it is what the nav, TOC and breadcrumb show); the **page title**
became:

| | English | German |
|---|---|---|
| `language-003` | *Same ideas, different words* | *Gleiche Konzepte, andere Begriffe* |

Chosen to match the declarative rhythm of the other page titles ("One machine,
pretending to be many", "Four operating systems, four jobs") and to state the
chapter's actual thesis, which its own lede already makes. It was the **only**
such collision — all 13 other chapters already had distinct page titles — and the
harness now fails if any chapter ever shares a label with one of its own pages.

`run_routecheck.sh` is now **69 checks**.

### 18.15 Follow-up (2026-08-05) — "Knowledge check" renamed to "Quiz"

User's call, and it also restores consistency: the page's original copy already
said *"each section ends with a short quiz"*, so "Knowledge check" had been the
odd word out since §18 introduced it.

Renamed in **13 page titles** plus the two prose strings that referred to it
(`hero-010`, `toc-022`) in both languages.

The nice part: **"Quiz" is the same word in German** (*das Quiz*), so the
`IBMZ_DE.js` entry was **deleted rather than changed**. `lookup()` returning the
input unchanged makes `doText` skip the node, so an identity mapping would be
dead weight. Two German strings needed gender agreement fixing along the way,
because *Wissensüberprüfung* is feminine and *Quiz* is neuter:

- `hero-010` — *eine* Wissensüberprüfung → *ein* Quiz
- `toc-022` — *die dazugehörige* Wissensüberprüfung → *das dazugehörige* Quiz,
  and *hat daher keine* → *hat daher keins*

`tools/chapterize/split.py` (which emits the title) and `add_de.py` (which no
longer adds the entry) were both updated, so re-running them from pristine still
reproduces the current file.

---

## 19. Session 6 (2026-08-14) — review pass: theme switch, correctness, a11y, mobile

A full review of the guide (design, comprehensibility, factual accuracy) followed
by fixes. Everything below is in the working copy and verified in headless Chrome
across 48 routes × {390, 820, 1440}px × {EN, DE} with zero JS errors and zero
layout overflow.

### 19.1 The theme switch was fighting itself

The reported symptom was "the light/dark toggle does not work properly". Two real
bugs, one of them reproducible:

1. **Stale timers re-applied an old theme.** The handler wrote `data-theme` inside
   the View-Transition callback and then set a 400 ms `setTimeout` "safety net"
   that re-asserted its captured `next` value. Two quick clicks left two such
   timers, which fired 400 ms later and flipped the page twice more. Measured,
   before: `0:dark → 35:light → 76:dark → 407:light → 465:dark`.
2. **No re-entrancy guard**, so a second click during the 750 ms reveal started a
   competing transition whose rejection handler then wrote a stale value.

Rewritten (`toggleTheme`) so that:

- the theme is written exactly once per click, and **nothing ever re-asserts a
  captured value** — a skipped transition still runs its update callback, so the
  only failure mode left is `startViewTransition` throwing, handled by `try/catch`;
- one reveal runs at a time, and a click during it is **queued** (`queued` flips
  per extra click) so N clicks always net N toggles instead of being dropped;
- the reveal is 450 ms, not 750 ms;
- `::view-transition-old/new(root)` get explicit `z-index` — without it the clip
  circle depends on default paint order.

Two things the switch did not do before and now does:

- **`aria-pressed` + a state-aware label** ("Switch to the dark theme" /
  "Switch to the light theme"), and the icon now shows the theme you would *get*
  (sun in dark mode), which is the convention every other toggle uses. The label
  is generated, so it cannot carry `data-i18a`; `applyMeta()` feeds it translated
  strings through `W.IBMZ_THEME_LABELS` instead (`theme-tolight` / `theme-todark`).
- **Follows the OS** via a `prefers-color-scheme` listener *while no explicit
  choice is stored*, and stops following the moment the reader presses the button.
  Absent `localStorage['ibmz-theme']` now means "auto" rather than "not yet read".

### 19.2 Factual corrections

| What | Was | Now |
|---|---|---|
| Dataset-name validator | rejected `-` | hyphen allowed after the first character (it is legal in a qualifier). A quiz claims the builder "enforces exactly these rules", so this mattered twice. |
| LPAR ceiling | "up to 85" unqualified | 85 on multi-frame ME1, **40 on the 9176 models** (also 3 CSS vs 6). New `hardware-022b` paragraph + spec-table scoping. |
| Sample JCL | no `RECFM` | `RECFM=FB` added with its own `data-explain` — the Datasets page had just taught that attribute. |
| SAP count | "up to 24 standard SAPs" | scales with the machine; IBM documents **10** on a two-drawer z17. Could not source 24. |
| `ADDI` | presented as what Bob PP4Z bundles | **Z Understand** (ADDI is the older, separately-sold name; kept in the glossary + a new `Z Understand` entry). |
| EBCDIC `^` | `0x5F` (that is CP1047, and CP037 `0x5F` is `¬`) | `0xB0`, and `¬` added at `0x5F`. |
| 16 TB per LPAR | unqualified | needs z/OS 2.5+; 2.4 stops at 4 TB. |
| z/OS UNIX | "fully POSIX-certified" | branded UNIX (X/Open UNIX 95). |
| Secure Execution | "isolates a workload" | **IBM Secure Execution for Linux**, isolates a Linux guest. |
| PDS analogy | `.zip/.ar` | `.zip`/`.tar`. |
| "the dozen terms" | 12 | 17 (that is how many cards there are). |
| ISPF emulator | option 8 missing | `8 LM Facility` added and accepted. |

**Verified as already correct** against IBM Documentation and SG24-8579/8580 while
checking the above, so do not "fix" these: 64 TB system memory (14 TB/drawer),
82 cores / 18 TB on ME2, 68 cores / 16 TB on z16 A02 (which makes the 20 %/12 %
claim right), Telum II specs, cache figures, Spyre (32 cores / 128 GB / 300+ TOPS
/ ensembles of 8), z/OS 2.4–3.2 support, and the 1 ms-per-100 km fibre rule.

### 19.3 Honesty about time

The hero promised **60–90 minutes**. The page's own per-leaf "N min read" figures
sum to **126 minutes** before any of the 27 widgets or 53 quiz questions. Now
"About 3 hours", and the five-minute skim is a twenty-minute skim.

### 19.4 Quizzes now teach on a wrong answer, and keep score

A wrong click said only *"Not quite. Try another answer."*, so the quiz could be
brute-forced and taught nothing on the way. Now:

- a wrong answer links **the pages in that chapter that answer the question**,
  generated from the routed DOM (so it is accurate by construction and picks up
  German headings automatically);
- `q.no[optionIndex]` is supported if you ever want to author per-distractor copy —
  it takes precedence over the generated pointer. **Not populated yet**: writing
  ~150 bespoke distractor notes is a content job, not a code one;
- first-try answers are counted and reported ("3 of 4 right first time"), so the
  chapter tick means something;
- the redundant third heading is gone — pages were showing `Quiz` (h2) +
  `Check yourself · N questions` + `<Chapter> — check yourself` (h4). All 13 call
  sites now pass `null` as the title.

### 19.5 Accessibility

- **The skip link navigated away.** `href="#orientation"` is a *route* under the
  router, so "Skip to content" threw the reader into chapter 1 from every other
  page. Now `#content`, intercepted to focus the current page's heading. Related:
  `resolve()` no longer falls back to Home for a real element that no leaf owns —
  it stays put, which is what any `#footer`-style anchor wants.
- **No `<h1>` on any routed page** (the hero owns the document's only one). Swapping
  the tag would break the i18n engine's positional index, so `markPageHeading()`
  puts `role="heading" aria-level="1"` on the active leaf's `h2` — equivalent in
  the accessibility tree, invisible to CSS and to the translator.

### 19.6 Layout and mobile

- **`main` was sized by its content, not its grid track.** `margin-inline:auto`
  disables a grid item's stretch, so one wide child made `main` fit-content. Fixed
  with an explicit `width:100%`. This is what let a diagram widen the whole reading
  column; worth remembering before adding anything wide.
- **Diagrams are legible on a phone.** Below 640px `.dg` holds a 560px floor and
  `.svgwrap` scrolls, so 13px labels render at ~10px instead of ~6px.
  `markScrollableDiagrams()` flags only the wrappers that actually overflow, adds
  `tabindex="0"` for keyboard scrolling, and the figcaption grows a
  "↔ scroll the diagram sideways" hint (German override supplied — and note CSS
  eats the space after a `\2194` escape, so the literal character is used).
- **`table.data` restacks below 700px** into labelled cards. `labelTables()` stamps
  each cell with its column header; a `<th>` inside `tbody` becomes the card title.
  Re-run from `setLang()`, because the labels are header text.
- **The zIIP bar showed a phantom 8px nub when off** — `padding-left:8px` on a
  `width:0` fill cannot go below padding+border under `border-box`. The inset is a
  `::before` spacer now.
- The specialty-engine and R4HA calculators had their slider read-out orphaned
  below the slider; `.controls` is a grid and `.control.row` keeps value beside
  slider.
- Portrait figures put the image beside its caption instead of a 340px column with
  the caption crushed under it.
- The Sysplex-Distributor flow no longer leaves an arrow pointing at nothing where
  the row wraps (`trimArrows()`, re-run from a `ResizeObserver`).
- The JES lifecycle diagram had **two boxes both labelled `INPUT`**; the first is
  `SUBMIT` now, and the caption says the SDSF names start at INPUT.
- The right-hand outline no longer lists card/tile `h4`s as if they were sections
  (`outlineable()`). A page with fewer than two real subheadings shows no outline,
  which is the file's existing stated policy.
- `N min read` is suppressed on reference and `/check` leaves ("17 min read" on the
  glossary was meaningless).
- Clickable JCL tokens have a standing dotted underline — "click a token" was
  undiscoverable when the only affordance was `:hover`.
- Glossary gained an **A–Z jump bar**, bucketed with the leading `z/` stripped so
  Z does not hold a third of the list.
- Print hid `.quiz .opt` and `button`, which printed questions with no answers;
  the whole `.quiz` is hidden now. All 48 sections still print as one document
  (verified: 104 A4 pages).

### 19.7 Links

`ibm.com/products/software-pricing-zsystems` → **301 to `/products`** (dead) and
the Communications Server deep link silently dropped its `?topic=`. Both replaced
(`/products/z/pricing`, z/OS 3.2 topic). **IBM Z Xplore** was dead in both
directions — `/z/xplore` → `/products/z/xplore` → `/products`; the live page is
`ibm.com/products/z/resources/zxplore`. `products/bob` → `bob.ibm.com`,
`gse.org.uk` → `www.`, `/z/artificial-intelligence` → `/products/...`. All 23
external links return 200 without a redirect chain as of this session.

### 19.8 A note on `tools/i18n/build.py`

It reads `tools/i18n/injected.html`, **which no longer exists**, so it cannot be
re-run as-is — the page itself is the source of truth now. The committed split
dictionaries (`de_ui_*.json`, `de_js_quiz1.json`, `de_rx_extra.json`) were updated
in step with every string changed this session, so the translation record is
accurate even though the generator is historical. `de_ui.json` / `de_js.json` /
`de_rx.json` are gitignored merges — do not hand-edit them.

---

## 20. Session 6b (2026-08-17) — GitHub Pages deployment

### 20.1 It was already deployable; here is the proof and what was missing

Verified by serving the repo over HTTP at a **project-site subpath**
(`/<owner>/<repo>/`, which is what both github.com and github.ibm.com give you)
and driving it in headless Chrome:

- the bare repo URL redirects into the guide, **keeping `?query` and `#hash`** —
  `…/?src=teams#/cost/pricing` lands on the R4HA page;
- all 48 routes resolve, **zero external network requests**, zero failed loads,
  zero page errors;
- `localStorage` (theme, language, quiz progress) works over `http://` as it does
  over `file://`;
- **nothing is root-relative**, which is the usual thing that breaks a project
  site — a `/img/x.png` works at `owner.github.io` and 404s at
  `owner.github.io/repo/`. Confirmed absent, and now enforced (§20.3).

Hash routing is what makes this painless: every chapter is a fragment of one real
file, so there is nothing for Pages to 404 on and **no SPA rewrite rules are
needed**. Do not "improve" this into path-based routing — on Pages it would need a
404 fallback per route and would break the emailable single-file property.

### 20.2 `404.html` (new)

Pages serves this for any missing path under the site. Since the guide is one file,
a 404 means a mistyped or **stale filename**, not a missing chapter — so it:

- echoes the path the reader actually asked for, rather than GitHub's generic page;
- **carries any `#hash` across**, so an old link like `…/guide.html#/hardware/sysplex`
  still gets to Parallel Sysplex;
- **does not auto-redirect.** Deliberate: silently bouncing a 404 hides broken links
  from whoever shared them. One obvious button instead.

Links are written `./ibm-z-basics.html` so it works at a subpath and at a root.

### 20.3 `tools/checks/verify_site.py` (new) — the guard that was missing

The single-file constraint fails *quietly*: a `<script src>` or a web font added
"just for now" still works on the author's machine and only breaks the emailed
copy and the offline read. This asserts, with no network access:

- no external stylesheet / script / font / image / `@import` / CSS `url()`;
- the ibm.com 360° tour still has its click-to-launch button (it must never load on
  arrival);
- no root-relative or `file://` URLs;
- every local link resolves to a file that is actually here;
- every **statically authored** in-page anchor resolves to a real id or route
  (fragments built by JS are skipped — the file contains `href="#/'+route+'"` in
  source form, which is not a link yet);
- `index.html` still has both redirects (JS **and** `<meta refresh>` for no-JS) and
  still preserves `location.search` + `location.hash`;
- balanced `<style>`/`<script>`, no NUL bytes, and the file is nowhere near the
  100 MB Pages per-file limit.

Run it before publishing: `python3 tools/checks/verify_site.py`. Verified it catches
a planted CDN `<script>`, a planted dead anchor, and a planted root-relative image.

### 20.4 Two deploy routes, and why both exist

`.github/workflows/pages.yml` deploys via Actions and publishes **only** the four
site files. `.github/workflows/verify.yml` runs the check on every push/PR and
works on any host.

The reason both routes are documented rather than one: this repo's remote is
**github.ibm.com** (GitHub Enterprise), and Actions-based Pages is not available on
every GHE Server version. "Deploy from a branch" is universal and needs no files
beyond `index.html` + `.nojekyll`, which were already there. Branch deploy also
serves `tools/` (1.8 MB) — checked for credentials, and there are none: `dl.py`
reads `DEEPL_KEY` from the environment. If that still bothers you, use the workflow.

### 20.5 Housekeeping

- `tools/i18n/prev2/` (29 files) and `tools/i18n/__pycache__/` were **tracked**.
  `.gitignore` already excluded `prev/`, so `prev2/` was an oversight. Both are now
  ignored and untracked (`git rm --cached`; the files are still on disk).
- `og:`/`twitter:` title, description and type added to both pages so a link pasted
  into Slack/Teams/Confluence unfurls with a name and summary. `og:url` and
  `og:image` are **deliberately absent** — both need an absolute URL that is unknown
  until the Pages address exists. The README says what to add.
- `theme-color` added for both schemes, so mobile browser chrome matches the page.
- The link job flags two **false positives** every run — `interskill.com` (403 to a
  scripted HEAD) and the IBM Community group URL (302 to its own `/home`). Both are
  fine in a browser; the job is `continue-on-error` for exactly this reason.

---

## 21. Session 6c (2026-08-17) — the theme switch is a crossfade now, not a reveal

**Read this before reinstating anything clever here.** The expanding-circle reveal
is gone. Two attempts at making the View Transitions API behave in Chrome both
failed on the reporter's machine, and the user's call was: *"change the animation to
a simple animation that just switches from dark to lightmode. nothing fancy."*

### 21.1 What the reveal actually did wrong

Worth recording so nobody re-derives it. Neither symptom ("lags", "starts fading
from the top middle, not top right") reproduced in headless Chrome, even at 8× CPU
throttling — both were diagnosed by inspecting the API.

- **A second animation was running the whole time.** §19 silenced `animation` on
  `::view-transition-old(root)` and `-new(root)` but not on the group or the
  image-pair. `document.getAnimations()` mid-transition showed *two*: our clip and
  `-ua-view-transition-group-anim-root` at 250 ms. A live UA cross-fade blurs the
  circle's edge into a soft whole-page fade with no obvious origin.
- **The clip was attached a JS round trip late.** It was created inside
  `vt.ready.then()`, i.e. a microtask *after* the pseudo-element tree existed. In
  that window `::view-transition-new(root)` had `animation:none` and no
  `clip-path`, so it sat fully opaque over the old snapshot: any frame painted then
  shows the new theme instantly across the whole viewport.
- Fixing both (CSS `@keyframes` driven by `--vt-x`/`--vt-y`, all UA animations
  silenced, radius `0 → 150%`) produced a *verifiably* correct animation — frozen
  frames showed a crisp circle centred on the button at 10% and growing outward at
  30% — and the reporter still saw it start from the top middle. At that point the
  effect was not worth more of anyone's time.

The lesson: a root view transition on a 1.4 MB document is a whole-document
snapshot plus a full style invalidation, and how that lands is engine- and
machine-specific in ways that are not worth fighting for a colour change.

### 21.2 What is there now

```css
:root{ --theme-fade:.22s }                       /* the one place the duration lives */
html.theme-anim, html.theme-anim *, ::before, ::after{
  transition: background-color/color/border-color var(--theme-fade) linear !important }
```

and `toggleTheme()` is now: work out the next theme, add `.theme-anim` unless
reduced motion is set, remove it on a timer, write the theme. That is all.

- **No snapshot, no promises, no latch.** The theme is written synchronously on the
  click, so rapid clicking just works — the `switching`/`queued` machinery §19
  needed to stop overlapping transitions is deleted, and with it the whole class of
  bug where an async callback re-applied a stale value.
- Only **three** properties transition. `fill` and `box-shadow` were in the old
  fallback rule; they were the expensive ones and the least visible.
- `--theme-fade` is read back by `fadeMs()` so the class always outlasts the
  transition. Change the duration in the CSS only; do not add a second constant.
- Reduced motion is handled twice on purpose: the handler does not add the class,
  and the CSS zeroes the transition anyway.

### 21.3 Measured

`theme applied in` = click → first painted frame with the new palette:

| CPU throttle | theme applied | frames during fade | worst frame gap |
|---|---|---|---|
| 1× | 8.9 ms | 60 | 16.5 ms |
| 4× | 10.4 ms | 25 | 48 ms |
| 10× | 26 ms | 18 | 120 ms |
| 20× | 72 ms | 3 | 293 ms |

The switch itself is immediate at every level; only the *smoothness* of the fade
degrades, toward an instant switch. That is the right failure mode — a crossfade
can look less smooth, but unlike the reveal it cannot look *wrong*.

About 362 colour transitions run on a typical page, which is the honest cost of
fading a whole document. Narrowing further would mean dropping `border-color`, and
this design leans on hairline borders — they would snap while backgrounds faded,
which looks worse than mild choppiness.

### 21.4 Unaffected

Everything else about the switch from §19 stands and was re-verified: OS-following
while no explicit choice is stored (and stopping once there is one), `aria-pressed`
plus a state-aware label, the icon showing the theme you would *get*, and the German
label fed in through `IBMZ_THEME_LABELS`.

---

## 22. Session 7 (2026-12-07) — product-currency review (December 2026)

Every product claim was re-checked against IBM announcement letters and withdrawal
notices (product-knowledge MCP, `sales_announcements_multi_blue` and others). The
edits were made EN + DE together, through a count-checked string replacer, never
by regenerating from `tools/i18n/*.json`, because those sources are **out of sync**
with the inline `IBMZ_DE` dictionary. Treat the HTML as the source of truth until
someone re-harvests them.

### 22.1 What changed

| Area | Old | Now | Basis |
|---|---|---|---|
| Hardware OS row | older z/OS / z/VM levels | z/OS 3.2 / 3.1 (2.5 / 2.4 extended support) · z/VM 7.5 / 7.4 / 7.3 | z17 support matrix |
| Hardware I/O row, CPC widget | OSA / RoCE Express | **Network Express** (OSA + RoCE on one card), OSA-Express7S 1.2 carry-forward, no RoCE Express on z17 | z17 announcement |
| Virtual L4 cache | ~2.88 GB | ~2.8 GB | SG24-8580 |
| Security (security-044, glossary-185) | zSecure Admin / Alert / Adapters for SIEM, Threat Detection for z/OS | **zSecure Access** and **zSecure Detection** | withdrawal 2 Nov 2026 (AD26-0381, AD25-1343) |
| Security (security-045) | Z Security and Compliance Center as current | withdrawn March 2026, support ends September 2027 | withdrawal notice |
| Ops / AI (ops-050, ai-032) | IBM Z Operational Log and Data Analytics | **IBM Z Observability Connect** (absorbed ZOLDA, 2026) | 5698-3A1 |
| AI (ai-031, lens "AI for Z", glossary-014) | IBM Z Anomaly Analytics | **IBM Concert for Z** (Anomaly Analytics withdrawn from marketing in Sep 2025) | 5698-OPE |
| AI (ai-022, glossary-164, next-025, lens "with") | watsonx Assistant for Z "runs Granite on Spyre" | v4.0: skill-based agentic; inferencing on Spyre (via AI Optimizer), on-prem GPU or cloud | 5900-BCK 4.0 |
| AI (ai-020) | "Orderable on z17" | Spyre GA since October 2025 | Spyre GA letter |
| AI (ai-044, glossary-168) | WMLz | MLz / Machine Learning for IBM z/OS (3.3 GA Dec 2026, AD26-0521) | AD26-0521 |
| Batch (ops, glossary-094) | IBM Workload Scheduler for z/OS | **IBM Z Workload Scheduler** (former name kept) | 10.2 announcement |
| Sources | "Last reviewed July 2026" | December 2026, with a currency note listing the letters above | — |

Checked and left alone because they are still current: the Spyre figures (32 cores,
128 GB, 300+ TOPS, clusters of 8 ≈ 1 TB), AI Optimizer for IBM Z and LinuxONE,
Db2 AI for z/OS (1.6), the IBM Bob Premium Package for Z (3.0 ordering, plus an
on-prem option), IDz / IDzEE, Wazi as a Service, ZD&T, DBB, Zowe, z/OS Connect,
OMEGAMON, System Automation, NetView, Z Xplore, and the 450B-inferences/day claim.

### 22.2 Traps hit

- In `js` strings the German dictionary uses a **real NBSP (U+00A0)**, while `ui`
  strings use `&nbsp;`. A replacement that types a plain space will match 0 times.
- When an English widget string changes, its German `js` key must change
  **byte-for-byte** with it, or the widget silently falls back to English. The
  examples here are the lens "for" text and "IBM Concert for Z".

### 22.3 Verified

`verify_site.py` passed, `run_verify.sh` reported 1101 units and `mismatched units: []`,
the route check passed, all inline scripts pass `node --check`, there are 0 NUL/control
characters, `_blank` = `noopener` = 37, and every trap grep is 0.

### 22.4 Next review

Watch for: z/OS 3.3, Concert for Z / Observability Connect releases, a watsonx
Assistant for Z 4.x successor, MLz 3.2 end of support, and the next IBM Z
generation (the last to support HCD, HMC Classic and DPM).

## 23. Session 8: in-depth currency review (7 Dec 2026)

Changes (EN + DE):
- Development tools (dev-028): removed the deprecated Wazi for Dev Spaces; added IBM Developer for z/OS on VS Code. Glossary (glossary-165): Wazi as a Service / Wazi Deploy.
- SCM vendors (dev-036, glossary-093): ChangeMan ZMF listed as Rocket Software (ownership from prior knowledge, NOT confirmed via MCP; re-check). ISPW is now sold as BMC AMI DevX Code Pipeline.
- ADDI note: still sold separately, with a trade-up path into the IBM Bob package.
- CPC drawer tooltip: was "16 TB per drawer, 4 × 16 = 64 TB". Now says 16 TB installed, up to 14 TB customer memory per drawer, 64 TB system max (SG24-8579 §2.5), which matches spec table hardware-188.
- Market statistic (orientation-017, sources-015): replaced "68 for 6" as the headline with IBM's current Think wording (ibm.com/think/topics/mainframe): >70% of transactional workloads, <10% of total IT spend, and 43 of the top 50 banks / 8 of the top 10 payment companies. "68 for 6" is kept as the older version. ~30B transactions/day was kept (no current confirmation, but it is already marked directional).

Confirmed current (no change): z/OS 3.2/3.1 with 2.5 (EoS 2026-09-30) and 2.4 on extended support only; z/VM 7.3 EoS 2027-04-30; Crypto Express8S (no CEX9S); CFCC 26; z17 ME1/ME2 specs; Spyre specs; z17 I/O cards; VSEn 6.3.1+/6.4 on z17; IBM Z MFA 2.4; MLz 3.3, IDAA 8.1, Db2ZAI 1.6, DVM 1.2, watsonx Assistant for Z 4.0, AI Optimizer 3.1, Concert for Z 1.1.2, Z Observability Connect 7.1.1, IZWS 10.2, ZD&T 14, zSecure Detection 3.2; WCA4Z 1.x EoS 30 Sep 2027.

All validations passed (verify_site, i18n verify, routecheck, node --check, NUL scan, 51/51 _blank/noopener).

## 24. Session 9 (7 Dec 2026): glossary review

The glossary was checked term by term against the product-knowledge MCP, and colleague feedback was applied. All changes are in EN and DE. The list now has 186 rows.

- **WMLz → MLz.** The product's current name is *Machine Learning for IBM z/OS*, abbreviated MLz.
  - The row now has the dt "MLz" and is moved alphabetically (MLC → MLz → MQ).
  - The old name, Watson Machine Learning for z/OS (WMLz), is kept in the definition as "formerly".
  - The supported frameworks list now names SnapML instead of Spark, matching MLz 3.2 docs.
- **ALNSCORE:** the glossary row is removed (feedback: too deep for a beginner glossary), along with its DE key `glossary-016`. It is still mentioned in the AI chapter prose (ai-044).
- **DVM:** the dt is now "Data Virtualization Manager (DVM)". The definition begins "Often called DVM", says Db2 for z/OS itself can query the virtual tables, and the DE imperative is fixed.
- **New: SQL Data Insights / SQL DI Pro** (`glossary-147a`, after Spyre).
  - SQL DI is built into Db2 13 for z/OS (AI_SIMILARITY and related functions).
  - SQL DI Pro (1.1.1) is a separate product that adds semantic analysis over structured data and unstructured text.
- **New: Db2 LUW** (`glossary-048a`, after Db2 for z/OS).
  - Db2 for Linux, UNIX and Windows, release 12.1. It is a separate code base from Db2 for z/OS and also runs on Linux on Z and LinuxONE.
  - The Db2 (for z/OS) row now points to it.
- **AI for Z / AI on Z:** both rows are kept. They are two distinct IBM terms, not a duplicate: AI *for* Z is AI that helps run the platform; AI *on* Z is running your own models on the platform. Each definition now states the contrast. The DE text for AI on Z was imperative ("Führe …") and is fixed.
- **IWS → "IWS / ZWS":** IBM docs abbreviate IBM Z Workload Scheduler as ZWS, formerly IWS, earlier TWS and OPC. The dt keeps IWS first so the row stays under I.
- **LinuxONE:** the z17-generation model list now includes LinuxONE 5 Express.
- **New keys use a suffix** (048a, 147a), following the `glossary-186b` precedent. All checks pass: verify_site, i18n roundtrip (0 mismatches), routecheck, node --check, and 51/51 `_blank`/`noopener`.
- **New: OCP / OpenShift** (`glossary-111a`, between NNPA and ODM). This is Red Hat OpenShift Container Platform on IBM Z and LinuxONE: s390x, running on IFLs in LPARs or under z/VM or KVM. Red Hat docs for OCP 5.0 cover installation on IBM Z and LinuxONE. The glossary now has 187 rows.
- **New product: IBM Z Database Assistant** (5698-AUR). It is added in three places, EN and DE:
  - an AI-for-Z bullet `ai-030a`, after Db2 AI for z/OS;
  - a glossary row `glossary-078a`, after IBM i, which brings the glossary to 188 rows;
  - a link in Where to go next `next-025a`, to ibm.com/products/ibm-z-database-assistant.
- **Database Assistant sources** (product-knowledge MCP):
  - The 1.1 announcement (82215) and the 1.2 announcement (82995, planned availability 6 Nov 2026).
  - The 1.1 and 1.2 docs (SSUVRQ) and the solution brief.
  - Facts used: it targets Db2 for z/OS and IMS DBAs. It has a dashboard for health, SQL tuning (top-N SQL, index and access-path advice), deadlock, timeout and blocked-DDL diagnosis, and a natural-language chat. Its agentic functions need watsonx Assistant for Z. In 1.2, agents reach the Db2 and IMS Administration Tools through MCP servers.
- The `_blank`/`noopener` count is now **53/53**: the one new link appears in EN and in the DE dict.
- **IDAA (feedback):** the dt is now "Db2 Analytics Accelerator (IDAA)", so the abbreviation is visible in the term itself. The definition takes the colleague's points and the ibm.com product page wording: a high-performance engine tightly integrated with Db2 for z/OS, which routes complex analytical SQL to it with no application changes. Today it is deployed in its own SSC LPAR on IFLs of IBM Z or LinuxONE (daafz 8.1 docs: "Db2 Analytics Accelerator on Z"). The row stays under D, next to the other Db2 entries, instead of moving to I.
- **watsonx Assistant for Z 4.0** (product-knowledge MCP sources: announcement 83167, released 6 Nov 2026; waz 4.0.0 docs "What's new", "System requirements" and "Planning to install"):
  - The guide used to say the assistant's models "run on z17 itself, on Spyre". That was misleading, and it has been rewritten in `ai-022`, `glossary-164`, `next-025` and the LENS `'with'` card. The Spyre card text `ai-019` no longer names the assistant as its example.
  - New facts in the guide:
    - It is built on the Agent Skills standard: a deep agent plans the work, then orchestrates prebuilt IBM Z skills and custom skills.
    - Actions run only with user approval.
    - Knowledge Transformer is now GA.
    - **The LLMs need GPUs:** an x86 inference server with 2× NVIDIA H100 or H200, or self-managed cloud GPUs.
    - It installs on x86 or in a RHEL 9 LPAR on a z16 or z17. GPU inferencing is not available on s390x, so an install on Z is a hybrid deployment.
    - Spyre, served via the AI Optimizer, is optional and used only by the z/OS agents.
  - The DE js keys for the LENS strings were re-keyed byte-exact. The old key `(on Spyre) to help teams operate…` is now unused and harmless.
- **AI on Z vs AI for Z, and the placement of watsonx Assistant for Z** (user feedback):
  - The "AI for Z" intro (`ai-027`/`ai-028`) now states the contrast explicitly. AI *on* Z means your own models run on the mainframe and score business data. AI *for* Z means the mainframe is what the AI works on, wherever the models run. The old wording read like AI on Z.
  - The long watsonx Assistant for Z paragraph `ai-022` was removed in EN and DE. It now appears as a short AI-for-Z bullet, `ai-029a`, placed after IBM Bob as its operations counterpart. This follows IBM's own positioning: Bob covers developers, watsonx Assistant for Z covers operations and business users.
  - Glossary "AI for Z" (`glossary-014`) now lists watsonx Assistant for Z.
  - The LENS changes:
    - The `'for'` card names the assistant.
    - The `'with'` card only covers watsonx.ai and watsonx.data. Its note explains that the assistant carries the watsonx name but belongs under AI for Z.
    - New DE js keys were added for the new LENS text segments.
