# 10. Improve CTA wording and placement: example code

Prompt: [10-cta.md](../../prompts/10-cta.md)

A button with loading, failure and retry. Navigation stays a link; an action is a button.

```html
<a href="/classes">See open dates</a>
<button id="book" type="button">Book this class</button>
<p id="book-status" role="status"></p>
```

```js
const button = document.querySelector('#book');
const status = document.querySelector('#book-status');
button.addEventListener('click', async () => {
  if (button.getAttribute('aria-disabled') === 'true') return;
  button.setAttribute('aria-disabled', 'true'); // keeps keyboard focus
  button.textContent = 'Booking…';
  try {
    const response = await fetch('/api/bookings', { method: 'POST' });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    status.textContent = 'Booked. Check your email.';
    button.textContent = 'Booked';
  } catch {
    status.textContent = 'The booking did not go through. Try again.';
    button.textContent = 'Book this class';
    button.removeAttribute('aria-disabled');
  }
});
```
