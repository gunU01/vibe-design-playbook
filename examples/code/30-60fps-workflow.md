# 30. Analyze and reproduce a 60fps motion: example code

Prompt: [30-60fps-workflow.md](../../prompts/30-60fps-workflow.md)

A press-and-release motion written from a storyboard, using the Web Animations API. The timing is a proposed value; compare with your reference and tune.

| Trigger | Start | Moving element | End |
| --- | --- | --- | --- |
| click | scale 1 | heart button | scale 1, pressed state toggled |

```html
<button id="like" type="button" aria-pressed="false">♥ Save</button>
```

```js
const like = document.querySelector('#like');
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
let running;
like.addEventListener('click', () => {
  like.setAttribute('aria-pressed', String(like.getAttribute('aria-pressed') !== 'true'));
  running?.cancel();
  if (reduced.matches) return;
  running = like.animate(
    [{ transform: 'scale(1)' }, { transform: 'scale(.9)' }, { transform: 'scale(1.08)' }, { transform: 'scale(1)' }],
    { duration: 320, easing: 'ease-out' },
  );
});
```

```css
#like[aria-pressed="true"] { color: #be123c; font-weight: 700; }
```
