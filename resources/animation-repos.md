# Open-source animation repositories

Fourteen repositories to hand to an AI coding agent when a screen, video, or asset needs motion. Checked on 2026-12-16 against each repository's GitHub metadata, README, and license file. I did not install or benchmark any of them.

## Pick by what you are making

| You need | Start with |
| --- | --- |
| UI motion in React, Vue, or plain JavaScript | [Motion](https://github.com/motiondivision/motion), [Anime.js](https://github.com/juliangarnier/anime) |
| A video rendered from code | [Remotion](https://github.com/remotion-dev/remotion), [Motion Canvas](https://github.com/motion-canvas/motion-canvas) |
| Math or concept explainer video | [Manim Community](https://github.com/ManimCommunity/manim) |
| Playback of a designer's After Effects animation | [lottie-web](https://github.com/airbnb/lottie-web) |
| Interactive 2D canvas, editors, diagrams | [Konva](https://github.com/konvajs/konva), [Two.js](https://github.com/jonobr1/two.js) |
| 3D scenes written as HTML elements | [LUME](https://github.com/lume/lume) |
| Only number interpolation or tweening | [Ola](https://github.com/franciscop/ola), [Shifty](https://github.com/jeremyckahn/shifty) |
| GIF export | [gifenc](https://github.com/mattdesl/gifenc) |
| 3D modeling, animation, rendering | [Blender](https://github.com/blender/blender) |

For a normal web screen, try CSS transitions first. Add a library when you need springs, timelines, layout transitions, or scroll-linked motion. Run [the small motion prompt](../prompts/19-micro-interactions.md) or [the scroll and 3D decision](../prompts/20-cinematic-motion.md) before choosing.

## All fourteen

Stars are rounded and will drift. "Last push" is the latest push to the repository, not the latest release.

| Repository | What it is | Language | License | Stars | Last push |
| --- | --- | --- | --- | --- | --- |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | Official agent skills for Remotion projects | TypeScript | No license file | 9.5k | 2026-12 |
| [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | Generator-based vector animation with a live editor, built for voice-over sync | TypeScript | MIT | 21k | 2026-07 |
| [motiondivision/motion](https://github.com/motiondivision/motion) | UI animation: springs, gestures, layout and scroll effects | TypeScript | MIT (Motion+ extras are paid) | 37k | 2026-12 |
| [franciscop/ola](https://github.com/franciscop/ola) | Smooth interpolation of numbers in real time | JavaScript | MIT | 2.1k | 2026-10 |
| [juliangarnier/anime](https://github.com/juliangarnier/anime) | Animation engine for CSS, SVG, HTML, Canvas, WebGL | JavaScript | MIT | 76k | 2026-12 |
| [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | Explanatory math animation engine | Python | MIT | 44k | 2026-12 |
| [jeremyckahn/shifty](https://github.com/jeremyckahn/shifty) | Small tweening engine meant to sit under higher-level tools | TypeScript | MIT | 1.8k | 2026-12 |
| [jonobr1/two.js](https://github.com/jonobr1/two.js) | 2D drawing API with SVG, Canvas, and WebGL renderers | JavaScript | MIT | 9k | 2026-12 |
| [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | Renders After Effects animations exported as JSON | JavaScript | MIT | 33k | 2025-09 |
| [CreateJS/TweenJS](https://github.com/CreateJS/TweenJS) | Chainable tweening, part of CreateJS | JavaScript | MIT | 3.8k | 2023-12 |
| [lume/lume](https://github.com/lume/lume) | Custom HTML elements for 2D and 3D, on CSS3D and WebGL | TypeScript | MIT | 1.8k | 2026-12 |
| [mattdesl/gifenc](https://github.com/mattdesl/gifenc) | Low-level, fast GIF encoder for browser and Node.js | JavaScript | MIT | 560 | 2024-09 |
| [konvajs/konva](https://github.com/konvajs/konva) | Canvas scene graph with events, drag and drop, export | TypeScript | MIT | 15k | 2026-12 |
| [blender/blender](https://github.com/blender/blender) | Read-only mirror of the 3D creation suite | C++ | GPL | 24k | 2026-12 |

The list this came from did not include [remotion-dev/remotion](https://github.com/remotion-dev/remotion) itself, but the skills repository is only useful with it, so the license note below covers it.

## Check before you use

- **Remotion is not MIT.** Its [license](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md) is free for individuals, non-profits, for-profit organizations with up to 3 employees, and evaluation. Larger companies need a paid company license.
- **remotion-dev/skills has no license file.** Install it for your own agent; do not copy its text into another repository.
- **Motion+** examples and premium APIs are paid. The core library is MIT.
- **Blender is GPL.** Using it to render your work is different from shipping its code; read the terms before the latter.
- **TweenJS** has had no push since 2023-12. For new work, prefer a maintained option.

## For AI agents

- Remotion: `npx skills add remotion-dev/skills`, or `npx remotion skills add` inside a Remotion project.
- Motion: `npx motion-ai` installs its skill and MCP servers; [motion.dev/llms.txt](https://motion.dev/llms.txt) indexes the docs.
- Others: these two are the only agent setups I confirmed. Point the agent at the official docs and pin the version, because APIs change between major versions.

These commands run third-party code. Read what they install first.

## Request template

```text
Add motion to {{screen or video}} using {{library and version}}.
1. Say what information or state change the motion shows. If there is none, stop and say so.
2. Read the official docs for this version before writing code.
3. Keep the existing content and layout, and respect prefers-reduced-motion for web UI.
4. Report the license terms that apply, and what you could not verify.
Done when: the motion runs, the static state still reads correctly, and unverified items are listed.
```
