# 17. Clean up UI copy: example code

Prompt: [17-ux-copy.md](../../prompts/17-ux-copy.md)

A before / after table, and the copy kept in one place so one concept has one word.

| Before | After | Reason |
| --- | --- | --- |
| Submit | Book this class | Says what happens |
| Error 409 | This date just filled up. Pick another date. | Problem and next step |
| No data | No classes yet. New dates open on Mondays. | Says how to proceed |

```js
export const copy = {
  book: 'Book this class',
  full: 'This date just filled up. Pick another date.',
  empty: 'No classes yet. New dates open on Mondays.',
  seats: count => `${count} ${new Intl.PluralRules('en').select(count) === 'one' ? 'seat' : 'seats'} left`,
};
```

Dates and facts above are invented. Keep only what is true for your product.
