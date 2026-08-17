# New to Z — a playable guide to the mainframe

An interactive, self-contained onboarding guide for people with **zero mainframe background** — new hires, distributed/cloud engineers, and students. After going through it, a reader should understand what an IBM Z mainframe is, why it exists, how the hardware and software stack fits together, be able to hold a conversation using the right terms, and know where to learn more.

The whole guide is **one HTML file** with hand-built, interactive widgets — it's meant to feel *playable*, not like a PDF in a browser.

## Quick start

Open [`ibm-z-basics.html`](ibm-z-basics.html) in any modern web browser. That's it.

- No build step, no install, no server.
- Works directly from `file://` (double-click the file, or drag it into a browser tab).
- Self-contained and offline — safe to email or share as a single file.

## Put it online (GitHub Pages)

There is no build step — the branch content *is* the site. Pick **one** of the two
routes below; you do not need both.

### A. Deploy from a branch — simplest, works everywhere

1. Commit and push to `main`.
2. In the repo, go to **Settings → Pages**.
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
4. Choose **Branch: `main`**, **Folder: `/ (root)`**, then **Save**.
5. Wait ~1 minute and open the URL shown on that same screen (that URL is
   authoritative). Typical patterns:
   - public **github.com**: `https://<user>.github.io/<repo>/`
   - this repo's host, IBM's internal **github.ibm.com** (GitHub Enterprise):
     `https://pages.github.ibm.com/<user>/<repo>/` — e.g.
     `https://pages.github.ibm.com/Maximilian-Rautland/new-to-z-guide/`

This publishes the whole repo, so `tools/` is served too. Harmless — nothing links
to it and it holds no secrets — but if that bothers you, use route B.
If you take this route you can delete `.github/workflows/pages.yml`.

### B. Deploy with the included workflow — publishes only the site files

Set **Settings → Pages → Source** to **GitHub Actions**. Then
[`.github/workflows/pages.yml`](.github/workflows/pages.yml) runs on every push to
`main` that touches the site, checks the file, and publishes just
`index.html`, `ibm-z-basics.html`, `404.html` and `.nojekyll`.

Needs Actions-based Pages, which github.com has and **older GitHub Enterprise
Server versions may not** — if the "GitHub Actions" option is missing under
Settings → Pages, use route A.

> On GitHub Enterprise (github.ibm.com), Pages must be enabled for the
> instance/org by an admin. If there is no **Pages** entry under Settings at all,
> ask your GitHub Enterprise admin. Everything else is identical to public GitHub.

### How it works

- [`index.html`](index.html) at the root redirects to
  [`ibm-z-basics.html`](ibm-z-basics.html), **preserving `?query` and `#hash`**, so
  the bare Pages URL opens the guide and a shared deep link such as
  `…/?utm=mail#/security/encryption` still lands on the right chapter. The guide
  keeps its own filename so it stays a single, emailable file.
- [`404.html`](404.html) catches mistyped or stale addresses. It does **not**
  auto-redirect (that would hide broken links from whoever shared them) — it says
  where you ended up and offers one button into the guide, carrying any `#chapter`
  across.
- [`.nojekyll`](.nojekyll) tells Pages to serve the files as-is (skip the Jekyll build).
- Navigation is a **hash** router, so every chapter is a fragment of one real file.
  There is nothing for Pages to 404 on, and no SPA rewrite rules are needed.
- **Nothing is root-relative**, so the site works identically at a user-site root
  and at a project-site subpath (`/<owner>/<repo>/`).
- The source decks in `New to Z/` are git-ignored, so **they are never published**.
- The guide is fully self-contained (images are inline data URIs; the only outbound
  call is the optional, click-to-load IBM z17 360° tour), so it behaves online
  exactly as it does offline.

### Before you publish

```bash
python3 tools/checks/verify_site.py
```

Asserts the things that break silently: no external stylesheet/script/font/image,
no `@import`, no root-relative URLs, no dead in-page anchors, no local link to a
missing file, and that the redirect still keeps `?query` and `#hash`. It runs on
every push and pull request via
[`.github/workflows/verify.yml`](.github/workflows/verify.yml) — worth keeping even
on route A, since it also reports outbound links that IBM has moved.

### Optional: richer link previews

