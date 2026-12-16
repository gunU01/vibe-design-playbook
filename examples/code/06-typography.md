# 06. Improve typography: example code

Prompt: [06-typography.md](../../prompts/06-typography.md)

A short type scale with safe wrapping for Korean and long English strings.

```css
body {
  font-family: system-ui, -apple-system, "Apple SD Gothic Neo", "Noto Sans KR", sans-serif;
  font-size: 1rem;
  line-height: 1.6;
}
h1 { font-size: clamp(1.75rem, 1.2rem + 2.5vw, 3rem); line-height: 1.2; text-wrap: balance; }
h2 { font-size: clamp(1.375rem, 1.1rem + 1.2vw, 2rem); line-height: 1.3; }
p  { max-width: 65ch; text-wrap: pretty; }
:lang(ko) { word-break: keep-all; }
h1, h2, p, a { overflow-wrap: anywhere; }
.secondary { font-size: .875rem; color: #57534e; }
button { font: inherit; line-height: 1.2; min-height: 2.75rem; padding: .5rem 1rem; }
```
