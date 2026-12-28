
import re
src = open('/workspace/w4a-2027-demo/original_linear_a_universal_tester.html', encoding='utf-8').read()
data_line = re.search(r'<script id="tester-data" type="application/json">.*?</script>', src, re.S).group(0)
core = re.search(r'<script>\n(\(function \(\) \{\n  "use strict";.*?window\.LinearATester = .*?;\n)', src, re.S).group(1)

css = r'''
  :root { --bg:#ffffff; --fg:#111111; --accent:#1a365d; --hi:#fff3b0; --btn:#e8eef7; --border:#333333; --ok:#0b5d1e; --bad:#8a1c1c; --fs:18px; --target:64px; --focus:#b34700; }
  html { background: var(--bg); }
  body { background:var(--bg); color:var(--fg); font-family: system-ui, -apple-system, "Segoe UI", Arial, sans-serif; font-size:var(--fs); line-height:1.6; margin:0; padding:16px; }
  /* High-contrast mode keeps a white background and uses pure black text, thicker borders and larger type. */
  body.contrast { --bg:#ffffff; --fg:#000000; --accent:#000000; --hi:#ffe600; --btn:#ffffff; --border:#000000; --ok:#003d12; --bad:#6b0000; --fs:24px; --target:80px; --focus:#000000; }
  body.contrast .card, body.contrast button, body.contrast input, body.contrast pre, body.contrast table { border-width: 3px; }
  body.contrast button { border-width: 4px; }
  header, main, footer, nav { max-width: 1100px; margin: 0 auto; }
  h1 { font-size:1.6em; color:var(--accent); margin-bottom: 0.2em; }
  h2 { font-size:1.3em; color:var(--accent); border-bottom:2px solid var(--accent); padding-bottom:4px; }
  h3 { font-size:1.1em; color:var(--accent); }
  a { color: #0b3d91; overflow-wrap: anywhere; }
  code { overflow-wrap: anywhere; word-break: break-word; }
  .table-wrap { contain: inline-size; }
  button, .choice { font: inherit; min-height: var(--target); min-width: var(--target); padding: 10px 18px; margin: 6px; border: 3px solid var(--border); border-radius: 10px; background: var(--btn); color: var(--fg); cursor: pointer; }
  button[aria-pressed="true"] { outline: 4px solid var(--accent); outline-offset: 2px; font-weight: 700; }
  button[aria-pressed="true"]::after { content: " (on)"; }
  button:disabled { opacity: 1; border-style: dashed; cursor: progress; }
  :focus-visible { outline: 4px solid var(--focus) !important; outline-offset: 3px; }
  .scan-focus { outline: 6px dashed var(--accent) !important; outline-offset: 3px; background: var(--hi) !important; color:#000000 !important; }
  input[type=text], select { font: inherit; min-height: 48px; padding: 6px 10px; border: 2px solid var(--border); background: var(--bg); color: var(--fg); }
  input[type=range] { min-height: 48px; width: 240px; }
  .card { border: 2px solid var(--border); border-radius: 12px; padding: 12px 16px; margin: 12px 0; background: var(--bg); }
  .map-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(170px, 1fr)); gap: 8px; }
  .map-item { display:flex; align-items:center; gap:6px; }
  .map-item label { min-width: 64px; font-weight: 700; }
  .map-item input { width: 90px; }
  pre, .linear-text { white-space: pre-wrap; overflow-wrap: anywhere; word-break: break-word; border: 2px solid var(--border); padding: 12px; font-size: 1em; font-family: inherit; background: var(--bg); color: var(--fg); }
  .table-wrap { overflow-x: auto; max-width: 100%; }
  body.linear .table-wrap { overflow: visible; }
  table { border-collapse: collapse; width: 100%; }
  caption { text-align: left; font-weight: 700; padding: 4px 0 8px; }
  th, td { border: 1px solid var(--border); padding: 6px; text-align: left; vertical-align: top; }
  .pass { color: var(--ok); font-weight: 700; }
  .fail { color: var(--bad); font-weight: 700; }
  .verdict { font-size: 1.4em; padding: 10px; border: 4px solid var(--border); border-radius: 12px; }
  .skip { position:absolute; left:-9999px; top:auto; width:1px; height:1px; overflow:hidden; }
  .skip:focus { position:fixed; left:8px; top:8px; width:auto; height:auto; background:var(--bg); color:var(--fg); padding:12px; border:3px solid var(--border); z-index: 10; }
  body.easy .standard-only { display:none; }
  body:not(.easy) .easy-only { display:none; }
  body.linear table { display:none; }
  body:not(.linear) .linear-only { display:none; }
  .scanbar { position: sticky; top: 0; background: var(--bg); border-bottom: 3px solid var(--accent); padding: 6px 0; z-index: 5; }
  .scan-controls[hidden] { display: none !important; }
  nav.steps ol { display: flex; flex-wrap: wrap; gap: 4px 18px; padding-left: 1.4em; }
  nav.steps a { display: inline-block; min-height: 44px; line-height: 44px; padding: 0 6px; }
  footer { border-top: 2px solid var(--border); margin-top: 24px; padding-top: 8px; font-size: 0.95em; }
  @media (prefers-reduced-motion: reduce) { * { scroll-behavior: auto !important; transition: none !important; animation: none !important; } }
  @media (max-width: 480px) { body { padding: 8px; } button { margin: 4px 2px; } }
  @media print { .scanbar, .skip { display: none; } }
'''