The pages already carry `og:`/`twitter:` title, description and type, so a link
pasted into Slack, Teams or Confluence unfurls with a proper name and summary. Two
tags are deliberately missing because both require an **absolute** URL that is only
known once you have the Pages address — add them to the `<head>` of both
`index.html` and `ibm-z-basics.html` if you want a preview image:

```html
<meta property="og:url" content="https://pages.github.ibm.com/<user>/<repo>/">
<meta property="og:image" content="https://pages.github.ibm.com/<user>/<repo>/preview.png">
```

(and commit `preview.png` — around 1200×630 — next to them, plus
`<meta name="twitter:card" content="summary_large_image">`).

## What's inside

The guide reads as a **documentation site**: 14 chapters split across 48 short pages, one page at a time, with a breadcrumb, a hierarchical contents tree, an "In this article" outline, and a next/previous pager. Each chapter opens with what you'll learn and ends with a quiz.

It is still **one file**. Navigation is a small client-side hash router, so every page has its own URL (`ibm-z-basics.html#/hardware/processors`), browser back/forward work, and any link can be shared — while the file stays self-contained, offline and emailable. With JavaScript off it falls back to the original single scroll.

The chapters, each with a hands-on widget:

| # | Section | Highlights |
|---|---|---|
| 1 | Orientation | Myth flip-cards (7, incl. "it's not an AS/400") · timeline scrubber (S/360 → z17) |
| 2 | Speak the language | Key-terms primer · mainframe ↔ distributed terminology translator (~25 terms) |
| 3 | Hardware | Explorable CPC diagram (frame → drawer → chip → core → cache) · specialty-engine calculator · sysplex failure demo · EBCDIC↔ASCII byte viewer · Capacity on Demand · **DR distance/RPO trade-off** |
| 4 | Virtualization | LPAR partitioning sandbox · HiperDispatch · DPM |
| 5 | Operating systems | Workload → OS picker · z/VSE → 21CS VSEn |
| 6 | z/OS fundamentals | Virtual-storage explorer · dataset-name builder · annotated JCL walkthrough · green-screen ISPF/SDSF emulator · **GDG generation stepper** · utilities (IDCAMS/DFSORT/IEBGENER) · middleware depth (CICS/IMS/Db2/MQ, two-phase commit) |
| 7 | **Networking** | **Network-path picker (HiperSockets / SMC-D / SMC-R / OSA)** · **Sysplex Distributor request-flow with failover** · SNA/VTAM · TN3270 · AT-TLS |
| 8 | Cost & licensing | MSU/MIPS · R4HA vs Tailored Fit pricing model · MLC metrics · SCRT |
| 9 | Running the machine | HMC vs system console · WTOR console · **batch-schedule Gantt with failure propagation** · **message-ID / abend decoder** · who-do-you-ask picker |
| 10 | Dev & modernization | Tabbed code viewer (COBOL/REXX/JCL/HLASM/PL/I/Python) · compile→link→bind · incumbent SCM (Endevor/ChangeMan/ISPW) · test & debug tooling |
| 11 | Security | RACF access ladder · encryption explorer (at rest / in flight / in use / quantum-safe) |
| 12 | AI on Z | Telum II on-chip inference · Spyre · inference pipeline · three-lenses toggle |
| 13 | The case against | The five objections that hold up, and when leaving makes sense |
| 14 | Where to go next | Ordered learning-path roadmap + resource cards |
| — | Glossary | Filterable glossary (~185 terms) |

Global features: breadcrumb navigation, a collapsible chapter tree with a title filter and a progress meter, an "In this article" outline per page, a next/previous pager, `/`-to-focus search that jumps straight to the right page, **English ⇄ German language switch**, light/dark theme toggle, per-chapter quiz tracking, and print styling (printing still produces the whole guide as one document).

## Languages

The guide ships in **English and German** in the same file. Use the `EN | DE` switch in the header; the choice is remembered per device (`localStorage['ibmz-lang']`) and applied before first paint.

