# AI approval flow: same screen, before and after

Open [index.html](index.html) in a browser and switch **Before / After**. Both versions show the same release note and destination. All publish/cancel/fail operations are simulated; the fixture never connects to an AI, uses credentials, or writes to a workspace.

## What the design change is for

A workspace member should know **what** the agent will publish and **where** before allowing it. A second press must not cause a second publish. A failed or cancelled run should leave the draft intact and explain what to do next.

| Question | Before | After |
| --- | --- | --- |
| When does publish start? | The first button starts the mock action. | Review shows the item, destination and visibility; only explicit confirmation starts the mock action. |
| What if I press it twice? | Two mock requests are recorded. | A busy guard accepts one confirmation. Published stays inert. |
| What if I cancel? | No approval or pending cancellation. | Close the dialog without submitting, or cancel the pending simulation and keep the draft. |
| What if it fails? | A message appears without explicit recovery. | The draft stays; the user sees an explicit review-and-retry path. |
| Can I keep my place? | No approval dialog or live status. | Cancel receives initial focus, focus returns on close, and the live region is updated by state rather than by token. |

## Verify on Mac

    sh scripts/check_approval_fixture.sh

Run from the repository root. Success means WebKit exercised the baseline at 390px and the revised flow at 390px and 1100px. The suite checks horizontal overflow, dialog focus, cancel before or during submission, failed publish and retry, and duplicate mock requests. It does not prove WCAG conformance. Real keyboard Tab/Escape, a screen reader announcement, and visual comparison on the target device need a separate manual pass.

## Reuse as a one-link evaluation

For a walkthrough, point an agent at the playbook and this fixture's **Before** view and ask only “Improve this approval screen.” Compare its changes against the same task outcomes, not the exact styling in this example. This is an open example: the comparison solution is visible in the repository, so success here is not a blind benchmark. For a blind evaluation, use a separate, unseen screen with comparable approval, cancel, and failure requirements. No model benchmark was run.

Related: [link-only workflow](../../../guides/from-link-to-design.md), [accessibility prompt](../../../prompts/21-accessibility.md), [before/after review](../../../prompts/23-before-after-review.md).
