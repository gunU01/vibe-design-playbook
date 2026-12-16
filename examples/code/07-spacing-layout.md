# 07. Improve spacing and alignment: example code

Prompt: [07-spacing-layout.md](../../prompts/07-spacing-layout.md)

One content width, one alignment axis, small gaps inside a group and large gaps between groups.

```html
<main class="page">
  <section class="group">
    <h2>Upcoming classes</h2>
    <p>Pick a date that works for you.</p>
  </section>
  <section class="group">
    <h2>Location</h2>
    <p>Second floor, next to the library.</p>
  </section>
</main>
```

```css
.page {
  width: min(100% - 2rem, 64rem);
  margin-inline: auto;
  display: grid;
  gap: 3rem;
}
.group { display: grid; gap: .5rem; min-width: 0; }
.group > * { margin: 0; }
```
