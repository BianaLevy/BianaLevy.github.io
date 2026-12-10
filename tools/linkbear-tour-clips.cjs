const { chromium } = require('playwright'); const { slow, clip } = require('/home/claude/scripts/clipper.cjs');
const OUT = '/home/claude/shots/clips';
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  for (const theme of ['light', 'dark']) {
    const page = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
    await page.goto('http://127.0.0.1:8097/?step=0&theme=' + theme); await page.waitForTimeout(800);
    await slow(page);
    for (let i = 0; i < 6; i++) {
      await page.evaluate(([i, th]) => { history.replaceState(null, '', `?step=${i}&theme=${th}`); }, [i, theme]);
      await page.reload(); await slow(page);
      console.log(theme, i, await clip(page, `${OUT}/linkbear-${theme}-${i}.mp4`, 4.6));
    }
    await page.close();
  }
  await browser.close();
})();
