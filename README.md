# New to Z — a playable guide to the mainframe

An interactive, self-contained onboarding guide for people with **zero mainframe background** — new hires, distributed/cloud engineers, and students. After going through it, a reader should understand what an IBM Z mainframe is, why it exists, how the hardware and software stack fits together, be able to hold a conversation using the right terms, and know where to learn more.

The whole guide is **one HTML file** with hand-built, interactive widgets — it's meant to feel *playable*, not like a PDF in a browser.

## Quick start

Open [`ibm-z-basics.html`](ibm-z-basics.html) in any modern web browser. That's it.

- No build step, no install, no server.
- Works directly from `file://` (double-click the file, or drag it into a browser tab).
- Self-contained and offline — safe to email or share as a single file.

## What's inside

The guide is organized as scrollable sections, each with a hands-on widget:

| Section | Highlights |
|---|---|
| Orientation | Myth flip-cards · timeline scrubber (S/360 → z17) |
| Language | Mainframe ↔ distributed terminology translator (~25 terms) |
| Hardware | Explorable CPC diagram (frame → drawer → chip → core → cache) · specialty-engine calculator · sysplex failure demo · EBCDIC↔ASCII byte viewer |
| Virtualization | LPAR partitioning sandbox |
| Operating systems | Workload → OS picker |
| z/OS | Virtual-storage explorer · dataset-name builder · annotated JCL walkthrough · green-screen ISPF/SDSF emulator |
| Development | Tabbed code viewer (COBOL / REXX / JCL / Python) |
| Security | Encryption explorer (at rest / in flight / in use / quantum-safe) |
| AI on Z | Telum II on-chip inference and Spyre accelerators |
| Next steps | Ordered learning-path roadmap + resource cards |
| Glossary | Filterable glossary (~90 acronyms) |

Global features: sticky scroll-spy table of contents, `/`-to-focus search, light/dark theme toggle, reading-progress bar, per-section quiz completion tracking, and print styling.

Content is grounded in current IBM Z facts (IBM z17 / Telum II generation) and verified against IBM Documentation and Redbooks. A "Sources & corrections" appendix inside the page documents the references and where older source decks were corrected.

## Design principles

- **One self-contained `.html` file** — all CSS and JS inline and vanilla; no frameworks, no CDN, no external fetch.
- **System font stacks only** — no web fonts.
- **Hand-authored inline SVG** diagrams and hand-rolled JS widgets — no stock imagery or clip art.
- **Accuracy over completeness** — no invented model numbers, capacities, or dates.
- **Modern IBM editorial** design language — light-first, IBM-blue primary; terminal/phosphor-green used only inside code and widget panes. Dark mode included.

## Repository contents

```
.
├── ibm-z-basics.html          # The guide (open this)
├── ibm-z-basics-HANDOVER.md   # Detailed build/handover notes: architecture, conventions, how to edit safely
├── New to Z/                  # Source decks and reference PDFs used to build the guide
└── README.md
```

See [`ibm-z-basics-HANDOVER.md`](ibm-z-basics-HANDOVER.md) for the full file architecture, the `window.IBMZ` widget API, CSS conventions, and rules for adding sections/widgets.

## Editing

Because everything lives in a single file, edit [`ibm-z-basics.html`](ibm-z-basics.html) directly and refresh the browser. The handover doc explains the internal structure (core engine IIFE, per-section script blocks, CSS custom-property theming) before you make changes.
