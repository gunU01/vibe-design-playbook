# From one playbook link to a verified design change

The user should not need to pick a prompt, supply a design brief, or choose a library. For an identified screen and an explicit design request, carry one coherent change from inspection through verification in the same run. For a review or inspiration request, do not edit. A playbook link alone does not authorize edits, installs, publishing, or sharing. See [reference safety](reference-safety.md).

## 1. Identify the job before picking a style

Read the target's instructions and design system. Open the actual screen if possible. For a new site, work from the user's product request, not the category name alone. Record:

> **Who** is here, **what** they came to finish, **what state** they are in, and **what must not change**.

For a flow with several steps, [map the user journey](user-journey.md) first. Identify the first meaningful action. Infer reversible choices from the project; mark assumptions. Ask only when the target is missing or the answer would change the product or scope. Never invent features, evidence, terms, or results. For an edit request on a project with no design system, write a [short DESIGN.md](design-md.md) first.

| Screen | What earns priority | What can wait |
| --- | --- | --- |
| Random 1:1 chat | Find a partner, cancel waiting, know when connected, write the first message | A brand manifesto, production controls, decorative signals that do not show state |
| Personal calendar | The selected date, scheduled items, day navigation, add an event | Hero copy, invented statistics, repeated labels |
| Booking | The service, date and time options, what selection actually does, confirmation or recovery | Decorative steps, artificial urgency, benefits the product cannot substantiate |

## 2. Make every visible element earn its place

For each heading, label, action, image, panel, badge and animation in the affected view, ask: **What would be harder to understand or do without it?** Assign one decision: keep, rewrite, move, or remove. Check real states, not just the happy-path screenshot. Do not remove context needed for usability, trust, safety, or accessibility.

- **Copy:** Combine headings or descriptions that say the same thing. Use names and verbs users recognize. “Find someone” initiates matching; “Confirm booking” commits a reservation. Do not label them “Initialize session” or “Continue” if the result can be named.
- **Hierarchy:** Give the main action unmistakable priority. Use a panel when it groups genuinely related content; do not wrap every section in another rounded box. Labels, status and decoration should not all have equal weight.
- **Style:** Keep project conventions that work. First resolve type, line breaks, spacing, alignment and contrast. Use a distinctive detail if it fits the service and does not compete with the next action. Neon is not forbidden; a glow that only reinforces a connected state earns its place more readily than a glowing page border.
- **States:** Waiting, empty, failure and success must tell users what happened and what they can do. A spinner or a color alone does not do this. The action label, visible status and focus behavior must agree.

Read at most one specialized prompt for the main obstacle unless the task genuinely spans more. References are optional and should change a concrete decision, not supply decorative defaults. Open an [advanced original](../examples/originals/README.md) when you need actual screen and code together. The [practice fixtures](../examples/fixtures/purpose-first/README.md) isolate decisions for testing rather than model finished design.

## 3. Implement the job, then look at it

Preserve task behavior, real data and project conventions. Reuse natural semantics and existing primitives. Where there is a genuine visual choice, compare two treatments with the same content, goal, state, and viewport. Do not make users approve routine visual decisions or run the tools themselves. Do not widen scope or add dependencies on the strength of a reference.

For an actual design edit:

1. Capture or inspect a baseline at a narrow and a wide viewport when available.
2. Render the edit at the same sizes and follow the primary action through a changed state and a recovery or empty state. Check keyboard use and any changed status, focus or reduced-motion behavior.
3. Open the screenshot and read it; code alone does not show a button word split across lines (for Korean text, start with `word-break: keep-all`). Inspect what a person sees first; check labels, awkward wraps, optical alignment, noisy controls and competing emphasis. Fix at least one observed issue if there is one, then render the affected state again. Do not invent a problem to satisfy this step.
4. If runtime or visual access is missing, do what can be verified in code and state the exact limitation. A passing link check, DOM query or screenshot capture alone is not a visual quality verdict.

Use the target project’s existing checks. For changes to this playbook, run the [shared repository check](verification.md).

## 4. Report only what was established

Name the user's job, the most important keep/rewrite/move/remove choice, the screens and states actually checked, and what remains unverified. Do not claim conversion, preference, or accessibility conformance from fixture or browser checks.

If the interaction already works and only precise visual values are under discussion, use the [development-only live tuning workflow](live-tuning.md). Keep those controls out of the normal experience.