- The switch is **instant** — no reload, no navigation, and it keeps your place on the page.
- Everything the reader sees is translated: prose, headings, the table of contents, widget output, quizzes, tooltips, search result labels, `aria-label`s, `alt` text, the page `<title>` and the meta description. Numbers follow German conventions (`3.336.805`, `5,5 GHz`).
- Deliberately **not** translated, because translating them would be wrong: code samples (COBOL/JCL/REXX/HLASM/PL-I/Python), the ISPF/SDSF green-screen panels and console output, message IDs, RACF keywords, glossary acronyms (the German text explains them), product names and Redbook titles.
- With JavaScript off, the page stays English and the `<noscript>` notice appears in both languages.

The German is produced with the **DeepL API** and a hand-built domain glossary,
then reviewed and corrected. The reader is addressed informally (*du*), and the
terms German mainframe practitioners actually use stay English — Dataset, Job,
Batch, LPAR, Sysplex, Core, Cache, Drawer, Frame, Workload, *the Line* and *the
Bar*. German typography is followed rather than the English source's: en dashes
(`–`) rather than em dashes, `„…“` quotes, and a non-breaking space before every
unit and `%`. See [`tools/i18n/README.md`](tools/i18n/README.md) for how to
re-run or extend the translation, and §14–15 of the handover doc for what the
automated checks can and cannot catch.

Content is grounded in current IBM Z facts (IBM z17 / Telum II generation) and verified against IBM Documentation and Redbooks. A "Sources & corrections" appendix inside the page documents the references and where older source decks were corrected.

## Design principles

- **One self-contained `.html` file** — all CSS and JS inline and vanilla; no frameworks, no CDN, no external fetch.
- **Bilingual from one source** — the German dictionary lives in the same file; the switch never re-fetches or re-navigates.
- **System font stacks only** — no web fonts.
- **Hand-authored inline SVG** diagrams and hand-rolled JS widgets — no stock imagery or clip art.
- **Accuracy over completeness** — no invented model numbers, capacities, or dates.
- **Modern IBM editorial** design language — light-first, IBM-blue primary; terminal/phosphor-green used only inside code and widget panes. Dark mode included.

## Repository contents

```
.
├── ibm-z-basics.html          # The guide (open this)
├── index.html                 # GitHub Pages entry point — redirects to the guide, keeping ?query and #hash
├── 404.html                   # Friendly not-found page; carries any #chapter into the guide
├── .nojekyll                  # Serve as-is on Pages (skip the Jekyll build)
├── ibm-z-basics-HANDOVER.md   # Detailed build/handover notes: architecture, conventions, how to edit safely
├── .github/workflows/
│   ├── verify.yml             # Runs the site check on every push/PR (any host)
│   └── pages.yml              # Optional Actions-based Pages deploy (route B above)
├── tools/checks/              # verify_site.py — the pre-publish self-containment check
├── tools/i18n/                # German translation source + the coverage/verification harness
├── tools/chapterize/          # The chapter-split transform + the routing test harness
├── New to Z/                  # Source decks / reference PDFs (git-ignored — not published)
└── README.md
```

See [`ibm-z-basics-HANDOVER.md`](ibm-z-basics-HANDOVER.md) for the full file architecture, the `window.IBMZ` widget API, CSS conventions, and rules for adding sections/widgets.

## Editing

Because everything lives in a single file, edit [`ibm-z-basics.html`](ibm-z-basics.html) directly and refresh the browser. The handover doc explains the internal structure (core engine IIFE, chapter router, per-section script blocks, CSS custom-property theming) before you make changes.

**Two rules the navigation depends on.** Chapter `<section>`s must stay **flat direct children of `#content`** — the inline term linker selects `#content > section[id]`, so nesting them in a wrapper silently removes all 44 term links. And the router `<script>` must stay **between the core engine and the German dictionary**: it needs `window.IBMZ`, and the i18n engine snapshots every `data-i18n` element exactly once, at its own boot.

After any change, run both harnesses:

```bash
./tools/chapterize/run_routecheck.sh   # 69 routing/navigation checks
./tools/i18n/run_verify.sh             # language round trip; textContent must restore byte-exact
```

**If you add or change reader-visible text, add the German too.** Prose elements carry a `data-i18n="<key>"` attribute and the German lives in the `window.IBMZ_DE` dictionary near the top of the scripts; text a widget renders is translated by content via the same dictionary's `js` map. A missing key is not an error — it simply leaves that string in English — so untranslated additions fail quietly. Section 13 of the handover doc explains the mechanism and how to verify coverage.
