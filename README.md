# Vibe Design Playbook

**31 copy-paste prompts for fixing UIs that look AI-made.** Use them with Claude Code or Codex to polish color, type, spacing, motion and more.

AI-built screens often share the same defaults: purple gradients, cards inside cards, a tiny uppercase label above every heading. Banning one only moves the agent to the next default, so the [list of patterns to avoid](guides/anti-patterns.md) also says what to use instead.

Each prompt comes with example code. The repository also has design tips, a review checklist, notes on six reference sites, and a comparison of nine UI component and motion libraries.

This repository is not a dump of paid prompts from MotionSites or any other service. It summarizes publicly available service descriptions with sources, and the prompts were written separately for real design edits. It is not affiliated with any of the services it mentions.

## For AI agents

Read [AGENTS.md](AGENTS.md) or use the [repository skill](.agents/skills/vibe-design-review/SKILL.md). The offline [router](scripts/route.py) picks one prompt from [the catalog](prompts/catalog.json) and defaults to analysis. [llms.txt](llms.txt) is the short discovery index.

## Claude Code and Codex explorer skill

Use the separate **vibe-design-explorer** skill to find prompts, guides, examples and source notes without reading the entire repository. Claude Code uses `/vibe-design-explorer`; Codex uses `$vibe-design-explorer`. Both can also select the skill for a matching repository-discovery request.

Preview personal installation from a trusted local checkout, then apply it:

```sh
python3 scripts/install_explorer.py
python3 scripts/install_explorer.py --apply
```

The installer links the host-specific skills into `~/.claude/skills` and `~/.agents/skills`, refuses to overwrite existing skills, and performs no download or host configuration changes. Local updates are visible through those links. See [installation, examples and limits](guides/agent-skills.md).

## Quick start

Give an agent this repository link and a short task, such as “Improve this calendar so I can find today's appointments quickly.” Provide access to the target project or screen; no form or prompt selection is required. The [purpose-first workflow](guides/from-link-to-design.md) tells the agent to identify the user task, justify visible elements, make the scoped change, and verify the result in the rendered screen.

Start with the [advanced original examples](examples/originals/README.md): live screens, exact upstream code, and the behavior to study. The [three before/after fixtures](examples/fixtures/purpose-first/README.md) are regression and teaching aids, not a gallery of finished product design. Use the [one-command evaluation protocol](guides/one-command-evaluation.md) to compare revisions on unfamiliar tasks.

## Shortcuts by situation

| Situation | Prompt to use first |
| --- | --- |
| I don't know what is wrong | [Audit the current screen](prompts/02-design-audit.md) |
| I have a reference but can't apply it | [Extract principles from a reference](prompts/03-reference-analysis.md) |
| The type is noisy and the spacing is awkward | [Typography](prompts/06-typography.md), [Spacing and alignment](prompts/07-spacing-layout.md) |
| The sign-up or purchase button doesn't stand out | [CTA](prompts/10-cta.md), [Pricing](prompts/11-pricing.md) |
| It breaks on mobile | [Responsive](prompts/15-responsive.md) |
| The motion feels stiff or excessive | [Small motion](prompts/19-micro-interactions.md), [Scroll and 3D decision](prompts/20-cinematic-motion.md) |
| It's "done" but I'm still uneasy | [Review](prompts/23-before-after-review.md), [Checklist](guides/checklist.md) |

## Contents

- [All 31 prompts](prompts/README.md)
- [Example code for every prompt](examples/code/README.md)
- [Openly licensed third-party prompt originals](third-party/README.md)
- [Workflow and tool usage](guides/workflow.md)
- [Safe use of external references](guides/reference-safety.md)
- [Read and verify a linked source before summarizing it](guides/source-intake.md)
- [Repository review and priorities](guides/repository-review.md)
- [Design improvement tips](guides/design-tips.md)
- [Completion checklist](guides/checklist.md)
- [Design patterns AI should avoid](guides/anti-patterns.md)
- [Recent design case studies and their evidence](resources/design-case-studies.md)
- [Comparison of six reference sites](resources/sites.md)
- [Nine UI component and motion libraries](resources/component-libraries.md)
- [Animation tools by job: UI, video, canvas and 3D](resources/animation-repos.md)
- [Sources, scope of verification, and how to update](resources/sources.md)
- [Live tuning panels for UI and 3D](guides/live-tuning.md)
- [Runnable AI approval before/after](examples/fixtures/agent-approval/README.md)
- [Landing page example](examples/landing-page.md)
- [Work brief template](examples/brief-template.md)

## Prompt groups

| Group | Prompts | Purpose |
| --- | --- | --- |
| Start | 01–04 | Brief, audit, reference analysis, visual direction |
| Foundations | 05–08 | Tokens, typography, spacing, color |
| Screens | 09–14 | Hero, CTA, pricing, forms, footer, navigation |
| Implementation | 15–18 | Responsive behavior, UI states, copy, imagery |
| Motion | 19–20 | Micro-interactions, scroll and 3D decisions |
| Review | 21–24 | Accessibility, performance, before/after, final polish |
| Tools | 25–31 | MotionSites, Studio, CTA Gallery, Fontshare, Footer Design, 60fps, live tuning |

Each prompt has the same shape: inputs as `{{placeholders}}`, numbered steps, a `Done when:` line, and a shared `Common rules:` block. Copy the whole code block into your AI tool.

## Scope of verification

The six-site guide was checked on **2026-12-15** and the component-library guide on **2026-12-21**, against public sources. This is not a record of testing paid accounts, real generated sites, or the conversion results of individual examples. Prices and plan limits may change.

The prompts do not assume a tech stack. Screen inspection, browser, MCP, and video analysis features depend on the AI environment you run them in. When a tool is missing, leave what you could not check marked as unverified.

## Verify changes

Run `sh scripts/check.sh` with Python 3.9+ and Node.js 20+; GitHub Actions runs the same offline check. On macOS, add `--webkit` to exercise the actual browser fixtures. See [verification](guides/verification.md) for what each check establishes. A green check does not replace visual review.

## Contributing

A new prompt should state its inputs, its scope, and a done-when line, and keep the common rules. Update `prompts/catalog.json` and the prompt index together. For service features and prices, record the check date and the official source. Do not commit paid originals, clips, screenshots, or font files without confirming the terms of use.

## License

The original prompts and guides in this repository are released under the [MIT License](LICENSE). Files in [third-party](third-party/README.md) keep their own licenses. Names, brands, paid content, and assets of third-party services remain with their owners; see [NOTICE](NOTICE.md).
