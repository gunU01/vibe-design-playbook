# 08. Clean up color and surfaces: example code

Prompt: [08-color-surface.md](../../prompts/08-color-surface.md)

Role colors, a selected state that does not rely on color alone, and a contrast calculator for real color pairs.

```css
:root { --bg: #fff; --text: #1c1917; --accent: #1d4ed8; --border: #78716c; }
.button { background: var(--accent); color: #fff; border: 2px solid var(--accent); }
.button:hover { filter: brightness(.9); }
.button:focus-visible { outline: 3px solid var(--text); outline-offset: 2px; }
.button:disabled { background: var(--bg); color: #57534e; border-style: dashed; border-color: var(--border); }
.option[aria-pressed="true"] { border: 2px solid var(--accent); font-weight: 700; }
.option[aria-pressed="true"]::before { content: "✓ "; }
```

```js
// Works in Node or the browser. Takes 6-digit hex colors.
function contrast(a, b) {
  const luminance = hex => {
    const [r, g, bl] = [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16) / 255)
      .map(c => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
    return 0.2126 * r + 0.7152 * g + 0.0722 * bl;
  };
  const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x);
  return (hi + 0.05) / (lo + 0.05);
}
console.log(contrast('#1c1917', '#ffffff').toFixed(2));
```
