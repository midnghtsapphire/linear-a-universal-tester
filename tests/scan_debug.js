
const puppeteer = require('puppeteer-core');
(async () => {
  const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox'] });
  const p = await b.newPage();
  await p.goto('file:///workspace/w4a-2027-demo/index.html');
  console.log('custom hidden before', await p.evaluate(() => document.getElementById('customBox').hidden));
  await p.click('#btnScan');
  await p.evaluate(() => { const s = document.getElementById('scanSpeed'); s.value = 1; s.dispatchEvent(new Event('input')); });
  const seen = [];
  for (let i = 0; i < 30; i++) {
    await new Promise(r => setTimeout(r, 1000));
    seen.push(await p.evaluate(() => { const el = document.querySelector('.scan-focus'); return el ? (el.id || el.textContent.trim().slice(0, 15)) : null; }));
    if (seen[seen.length - 1] === 'btnRun' && seen.length > 3) break;
  }
  console.log(seen.join(' > '));
  const before = await p.evaluate(() => document.getElementById('verdict').textContent);
  await p.keyboard.press('Space');
  await new Promise(r => setTimeout(r, 6000));
  console.log('verdict before:', before.trim(), '| after:', (await p.evaluate(() => document.getElementById('verdict').textContent)).trim().slice(0, 150));
  console.log('live assertive:', await p.evaluate(() => document.getElementById('liveAssertive').textContent));
  await b.close();
})();
