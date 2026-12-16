# 23. Review before and after: example code

Prompt: [23-before-after-review.md](../../prompts/23-before-after-review.md)

Takes the same screenshots before and after a change. Requires Playwright in your project (`npm i -D playwright` and `npx playwright install chromium`).

```js
// shots.mjs — usage: node shots.mjs http://localhost:3000 before
import { chromium } from 'playwright';

const [url, label] = process.argv.slice(2);
if (!url || !label) throw new Error('usage: node shots.mjs <url> <label>');

const browser = await chromium.launch();
for (const [name, width, height] of [['mobile', 390, 844], ['desktop', 1440, 900]]) {
  const page = await browser.newPage({ viewport: { width, height }, reducedMotion: 'reduce' });
  await page.goto(url, { waitUntil: 'networkidle' });
  await page.screenshot({ path: `shots/${label}-${name}.png`, fullPage: true });
  await page.close();
}
await browser.close();
```

| Problem from the brief | Result | Evidence |
| --- | --- | --- |
| Button not visible on mobile | pass / unresolved / cannot verify | screenshot names |
