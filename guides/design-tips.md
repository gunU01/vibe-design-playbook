# Design improvement tips

Everything below is practical advice from this repository. It is not a vendor's guarantee of results and not the outcome of a conversion experiment.

## Information hierarchy

- Decide the task the user must complete on each screen first. The order of heading, description, input, and action button follows that task.
- The first screen should show who the product is for, what it solves, and what they can do next.
- Do not apply the same spacing and type rules unchanged to a data-dense tool and a promotional landing page.
- Before adding more emphasis, reduce the visual strength of the less important elements.

## Typography

- Before swapping typefaces, check size, weight, line height, and line length. The same typeface can give a different hierarchy.
- Give headings, body, and secondary text distinct roles, and reduce one-off sizes. Apart from the logo, start by considering one or two type families.
- Check Korean with real headings and body text. Do not assume the Hangul pairing is good because an English sample looks nice.
- If a font does not support Hangul, a fallback is used. Put Hangul, Latin, and numerals side by side and compare height and weight.
- Reduce web font files and weights, and check line breaks before and after loading. Check separately whether free use and redistribution of the font files are allowed.

## Spacing and layout

- Keep things inside a group close and put more space between groups. Spacing shows how content relates.
- Set a maximum content width and an alignment axis. Do not stretch body text endlessly as the screen widens.
- Before adding cards, borders, or shadows, see whether whitespace and headings alone can separate the content.
- Verify fixed heights and absolute positioning with long content, not just the length of the demo sentences.
- Group repeated spacing into tokens, but do not scale every value down uniformly for small screens.

## Color and surfaces

- Manage color by role, not decoration. Keep emphasis, error, success, and selected states from mixing.
- Reduce competing emphasis around the important action so it stands out.
- Gradients, glass effects, and shadows are not bad in themselves. Check whether they serve to separate information or a brand purpose.
- Overly faint disabled and secondary text is hard to read. Measure contrast against the real background.

## CTA, pricing, and forms

- Let the button name predict the next action. Do not unify everything under the same "Get started".
- Put the facts needed for a decision, such as price, whether sign-up is required, and the expected steps, close to the button.
- Use "recommended", "popular", and discount labels only when there is real basis for them.
- Give inputs labels and tie errors to the field that has the problem. Keep the entered values and offer a retry.
- A good-looking CTA example is a starting hypothesis. Measure real conversion separately, after defining the event and the denominator.

## Footer

- Make the list of real links first and group them by what users are trying to do.
- Do not force a huge multi-column footer onto a service with few links.
- Place support, terms, and privacy where they are easy to find. Do not pad with generated links to pages that do not exist.
- Choose large type and motion only when they suit the mood and amount of information on the whole page.

## Motion and 3D

- For each motion you should be able to say what was pressed and what changed.
- Define the start, change, and end states first. Treat timing references as a starting point and tune on real devices.
- Prefer transform and opacity for simple movement and fades, but measure the real bottleneck.
- Function must survive repeated clicks, cancelled actions, slow devices, and reduced-motion settings.
- If video or 3D fails to load, the message and the CTA should still work. Do not lock access to content behind an intro.

## How to ask the AI

- Follow "make it premium" with criteria. For example: "Make the heading contrast and the spacing between groups clear while keeping body text readable."
- Give the area to change, the features to keep, the real content, and the references together.
- Rather than changing everything at once, review one representative screen and then extend the same rules.
- When iterating, state only the conditions that changed. Do not re-derive a direction you already agreed on every time.
- A report that something was "checked" should name the environment and the method. Leave screens you did not see and checks you did not run as unverified.
