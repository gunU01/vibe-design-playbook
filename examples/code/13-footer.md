# 13. Improve footer information architecture: example code

Prompt: [13-footer.md](../../prompts/13-footer.md)

Grouped links with headings, in the same order on every screen width. Use only pages that exist.

```html
<footer class="footer">
  <p>Evening pottery classes.</p>
  <nav aria-label="Footer">
    <section>
      <h2>Classes</h2>
      <ul><li><a href="/classes">Open dates</a></li><li><a href="/pricing">Pricing</a></li></ul>
    </section>
    <section>
      <h2>Support</h2>
      <ul><li><a href="/contact">Contact</a></li><li><a href="/refunds">Refunds</a></li></ul>
    </section>
    <section>
      <h2>Legal</h2>
      <ul><li><a href="/terms">Terms</a></li><li><a href="/privacy">Privacy</a></li></ul>
    </section>
  </nav>
</footer>
```

```css
.footer { width: min(100% - 2rem, 64rem); margin-inline: auto; padding-block: 2rem; }
.footer nav { display: grid; grid-template-columns: repeat(auto-fit, minmax(10rem, 1fr)); gap: 2rem; }
.footer h2 { font-size: .875rem; }
.footer ul { list-style: none; padding: 0; margin: 0; }
.footer a { display: inline-block; padding-block: .25rem; }
```
