# 02. Audit the current screen: example code

Prompt: [02-design-audit.md](../../prompts/02-design-audit.md)

A console snippet that collects facts for the audit. It reports candidates to look at, not verdicts.

```js
const all = [...document.querySelectorAll('body *')].filter(el => el.getClientRects().length);
const count = prop => Object.entries(all.reduce((acc, el) => {
  const value = getComputedStyle(el)[prop];
  acc[value] = (acc[value] || 0) + 1;
  return acc;
}, {})).sort((a, b) => b[1] - a[1]);

console.table(count('fontSize'));
console.table(count('color'));

const smallTargets = [...document.querySelectorAll('a[href],button,input,select')].filter(el => {
  const r = el.getBoundingClientRect();
  return r.width && (r.width < 24 || r.height < 24);
});
console.log('targets under 24px:', smallTargets);
console.log('images without alt:', [...document.querySelectorAll('img:not([alt])')]);
console.log('horizontal scroll:', document.documentElement.scrollWidth > innerWidth);
```
