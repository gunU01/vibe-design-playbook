# 11. Improve the pricing comparison: example code

Prompt: [11-pricing.md](../../prompts/11-pricing.md)

A real table keeps features on the same row and stays readable to screen readers. Prices are invented.

```html
<div class="scroll" role="region" aria-labelledby="plans" tabindex="0">
  <table>
    <caption id="plans">Plans, billed monthly, tax included</caption>
    <thead>
      <tr><th scope="col">Feature</th><th scope="col">Starter<br>$10 / month</th><th scope="col">Studio<br>$25 / month</th></tr>
    </thead>
    <tbody>
      <tr><th scope="row">Classes per month</th><td>2</td><td>8</td></tr>
      <tr><th scope="row">Glazing included</th><td>No</td><td>Yes</td></tr>
      <tr><th scope="row">Choose</th><td><a href="/join?plan=starter">Choose Starter</a></td><td><a href="/join?plan=studio">Choose Studio</a></td></tr>
    </tbody>
  </table>
</div>
```

```css
.scroll { overflow-x: auto; }
table { border-collapse: collapse; width: 100%; min-width: 30rem; font-variant-numeric: tabular-nums; }
th, td { border-bottom: 1px solid #d6d3d1; padding: .75rem; text-align: left; }
```
