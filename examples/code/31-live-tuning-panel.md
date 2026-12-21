# Live development tuning

Run the [live tuning fixture](../fixtures/live-tuning/README.md) for a plain HTML version with six controls, named presets, baseline comparison, and explicit Apply. It exports token values only; it never writes a project file.

For a web app, map the draft to an isolated preview container's existing design tokens. Put the panel in a development-only entry point. Verify the production bundle rather than relying on a hidden panel or a secret query flag.

For a 3D scene, start with exposure, key light intensity, roughness on one material group, fog density, and camera field of view if the scene makes those useful. Capture the baseline camera transform and animation time for an equal comparison. Update simple uniform values without replacing the scene; stage mesh regeneration, expensive simulation changes, and resource-heavy post-processing for pointer release or an explicit Apply. A preset is a checked list of values, not serialized engine objects or source code.

See [the practical guide](../../guides/live-tuning.md) for guardrails and verification.
