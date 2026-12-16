# 01. Write a project brief: example code

Prompt: [01-project-brief.md](../../prompts/01-project-brief.md)

A filled brief for an invented booking app, and a console snippet that lists what the current screen already asks a visitor to read and do.

```text
Service: class booking for a small pottery studio (invented)
Target users: adults booking a first class on their phone
Target screen: /classes
Most important action: book a trial class
Keep as is: class names, prices, the logo

Priority: 1) what the class is  2) date and price  3) book  4) studio location
In scope: list layout, button labels, empty-date state
Deferred: payment page, admin screens
Assumption: booking does not require an account
```

```js
// Paste into the browser console.
const visible = el => el.getClientRects().length > 0;
const texts = selector => [...document.querySelectorAll(selector)]
  .filter(visible)
  .map(el => (el.getAttribute('aria-label') || el.textContent).trim().replace(/\s+/g, ' '))
  .filter(Boolean);
console.log({ headings: texts('h1,h2,h3'), actions: texts('a[href],button') });
```
