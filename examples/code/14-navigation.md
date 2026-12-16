# 14. Improve navigation: example code

Prompt: [14-navigation.md](../../prompts/14-navigation.md)

A mobile menu with current-page marking, Escape to close, and focus returned to the toggle.

```html
<header>
  <button id="toggle" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
  <nav id="menu" aria-label="Main" hidden>
    <a href="/classes" aria-current="page">Classes</a>
    <a href="/pricing">Pricing</a>
    <a href="/studio">Studio</a>
  </nav>
</header>
```

```css
#menu:not([hidden]) { display: grid; gap: .5rem; }
[aria-current="page"] { font-weight: 700; text-decoration: underline; }
html { scroll-padding-top: 4rem; }
```

```js
const toggle = document.querySelector('#toggle');
const menu = document.querySelector('#menu');
function setOpen(open) {
  menu.hidden = !open;
  toggle.setAttribute('aria-expanded', String(open));
}
toggle.addEventListener('click', () => setOpen(menu.hidden));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && !menu.hidden) {
    setOpen(false);
    toggle.focus();
  }
});
```
