# 15. Handle mobile and long content: example code

Prompt: [15-responsive.md](../../prompts/15-responsive.md)

A grid that needs no breakpoint, media that cannot overflow, and a check for what still does.

```css
*, *::before, *::after { box-sizing: border-box; }
img, video, iframe { max-width: 100%; }
img, video { height: auto; }
.cards { display: grid; gap: 1rem; grid-template-columns: repeat(auto-fit, minmax(min(100%, 18rem), 1fr)); }
.cards > * { min-width: 0; overflow-wrap: anywhere; }
.table-wrap { overflow-x: auto; }
```

```js
// Lists elements that stick out past the viewport.
console.log([...document.querySelectorAll('body *')].filter(el => {
  const r = el.getBoundingClientRect();
  return r.width && (r.right > document.documentElement.clientWidth + 1 || r.left < -1);
}));
```
