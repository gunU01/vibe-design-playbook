# 18. Clean up images and icons: example code

Prompt: [18-imagery.md](../../prompts/18-imagery.md)

Reserved image size, a fallback when loading fails, and icons that follow text color.

```html
<figure class="shot">
  <img src="/images/class.jpg" width="800" height="600" loading="lazy" alt="Two students shaping bowls on wheels">
</figure>
<button type="button">
  <svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">
    <path d="M10 4v12M4 10h12"/>
  </svg>
  Add date
</button>
```

```css
.shot { aspect-ratio: 4 / 3; background: #e7e5e4; margin: 0; }
.shot img { width: 100%; height: 100%; object-fit: cover; }
.shot.failed img { display: none; }
.shot.failed::after { content: "Photo unavailable"; display: grid; place-items: center; height: 100%; }
button svg { vertical-align: middle; }
```

```js
document.querySelectorAll('.shot img').forEach(img => {
  const fail = () => img.parentElement.classList.add('failed');
  if (img.complete && !img.naturalWidth) fail();
  else img.addEventListener('error', fail);
});
```
