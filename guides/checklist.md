# Completion checklist

Record each item as pass / unresolved / unverified / not applicable. For "not applicable", give the reason. This list is not a full accessibility certification or a performance guarantee.

## Scope and function

- [ ] I checked the diff to confirm user changes were preserved and nothing outside the request was edited.
- [ ] I verified existing routing, data, form submission, and key behavior.
- [ ] The target action is clear and the button wording matches what actually happens.
- [ ] No fake testimonials, clients, numbers, links, or demo copy remain.

## Visuals and content

- [ ] The hierarchy of headings, body, and secondary text is visible.
- [ ] Color, type, spacing, and corner radii are consistent for the same role.
- [ ] I tested with real Korean, English, numbers, and long content.
- [ ] I checked image crops, broken images, and alt text.
- [ ] I recorded the source and terms of every external asset I used.

## Responsive behavior and states

- [ ] I checked for overlap and clipping on small and wide screens.
- [ ] I checked enlarged text and any intermediate widths that matter.
- [ ] I checked loading, empty, error, success, and retry.
- [ ] I checked that things still work with rapid repeated actions and with back navigation.

## Accessibility and motion

- [ ] I completed the core flow with the keyboard alone.
- [ ] Focus is visible, and closing a modal returns focus to a sensible place.
- [ ] I checked labels, heading order, alt text, and status announcements.
- [ ] I measured contrast on the actual color pairs, and there are cues other than color.
- [ ] The page is usable with reduced motion and when motion assets fail.
- [ ] For AI or streaming UI, I checked meaningful status announcements, Cancel/Retry, and focus during updates with a screen reader or marked them unverified. See [WCAG 2.2](https://www.w3.org/TR/WCAG22/).

## Verification record

- [ ] I ran the relevant build, lint, and tests and recorded the real results.
- [ ] I compared before and after on the same content and viewport. If I had no "before", I labeled it a current-state check.
- [ ] When claiming a performance result, I wrote down the environment and the before/after numbers.
- [ ] I listed unchecked items and remaining problems separately.

Record format:

| Item | Verdict | Method and evidence | What is left |
| --- | --- | --- | --- |
| Example: mobile form submit | Unverified | Test API not reachable | Submit for real once connected |
