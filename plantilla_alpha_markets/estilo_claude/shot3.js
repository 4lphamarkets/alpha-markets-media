const { chromium } = require('playwright');
const [,, a, b, step] = process.argv;
(async () => {
  const br = await chromium.launch();
  const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto('file:///home/claude/btc_test/pce2_r.html');
  await pg.evaluate(() => document.fonts.ready);
  await pg.waitForTimeout(500);
  for (let f = +a; f <= +b; f += (+step || 1)) {
    await pg.evaluate(t => render(t), f / 30);
    await pg.screenshot({ path: `/home/claude/btc_test/frames3/f${String(f).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 95 });
  }
  await br.close();
})();
