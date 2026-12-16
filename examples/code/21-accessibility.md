# 21. Check and fix accessibility: example code

Prompt: [21-accessibility.md](../../prompts/21-accessibility.md)

Skip link, visible focus, a modal that returns focus, and reduced motion.

```html
<a class="skip" href="#main">Skip to content</a>
<main id="main" tabindex="-1">
  <button id="open" type="button">Cancel booking</button>
  <dialog id="confirm" aria-labelledby="confirm-title">
    <h2 id="confirm-title">Cancel this booking?</h2>
    <form method="dialog">
      <button value="keep">Keep booking</button>
      <button value="cancel">Cancel booking</button>
    </form>
  </dialog>
</main>
```

```css
.skip { position: absolute; left: -999rem; }
.skip:focus { left: 1rem; top: 1rem; background: #fff; color: #000; padding: .5rem 1rem; }
:focus-visible { outline: 3px solid #1d4ed8; outline-offset: 2px; }
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; scroll-behavior: auto !important; }
}
```

```js
// showModal() traps focus, closes on Escape and restores focus on close.
const dialog = document.querySelector('#confirm');
document.querySelector('#open').addEventListener('click', () => {
  dialog.returnValue = '';
  dialog.showModal();
});
dialog.addEventListener('close', () => {
  if (dialog.returnValue === 'cancel') console.log('cancel the booking here');
});
```
