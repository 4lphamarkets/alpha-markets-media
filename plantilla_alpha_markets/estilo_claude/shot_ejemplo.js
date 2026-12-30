const { chromium } = require('playwright');
const [,, a, b, mode] = process.argv;
(async () => {
  const br = await chromium.launch({args:['--allow-file-access-from-files']});
  const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  pg.on('pageerror', e => { console.error('ERR', e.message); process.exit(1); });
  await pg.goto('file:///tmp/claude-0/fed/v.html');
  await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(500);
  const list = mode === 't' ? a.split(',').map(Number) : null;
  if (list) { for (const t of list) { await pg.evaluate(t => render(t), t); await pg.screenshot({ path: `prev_${t}.jpg` }); } }
  else for (let f = +a; f < +b; f++) { await pg.evaluate(t => render(t), f / 30); await pg.screenshot({ path: `frames/f${String(f).padStart(4,'0')}.jpg`, type:'jpeg', quality:93 }); }
  await br.close();
})();
