# `tools/chapterize` — the chapter restructure and its test harness

These scripts turned the guide from one long scrolling page into 48 routed
chapter pages (see §18 of `ibm-z-basics-HANDOVER.md`). They are kept because they
are **re-runnable and self-asserting**: each one refuses to write if its
invariants don't hold, which is how the restructure was done safely against a
1.4 MB single-file document with a positional translation engine inside it.

## The transforms, in the order they were applied

| Script | What it does |
|---|---|
| `split.py` | Inserts `</section><section data-route=…>` boundaries at 31 points and promotes each new leaf's leading `<h3>` to `<h2>`. Refuses to run twice. Asserts: `data-i18n` count unchanged, `<section>` open/close balance, 48 unique routes, h2/h3 deltas reconcile, no control bytes. |
| `add_de.py` | Appends the navigation chrome's German to `window.IBMZ_DE` (4 `ui`, 7 `js`, 3 `rx`). Idempotent. |
| `add_learn_lists.py` | Adds the 14 "What you'll learn" blocks in both languages, asserting equal bullet counts. |
| `fix_stale_copy.py` | Rewrites the three strings the restructure made false (most importantly "it follows you as you scroll"). Verifies the English and German text-node counts still match, per key. |

All of them are **destructive in place**. `git checkout -- ibm-z-basics.html`
is the undo. Most take `--check` for a dry run.

## The harness

```bash
./run_routecheck.sh        # 36 checks
```

Strips the base64 images (for speed only), injects `route_check.js`, runs headless
Chrome with `--dump-dom`, and parses the JSON the harness leaves in a `<textarea>`.
Exits non-zero on any failure. Covers routing, breadcrumb depth, `aria-current`,
ancestor auto-expand, the rail, pager endpoints, all legacy `#anchor` targets,
route-aware search and term jumps, quiz-completion keys, the language switch, and
the nav filter.

Run it together with the translation harness — they catch different things:

```bash
./run_routecheck.sh
../i18n/run_verify.sh
```

> `run_verify.sh` is the more valuable of the two for chrome changes. Its
> byte-exact `#content` textContent restore across `en→de→en→de→en` caught a
> duplicate meta line accumulating on the home page that all 36 structural checks
> passed straight through.

## Two things not to break

1. Chapter `<section>`s must stay **flat direct children of `#content`**. The
   inline term linker selects `#content > section[id]`; nesting them in a wrapper
   silently removes all 44 term links, and nothing else notices.
2. The router `<script>` must stay **between the core engine and the German
   dictionary**. It needs `window.IBMZ`, and the i18n engine's `indexUnits()`
   snapshots every `[data-i18n]` element exactly once at its own boot and is not
   re-runnable.

Generated artifacts (`routecheck.html`, `rdom.html`, `rerr.txt`) are git-ignored.
