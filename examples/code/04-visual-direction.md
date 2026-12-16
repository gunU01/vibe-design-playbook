# 04. Compare two visual directions: example code

Prompt: [04-visual-direction.md](../../prompts/04-visual-direction.md)

Two directions as token sets over the same markup, so only the visual decisions change.

```html
<body data-direction="calm">
  <button id="switch" type="button">Switch direction</button>
  <article>
    <h1>Trial pottery class</h1>
    <p>Two hours, all materials included.</p>
    <a class="action" href="#book">Book a trial class</a>
  </article>
</body>
```

```css
[data-direction="calm"]  { --bg: #faf8f5; --text: #222; --accent: #1f5f4a; --title: 2rem; --gap: 1.5rem; --radius: 4px; }
[data-direction="dense"] { --bg: #ffffff; --text: #111; --accent: #1746a2; --title: 1.5rem; --gap: .75rem; --radius: 8px; }
body { background: var(--bg); color: var(--text); font-family: system-ui, sans-serif; }
article { display: grid; gap: var(--gap); max-width: 36rem; justify-items: start; }
h1 { font-size: var(--title); margin: 0; }
p { margin: 0; }
.action { background: var(--accent); color: #fff; padding: .75rem 1.25rem; border-radius: var(--radius); }
```

```js
document.querySelector('#switch').addEventListener('click', () => {
  const { dataset } = document.body;
  dataset.direction = dataset.direction === 'calm' ? 'dense' : 'calm';
});
```
