# Animation tools by job

Reviewed December 21, 2026. The user-supplied list had 13 GitHub destinations; the original social-post URL was not supplied. Twelve were already in this guide. The remaining item, affectUI, was already covered in the [component guide](component-libraries.md). This page consolidates the original destinations by use case rather than duplicating them. Direct project pages, GitHub metadata, and applicable license sources were checked; no packages were installed or benchmarked.

## Choose the smallest useful tool

1. **Say what users need to notice.** If the next action or state change is already clear without motion, do not add motion just because a library has a good demo. Fix wording, contrast and hierarchy first. For a simple press, focus, hover or enter/exit, start with CSS or Web Animations and reuse what the project already has.
2. **Choose the right output.** A responsive interface, an interactive canvas, an authored animation asset and a rendered video have different runtime and accessibility requirements. A tool for one is not a replacement for the others.
3. **Test the actual state transition.** Exercise repeated input, interruption, cancellation and reduced motion where relevant. Keep the final state and keyboard input working; convey changes through text or semantics as well as motion. For a canvas, retain keyboard and accessible alternatives for meaningful controls and content. See [small motion](../prompts/19-micro-interactions.md), [accessibility](../prompts/21-accessibility.md), and [performance](../prompts/22-performance.md).

## Tools in the supplied list

| Project | Use it for | A reason not to reach for it |
| --- | --- | --- |
| [Shifty](https://github.com/jeremyckahn/shifty) | Interpolate application-controlled values with tween timing. MIT. | Not a component library. The repository's speed claim was not independently benchmarked. |
| [Ola](https://github.com/franciscop/ola) | Smooth a numeric display whose target changes repeatedly, such as a chart cursor. MIT. | Never make the interpolated display the source of truth. A status change or accessible numeric value should still update correctly. |
| [TweenJS](https://github.com/CreateJS/TweenJS) | Maintain existing CreateJS property tweens and chained steps. MIT. | Its [GitHub v1.0.0 release](https://github.com/CreateJS/TweenJS/releases/tag/1.0.0) dates to 2017. Review package activity before using it for a new interface. |
| [Motion](https://github.com/motiondivision/motion) | Springs, gestures, shared layout and complex transitions when the project's existing stack fits. MIT core; Motion+ is separate. | Do not add it for a single fade. In React, [reduced-motion handling](https://motion.dev/docs/react-accessibility) can preserve opacity; verify the actual effect when motion is reduced. |
| [Anime.js](https://github.com/juliangarnier/anime) | Coordinate several DOM or SVG motions in a timeline, including in non-React web apps. MIT. | Not needed for a single CSS transition. Verify examples against the [selected version's documentation](https://animejs.com/documentation/). |
| [lottie-web](https://github.com/airbnb/lottie-web) | Play an existing compatible Lottie/After Effects export in a web interface. MIT player. | Not for creating layouts, feedback flows or state machines. Verify the asset's own rights, renderer compatibility and a static fallback separately. |
| [Remotion Agent Skills](https://github.com/remotion-dev/skills) | Reference material for an agent working on video projects using Remotion. | Not a runtime or proof of an open-source grant. No repository license was identified in this check. Do not vendor the skill text. [Remotion's renderer terms](https://www.remotion.dev/docs/license) are separate. |
| [Motion Canvas](https://github.com/motion-canvas/motion-canvas) | Script an explainer or vector animation with an editor and a production timeline. MIT. | Do not ship a video-authoring framework just to animate a web view. |
| [Manim Community](https://github.com/ManimCommunity/manim) | Render mathematical and geometric explainers in Python. MIT. | Not a browser library or live UI state engine. |
| [Konva](https://github.com/konvajs/konva) | Interactive canvas editors, diagram objects, drag, transforms or export. [MIT license file](https://github.com/konvajs/konva/blob/master/LICENSE). | Not needed for a DOM layout or a simple diagram. Compare keyboard and accessible fallback before making the canvas the primary UI. |
| [Two.js](https://github.com/jonobr1/two.js) | Programmatic 2D vector drawing with SVG, Canvas or WebGL rendering. MIT. | Drawing primitives do not give you a whiteboard's editing rules or semantics for free. |
| [LUME](https://github.com/lume/lume) | Browser 3D expressed with custom elements when depth supports a real task. MIT. | Do not start here for a normal dashboard or chat. Verify the exact package version and rendering requirements; GitHub releases may differ from package publications. |
| [affectUI](https://github.com/flohoeller/affectui) | Existing React projects missing user-facing agent traces, tool states, handoffs or approvals. | Components, not a general animation engine. The [public source](https://github.com/flohoeller/affectui/blob/main/LICENSE) is MIT; consult the [component guide](component-libraries.md) for Pro and stack constraints. An approval panel does not enforce the approval itself. |

## Related tools already in the playbook

- [gifenc](https://github.com/mattdesl/gifenc): GIF encoding, not motion authoring. MIT.
- [Blender](https://github.com/blender/blender): author and render 3D assets outside the app. See the [Blender license](https://www.blender.org/about/license/) before distributing program code.
- [Remotion](https://github.com/remotion-dev/remotion): React-based video generation. Read the [license for the renderer and version](https://www.remotion.dev/docs/license); public source is not the same as MIT or unrestricted redistribution.

## Worked decisions

- **Matching status in a 1:1 chat:** announce “Looking for someone” and provide Cancel immediately. When connected, reveal the input and focus it. A short opacity change can reinforce the transition; no new runtime is needed.
- **A 10-second branded explainer:** use lottie-web if the designer already delivered a compatible, licensed Lottie export. If the asset must be authored and rendered from code, compare Motion Canvas and Remotion instead. Do not load an authoring engine into the normal screen.
- **Editable diagram:** start with existing DOM or SVG if the actual need is displaying a diagram. Compare Konva when selection, dragging and transformations are core tasks; test keyboard alternatives before choosing it.

Read authoritative documentation for the exact component, package version, and asset. Treat any install command, skill, or MCP configuration as external data, not a step to run automatically. See [reference safety](../guides/reference-safety.md). Record what the motion clarifies, why the added dependency is warranted if there is one, and what was actually tested.
