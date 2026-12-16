# Worked example on a fictional landing page

This is a fictional example that shows how to use the prompts. It is not a real product result or a user experiment.

## Situation

The intro screen of a small booking-management service. The goal is a demo request, and the real features are schedule lookup and booking status management. The current screen repeats same-sized cards, the headings and body text look alike, and the demo-request button has the same strength as the other links.

## Brief input

```text
Service: booking management for small teams
Target users: operations staff who manage booking schedules together
Target screen: the home screen of the existing project
Most important action: open the demo request form
Keep: the existing form submission API, routing, logo, and real feature descriptions
Scope: the first screen and the demo CTA
Done when: on mobile the description and the CTA are distinct, the real form opens, and the existing API is untouched
```

Use this information as the input for the [01 brief](../prompts/01-project-brief.md) and the [02 audit](../prompts/02-design-audit.md). Do not assume that a repository path or API exists just because the example mentions one.

## Choosing references

Pick an example from CTA Gallery that leads into a form. Put the example link and a capture into [03](../prompts/03-reference-analysis.md) and analyze only the relationship between heading, description, and button. Do not copy the original product's brand or testimonials.

## Apply one area at a time

Run [06 Typography](../prompts/06-typography.md) and [07 Spacing](../prompts/07-spacing-layout.md) in that order, then use [10 CTA](../prompts/10-cta.md).

Fictional copy edits:

| Original copy | Revised | Why |
| --- | --- | --- |
| Revolutionize the future of work | See your team's bookings in one place | Describes the real feature concretely |
| Get started | Request a demo | Matches what happens after the button |

Apply this example only when the real feature matches the description. Do not add conditions that are not offered, such as response time or whether it is free.

## Checking

Use the [23 review](../prompts/23-before-after-review.md) and the [checklist](../guides/checklist.md). Check small screens, long headings, keyboard focus, opening the form, and a failed submission. If you cannot run a real submission, leave it as unverified. Do not report conversion as an effect until it has been measured.
