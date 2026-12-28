
const puppeteer = require('puppeteer-core');
(async () => {
  const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox'] });
  const p = await b.newPage();
  await p.goto('file:///workspace/w4a-2027-demo/index.html');
  for (const [w, mode] of [[320, null], [320, '#btnContrast'], [320, '#btnCustom']]) {
    await p.setViewport({ width: w, height: 900 });
    if (mode) await p.click(mode);
    const res = await p.evaluate(() => {
      const win = window.innerWidth; const bad = [];
      document.querySelectorAll('body *').forEach(e => { const r = e.getBoundingClientRect(); if (r.right > win + 1 && r.right < 460 + 0 && r.width > 0 && !e.closest('.table-wrap') && getComputedStyle(e).position !== 'absolute') bad.push((e.tagName + (e.id ? '#' + e.id : '') + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ').join('.') : '')) + ' right=' + Math.round(r.right) + ' w=' + Math.round(r.width)); });
      return { doc: document.documentElement.scrollWidth, win, bad: bad.slice(0, 15) };
    });
    console.log(w, mode, JSON.stringify(res, null, 1));
    if (mode) await p.click(mode);
  }
  await b.close();
})();
