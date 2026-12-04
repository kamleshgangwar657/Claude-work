const { chromium } = require('playwright');
const fs = require('fs');
const D = process.argv[2];
(async () => {
  const ctx = await chromium.launchPersistentContext(D + '/profile', { viewport: { width: 1280, height: 800 }, acceptDownloads: true });
  const page = ctx.pages()[0] || await ctx.newPage();
  await page.goto('https://muse.ai', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(8000);
  await page.screenshot({ path: D + '/relaunch.png' });
  fs.writeFileSync(D + '/out.txt', 'READY ' + page.url());
  const end = Date.now() + 5*60*60*1000;
  while (Date.now() < end) {
    const f = D + '/cmd.js';
    if (fs.existsSync(f)) {
      const src = fs.readFileSync(f, 'utf8'); fs.unlinkSync(f);
      try { const r = await eval('(async()=>{' + src + '})()'); fs.writeFileSync(D + '/out.txt', 'OK ' + String(r)); }
      catch (e) { fs.writeFileSync(D + '/out.txt', 'ERR ' + e.message); }
    }
    await new Promise(r => setTimeout(r, 500));
  }
  await ctx.close();
})().catch(e => { fs.writeFileSync(D + '/out.txt', 'FATAL ' + e.stack); process.exit(1); });
