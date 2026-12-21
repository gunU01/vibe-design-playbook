# From one playbook link to a verified design change

Normal request: “Use this playbook to improve this screen.” The user should not need to choose a prompt, supply a polished brief, install a tool, or assemble references. The target screen, code or mockup still has to be accessible; the playbook URL cannot replace it.

## 1. Find the smallest real target

Read the target project's own instructions, change status, and any existing DESIGN.md, tokens, or component rules. Use the user's current route or selection when it is clear. Find the task that matters most on that screen and the behavior that must remain. If you can see only code, say so. Ask for a screenshot, route, or one clarification only if no safe target can be inferred or the missing choice would change the result.

For a review or a request for inspiration, stop before editing. A request to improve the identified target authorizes scoped design edits, not new dependencies, global installations, remote writes, publication, or sharing private code. Follow the [reference boundary](reference-safety.md).

## 2. Diagnose before you pick a style

Record a compact baseline: target and role, first user action, one observed obstacle, and what must not change. Rank competing issues by impact on the main task, clarity of evidence, and cost of change. Focus first on a single obstacle. Resolve missing or inconsistent UI states, hierarchy, and navigation before ornamental motion.

| If the main goal is… | First comparison | Verify |
| --- | --- | --- |
| Completing a form, checkout, or recurring task | An existing project component or a similarly constrained flow | Main action, validation, failure recovery, keyboard focus |
| Scanning a workspace or dense dashboard | Structure, grouping, stable placement of actions | Long data, density, responsive overflow, empty state |
| Understanding or trusting an AI action | Explicit pending, decision, cancellation, and result states | Screen-reader status, Cancel/Retry, approvals and focus |
| Recognizing a brand or understanding the offer | Typography, composition and one expressive moment | Clear offer with or without images or motion, and a meaningful call to action |

Use the [case studies](../resources/design-case-studies.md) for candidate principles and the [library guide](../resources/component-libraries.md) only if a component is genuinely missing. Skip options that do not fit the target task, stack, rendering environment, license, or dependency constraints. Two good observations beat a pile of screenshots.

## 3. Change one coherent slice

Select one prompt from [the agent guide](../AGENTS.md). Reuse the existing component and tokens; don't change branding without a reason or invent claims. When a pattern is already repeated, fix the shared primitive only if changing every affected screen is in scope. Implement the small-screen and failure behavior alongside the normal state. Use native semantics and reduced-motion behavior rather than adding visual effects as a substitute for feedback.

## 4. Show evidence that fits the change

Compare the same content and viewport before and after. Check the primary action, narrow and wide layouts where relevant, one adverse state, and keyboard focus. Test touch, screen readers, reduced motion, or performance when the change touches them. Use the project's existing test entry point; record which checks ran. If the UI cannot be opened, verify code where possible and label visual and interaction checks unverified. Never substitute automated rule checks for usability evidence.

Keep the response brief:

- **Problem observed:** one concrete issue in the target screen.
- **Change and reason:** what was kept and why the change helps.
- **Evidence:** contexts checked, results, and anything unverified.


For one runnable before/after example, open the [AI approval fixture](../examples/fixtures/agent-approval/README.md). It holds the task and data constant and supplies checks that can be reused to evaluate another agent's solution.

If the interaction already works and the remaining choices are visual, use the [development-only live tuning workflow](live-tuning.md) instead of iterating through chat on incremental tweaks.
