# 05. Consolidate design tokens: example code

Prompt: [05-design-tokens.md](../../prompts/05-design-tokens.md)

Role-based tokens and one component that uses only them.

```css
:root {
  --color-bg: #ffffff;
  --color-surface: #f5f5f4;
  --color-text: #1c1917;
  --color-muted: #57534e;
  --color-border: #d6d3d1;
  --color-accent: #1d4ed8;
  --color-danger: #b91c1c;
  --space-1: .25rem;
  --space-2: .5rem;
  --space-3: 1rem;
  --space-4: 2rem;
  --radius: .5rem;
  --text-sm: .875rem;
  --text-base: 1rem;
  --text-lg: 1.5rem;
}
.card {
  background: var(--color-surface);
  color: var(--color-text);
  border: 1px solid var(--color-border);
  border-radius: var(--radius);
  padding: var(--space-3);
}
.card h3 { font-size: var(--text-lg); margin: 0 0 var(--space-2); }
.card small { font-size: var(--text-sm); color: var(--color-muted); }
```

```bash
# Find repeated raw color values before replacing them.
grep -rhoE '#[0-9a-fA-F]{3,8}\b' src --include='*.css' | sort | uniq -c | sort -rn | head
```
