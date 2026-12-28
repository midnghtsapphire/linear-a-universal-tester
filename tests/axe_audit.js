
const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');
const axePath = require.resolve('axe-core/axe.min.js');
const file = process.argv[2];
const out = process.argv[3] || 'axe.json';
const modes = JSON.parse(process.argv[4] || '[{}]');
(async () => {
  const browser = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox', '--allow-file-access-from-files'] });
  const results = [];
  for (const mode of modes) {
    const page = await browser.newPage();
    await page.setViewport({ width: mode.width || 1280, height: 900 });
    const errors = [];
    page.on('pageerror', e => errors.push(String(e)));
    page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    await page.goto('file://' + path.resolve(file), { waitUntil: 'load' });
    for (const sel of (mode.clicks || [])) { await page.click(sel); }
    if (mode.run) { await page.click('#btnRun'); await new Promise(r => setTimeout(r, mode.wait || 8000)); }
    if (mode.zoom) { await page.evaluate(z => { document.body.style.zoom = z; }, mode.zoom); }
    await page.addScriptTag({ path: axePath });
    const res = await page.evaluate(async () => {
      return await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a','wcag2aa','wcag2aaa','wcag21a','wcag21aa','wcag22aa','best-practice'] } });
    });
    const summary = {
      mode: mode.name || 'default',
      violations: res.violations.map(v => ({ id: v.id, impact: v.impact, tags: v.tags.filter(t=>t.startsWith('wcag')), help: v.help, nodes: v.nodes.length, targets: v.nodes.slice(0,5).map(n => n.target.join(' ')), detail: v.nodes.slice(0,3).map(n => n.failureSummary) })),
      incomplete: res.incomplete.map(v => ({ id: v.id, impact: v.impact, nodes: v.nodes.length, targets: v.nodes.slice(0,5).map(n => n.target.join(' ')) })),
      passes: res.passes.length,
      inapplicable: res.inapplicable.length,
      errors,
    };
    results.push(summary);
    if (mode.shot) await page.screenshot({ path: mode.shot, fullPage: true });
    await page.close();
  }
  fs.writeFileSync(out, JSON.stringify(results, null, 2));
  for (const s of results) {
    console.log('== ' + s.mode + ' | passes ' + s.passes + ' | violations ' + s.violations.length + ' | incomplete ' + s.incomplete.length + ' | js errors ' + s.errors.length);
    for (const v of s.violations) console.log('  V', v.id, v.impact, v.tags.join(','), 'nodes', v.nodes, JSON.stringify(v.targets), JSON.stringify(v.detail).slice(0, 400));
    for (const v of s.incomplete) console.log('  I', v.id, v.impact, 'nodes', v.nodes, JSON.stringify(v.targets));
    for (const e of s.errors) console.log('  E', e);
  }
  await browser.close();
})();
