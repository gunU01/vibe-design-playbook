# 16. Loading, empty, error, and success states: example code

Prompt: [16-ui-states.md](../../prompts/16-ui-states.md)

One render function per request, with loading, empty, error and success. A newer request cancels the older one.

```html
<input id="query" type="search" aria-label="Search classes">
<p id="state" role="status"></p>
<button id="retry" type="button" hidden>Try again</button>
<ul id="results"></ul>
```

```js
const query = document.querySelector('#query');
const state = document.querySelector('#state');
const retry = document.querySelector('#retry');
const results = document.querySelector('#results');
let controller;

async function search() {
  controller?.abort();
  controller = new AbortController();
  const { signal } = controller;
  state.textContent = 'Loading…';
  retry.hidden = true;
  results.replaceChildren();
  try {
    const response = await fetch(`/api/classes?q=${encodeURIComponent(query.value)}`, { signal });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const items = await response.json();
    if (signal.aborted) return;
    state.textContent = items.length
      ? `${items.length} found`
      : query.value ? 'No matches. Try another word.' : 'No classes yet. Check back next week.';
    results.replaceChildren(...items.map(item => {
      const li = document.createElement('li');
      li.textContent = item.name;
      return li;
    }));
  } catch {
    if (signal.aborted) return;
    state.textContent = 'Could not load classes.';
    retry.hidden = false;
  }
}
query.addEventListener('input', search);
retry.addEventListener('click', search);
search();
```
