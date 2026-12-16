# 09. Improve the hero message and layout: example code

Prompt: [09-hero.md](../../prompts/09-hero.md)

Headline, explanation, one primary action, the condition next to it, then the real product screen.

```html
<section class="hero">
  <div>
    <h1>Book a pottery class from your phone</h1>
    <p>Small evening classes for first-timers. All materials included.</p>
    <p class="actions">
      <a class="primary" href="/classes">See open dates</a>
      <a href="/studio">Visit the studio</a>
    </p>
    <p class="note">No account needed. You pay at the studio.</p>
  </div>
  <img src="/images/booking-screen.png" width="640" height="480" alt="List of class dates with open seats">
</section>
```

```css
.hero { display: grid; gap: 2rem; align-items: center; width: min(100% - 2rem, 70rem); margin: 3rem auto; }
.hero img { max-width: 100%; height: auto; }
.actions { display: flex; flex-wrap: wrap; gap: 1rem; align-items: center; }
.primary { background: #1d4ed8; color: #fff; padding: .75rem 1.25rem; border-radius: .5rem; }
@media (min-width: 48rem) { .hero { grid-template-columns: 1fr 1fr; } }
```

The product, text and image path are invented. Use real ones.
