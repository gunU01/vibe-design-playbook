# 25. Apply a MotionSites design to existing code: example code

Prompt: [25-motionsites-workflow.md](../../prompts/25-motionsites-workflow.md)

An adapter pattern for bringing a design you are entitled to use into existing code: your data and handlers stay, only the presentation changes. No MotionSites material is included here.

| Source part | Existing component | Action |
| --- | --- | --- |
| Hero layout | `Hero` | restyle |
| Signup button | `SignupForm` | keep behavior |
| Background video | none | add poster image first |

```html
<section class="hero-media">
  <video muted loop playsinline preload="none" poster="/images/hero-still.jpg" aria-hidden="true">
    <source src="/video/hero.mp4" type="video/mp4">
  </video>
  <h1>Your real headline</h1>
</section>
```

```js
const video = document.querySelector('.hero-media video');
const allowed = matchMedia('(prefers-reduced-motion: no-preference) and (min-width: 48rem)');
const sync = () => (allowed.matches ? video.play().catch(() => {}) : video.pause());
allowed.addEventListener('change', sync);
sync();
```

Add a visible pause control if the video runs longer than five seconds.
