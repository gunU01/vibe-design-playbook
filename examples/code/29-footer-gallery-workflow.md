# 29. Apply a Footer Design example: example code

Prompt: [29-footer-gallery-workflow.md](../../prompts/29-footer-gallery-workflow.md)

The layout idea common to large footers (big wordmark, link columns, legal line) written from scratch. Include the large type only if it earns its space.

```html
<footer class="big-footer">
  <p class="wordmark">CLAYROOM</p>
  <nav aria-label="Footer">
    <a href="/classes">Classes</a>
    <a href="/contact">Contact</a>
    <a href="/privacy">Privacy</a>
  </nav>
  <p><small>© Clayroom</small></p>
</footer>
```

```css
.big-footer { container-type: inline-size; padding: 2rem 1rem; }
.wordmark { font-size: 16cqi; font-weight: 800; line-height: 1; margin: 0; white-space: nowrap; }
.big-footer nav { display: flex; flex-wrap: wrap; gap: .5rem 2rem; margin-block: 2rem; }
```
