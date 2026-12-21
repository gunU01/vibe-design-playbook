# 31. Add a live development tuning panel

Group: Tools · Original reusable prompt

Example code: [31-live-tuning-panel](../examples/code/31-live-tuning-panel.md)

Fill in each {{placeholder}} and copy the whole code block.

```text
Target: {{screen or 3D scene}}
Existing controls: {{tokens, render settings, and current baseline}}
What to adjust: {{specific visual qualities and things that must not change}}

Give me a development-only panel so I can make visual adjustments directly while keeping the baseline until I choose to apply a draft.
1. Pick five to eight high-impact parameters, grouped by job. Show each label, value, unit, useful minimum/maximum/step, and reset. Reuse the existing engine, token names, and dependency set.
2. Keep original baseline, editable draft, and explicitly applied values separate. Preview changes without writing project settings; compare the same content, viewport or locked camera and timing. Reset the draft without resetting committed values.
3. Save named, versioned presets and validate data before loading it into the draft. Export only explicitly applied values for review. If saving fails, describe whether the preset survives a restart. Do not accept commands, file paths, or code in presets.
4. Test keyboard control and reduced motion. Update cheap values live; defer expensive rebuilds or coalesce them to one frame. Run the production build and check that it contains no panel, presets, or developer-only route.
Done when: the user can adjust, reset, save/load, A/B compare, and apply without changing product behavior or shipping the panel. Report any checks you could not run.

Common rules:
- Read the repository's own instructions and uncommitted user changes first. Keep the requested screen and scope.
- Reuse existing components and dependencies. No unapproved installs, external tools, or disclosure of project data.
- Do not claim to have seen or tested something you could not access. Say which checks you ran and which remain.
- Review existing features, routing and data flow. Do not deploy unless asked.
```
