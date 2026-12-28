# Accessibility Report (automated checks only)

Date: 2026-12-28. Page tested: `index.html` (SHA-256 78f77cf24621837f60da34ed13bd0c34b8fb93dfdbf4161367d1c9fc1dfb4e15).

Tools: axe-core 4.14.1 run through puppeteer-core in Google Chrome; pa11y 10.0.0 with the HTML CodeSniffer and axe runners at WCAG2AAA; scripted browser checks in Chrome.

## axe-core

Rule tags: wcag2a, wcag2aa, wcag2aaa, wcag21a, wcag21aa, wcag22aa, best-practice.

| State | Violations | Needs review (incomplete) | Rules passed |
|---|---:|---|---:|
| Default | 0 | none | 49 |
| Default, after running the test | 0 | none | 49 |
| Easy-Read Mode, after running the test | 0 | none | 49 |
| High-Contrast / Large-Text Mode, after running the test | 0 | none | 49 |
| Braille / Linear Text Mode, after running the test | 0 | none | 44 |
| All four modes on, after running the test | 0 | none | 44 |
| Custom mapping open, after running the test | 0 | color-contrast, 1 node (label for sign I) | 50 |
| 320 px wide, after running the test | 0 | color-contrast, 24 nodes (cells in the sideways-scrolling results table) | 50 |
| 320 px wide, high-contrast mode, after running the test | 0 | color-contrast, 29 nodes (cells in the sideways-scrolling results table) | 50 |

The "needs review" items are cases where axe could not compute the background (content partly outside the visible scroll area) or judged the text too short. They are not failures, but they are not passes either.

Enhanced contrast (WCAG 1.4.6, AAA, 7:1), desktop width 1280 px: default mode 186 text nodes passed, 0 failed, 0 undecided; high-contrast mode 186 passed, 0 failed, 0 undecided.

## pa11y (WCAG2AAA, HTML CodeSniffer + axe)

| Page | Errors | Warnings | Notices |
|---|---:|---:|---:|
| Original published tester | 2 | 4 | 204 |
| This demo (`index.html`) | 0 | 0 | 164 |

Original errors: `aria-prohibited-attr` (aria-label on a `<pre>`), `th-has-data-cells` (empty results table). Original warnings: two tables without captions, and preformatted text that may need two-dimensional scrolling. Notices are manual checks that the tool cannot decide.

## Scripted browser checks

24 of 24 passed (`functional_results.json`, `functional_log.txt`):

- The browser results equal the stored Python results for the conventional mapping (unseen holdout: 18 unique words, 5.56% hit rate, bigram score -4.3291), and the demo's results are identical to the original tester's for all three word sets.
- The first Tab key reaches the skip link.
- Easy-Read toggles with Enter; high-contrast mode keeps a white background.
- All 50 mapping inputs have labels.
- The pause button is hidden while scanning is off; scanning moves the highlight, pause stops it, resume restarts it.
- One Space press while Run the test is highlighted runs the test, and the result is announced in a live region.
- No page-level horizontal scrolling at 320 px or 640 px, including large-text mode at 320 px.
- Every visible control is at least 44 by 44 CSS px.

## Changes from the published tester

- Fixed the two axe/pa11y errors and four warnings listed above.
- High-contrast mode now keeps a white background with pure black text (the original used white on black).
- Added a Pause scanning button, a step menu, visible focus outlines, table captions, abbreviation expansions, and a footer.
- Fixed horizontal overflow at 320 px width.
- The pause control is hidden from view and from the Tab order while scanning is off.

## Limits

Automated tools detect only some accessibility problems. This page has **not** been tested with real screen readers, Braille displays, switches, eye-gaze devices, or disabled users. No conformance claim based on user testing is made.
