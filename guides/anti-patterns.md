# Design patterns AI should avoid

Generated screens are often recognizable not because they are ugly but because they look the same everywhere. Use this list when reviewing or polishing a screen.

Checked on 2026-12-17. Written in our own words from the [sources](#sources) below.

## How to use it

- **Standard** items below have a published accessibility criterion. Fix them.
- **Taste** items are judgment calls by the authors of those sources, not research findings. Keep one if the brand or the content gives a reason, and say what the reason is.
- Do not just ban a pattern. An agent told "no purple" moves to the next default. Say what to use instead and why it fits this product.

## Standard

| Avoid | Threshold | Criterion |
| --- | --- | --- |
| Low-contrast text | 4.5:1, or 3:1 for large text | [WCAG 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) (AA) |
| Faint icons, field borders, or focus rings needed to use the UI | 3:1 | [WCAG 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) (AA) |
| Small click targets | 24×24 CSS px, with exceptions | [WCAG 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) (AA) |
| No visible keyboard focus | Focus indicator visible | [WCAG 2.4.7](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html) (AA) |
| Two-way scrolling on narrow screens | Content reflows at 320 CSS px | [WCAG 1.4.10](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) (AA) |
| Auto-moving content with no way to stop it | Pause, stop, or hide for motion over 5 seconds | [WCAG 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) (A) |
| Motion on interaction that cannot be turned off | Respect `prefers-reduced-motion` | [WCAG 2.3.3](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) (AAA) |

## Taste

### Color and surface

| Avoid | Instead |
| --- | --- |
| Purple-to-blue gradients, cyan or neon on dark, gradient text | One color taken from the brand, solid text |
| A framework's default palette, such as Tailwind indigo | Colors named as project tokens |
| Cream background, large serif headline, earth-tone accent applied by reflex | A palette and type chosen for this product's audience |
| Dark mode when nobody asked for it | Follow the brief or the user's system setting |
| Glows, blurred orbs, decorative grids and stripes | Flat surfaces |

### Type

| Avoid | Instead |
| --- | --- |
| Inter or another common default as the display face without a reason | A face that matches the product's tone |
| One word in a headline set in italic or another color | One style for the whole headline |
| Heading and body sizes that are nearly the same | A clear size step |
| Tiny letter-spaced uppercase labels above every heading | The heading alone |

### Layout and decoration

| Avoid | Instead |
| --- | --- |
| Hero, three equal cards, call to action, footer | A structure that follows the content |
| Cards inside cards, or a card around everything | Spacing and dividers; cards only for things you can act on |
| The same gap everywhere | Tight inside a group, generous between sections |
| Thick colored bar on one side of a rounded box | A full border, a background tint, or a label |
| Icon in a rounded tile above each heading, emoji as icons | One icon set, or no icon |
| `01 / 02 / 03` numbering on sections that are not a sequence | Plain headings |

### Copy and content

| Avoid | Instead |
| --- | --- |
| "Seamless", "empower", "supercharge", and similar filler | What the product does, concretely |
| "Not X. Just Y." lines repeated across sections | A plain statement |
| Invented metrics, testimonials, logos, or placeholder names | Real information, or mark it as missing |
| Product screenshots or browser frames drawn in CSS | A real screenshot, or nothing |
| A form that shows success without sending anything | A real request with error handling |

### Motion

| Avoid | Instead |
| --- | --- |
| Bounce and elastic easing on interface state | Ease-out |
| Marquees, pulsing dots, and blinking cursors as decoration | Motion only when something changes |
| The same lift on every card, several effects on one element | One small effect on things that respond |
| `transition: all` | List the properties; prefer `transform` and `opacity` |

## Sources

| Source | License | What it adds |
| --- | --- | --- |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache-2.0 | A larger rule list and a detector |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | MIT | Detailed gates and a lint script |
| [referodesign/refero_skill](https://github.com/referodesign/refero_skill) | MIT | A short ban list with alternatives |

Their detectors and scripts were not run for this page.
