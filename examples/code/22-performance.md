# 22. Check the performance impact of design changes: example code

Prompt: [22-performance.md](../../prompts/22-performance.md)

Cheap fixes for common costs, and a console measurement of LCP and layout shift. These are lab numbers from one device.

```html
<img src="/images/hero.webp" width="1200" height="800" fetchpriority="high" alt="Studio wheels by the window">
<img src="/images/shelf.webp" width="600" height="400" loading="lazy" alt="Glazed bowls on a shelf">
```

```css
@font-face { font-family: "Brand"; src: url("/fonts/brand.woff2") format("woff2"); font-display: swap; }
```

```js
new PerformanceObserver(list => {
  const last = list.getEntries().at(-1);
  console.log('LCP ms', Math.round(last.startTime), last.element);
}).observe({ type: 'largest-contentful-paint', buffered: true });

let shift = 0;
new PerformanceObserver(list => {
  for (const entry of list.getEntries()) if (!entry.hadRecentInput) shift += entry.value;
  console.log('layout shift total', shift.toFixed(3));
}).observe({ type: 'layout-shift', buffered: true });
```

`layout-shift` is only available in Chromium browsers. The total above is a simple sum, not the windowed CLS score.

```bash
npx lighthouse http://localhost:3000 --only-categories=performance --view
```