body = r'''<body>
<a class="skip" href="#main">Skip to main content</a>
<header>
  <h1>Linear A Universal Tester</h1>
  <p id="subtitle" class="standard-only">Test a proposed English reading of Linear A yourself. This page is built so that anyone can use it, including people with Down syndrome or other cognitive disabilities, people who are blind, deaf, or deaf-blind, and people who cannot use their hands.</p>
  <p class="easy-only">This page lets you test an idea: is Linear A English? Anyone can use it.</p>
  <div class="scanbar" role="group" aria-label="Access settings">
    <button type="button" id="btnEasy" aria-pressed="false">Easy-Read Mode</button>
    <button type="button" id="btnContrast" aria-pressed="false">High-Contrast / Large-Text Mode</button>
    <button type="button" id="btnScan" aria-pressed="false">Single-Switch Auto-Scan Mode</button>
    <button type="button" id="btnLinear" aria-pressed="false">Braille / Linear Text Mode</button>
    <span class="scan-controls" id="scanControls" hidden>
      <button type="button" id="btnPauseScan" aria-pressed="false">Pause scanning</button>
    </span>
    <label for="scanSpeed">Scan speed (seconds per item): </label>
    <input type="range" id="scanSpeed" min="1" max="6" step="0.5" value="3" aria-valuetext="3 seconds per item">
    <output id="scanSpeedOut" for="scanSpeed">3</output>
  </div>
  <p id="scanHelp" hidden>Auto-Scan is on. The highlight moves by itself. Press <strong>Space</strong>, <strong>Enter</strong>, or your switch once to choose the highlighted item. In a text box, press once to start typing, then press again to finish. Use <strong>Pause scanning</strong> to stop the highlight from moving.</p>
</header>

<nav class="steps" aria-label="Steps on this page">
  <ol>
    <li><a href="#step1">Step 1: Choose how to read the signs</a></li>
    <li><a href="#step2">Step 2: See the 10 test tablet sides</a></li>
    <li><a href="#step3">Step 3: Run the test</a></li>
    <li><a href="#step4">Step 4: Results</a></li>
  </ol>
</nav>

<main id="main" tabindex="-1">
  <div id="livePolite" role="status" aria-live="polite" aria-atomic="true" class="skip"></div>
  <div id="liveAssertive" role="alert" aria-live="assertive" aria-atomic="true" class="skip"></div>

  <section aria-labelledby="easyTitle" class="card easy-only">
    <h2 id="easyTitle">Easy-Read: what is this?</h2>
    <ol>
      <li>Linear A is an old writing from Crete. Nobody has fully read it yet.</li>
      <li>Some people wonder: is Linear A really English?</li>
      <li>This page lets you test that idea yourself.</li>
      <li>You can use the usual sign sounds, or type your own.</li>
      <li>The page checks 10 clay tablet sides it kept aside.</li>
      <li>It compares your result with random guesses.</li>
      <li>Our own test found: Linear A does not read as English. The English matches were about what chance gives.</li>
      <li>If your idea passes all three checks, that would be big news. Tell us!</li>
    </ol>
  </section>

  <section aria-labelledby="step1" class="card">
    <h2 id="step1" tabindex="-1">Step 1. Choose how to read the signs</h2>
    <button type="button" id="btnConventional" aria-pressed="true">Use the usual (conventional) sign sounds</button>
    <button type="button" id="btnCustom" aria-pressed="false">Use my own English mapping</button>
    <div id="customBox" hidden>
      <p id="customHelp">Type the English letters or sound for each sign. Leave a sign as it is to keep the usual sound.</p>
      <button type="button" id="btnResetMap">Reset all signs to usual sounds</button>
      <div class="map-grid" id="mapGrid" role="group" aria-label="Sign to English mapping"></div>
    </div>
  </section>

  <section aria-labelledby="step2" class="card">
    <h2 id="step2" tabindex="-1">Step 2. See the 10 test tablet sides</h2>
    <p>These 10 sides were set aside before testing: <span id="holdoutList"></span>.</p>
    <div class="table-wrap" role="region" aria-label="Test tablet sides table, scroll sideways if needed" tabindex="0">
    <table>
      <caption>The 10 test tablet sides and their text</caption>
      <thead><tr><th scope="col">#</th><th scope="col">Side</th><th scope="col">Text as written (lines split by " / ")</th></tr></thead>
      <tbody id="facesBody"></tbody>
    </table>
    </div>
    <h3 id="facesLinearTitle" class="linear-only">The 10 test tablet sides, in linear text</h3>
    <div class="linear-text linear-only" id="facesLinear" role="region" aria-labelledby="facesLinearTitle" tabindex="0"></div>
  </section>

  <section aria-labelledby="step3" class="card">
    <h2 id="step3" tabindex="-1">Step 3. Run the test</h2>
    <button type="button" id="btnRun">Run the test</button>
    <p class="standard-only">To pass, a mapping must meet all three checks on the unseen holdout words: (C1) top-10,000 English hit rate above the 95th percentile of 1,000 shuffled mappings; (C2) both <abbr title="probability values">p-values</abbr> below 0.005 (0.01 with Bonferroni correction for two tests); (C3) unseen hit rate at least 34.97%, the encrypted-English positive-control benchmark.</p>
    <p class="easy-only">To pass, your idea must do better than almost all random guesses, and do about as well as real hidden English.</p>
  </section>

  <section aria-labelledby="step4" class="card">
    <h2 id="step4" tabindex="-1">Step 4. Results</h2>
    <div id="verdict" class="verdict">No test run yet.</div>
    <div class="table-wrap" role="region" aria-label="Results table, scroll sideways if needed" tabindex="0">
    <table>
      <caption>Results for each word set</caption>
      <thead><tr><th scope="col">Word set</th><th scope="col">Unique words</th><th scope="col">English hit rate</th><th scope="col">Random-guess 95th <abbr title="percentile">pct</abbr></th><th scope="col"><abbr title="probability value">p</abbr> (hits)</th><th scope="col">Bigram <abbr title="log-likelihood">LL</abbr></th><th scope="col"><abbr title="probability value">p</abbr> (LL)</th><th scope="col">Hits</th></tr></thead>
      <tbody id="resultsBody"><tr><th scope="row">No test run yet</th><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr></tbody>
    </table>
    </div>
    <h3 id="resultsLinearTitle">Results in plain text, for screen readers and Braille displays</h3>
    <div class="linear-text" id="resultsLinear" role="region" aria-labelledby="resultsLinearTitle" tabindex="0">No test run yet.</div>
  </section>

  <section aria-labelledby="about" class="card standard-only">
    <h2 id="about">About this tester</h2>
    <p>Companion to Appendix C of <em>Testing the "Linear A Is English" Hypothesis</em> by Audrey Walter-Evans (v1.3, <a href="https://doi.org/10.5281/zenodo.25507716">DOI 10.5281/zenodo.25507716</a>). It repeats the scoring of <code>test_custom_english_mapping.py</code> in the browser: same word extraction, same top-10,000 English list and bigram model from the pyspellchecker English frequency list, same 10-face holdout, same shuffled-null test with 1,000 permutations. The browser uses its own seeded random generator (seed 20261220), so shuffled-null means and <abbr title="probability values">p-values</abbr> can differ slightly from the Python run; the observed hit rates and bigram scores are the same. Works offline. No data leaves your device.</p>
    <h3 id="a11yTitle">Accessibility of this page</h3>
    <p>This page uses a white background, text contrast above 7 to 1, buttons at least 64 pixels tall, visible focus outlines, headings and landmarks, and status messages that screen readers announce. It works with the keyboard alone and reflows on small screens and at 400% zoom. It has been checked with automated tools only. It has not yet been tested with real screen readers, Braille displays, switch devices, or disabled users.</p>
  </section>
</main>

<footer>
  <p>Linear A Universal Tester, by Audrey Walter-Evans, Freedom Angel Corp. Companion paper: <a href="https://doi.org/10.5281/zenodo.25507716">Testing the "Linear A Is English" Hypothesis (Zenodo)</a>.</p>
</footer>
'''

