# 24. Final polish: example code

Prompt: [24-final-polish.md](../../prompts/24-final-polish.md)

Shared values for the small inconsistencies, and a snippet that finds them.

```css
:root { --control-height: 2.75rem; --radius: .5rem; --icon: 1.25rem; }
button, input, select { min-height: var(--control-height); border-radius: var(--radius); font: inherit; }
.icon { width: var(--icon); height: var(--icon); flex: none; }
.amount { font-variant-numeric: tabular-nums; text-align: right; }
```

```js
for (const prop of ['height', 'borderRadius']) {
  const values = [...document.querySelectorAll('button,input,select')]
    .map(el => getComputedStyle(el)[prop]);
  console.log(prop, [...new Set(values)]);
}
```
