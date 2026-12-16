# 03. Extract principles from a reference: example code

Prompt: [03-reference-analysis.md](../../prompts/03-reference-analysis.md)

Run this on the reference page and on your own page, then compare the two outputs. It reads computed styles; it does not copy code or assets.

```js
const pick = selector => {
  const el = document.querySelector(selector);
  if (!el) return null;
  const s = getComputedStyle(el);
  return {
    selector,
    size: s.fontSize,
    weight: s.fontWeight,
    lineHeight: s.lineHeight,
    color: s.color,
    width: Math.round(el.getBoundingClientRect().width),
    left: Math.round(el.getBoundingClientRect().left),
    marginBottom: s.marginBottom,
  };
};
console.table(['h1', 'h2', 'p', 'button', 'a', 'main'].map(pick).filter(Boolean));
```
