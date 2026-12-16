# 27. Apply a CTA Gallery example: example code

Prompt: [27-cta-gallery-workflow.md](../../prompts/27-cta-gallery-workflow.md)

A closing CTA block built from principles (one message, one action, one condition), not from a copied design.

```html
<section class="cta" aria-labelledby="cta-title">
  <h2 id="cta-title">Try one class first</h2>
  <p>Two hours, materials included.</p>
  <a href="/classes">See open dates</a>
  <p><small>No account needed.</small></p>
</section>
```

```css
.cta { text-align: center; padding: 3rem 1rem; background: #f5f5f4; }
.cta a { display: inline-block; background: #1d4ed8; color: #fff; padding: .75rem 1.5rem; border-radius: .5rem; }
.cta a:hover { background: #1e40af; }
.cta a:focus-visible { outline: 3px solid #1c1917; outline-offset: 2px; }
```

| Event to propose | Denominator |
| --- | --- |
| `cta_click` | visitors who saw the block |
