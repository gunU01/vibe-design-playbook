# 26. Brief for editing in MotionSites Studio: example code

Prompt: [26-studio-customization.md](../../prompts/26-studio-customization.md)

Keep brand facts in one object and fill the exported markup from it, so demo copy is easy to find.

```html
<h1 data-brand="headline"></h1>
<p data-brand="description"></p>
<a data-brand="action" href="/classes"></a>
```

```js
const brand = {
  headline: 'Book a pottery class',
  description: 'Small evening classes for first-timers.',
  action: 'See open dates',
};
document.querySelectorAll('[data-brand]').forEach(el => {
  const value = brand[el.dataset.brand];
  if (!value) console.warn('missing brand value:', el.dataset.brand);
  el.textContent = value ?? '';
});
```

```bash
# Look for leftover demo content in the exported code.
grep -rniE 'lorem|acme|your company|example\.com|href="#"' src
```

In a production site, render these values on the server or at build time.
