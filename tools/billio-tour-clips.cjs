const { chromium } = require('playwright'); const { slow, clip } = require('/home/claude/scripts/clipper.cjs');
const OUT = '/home/claude/shots/clips'; const BASE = 'http://127.0.0.1:3000';
const now = Date.now(); const U = '11111111-1111-4111-8111-111111111111';
const user = { id: U, aud: 'authenticated', role: 'authenticated', email: '', is_anonymous: true, user_metadata: {}, app_metadata: {}, created_at: new Date(now - 3600e3).toISOString() };
const session = { access_token: 'x.eyJzdWIiOiIxIn0.x', token_type: 'bearer', expires_in: 3600, expires_at: Math.floor(now / 1000) + 36000, refresh_token: 'r', user };
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  for (const loc of (process.env.LOCS || 'he,en').split(',')) for (const theme of ['light', 'dark']) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, colorScheme: theme, locale: loc === 'en' ? 'en-US' : 'he-IL' });
    if (loc === 'en') await ctx.addCookies([{ name: 'billio_locale', value: 'en', url: BASE }]);
    await ctx.addInitScript(([th, ses]) => { localStorage.setItem('sb-zmuqgsylzjqzlwrsufsy-auth-token', JSON.stringify(ses)); localStorage.setItem('billio_theme', th); localStorage.setItem('billio_welcome_v1', '1'); localStorage.setItem('billio_tour_v2', '1'); localStorage.setItem('billio_seen_version', '99.0.0'); const d = new Date(); localStorage.setItem('billio_signin_day', `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`); }, [theme, session]);
    await ctx.route(/supabase\.co/, (r) => { const u = new URL(r.request().url()).pathname; const one = (r.request().headers()['accept'] || '').includes('vnd.pgrst.object');
      const b = u.startsWith('/auth/v1/user') ? user : u.startsWith('/auth') ? session : u.startsWith('/rest/v1/rpc') ? null : (one ? null : []);
      return r.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(b) }); });
    const page = await ctx.newPage();
    await page.goto(BASE + '/'); await page.waitForTimeout(2500);
    await slow(page);
    await page.getByRole('button', { name: /איך זה עובד|How it works/ }).first().click();
    for (let i = 0; i < 7; i++) {
      if (i > 0) await page.getByRole('button', { name: /^הבא$|^Next$/ }).first().click();
      const n = await clip(page, `${OUT}/billio-${loc}-${theme}-${i}.mp4`, 4.6);
      console.log(loc, theme, i, n);
    }
    await ctx.close();
  }
  await browser.close();
})();
