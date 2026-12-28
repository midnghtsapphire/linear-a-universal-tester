
const puppeteer = require('puppeteer-core');
(async () => {
  const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox'] });
  const p = await b.newPage(); await p.setViewport({width:320,height:900});
  await p.goto('file:///workspace/w4a-2027-demo/index.html');
  await p.click('#btnCustom');
  await p.addScriptTag({ path: require.resolve('axe-core/axe.min.js') });
  const r = await p.evaluate(async () => { const r = await axe.run(document, { runOnly: ['color-contrast','color-contrast-enhanced'] }); return r.incomplete.concat(r.violations).map(v => v.id + ' ' + v.nodes.map(n => n.target.join(' ') + ' :: ' + (n.any.concat(n.all).map(c => c.message).join(' | '))).join(' ;; ')); });
  console.log(r.join('\n'));
  await p.setViewport({width:1280,height:900});
  for (const m of [[], ['#btnContrast']]) {
    for (const c of m) await p.click(c);
    const r2 = await p.evaluate(async () => { const r = await axe.run(document, { runOnly: ['color-contrast-enhanced'] }); return {v: r.violations.map(v=>v.nodes.length), inc: r.incomplete.map(v=>v.nodes.map(n=>n.target.join(' '))), pass: r.passes.map(v=>v.nodes.length)}; });
    console.log('desktop enhanced', m.join(','), JSON.stringify(r2));
  }
  await b.close();
})();
