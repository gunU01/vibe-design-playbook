# 21. Check and fix accessibility

Group: Review · Original reusable prompt

Example code: [21-accessibility](../examples/code/21-accessibility.md)

Fill in each `{{placeholder}}` and copy the whole code block. Attach any files or grant any access the prompt needs.

```text
Target: {{screen}}
Key user flow: {{flow}}

Find accessibility problems and fix them within the scope of this screen.
1. Check semantic elements, heading order, labels, and alt text.
2. Complete the flow with the keyboard only, and check focus visibility, order, and return after a modal.
3. Check text and control contrast, state cues other than color, zoom and reflow, and reduced motion.
4. Record automated and manual results separately. If you need threshold values, look up the current official WCAG documents.
Done when: reproduction steps, fixes, and re-check results are on record. Do not declare full WCAG conformance from passing automated checks.

Common rules:
- Read the repository's own instructions and any uncommitted user changes first, and stay inside the requested screen and scope.
- Keep existing features, routing, and data flow. Reuse existing components and dependencies where you can.
- If you cannot open a reference URL or see the screen, say so. Never claim to have analyzed something you did not see.
- Do not invent client logos, testimonials, user counts, discounts, or conversion rates. Mark missing real information as missing.
- For a code-change request, check the "Done when" line above. For a planning or diagnosis request, do not implement anything; report the analysis only.
- In the result, briefly state why you changed things, which checks you actually ran, and what is still open. Deploy or take payment only when asked separately.
```
