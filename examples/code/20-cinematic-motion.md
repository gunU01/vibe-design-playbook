# 20. Decide on scroll and 3D effects: example code

Prompt: [20-cinematic-motion.md](../../prompts/20-cinematic-motion.md)

A scroll reveal as progressive enhancement: content is visible by default, and motion is added only where supported and wanted.

```html
<section class="reveal">
  <h2>From clay to bowl</h2>
  <p>Shape, dry, glaze, fire.</p>
</section>
```

```css
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .reveal {
      animation: rise linear both;
      animation-timeline: view();
      animation-range: entry 0% entry 60%;
    }
  }
}
@keyframes rise {
  from { opacity: 0; transform: translateY(2rem); }
  to { opacity: 1; transform: none; }
}
```

For 3D or video, keep a still image as the default and load the heavy asset only after the same checks pass.
