# Handover — `ibm-z-basics.html` (interactive IBM Z beginner's guide)

**For:** the next AI agent (or human) picking up this work.
**Status:** ✅ Complete and validated. Single HTML file; Session 2 added embedded z17 photos, an **AI on Z** section, and one opt-in external embed (IBM's z17 360° tour).
**Deliverable (current working copy):** `/Users/maximilianrautland/Downloads/new_to_z_html/ibm-z-basics.html` (~378 KB).
**Original plan file:** `/Users/maximilianrautland/.claude/plans/task-build-a-curried-dongarra.md`
**Date built:** 2026-07-28. **Last updated:** 2026-07-28 (Session 2).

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
