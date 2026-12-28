
// Compares the browser tester's results with the stored Python results, and checks keyboard, modes and scanning.
const puppeteer = require('puppeteer-core');
const fs = require('fs');
const py = JSON.parse(fs.readFileSync('/workspace/linear-a-english-wp/tester_conventional_results.json', 'utf8'));
const out = { checks: [] };
function check(name, ok, detail) { out.checks.push({ name, ok: !!ok, detail }); }
(async () => {
  const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox'] });
  for (const file of ['original_linear_a_universal_tester.html', 'index.html']) {
    const p = await b.newPage();
    const errs = []; p.on('pageerror', e => errs.push(String(e)));
    await p.goto('file:///workspace/w4a-2027-demo/' + file);
    await p.click('#btnRun');
    await p.waitForFunction(() => window.__lastResult, { timeout: 60000 });
    const r = await p.evaluate(() => window.__lastResult);
    const u = r.sets['Holdout, unseen words'];
    const pu = py.holdout_unseen;
    check(file + ': conventional unseen hit rate equals Python', Math.abs(u.hr - pu.top10k_hit_rate) < 5e-5, u.hr + ' vs ' + pu.top10k_hit_rate);
    check(file + ': conventional unseen bigram LL equals Python (4 dp)', Math.abs(u.ll - pu.bigram_ll) < 6e-5, u.ll.toFixed(4) + ' vs ' + pu.bigram_ll);
    check(file + ': conventional unseen unique words equals Python', u.n === pu.n_unique_words, u.n + ' vs ' + pu.n_unique_words);
    check(file + ': overall verdict', true, r.overall + ' C1=' + r.c1 + ' C2=' + r.c2 + ' C3=' + r.c3 + ' pHR=' + u.pHR.toFixed(5) + ' pLL=' + u.pLL.toFixed(5));
    check(file + ': no page errors', errs.length === 0, errs.join('; '));
    out[file] = { overall: r.overall, sets: Object.fromEntries(Object.entries(r.sets).map(([k, v]) => [k, { n: v.n, hr: v.hr, ll: v.ll, p95: v.p95, pHR: v.pHR, pLL: v.pLL }])) };
    await p.close();
  }
  // keyboard and modes on the new demo
  const p = await b.newPage();
  await p.setViewport({ width: 1280, height: 900 });
  await p.goto('file:///workspace/w4a-2027-demo/index.html');
  await p.keyboard.press('Tab');
  check('first Tab lands on skip link', await p.evaluate(() => document.activeElement.classList.contains('skip')), await p.evaluate(() => document.activeElement.outerHTML.slice(0, 80)));
  const order = [];
  for (let i = 0; i < 12; i++) { await p.keyboard.press('Tab'); order.push(await p.evaluate(() => (document.activeElement.id || document.activeElement.textContent.trim().slice(0, 30)))); }
  out.tabOrder = order;
  await p.focus('#btnEasy'); await p.keyboard.press('Enter');
  check('Easy-Read toggles with keyboard', await p.evaluate(() => document.body.classList.contains('easy') && document.getElementById('btnEasy').getAttribute('aria-pressed') === 'true'));
  await p.keyboard.press('Enter');
  await p.focus('#btnContrast'); await p.keyboard.press('Space');
  const bg = await p.evaluate(() => getComputedStyle(document.body).backgroundColor);
  check('High-contrast mode keeps white background', bg === 'rgb(255, 255, 255)', bg);
  await p.keyboard.press('Space');
  await p.focus('#btnCustom'); await p.keyboard.press('Enter');
  check('Custom mapping opens', await p.evaluate(() => !document.getElementById('customBox').hidden));
  const nInputs = await p.evaluate(() => document.querySelectorAll('#mapGrid input').length);
  const unlabeled = await p.evaluate(() => Array.from(document.querySelectorAll('#mapGrid input')).filter(i => !document.querySelector('label[for="' + i.id + '"]')).length);
  check('every mapping input has a label', nInputs > 0 && unlabeled === 0, nInputs + ' inputs, ' + unlabeled + ' unlabeled');
  // scan mode
  await p.goto('file:///workspace/w4a-2027-demo/index.html'); // fresh page, custom mapping closed
  await p.evaluate(() => { const s = document.getElementById('scanSpeed'); s.value = 1; s.dispatchEvent(new Event('input')); });
  check('pause button hidden and not tabbable while scanning is off', await p.evaluate(() => document.getElementById('btnPauseScan').offsetParent === null));
  await p.click('#btnScan');
  await new Promise(r => setTimeout(r, 3500));
  const s1 = await p.evaluate(() => window.__scanState());
  check('scan moves highlight', s1.on && s1.idx >= 0, JSON.stringify(s1));
  await p.click('#btnPauseScan');
  const a = await p.evaluate(() => window.__scanState().idx);
  await new Promise(r => setTimeout(r, 7000));
  const s2 = await p.evaluate(() => window.__scanState());
  check('pause stops highlight', s2.paused && s2.idx === a, 'idx ' + a + ' -> ' + s2.idx);
  await p.click('#btnPauseScan');
  await new Promise(r => setTimeout(r, 3500));
  const s3 = await p.evaluate(() => window.__scanState());
  check('resume restarts highlight', !s3.paused && s3.idx !== a, JSON.stringify(s3));
  // move highlight to Run button then select with Space
  let guard = 0;
  while (guard++ < 80) {
    const cur = await p.evaluate(() => { const el = document.querySelector('.scan-focus'); return el ? el.id : null; });
    if (cur === 'btnRun') break;
    await new Promise(r => setTimeout(r, 300));
  }
  const cur = await p.evaluate(() => { const el = document.querySelector('.scan-focus'); return el ? el.id : null; });
  if (cur === 'btnRun') {
    await p.evaluate(() => { document.activeElement && document.activeElement.blur(); });
    await p.keyboard.press('Space');
    await p.waitForFunction(() => window.__lastResult && document.getElementById('verdict').textContent.indexOf('Overall') >= 0, { timeout: 60000 }).catch(() => {});
    check('single switch (Space) on highlighted Run button runs the test', await p.evaluate(() => document.getElementById('verdict').textContent.indexOf('Overall') >= 0), await p.evaluate(() => document.getElementById('verdict').textContent.slice(0, 120)));
  } else check('highlight reached Run button', false, 'stopped at ' + cur);
  // reflow: horizontal scrolling of the page at 320px
  for (const w of [320, 640]) {
    await p.setViewport({ width: w, height: 900 });
    const sw = await p.evaluate(() => ({ doc: document.documentElement.scrollWidth, win: window.innerWidth }));
    check('no page-level horizontal scroll at ' + w + 'px', sw.doc <= sw.win + 1, JSON.stringify(sw));
  }
  await p.setViewport({ width: 320, height: 900 });
  await p.click('#btnContrast');
  const sw = await p.evaluate(() => ({ doc: document.documentElement.scrollWidth, win: window.innerWidth }));
  check('no page-level horizontal scroll at 320px in large-text mode', sw.doc <= sw.win + 1, JSON.stringify(sw));
  // target sizes
  await p.setViewport({ width: 1280, height: 900 });
  await p.click('#btnContrast');
  const small = await p.evaluate(() => Array.from(document.querySelectorAll('button, a[href], input')).filter(e => e.offsetParent !== null && !e.classList.contains('skip')).map(e => { const r = e.getBoundingClientRect(); return { id: e.id || e.textContent.trim().slice(0, 20), w: Math.round(r.width), h: Math.round(r.height) }; }).filter(x => x.w < 44 || x.h < 44));
  check('targets at least 44x44 CSS px (WCAG 2.5.5)', small.length === 0, JSON.stringify(small));
  // live region text after run
  out.live = await p.evaluate(() => ({ polite: document.getElementById('livePolite').textContent, assertive: document.getElementById('liveAssertive').textContent }));
  await b.close();
  fs.writeFileSync('/workspace/w4a-2027-demo/functional_results.json', JSON.stringify(out, null, 2));
  for (const c of out.checks) console.log((c.ok ? 'PASS ' : 'FAIL ') + c.name + (c.detail ? ' | ' + c.detail : ''));
  console.log('tab order:', order.join(' > '));
  console.log('live:', JSON.stringify(out.live));
  const A = out['original_linear_a_universal_tester.html'].sets, B = out['index.html'].sets;
  console.log('original vs demo results identical:', JSON.stringify(A) === JSON.stringify(B));
})();
