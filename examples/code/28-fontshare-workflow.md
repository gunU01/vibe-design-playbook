# 28. Choose and apply a Fontshare font: example code

Prompt: [28-fontshare-workflow.md](../../prompts/28-fontshare-workflow.md)

Self-hosted font with a Korean fallback. Download the files from Fontshare yourself and check the license; no font files are stored in this repository.

```css
@font-face {
  font-family: "Satoshi";
  src: url("/fonts/Satoshi-Variable.woff2") format("woff2");
  font-weight: 300 900;
  font-display: swap;
}
:root { --font: "Satoshi", "Apple SD Gothic Neo", "Noto Sans KR", system-ui, sans-serif; }
body { font-family: var(--font); }
:lang(ko) { word-break: keep-all; line-height: 1.7; }
```

```js
document.fonts.load('1rem "Satoshi"').then(faces => {
  console.log(faces.length ? 'font loaded' : 'no matching font face');
}).catch(() => console.log('font failed; fallback in use'));
```
