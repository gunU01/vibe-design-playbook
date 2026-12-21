# Tune visual details directly

Use this after the task flow and information hierarchy already work. A tuning panel is useful for decisions that need visual feedback and are expensive to express repeatedly: type rhythm, density, motion timing, lighting, materials, or camera framing. It is not a substitute for accessible behavior or deciding what the user needs to do.

| Target | Useful first controls | Keep fixed for comparison |
| --- | --- | --- |
| Web or Mac UI | Padding, gap, line height, radius, accent and transition duration | Same copy, data, viewport, theme, focus and UI state |
| 3D scene | Exposure, light intensity, material roughness, fog and camera field of view | Same camera pose, scene state, animation time and device/render settings |

Put the original baseline, draft preview, and applied/exported settings in distinct states. Saving a preset must not imply applying it. Label values and give bounded ranges and reset. Start with five to eight knobs only; include another control when it answers a specific decision. Capture a baseline before touching the target. For motion or expensive 3D changes, validate reduced-motion and capability fallbacks, compare the same state, and measure on the intended device before claiming a performance impact.

Use [prompt 31](../prompts/31-live-tuning-panel.md), or open the [plain HTML reference fixture](../examples/fixtures/live-tuning/README.md). The static example is stand-alone, not a package dependency or deployment recipe. In a real project, gate the entire entry point out of the release build and check the build output. Keep presets local or export explicit numeric values; do not store secrets, customer data or project source in them.
