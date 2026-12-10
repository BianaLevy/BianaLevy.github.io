const { chromium } = require('playwright'); const { slow, clip } = require('/home/claude/scripts/clipper.cjs');
const { openParis } = require('/home/claude/tripro/marketing/promo-video/capture/paris.cjs');
const OUT = '/home/claude/shots/clips';
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  for (const theme of ['light', 'dark']) {
    const r = await openParis(browser, { path: '/welcome?tour=1', viewport: { width: 390, height: 844 }, dpr: 2, dark: theme === 'dark' });
    await r.context.addInitScript((t) => localStorage.setItem('theme', t), theme);
    await r.page.reload({ waitUntil: 'domcontentloaded' }); const page = r.page; await page.waitForTimeout(4000);
    await slow(page);
    const tabs = page.getByRole('tab');
    for (let i = 0; i < 7; i++) { await tabs.nth(i).click(); await page.waitForTimeout(3200); console.log(theme, i, await clip(page, `${OUT}/trippro-${theme}-${i}.mp4`, 4)); }
    await r.context.close();
  }
  await browser.close();
})();