ui = r'''
  // ---------- UI ----------
  var $ = function (id) { return document.getElementById(id); };
  function announce(msg, assertive) { var el = assertive ? $("liveAssertive") : $("livePolite"); el.textContent = ""; setTimeout(function () { el.textContent = msg; }, 80); }
  function toggle(btn, cls, name) {
    btn.addEventListener("click", function () {
      var on = btn.getAttribute("aria-pressed") !== "true";
      btn.setAttribute("aria-pressed", on ? "true" : "false");
      if (cls) document.body.classList.toggle(cls, on);
      announce(name + (on ? " on" : " off"));
      if (btn.id === "btnScan") setScan(on);
      if (btn.id === "btnLinear") renderLinearFaces();
    });
  }
  toggle($("btnEasy"), "easy", "Easy-Read Mode");
  toggle($("btnContrast"), "contrast", "High-Contrast Large-Text Mode");
  toggle($("btnScan"), null, "Single-Switch Auto-Scan Mode");
  toggle($("btnLinear"), "linear", "Braille Linear Text Mode");
  $("scanSpeed").addEventListener("input", function () { $("scanSpeedOut").textContent = this.value; this.setAttribute("aria-valuetext", this.value + " seconds per item"); if (scanOn && !scanPaused) setScan(true, true); });

  // mapping grid
  var grid = $("mapGrid");
  SIGNS.forEach(function (s) {
    var d = document.createElement("div"); d.className = "map-item";
    var l = document.createElement("label"); l.htmlFor = "map_" + s; l.textContent = s;
    var i = document.createElement("input"); i.type = "text"; i.id = "map_" + s; i.value = conventional(s); i.autocomplete = "off"; i.spellcheck = false;
    i.setAttribute("aria-describedby", "customHelp");
    i.addEventListener("input", function () { mapping[s] = i.value.trim(); });
    d.appendChild(l); d.appendChild(i); grid.appendChild(d);
  });
  $("btnResetMap").addEventListener("click", function () { SIGNS.forEach(function (s) { mapping[s] = conventional(s); $("map_" + s).value = conventional(s); }); announce("All signs reset to usual sounds"); });
  function setMode(custom) {
    useCustom = custom; $("customBox").hidden = !custom;
    $("btnCustom").setAttribute("aria-pressed", custom ? "true" : "false");
    $("btnConventional").setAttribute("aria-pressed", custom ? "false" : "true");
    announce(custom ? "Using your own English mapping" : "Using the usual sign sounds");
  }
  $("btnConventional").addEventListener("click", function () { setMode(false); });
  $("btnCustom").addEventListener("click", function () { setMode(true); });

  // faces
  $("holdoutList").textContent = DATA.holdout.join(", ");
  var tb = $("facesBody");
  DATA.holdout.forEach(function (f, i) {
    var tr = document.createElement("tr");
    [String(i + 1), f, (DATA.faces[f] || []).join(" / ")].forEach(function (v, q) { var c = document.createElement(q === 1 ? "th" : "td"); if (q === 1) c.scope = "row"; c.textContent = v; tr.appendChild(c); });
    tb.appendChild(tr);
  });
  function renderLinearFaces() {
    $("facesLinear").textContent = DATA.holdout.map(function (f, i) { return (i + 1) + ". " + f + ": " + (DATA.faces[f] || []).join(" / "); }).join("\n");
  }
  renderLinearFaces();

  function f4(x) { return (Math.round(x * 10000) / 10000).toFixed(4); }
  function pc(x) { return (x * 100).toFixed(2) + "%"; }
  $("btnRun").addEventListener("click", function () {
    var m = useCustom ? mapping : window.LinearATester.conventionalMapping();
    announce("Running the test. Please wait.");
    $("btnRun").disabled = true;
    $("btnRun").setAttribute("aria-busy", "true");
    setTimeout(function () {
      var r = runTest(m, 1000);
      var label = useCustom ? "your own mapping" : "the usual sign sounds";
      var v = $("verdict");
      v.innerHTML = "";
      var s = document.createElement("p"); s.className = r.overall === "PASS" ? "pass" : "fail";
      s.textContent = "Overall: " + r.overall + " (tested with " + label + ")";
      v.appendChild(s);
      var ul = document.createElement("ul");
      [["C1: better than 95% of random guesses", r.c1], ["C2: both p-values below 0.005", r.c2], ["C3: at least 34.97% English hits on unseen words", r.c3]].forEach(function (c) {
        var li = document.createElement("li"); li.textContent = c[0] + ": " + (c[1] ? "met" : "not met"); ul.appendChild(li);
      });
      v.appendChild(ul);
      var body = $("resultsBody"); body.innerHTML = ""; var lines = ["Results for " + label + ". Overall: " + r.overall + "."];
      Object.keys(r.sets).forEach(function (name) {
        var x = r.sets[name]; var tr = document.createElement("tr");
        [name, x.n, pc(x.hr), pc(x.p95), x.pHR.toFixed(5), f4(x.ll), x.pLL.toFixed(5), x.hits.join(", ") || "none"].forEach(function (val, q) { var c = document.createElement(q === 0 ? "th" : "td"); if (q === 0) c.scope = "row"; c.textContent = val; tr.appendChild(c); });
        body.appendChild(tr);
        lines.push(name + ": " + x.n + " unique words. English hit rate " + pc(x.hr) + ". Random-guess average " + pc(x.nullMean) + ", 95th percentile " + pc(x.p95) + ". p for hits " + x.pHR.toFixed(5) + ". Bigram score " + f4(x.ll) + ", p " + x.pLL.toFixed(5) + ". Vowel share " + pc(x.vr) + " (English " + pc(DATA.englishVowelRatio) + "). Consonant pairs " + pc(x.cc) + " (English " + pc(DATA.englishCCRate) + "). Hits: " + (x.hits.join(", ") || "none") + ".");
      });
      lines.push("C1 " + (r.c1 ? "met" : "not met") + ". C2 " + (r.c2 ? "met" : "not met") + ". C3 " + (r.c3 ? "met" : "not met") + ".");
      $("resultsLinear").textContent = lines.join("\n");
      $("btnRun").disabled = false;
      $("btnRun").removeAttribute("aria-busy");
      announce("Test finished. Overall " + r.overall + ". C1 " + (r.c1 ? "met" : "not met") + ". C2 " + (r.c2 ? "met" : "not met") + ". C3 " + (r.c3 ? "met" : "not met") + ".", true);
      window.__lastResult = r;
    }, 30);
  });

  // ---------- Single-switch auto-scan ----------
  var scanOn = false, scanPaused = false, scanTimer = null, scanIdx = -1, typing = null;
  function scanItems() {
    return Array.from(document.querySelectorAll("button, input, select, a[href]")).filter(function (el) {
      return !el.disabled && el.offsetParent !== null && !el.classList.contains("skip");
    });
  }
  function clearFocus() { document.querySelectorAll(".scan-focus").forEach(function (e) { e.classList.remove("scan-focus"); }); }
  function labelOf(el) {
    var t = el.getAttribute("aria-label");
    if (!t && el.id) { var lab = document.querySelector('label[for="' + el.id + '"]'); if (lab) t = lab.textContent; }
    if (!t) t = el.textContent || el.value || el.id;
    return String(t).trim().slice(0, 60);
  }
  function step() {
    var items = scanItems(); if (!items.length) return;
    scanIdx = (scanIdx + 1) % items.length; clearFocus();
    var el = items[scanIdx]; el.classList.add("scan-focus"); el.scrollIntoView({ block: "center" });
    announce("Highlight: " + labelOf(el));
  }
  function stopTimer() { if (scanTimer) { clearInterval(scanTimer); scanTimer = null; } }
  function setScan(on, keepIdx) {
    scanOn = on; $("scanHelp").hidden = !on; $("scanControls").hidden = !on;
    stopTimer();
    if (!keepIdx) { clearFocus(); scanIdx = -1; }
    if (!on) { scanPaused = false; $("btnPauseScan").setAttribute("aria-pressed", "false"); $("btnPauseScan").textContent = "Pause scanning"; clearFocus(); return; }
    if (!scanPaused) { scanTimer = setInterval(step, parseFloat($("scanSpeed").value) * 1000); if (!keepIdx) step(); }
  }
  $("btnPauseScan").addEventListener("click", function () {
    if (!scanOn) return;
    scanPaused = !scanPaused;
    this.setAttribute("aria-pressed", scanPaused ? "true" : "false");
    this.textContent = scanPaused ? "Resume scanning" : "Pause scanning";
    stopTimer();
    if (!scanPaused) scanTimer = setInterval(step, parseFloat($("scanSpeed").value) * 1000);
    announce(scanPaused ? "Scanning paused" : "Scanning resumed");
  });
  document.addEventListener("keydown", function (e) {
    if (!scanOn) return;
    if (e.key !== " " && e.key !== "Enter" && e.code !== "Space") return;
    // Let Space/Enter work normally on the pause button and on form controls while typing.
    if (e.target && e.target.id === "btnPauseScan") return;
    if (typing) { typing = null; if (scanTimer === null && !scanPaused) scanTimer = setInterval(step, parseFloat($("scanSpeed").value) * 1000); announce("Finished typing"); e.preventDefault(); return; }
    if (e.target && (e.target.tagName === "INPUT" && e.target.type === "text")) return;
    var items = scanItems(); var el = items[scanIdx]; if (!el) return;
    e.preventDefault();
    if (el.tagName === "INPUT" && (el.type === "text" || el.type === "range")) {
      typing = el; el.focus(); stopTimer();
      announce("Editing " + labelOf(el) + ". Press Space or Enter again when done.");
    } else if (el.tagName === "A") { el.click(); }
    else { el.focus(); el.click(); }
  }, true);
  window.__scanState = function () { return { on: scanOn, idx: scanIdx, typing: !!typing, paused: scanPaused }; };
})();
'''

html = '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="color-scheme" content="light">\n<meta name="description" content="An accessible web page for testing whether Linear A reads as English, with Easy-Read, high-contrast, single-switch and Braille-friendly modes.">\n<title>Linear A Universal Tester: Test Linear A as English Yourself</title>\n<style>' + css + '</style>\n</head>\n' + body + '\n' + data_line + '\n<script>\n' + core + ui + '</script>\n</body>\n</html>\n'
open('/workspace/w4a-2027-demo/index.html', 'w', encoding='utf-8').write(html)
print(len(html))
# verify core unchanged
orig_core = re.search(r'<script>\n(\(function \(\) \{\n  "use strict";.*?window\.LinearATester = .*?;\n)', src, re.S).group(1)
print('core identical:', orig_core == core, 'data identical:', data_line in src)
