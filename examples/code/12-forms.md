# 12. Improve forms and sign-up flow: example code

Prompt: [12-forms.md](../../prompts/12-forms.md)

Labels, autocomplete, errors beside the field, no double submit, and values kept after a failure. The server must validate again.

```html
<form id="signup" action="/api/signup" method="post" novalidate>
  <label for="email">Email</label>
  <input id="email" name="email" type="email" autocomplete="email" required aria-describedby="email-error">
  <p id="email-error" class="error"></p>
  <button type="submit">Create account</button>
  <p id="form-status" role="status"></p>
</form>
```

```js
const form = document.querySelector('#signup');
const email = form.elements.email;
const error = document.querySelector('#email-error');
const status = document.querySelector('#form-status');
const submit = form.querySelector('button');
let sending = false;

form.addEventListener('submit', async event => {
  event.preventDefault();
  if (sending) return;
  const valid = email.validity.valid;
  email.setAttribute('aria-invalid', String(!valid));
  error.textContent = valid ? '' : 'Enter an email like name@example.com.';
  if (!valid) return email.focus();

  sending = true;
  submit.textContent = 'Creating…';
  status.textContent = '';
  try {
    const response = await fetch(form.action, { method: 'POST', body: new FormData(form) });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    status.textContent = 'Account created.';
    form.reset();
  } catch {
    status.textContent = 'Could not create the account. Your input is still here; try again.';
  } finally {
    sending = false;
    submit.textContent = 'Create account';
  }
});
```
