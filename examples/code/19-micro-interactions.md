# 19. Add small motion: example code

Prompt: [19-micro-interactions.md](../../prompts/19-micro-interactions.md)

An expand panel: the trigger, both states and reduced motion. Repeated clicks reverse the transition cleanly.

```html
<button id="more" type="button" aria-expanded="false" aria-controls="details">Class details</button>
<div id="details" class="panel" inert>
  <div><p>Two hours. Aprons provided.</p></div>
</div>
```

```css
.panel { display: grid; grid-template-rows: 0fr; opacity: 0; transition: grid-template-rows 200ms ease-out, opacity 200ms ease-out; }
.panel > div { overflow: hidden; }
.panel.open { grid-template-rows: 1fr; opacity: 1; }
@media (prefers-reduced-motion: reduce) { .panel { transition: none; } }
```

```js
const more = document.querySelector('#more');
const panel = document.querySelector('#details');
more.addEventListener('click', () => {
  const open = panel.classList.toggle('open');
  panel.inert = !open;
  more.setAttribute('aria-expanded', String(open));
});
```

The 200ms value is a proposal, not a measurement. Tune it on a device.
