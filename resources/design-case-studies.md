# Design examples with an evidence trail

Checked **2026-12-21**. Examples were selected for different jobs, not ranked. GitHub stars indicate interest in a repository, design awards show recognition by a judging program, and a case study measures one team's results. Those signals are not interchangeable. This review used public material; we did not run a design-agent benchmark or independently test these products.

## Agent workflows and design systems

| Example and evidence | What to carry over | What not to assume |
| --- | --- | --- |
| [Impeccable](https://github.com/pbakaus/impeccable) · about **129k GitHub stars**, with a [Dec 20 release](https://github.com/pbakaus/impeccable/releases) | Separate the product context, design direction, and repeatable critique. Use deterministic warnings as inputs to a review. | Its popularity does not validate every aesthetic rule. Do not install global hooks by default. |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) · about **166k GitHub stars** | Select a design pattern from the product type and stack; keep shared decisions distinct from exceptions on one screen. | Treat its suggested system as a starting point, not a replacement for the target project's established components. |
| [Awesome DESIGN.md](https://github.com/VoltAgent/awesome-design-md) · about **143k GitHub stars**, paired with Google's [DESIGN.md format](https://github.com/google-labs-code/design.md) · about **30k GitHub stars** | Make visual rules explicit and searchable: roles for color and type, layouts, and constraints the agent can refer to on later screens. | Community analyses are not official brand guidelines, nor are they permission to clone somebody else's style or assets. |
| [shadcn/ui](https://github.com/shadcn-ui/ui) · about **131k GitHub stars** | Reuse composable, editable primitives when they match the stack. First identify the few components the change needs. | Do not install React or replace a non-React app's component system for a visual reference. Accessibility defaults still need flow testing. |
| [Chrome and note inc.](https://developer.chrome.com/blog/mwg-with-internal-component) · reported **61% to 94%** on **19 automated browser checks** | Combine platform guidance with the project's own component rules. Test the behavior generated code is meant to guarantee. | This is a reported site-specific benchmark in Chromium and WebKit, not a user satisfaction metric or an expected gain for this playbook. |

## Real screens

| Example and evidence | What to look at | When not to borrow it |
| --- | --- | --- |
| [Linear's March 2026 refresh](https://linear.app/now/behind-the-latest-design-refresh) · team-authored before/after and rationale, not a community-vote claim | Keep contextual actions in predictable locations across views; simplify dividers and visual structure before decorating. | Copy the grouping logic, not Linear's entire visual treatment or density. Task frequency and window size differ. |
| **Guitar Wiz** · [2026 Apple Design Award for Inclusivity](https://developer.apple.com/design/awards/) | Make the task understandable without relying on sight: speak the relevant state and next action, not just the control name. Verify larger text and non-color cues. | An app award does not establish conformance for your copy. Test the actual screen reader and flow on your target platform. |
| **Baseline Studio** · [Awwwards Site of the Day, Dec 20, score 7.29/10](https://www.awwwards.com/) | Use it as a reference for the visual opening of a brand or portfolio page. Ask whether one clear idea controls the first impression. | Award recognition is not evidence of conversion, accessibility, or a good pattern for a recurring workflow such as a calendar or checkout. The Awwwards homepage rotates; use its [winners archive](https://www.awwwards.com/websites/sites_of_the_day/) to find the dated entry. |

## Decisions for this playbook

1. Start with observations about the target product, then read one relevant prompt. Do not generate a new design system when the product already has one.
2. Pull at most two useful references: one for the problem and an optional second for a verification gap. Every reference must change a specific decision.
3. Give checks and requirements separate weight. A lint flag, GitHub star count or award is supporting evidence; none overrides the user's goal or project constraints.
4. Keep an auditable verdict: what changed, what was tested, and what the agent could not see or verify.

Use the [link-only workflow](../guides/from-link-to-design.md) to put these decisions into practice.
