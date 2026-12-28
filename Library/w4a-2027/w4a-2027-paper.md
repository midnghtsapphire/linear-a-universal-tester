# The Linear A Universal Tester: An Accessible Web Page for Testing an Ancient-Script Hypothesis

**Author:** Audrey Walter-Evans, Freedom Angel Corp, Colorado Springs, Colorado, USA. audrey@freedomangelcorps.com

## Abstract

Research on undeciphered ancient scripts is usually shared as dense papers, command-line scripts and tables. These formats shut out many people, including people with cognitive disabilities, people who are blind or deaf-blind, and people who cannot use a keyboard or mouse. We present the **Linear A Universal Tester**, a single self-contained web page that lets anyone test a proposed reading of Linear A, the undeciphered Bronze Age script of Crete, against a fixed statistical check. It accompanies the paper *Testing the "Linear A Is English" Hypothesis* [1].

The design goal is zero-barrier participation: a person with Down syndrome or another cognitive disability, a deaf-blind Braille user, or a person with no use of their hands should be able to run the same test, on the same data, with the same pass/fail rules as any researcher. Four access modes (Easy-Read, High-Contrast / Large-Text, Single-Switch Auto-Scan, and Braille / Linear Text) can be combined freely. We report automated accessibility results and state openly that testing with disabled users and assistive technology has not yet been done.

## 1. The task the tester supports

The tester scores a sign-to-sound mapping on ten tablet sides set aside in advance (HT 28a to HT 37, except HT 35). The user keeps the conventional sign sounds or types an English mapping. The page then applies three checks to the unseen holdout words:

- **C1:** the rate of matches to the 10,000 most common English words is above the 95th percentile of 1,000 shuffled mappings.
- **C2:** both p-values, for the match rate and for the English letter-pair score, are below 0.005.
- **C3:** the unseen match rate is at least 34.97%, the benchmark reached by encrypted English through the same pipeline.

The page repeats the scoring of the command-line tester `test_custom_english_mapping.py`: the same word extraction, English word list, letter-pair model, holdout and 1,000-permutation comparison. It works offline, and no data leaves the user's device. With the conventional sounds, the unseen holdout has 18 unique words and a 5.56% English hit rate, and the overall result is FAIL (C1, C2 and C3 not met). The browser demo gives the same results as the original tester for every word set.

## 2. Access modes and design

- **Cognitive disabilities, including Down syndrome:** **Easy-Read Mode** gives a plain-language summary in short sentences, numbered steps 1 to 4, and results in plain words ("met", "not met", "PASS", "FAIL").
- **Blind, deaf-blind, screen-reader and Braille users:** **Braille / Linear Text Mode** uses semantic HTML, landmarks and headings, replaces tables with ordered plain-text lines, and announces status through live regions.
- **Deaf and hard-of-hearing users:** every step works by sight and text; nothing needs sound.
- **People who cannot use their hands:** **Single-Switch Auto-Scan Mode** moves a highlight from item to item; one press of Space, Enter or a switch selects it. Speed is adjustable (1 to 6 seconds), a Pause scanning button stops the highlight, and buttons are at least 64 px tall (80 px in large-text mode). No drag-and-drop and no time limit.
- **Low vision:** **High-Contrast / Large-Text Mode** keeps the white background, uses pure black text and thicker borders, and raises the base text size to 24 px.

The page also has a skip link, visible focus outlines, a white background in every mode, and a layout that reflows at 320 px width (equivalent to 400% zoom).

## 3. Automated accessibility evaluation

We tested the demo with axe-core 4.14.1 (rules for WCAG 2.0, 2.1 and 2.2 at levels A, AA and AAA, plus best practices) in nine states: default, after running the test, Easy-Read, high contrast, linear text, all modes together, custom mapping open, and 320 px width in normal and large-text mode. **All nine states had 0 violations.** Two states had items axe could not decide: contrast of table cells inside the sideways-scrolling results table at 320 px, and one mapping label. On a desktop-width screen, axe's enhanced-contrast (AAA, 7:1) rule passed all 186 text elements in both the default and high-contrast modes, with 0 failures. pa11y 10.0.0 at WCAG2AAA (HTML CodeSniffer and axe) reported **0 errors and 0 warnings** on the demo. The original published tester had 2 errors and 4 warnings under the same pa11y run; these were fixed (a prohibited ARIA label, an empty results table, missing table captions, and non-wrapping preformatted text). pa11y also lists 164 notices, which are manual checks that a tool cannot decide.

Scripted browser checks (24 of 24 passed) confirmed: the first Tab key reaches the skip link; modes toggle from the keyboard; all 50 mapping inputs have labels; scanning moves, pauses and resumes; one Space press on the highlighted Run button runs the test; there is no page-level horizontal scrolling at 320 px; and every control is at least 44 by 44 px.

**Limits.** Automated tools find only part of accessibility problems. The page has not been tested with real screen readers, Braille displays, switches or eye-gaze devices, or by disabled users. We do not claim conformance based on user testing.

## 4. Planned user testing

A written protocol covers five participant groups (cognitive disability, blind or deaf-blind screen-reader or Braille users, switch users, low-vision users, and deaf users), with tasks for each mode, success measures, and consent and accessibility arrangements. Results will be added only after real sessions are held.

## 5. Contribution

The tester shows how a statistical research tool can be offered to the public without shutting anyone out. The same pattern (plain-language mode, linear Braille-friendly text, single-switch scanning with pause, large targets, white high-contrast design, offline use) can be reused for other citizen-science and reproducibility tools. Demo: https://midnghtsapphire.github.io/linear-a-universal-tester/ . Source: https://github.com/midnghtsapphire/linear-a-universal-tester . Paper and original tester: DOI 10.5281/zenodo.25507716 [1].

## References

[1] Audrey Walter-Evans. 2026. Testing the "Linear A Is English" Hypothesis: Complete 149-Symbol Inventory of the 37 Haghia Triada Tablets (HT 1–HT 37) and Two-Way Computational Falsification Audit, v1.3. Zenodo. https://doi.org/10.5281/zenodo.25507716

[2] W3C. 2023. Web Content Accessibility Guidelines (WCAG) 2.2. W3C Recommendation. https://www.w3.org/TR/WCAG22/

[3] Deque Systems. axe-core accessibility engine. https://github.com/dequelabs/axe-core

[4] pa11y. Automated accessibility testing tool. https://pa11y.org/
