# Linear A Universal Tester

An accessible, single-page web demo that lets anyone test whether Linear A, the undeciphered Bronze Age script of Crete, reads as English.

**Live demo:** https://midnghtsapphire.github.io/linear-a-universal-tester/

**Author:** Audrey Walter-Evans, Freedom Angel Corp, Colorado Springs, Colorado, USA.

**Companion paper:** Audrey Walter-Evans, *Testing the "Linear A Is English" Hypothesis*, v1.3, Zenodo, https://doi.org/10.5281/zenodo.25507716 (the original tester is published there under CC BY 4.0).

## What it does

The page scores a sign-to-sound mapping on ten tablet sides set aside in advance (HT 28a to HT 37, except HT 35). You keep the conventional sign sounds or type your own English mapping, then run the test. Three checks are applied to the unseen holdout words:

- **C1:** the top-10,000 English hit rate is above the 95th percentile of 1,000 shuffled mappings.
- **C2:** both p-values (hit rate and English letter-pair score) are below 0.005.
- **C3:** the unseen hit rate is at least 34.97%, the encrypted-English benchmark.

The scoring code and the embedded data are unchanged from the published tester. With the conventional sounds the overall result is FAIL. The page works offline, and no data leaves your device.

## Access modes

The four buttons at the top can be combined:

- **Easy-Read Mode:** plain-language summary in short sentences.
- **High-Contrast / Large-Text Mode:** white background, pure black text, thicker borders, 24 px base text.
- **Single-Switch Auto-Scan Mode:** a highlight moves by itself; one press of Space, Enter or a switch selects the highlighted item. Scanning can be paused, and the speed can be set from 1 to 6 seconds.
- **Braille / Linear Text Mode:** tables are shown as ordered plain-text lines.

## Accessibility results (automated only)

- axe-core 4.14.1 (WCAG 2.0/2.1/2.2 A, AA, AAA and best-practice rules): **0 violations** in nine states of the page.
- axe enhanced contrast (AAA, 7:1), desktop width: all 186 text elements pass in default and high-contrast modes.
- pa11y 10.0.0, WCAG2AAA (HTML CodeSniffer and axe): **0 errors, 0 warnings**, 164 notices (manual checks).
- 24 of 24 scripted browser checks passed (keyboard order, labels, scanning, pause, switch selection, reflow at 320 px, target size).

Details: [Library/accessibility/ACCESSIBILITY_REPORT.md](Library/accessibility/ACCESSIBILITY_REPORT.md).

**Not yet done:** testing with real screen readers, Braille displays, switch devices, eye-gaze devices, or disabled users. The plan is in [Library/w4a-2027/w4a-2027-user-testing-protocol.md](Library/w4a-2027/w4a-2027-user-testing-protocol.md). Automated results alone do not show that the page is usable by disabled people.

## Files

| Path | Contents |
|---|---|
| `index.html` | The accessible demo (one self-contained file). |
| `Library/` | Source copy of the published tester, build script, accessibility results, screenshots, and the W4A 2027 challenge materials. |
| `tests/` | Scripts used for the automated checks (need Node.js, puppeteer-core, axe-core, pa11y and Google Chrome). |
| `CHANGELOG.md`, `LEDGER.md` | Change history and dated work log. |

## Run locally

Download `index.html` and open it in a browser. No server or internet connection is needed.

## License

Creative Commons Attribution 4.0 International (CC BY 4.0). See [LICENSE](LICENSE).
